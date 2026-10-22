import hashlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
import zipfile
import zlib

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/trimui-brick-setup/scripts"


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


snap = load("card_snapshot")
rom = load("rom_identity")


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.base = Path(self.temporary.name)
        self.card = self.base / "card"
        self.card.mkdir()
        self.name = "saves/测试游戏.srm"
        self.file = self.card / self.name
        self.file.parent.mkdir()
        self.data = bytes(range(256)) * 4
        self.file.write_bytes(self.data)

    def test_roundtrip_is_byte_exact_and_source_unchanged(self):
        target = self.base / "backup"
        manifest = snap.backup(self.card, [self.name], target)
        self.assertEqual((target / "files" / self.name).read_bytes(), self.data)
        self.assertEqual(self.file.read_bytes(), self.data)
        self.assertEqual(snap.verify(target / "files", manifest), 1)
        self.assertEqual(snap.verify(self.card, json.loads((target / "manifest.json").read_text("utf-8"))), 1)

    def test_same_length_corruption_is_detected(self):
        manifest = snap.backup(self.card, [self.name], self.base / "backup")
        self.file.write_bytes(b"x" * len(self.data))
        with self.assertRaisesRegex(ValueError, "Content differs"):
            snap.verify(self.card, manifest)

    def test_existing_snapshot_is_not_overwritten(self):
        target = self.base / "backup"
        snap.backup(self.card, [self.name], target)
        self.file.write_bytes(b"new progress")
        with self.assertRaises(ValueError):
            snap.backup(self.card, [self.name], target)
        self.assertEqual((target / "files" / self.name).read_bytes(), self.data)

    def test_missing_file_fails_before_creating_backup(self):
        target = self.base / "backup"
        with self.assertRaises(ValueError):
            snap.backup(self.card, [self.name, "missing.sav"], target)
        self.assertFalse(target.exists())

    def test_traversal_absolute_and_ambiguous_paths_are_refused(self):
        outside = self.base / "private.sav"
        outside.write_bytes(b"private")
        for name in ["../private.sav", "/private.sav", "C:/private.sav", "saves/../saves/测试游戏.srm", "saves//测试游戏.srm", "saves\\测试游戏.srm", "saves/测试游戏.srm.", "saves/测试游戏.srm "]:
            with self.subTest(name=name), self.assertRaises(ValueError):
                snap.selected_path(self.card, name)
        self.assertEqual(outside.read_bytes(), b"private")

    def test_link_outside_card_is_refused(self):
        outside = self.base / "outside.sav"
        outside.write_bytes(b"private")
        link = self.card / "link.sav"
        try:
            link.symlink_to(outside)
        except OSError:
            self.skipTest("Symlink creation unavailable for this account")
        with self.assertRaises(ValueError):
            snap.selected_path(self.card, "link.sav")

    def test_backup_on_card_and_case_collisions_are_refused(self):
        with self.assertRaises(ValueError):
            snap.backup(self.card, [self.name], self.card / "backup")
        with self.assertRaises(ValueError):
            snap.backup(self.card, [self.name, self.name.upper()], self.base / "backup")
        self.assertFalse((self.card / "backup").exists())

    def test_changed_backup_and_wrong_root_are_detected(self):
        target = self.base / "backup"
        manifest = snap.backup(self.card, [self.name], target)
        (target / "files" / self.name).write_bytes(b"damaged")
        with self.assertRaises(ValueError):
            snap.verify(target / "files", manifest)
        other = self.base / "other-card"
        other.mkdir()
        with self.assertRaises(ValueError):
            snap.verify(other, manifest)


class IdentityTests(unittest.TestCase):
    def test_hashes_are_uncompressed_content_hashes(self):
        data = bytearray(1024)
        data[0xAC:0xB0] = b"TEST"
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "game.zip"
            with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
                archive.writestr("folder/game.gba", data)
                archive.writestr("readme.txt", "metadata")
            result = rom.identify(path)
            self.assertEqual(result["header_game_code"], "TEST")
            self.assertEqual(result["sha256"], hashlib.sha256(data).hexdigest())
            self.assertEqual(result["crc32"], f"{zlib.crc32(data):08X}")
            self.assertEqual(list(Path(folder).iterdir()), [path])

    def test_multiple_roms_require_explicit_choice(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "games.zip"
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("a.gb", b"one")
                archive.writestr("b.gb", b"two")
            with self.assertRaises(ValueError):
                rom.identify(path)
            result = rom.identify(path, member="b.gb")
            self.assertEqual(result["sha256"], hashlib.sha256(b"two").hexdigest())

    def test_nds_crc_conventions_are_labeled_separately(self):
        data = bytearray(1024)
        data[12:16] = b"TEST"
        result = rom.inspect_stream(io.BytesIO(data), "game.nds", 1024)
        crc = zlib.crc32(data[:512])
        self.assertEqual(result["header_game_code"], "TEST")
        self.assertEqual(result["crc32_first_512"], f"{crc:08X}")
        self.assertEqual(result["crc32_first_512_without_final_xor"], f"{crc ^ 0xffffffff:08X}")

    def test_size_limit_prevents_unbounded_read(self):
        with self.assertRaises(ValueError):
            rom.inspect_stream(io.BytesIO(b"x" * 20), "game.gba", 10)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "game.zip"
            with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
                archive.writestr("large.gba", b"x" * 1000)
            with self.assertRaises(ValueError):
                rom.identify(path, max_bytes=10)


if __name__ == "__main__":
    unittest.main()
