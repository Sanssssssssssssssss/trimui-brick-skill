#!/usr/bin/env python3
"""Read uncompressed-content hashes and GB/GBC/GBA/NDS headers without extracting ZIPs."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile
import zlib

SUFFIXES = {".gb", ".gbc", ".gba", ".agb", ".nds", ".nes", ".sfc", ".smc", ".md", ".gen"}


def inspect_stream(stream, name, max_bytes):
    sha1, sha256, crc, size, header = hashlib.sha1(), hashlib.sha256(), 0, 0, b""
    while chunk := stream.read(1024 * 1024):
        size += len(chunk)
        if size > max_bytes:
            raise ValueError("Uncompressed size exceeds --max-mib")
        if len(header) < 512:
            header += chunk[:512 - len(header)]
        sha1.update(chunk)
        sha256.update(chunk)
        crc = zlib.crc32(chunk, crc)
    result = {"name": name, "bytes": size, "crc32": f"{crc & 0xffffffff:08X}", "sha1": sha1.hexdigest(), "sha256": sha256.hexdigest()}
    suffix = Path(name).suffix.lower()
    if suffix in {".gba", ".agb"} and len(header) >= 0xB0:
        result["header_game_code"] = header[0xAC:0xB0].decode("ascii", errors="replace")
    elif suffix == ".nds" and len(header) == 512:
        header_crc = zlib.crc32(header) & 0xffffffff
        result.update(header_game_code=header[0x0C:0x10].decode("ascii", errors="replace"),
                      crc32_first_512=f"{header_crc:08X}",
                      crc32_first_512_without_final_xor=f"{header_crc ^ 0xffffffff:08X}")
    elif suffix in {".gb", ".gbc"} and len(header) >= 0x144:
        result["cgb_flag"] = f"{header[0x143]:02X}"
    return result


def identify(path, member=None, max_bytes=512 * 1024 * 1024):
    if max_bytes <= 0:
        raise ValueError("Size limit must be positive")
    if path.suffix.lower() == ".zip":
        with zipfile.ZipFile(path) as archive:
            candidates = [item for item in archive.infolist() if not item.is_dir()
                          and (item.filename == member if member is not None else Path(item.filename).suffix.lower() in SUFFIXES)]
            if len(candidates) != 1:
                raise ValueError(f"Expected one ROM member, found {len(candidates)}; use --member with its exact name")
            info = candidates[0]
            if info.file_size > max_bytes:
                raise ValueError("ZIP member exceeds --max-mib")
            with archive.open(info) as stream:
                result = inspect_stream(stream, info.filename, max_bytes)
            result["archive"] = path.name
            return result
    if member is not None:
        raise ValueError("--member is only valid for ZIP files")
    if path.stat().st_size > max_bytes:
        raise ValueError("ROM exceeds --max-mib")
    with path.open("rb") as stream:
        return inspect_stream(stream, path.name, max_bytes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rom", type=Path)
    parser.add_argument("--member")
    parser.add_argument("--max-mib", type=int, default=512)
    args = parser.parse_args()
    try:
        print(json.dumps(identify(args.rom, args.member, args.max_mib * 1024 * 1024), ensure_ascii=False, indent=2))
    except (OSError, ValueError, RuntimeError, zipfile.BadZipFile) as error:
        parser.exit(1, f"ERROR: {error}\n")


if __name__ == "__main__":
    main()
