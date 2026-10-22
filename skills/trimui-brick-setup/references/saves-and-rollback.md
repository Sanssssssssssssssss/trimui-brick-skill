# Save protection and rollback

Start from the launch script and emulator configuration. The paths below are observed examples, not a schema shared by every firmware.

| Stack | Places to inspect |
| --- | --- |
| Stock RetroArch | `RetroArch/retroarch.cfg`, `.retroarch/saves`, `.retroarch/states`, game-adjacent hidden directories such as `.mgba_libretro` |
| Franchise collections | `Best/<collection>/launch.sh`, `Best/<collection>/Roms`, the selected core and ROM basename |
| DraStic | The launched DraStic directory's `backup`, `savestates`, `config`, and any redirected `states` / save path |
| NextUI / MinUI DS pak | The installed pak's launch script; upstream currently documents `Saves/NDS` and `.userdata/shared/NDS-advanced-drastic` |
| PPSSPP | The active profile's `PSP/SAVEDATA` and `PSP/PPSSPP_STATE`; trace redirection rather than guessing the profile |

For each selected game collect its normal save plus all state slots, state screenshots, and metadata. Preserve ROM hash, core identity/version, and the launch path as local evidence. A save state may be tied to an exact emulator build; changing cores is a separate migration, even when `.sav` files are portable. ZIP member names and launcher aliases can produce different save names.

## Helper commands

Create a UTF-8 JSON file listing exact card-relative files, for example:

```json
[
  "RetroArch/.retroarch/saves/Example Game.srm",
  "Best/example/Roms/.mgba_libretro/Example Game.0.state",
  "RetroArch/.retroarch/config/mGBA/mGBA.cfg"
]
```

Run from the skill directory; choose the current card root and a new computer-side destination:

```powershell
python scripts/card_snapshot.py backup --root X:/ --files-from selected-files.json --dest C:/handheld-backups/run-001
python scripts/card_snapshot.py verify --root C:/handheld-backups/run-001/files --manifest C:/handheld-backups/run-001/manifest.json
python scripts/card_snapshot.py verify --root X:/ --manifest C:/handheld-backups/run-001/manifest.json
```

The last command checks that the selected source files still match the snapshot. If the list includes intentionally changed configurations, verify unchanged saves with a separate save-only manifest and verify changed configurations against the deployment record. The tool does not identify the physical device: do that before using a drive root. It rejects path escapes, links/junctions, ambiguous path spelling, existing backup destinations, and backups placed inside the source root.

## Deployment record

Record each relative destination, whether it existed, original SHA-256, staged SHA-256, and its backup path. Keep the record outside the card. Build the record from a whitelist, not an unrestricted copy of the task folder. Keep personal paths, device serials, saves, screenshots and ROM inventories out of public repositories.

Restore only the files from this change. Compare current hashes against the deployed hashes first; preserve any subsequent user edits before restoring older configuration. Restore replacements from verified backups and move added files out of active configuration paths. Do not restore older save files just to undo a visual change. Recheck the affected configuration and unchanged saves, then safely eject.

Never run a previous deployment script against a new session without regenerating its plan: it may reset recent preferences or compare against stale save hashes. A partial backup is not a full-card recovery image.
