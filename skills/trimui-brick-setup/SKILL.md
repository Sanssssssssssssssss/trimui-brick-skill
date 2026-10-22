---
name: trimui-brick-setup
description: "Configure TRIMUI Brick and Brick Pro handhelds: identify the installed OS, protect selected saves, match cheats, adjust themes and RetroArch visuals, and investigate Nintendo DS layouts. Use for a connected SD card or a configuration plan; firmware flashing requires a separate device-specific recovery plan."
---

# TRIMUI Brick / Brick Pro

Help the user play comfortably while preserving their saves and familiar game organization. Respond in their language. Identify the device and installed software before selecting a workflow.

## Identify the actual target

- Distinguish Brick TG3040, Brick Pro TG4040, and Smart Pro TG5040. Shared processor families and software platform IDs do not make firmware interchangeable. NextUI/MinUI may use `tg5040` for a Brick; a directory name alone does not identify the hardware.
- On Windows, inspect `Get-Volume`, `Get-Partition -DriveLetter <letter> | Get-Disk`, capacity, and top-level folders. Never reuse a remembered drive letter or device serial without checking the current connection.
- A USB cable does not guarantee a mounted SD card. Ask the user to save and exit their game, enable USB storage, or shut down and use a reader when required. Cancel unexpected format/repair prompts. Do not work on a card while the handheld is actively writing it.
- Read launch scripts and their selected cores. Stock-style cards often use `Emus`, `Best`, `Roms`, `RetroArch`; other systems use different layouts. Follow paths from the installed configuration, not guessed defaults.
- Discover configuration files first; avoid reading every ROM or recursively backing up the card when only one game needs protection.

## Protect the selected progress

Read [save protection and rollback](references/saves-and-rollback.md) before any writes.

1. Resolve the launch entry, actual ROM, save directories, state sidecars, and aliases. Game saves and emulator states are separate. Capture the current revision after the user's latest play session.
2. Copy the selected saves and every existing configuration that will change into a new backup directory on the computer. Record SHA-256 and verify the copies. The helper `scripts/card_snapshot.py` operates on an explicit JSON list of relative paths; it never writes to the source card.
3. Stage only the requested configuration/assets. Preserve unrelated settings and original file encoding. Keep an explicit list of additions, replacements, and their before/after hashes.
4. Before writing, recheck the device, backups, and current hashes. Stop if the device disappeared, a protected file changed, or the source cannot be read reliably. Write only the reviewed list and verify it afterward.

Respect authorization already given in the conversation. A request to configure cheats/themes does not authorize formatting, firmware replacement, library reorganization, or save migration. For a new OS, use a spare card where practical and establish model-specific recovery first.

## Choose the requested configuration

| Request | Read when needed |
| --- | --- |
| Cheats / 金手指 / automatic health or money | [Cheat identity and enablement](references/cheats.md) |
| Themes, bright filters, bezels, GB/GBC/GBA scaling | [Visual configuration](references/visuals.md) |
| NDS large/small screens, PortMaster, mistaken 3DS expectations | [DS layouts and ports](references/ds-and-ports.md) |
| Source selection or what has actually been tested | [Sources and validation boundaries](references/sources-and-validation.md) |

Do not turn one user's preference into a default for everyone. Clarify meaningful contradictions such as “GBA without borders” followed by “GB/GBA with borders”; continue work that does not depend on that choice. Preserve the existing viewport when the user already likes its size.

## Finish with evidence the user can use

Report what changed, where the backup is, how to undo it, and which checks passed. Separate file validation, database identity matching, and gameplay feedback. A successfully copied cheat is not a proven working cheat; a valid shader preset is not proof that the device GPU compiled it.

Have the user safely eject the card, exit USB storage, and restart the affected game. Ask for the smallest useful check: original progress loads, expected code activates, image fits, controls respond, and gameplay remains smooth. If the user defers this check, record it as pending and carry on with independent requested work.
