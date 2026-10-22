# Cheat identity and enablement

Separate four stages: a database candidate exists; the exact ROM revision matches; the installed emulator accepts the format; the expected behavior was observed. Report these distinctly.

## Match the game

Use `scripts/rom_identity.py <rom>` to get uncompressed-content hashes and available header fields. For ZIPs with multiple candidate ROMs, specify `--member`; the helper never extracts archives. Use an authoritative DAT or the database's own identity format to match region and revision. Header game IDs are supporting evidence, not proof that a translation or hack has the same memory layout as its base game.

- GBA: verify region/revision and emulator-specific code format. mGBA and gpSP accepting similar-looking strings does not prove the same code works in both. Do not generalize an observed RAM address conversion to every cheat type.
- GB/GBC and other RetroArch cores: inspect the code handler expected by the core and retain conditional/master codes when the database requires them.
- PS1: use disc identity and revision; a localized title alone is insufficient.
- PSP: match the disc ID and active PPSSPP profile; follow its CWCheat format and toggle semantics.
- NDS: `usrcheat.dat` commonly indexes game code plus a header-derived checksum. Confirm the parser's CRC convention; standard CRC-32 and a non-final-XOR value are different. Translations can invalidate an otherwise matching ID.
- Arcade: match short ROM set name and core/database version. Some native cheat menus reset on boot. Do not promise that RetroArch's automatic `.cht` setting controls those menus.

## Prepare useful toggles

Translate labels into plain descriptions such as health, ammo, or money, keeping original labels as provenance when useful. Put common survival options first. A user request to “enable cheats by default” authorizes the chosen compatible codes, not mutually exclusive region variants, item/quest unlocks, or every code in a database.

Choose one coherent code source per ROM, retain prerequisites, and detect basename collisions. If two ROM revisions share a basename, an automatically loaded file may select the wrong codes. Resolve that without renaming an existing library unless the user asked for reorganization.

Automatic activation should use exact or adequately tested matches. Keep filename-only candidates off until tested. For persistent progression edits (money, wallet capacity, all items), explain the effect and use an appropriate save backup. A high money value can exceed the current wallet; health set to a large value is not necessarily damage immunity.

## RetroArch example workflow

Read the installed core's actual library name and `cheat_database_path`. The observed stock card used `.retroarch/cheats/<Core>/<ROM basename>.cht`; verify automatic loading in the installed build, including ZIP aliases, rather than assuming this naming rule is universal.

Relevant settings include `apply_cheats_after_load`, `apply_cheats_after_toggle`, and `quick_menu_show_cheats`. Preserve unrelated global options. In the game, locate RetroArch's Quick Menu → Cheats, load the matching file if necessary, enable the desired entry and apply changes. Local frontends can put RetroArch behind a different menu button/label.

Start with one backed-up game. Confirm original progress loads and the actual requested effect works, then expand. Store unmatched, ambiguous, configured, enabled, and hardware-confirmed counts separately. Do not describe every installed code as tested.
