<h1 align="center">
  <img src="./docs/wordmark.svg" width="366" alt=""><br>
  <sub>TRIMUI Brick Setup</sub>
</h1>

<p align="center">
  <a href="./README.md">简体中文</a> &nbsp;·&nbsp; <strong>English</strong>
</p>

<p align="center">
  <img src="./docs/pit-stop.webp" width="100%" alt="A miniature pit crew tunes a purple handheld while a forklift carries its memory card to a padded case.">
</p>

<p align="center">
  <strong>Give your Game Boy games a bezel. Keep the GBA scaling you like.</strong><br>
  Codex backs up the saves and settings you choose before tuning your Brick or Brick Pro.
</p>

<p align="center">
  <strong><a href="#install">Install</a></strong> &nbsp;·&nbsp; <a href="#connect-a-card-for-the-first-time">First connection</a> &nbsp;·&nbsp; <a href="./skills/trimui-brick-setup/references/saves-and-rollback.md">Rollback</a> &nbsp;·&nbsp; <a href="./skills/trimui-brick-setup/references/sources-and-validation.md">Hardware tests</a>
</p>

Tell Codex which systems to tune and which settings to keep. It follows the launch scripts on your card to find the active emulator, core and configuration files.

## Install

Copy the entire [`trimui-brick-setup` directory](skills/trimui-brick-setup) into `~/.codex/skills/`. On Windows this is usually `%USERPROFILE%\.codex\skills\`. If you already have a copy, compare the versions and back up the old one first. Check for the file below, then start a new Codex session.

```text
~/.codex/skills/trimui-brick-setup/SKILL.md
```

## Connect a card for the first time

Save and exit the game. Wait for writes to finish, then enable USB storage or power off the handheld and use a card reader. Cancel any unexpected format or repair prompts.

**Start with an inspection.** Replace *Lighthouse* with the name of your game.

> Use `$trimui-brick-setup` to inspect the Brick Pro I just connected. Keep the card read only. Find the active core, regular save and all save states for Lighthouse. Show me the backup list and wait for confirmation.

**Request a specific change** once you’ve checked the list.

> Use `$trimui-brick-setup` to back up my Lighthouse saves and the settings you’ll edit to my computer. Verify the copies, then add bezels to GB and GBC only. Keep the GBA scale and my game categories. Show me where the backup is and how to undo the changes.

Recheck the drive letter and device on every connection. The Brick is TG3040 and the Brick Pro is TG4040. Some systems share a `tg5040` folder across devices, so the folder name alone can’t identify the hardware.

## Undo a change

Before editing the card, Codex copies the selected saves and affected settings into a new folder on the computer. It verifies SHA-256 hashes and rechecks the source before writing. If the card disconnects or a protected file changes, it stops. Afterward it checks the files against the plan and records each addition and replacement.

To undo a bezel change, restore the affected settings and keep the progress you’ve made since. **A snapshot covers only the files you selected.** Firmware changes require a separate recovery plan for your model.

| Task | Guide |
| --- | --- |
| Locate saves, states and related files | [Backup lists and rollback](skills/trimui-brick-setup/references/saves-and-rollback.md) |
| Match a cheat to a specific game revision | [ROM identity, hashes and activation](skills/trimui-brick-setup/references/cheats.md) |
| Adjust themes, filters, bezels and scale | [Display settings](skills/trimui-brick-setup/references/visuals.md) |
| Change the DS screen layout or check a port | [DraStic and PortMaster](skills/trimui-brick-setup/references/ds-and-ports.md) |

## Hardware coverage

On a Brick Pro TG4040, the setup included a verified backup of selected saves, configuration changes and checks on protected files. A user reported full health in one GBA game. The original Brick still needs hardware testing. Confirm bezel fit, filter performance and DS button mappings on your own build. [Sources and validation details](skills/trimui-brick-setup/references/sources-and-validation.md)

After ejecting safely, reopen the game and load your latest save. Then check the picture, controls and frame rate.

## Use the backup tools directly

The helpers use the Python 3.11+ standard library. In `skills/trimui-brick-setup/`, prepare [`selected-files.json`](skills/trimui-brick-setup/references/saves-and-rollback.md#helper-commands) with exact paths relative to the root of the card. Replace `X:/` with the drive you just identified. Pick a new destination on your computer.

```powershell
python scripts/card_snapshot.py backup --root X:/ --files-from selected-files.json --dest C:/handheld-backups/run-001
python scripts/card_snapshot.py verify --root C:/handheld-backups/run-001/files --manifest C:/handheld-backups/run-001/manifest.json
```

[`card_snapshot.py`](skills/trimui-brick-setup/scripts/card_snapshot.py) copies and verifies selected files. [`rom_identity.py`](skills/trimui-brick-setup/scripts/rom_identity.py) identifies a ROM or a selected member of a ZIP archive. Both helpers read the source card without writing to it.

Run `python -X utf8 -m unittest discover -s tests -v` from the repository root. Tests use temporary files and require no handheld. Original documentation and code use the [MIT License](LICENSE). Third party assets retain their own licenses. Supply your own games, BIOS files and saves.
