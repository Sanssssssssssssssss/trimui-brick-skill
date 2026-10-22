# Sources and validation boundaries

Recheck current versions and compatibility when configuring a new card. The links below are entrypoints, not instructions to install the latest release automatically.

## Primary sources

- [TRIMUI Brick firmware](https://github.com/trimui/firmware_brick)
- [TRIMUI Brick Pro firmware](https://github.com/trimui/firmware_brickpro)
- [Brick Pro SD base assets](https://github.com/trimui/assets_brickpro)
- [RetroArch overrides](https://docs.libretro.com/guides/overrides/)
- [RetroArch shader presets](https://docs.libretro.com/guides/shaders/)
- [RetroArch overlay guide](https://docs.libretro.com/guides/libretro-overlays/)
- [Libretro GLSL shaders](https://github.com/libretro/glsl-shaders)
- [Libretro cheat and metadata database](https://github.com/libretro/libretro-database)
- [FBNeo native cheats](https://github.com/finalburnneo/FBNeo-cheats)
- [MAME 2003 Plus cheat data](https://github.com/libretro/mame2003-plus-libretro/blob/master/metadata/cheat.dat)
- [Advanced DraStic](https://github.com/trngaje/advanced_drastic)
- [Advanced DraStic layouts](https://github.com/trngaje/drastic_layout)
- [MinUI / NextUI DS pak](https://github.com/josegonzalez/minui-nintendo-ds-pak)
- [NextUI documentation](https://nextui.loveretro.games/docs/)
- [PortMaster FAQ](https://portmaster.games/faq.html)
- [PortMaster game catalog](https://portmaster.games/games.html)

## Community observations, read 2026-10-22

- [Brick DS layouts and screen swapping](https://www.reddit.com/r/trimui/comments/1jxm89r/)
- [Brick Hammer: full screen and translucent secondary screen](https://www.reddit.com/r/trimui/comments/1th4hhb/brick_hummer_nds/)
- [Brick Pro DS discussion](https://www.reddit.com/r/trimui/comments/1watutk/certain_pokemon_titles_playable_on_trimui_brick/)
- [Advanced DraStic configuration and differing firmware behavior](https://www.reddit.com/r/trimui/comments/1i7cbbm/update_drastic_advanced_nds_on_the_trimui_brick/)

Use community reports for preferences and failure patterns; use installed files and upstream code/documentation to establish config behavior. A user report from NextUI does not establish that the same key mapping works on stock.

## What this skill was derived from

A Brick Pro TG4040 stock-style card was inspected and configured through Windows USB storage on 2026-10-22. Targeted saves and changed configs were backed up, deployed files were hash-verified, and selected protected files were checked unchanged. The user reported seeing full health in one GBA game. That observation does not establish damage immunity, all-code compatibility, or correctness for other ROM revisions.

The visual configuration was written and file-validated; the user deferred the hardware display/performance check and subsequently chose GBA without frames, GB/GBC with frames. No original Brick hardware test was performed for this skill. DS layout guidance was researched and installed configs inspected; controls and layout changes require build-specific verification. The helper scripts are tested against synthetic fixtures, not a guarantee of recovery from failing hardware.

No firmware flash was part of the case. This package contains original instructions and helper code, not a card image, ROMs, BIOS, commercial game assets, emulator binaries, downloaded themes, or personal backups. Upstream assets retain their own licenses.
