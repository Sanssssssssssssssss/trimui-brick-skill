# Nintendo DS layouts and PortMaster

First establish whether the user means Brick/Brick Pro or a separate Android handheld. DraStic emulates Nintendo DS, not 3DS. Seeing two screens or a “3D” rendering option does not identify a 3DS emulator. Inspect launch targets and ROM types; do not promise 3DS support from a DS layout setting.

## DS layouts

Read the installed build's launch script, selected device profile, `config/drastic.cfg`, `resources/settings.json`, resolution-specific `layout.json`, and per-game overrides where present. Stock, Advanced DraStic, NextUI pak, and other distributions can have different option meanings and mappings. Do not replace a working emulator just to obtain a layout already present.

Common choices on a 4:3 screen:

| Layout | Use |
| --- | --- |
| Main screen fills display; small translucent secondary screen in a corner | Games where the second screen is a menu/map; preserve legibility and avoid covering critical UI |
| Single full screen plus a swap button | Largest picture; useful when frequent simultaneous viewing is unnecessary |
| Equal screens stacked vertically | Both screens continuously visible; suitable for games designed around the vertical relationship |

On a 1024 × 768 panel each DS screen is natively 256 × 192: full-screen is 4×; a small 256 × 192 inset is 1×; two stacked 512 × 384 screens are each 2×. Keep the 4:3 ratio for each screen. A 768 × 576 main screen plus 256 × 192 secondary can leave substantial unused area; it is a deliberate layout, not automatically a rendering defect.

Community examples favor both picture-in-picture and single-screen swapping. That is qualitative feedback, not a popularity ranking or proof of compatibility with the user's build. Check the official implementation/schema before editing numeric `mode`, `alpha`, `position`, or input IDs. Do not assume `alpha=1` means fully opaque; some builds use menu indexes. Confirm which emulated screen receives stylus input after swapping.

Upstream Advanced DraStic documents Select+Left/Right for layout, R2 for screen swap, L2 for stylus/D-pad, and Menu for settings. Its NextUI pak can use Select+Start for custom settings, while another distribution uses it to exit. Therefore read the installed profile and verify controls on the handheld before giving definitive instructions. On devices without a touchscreen, stylus control and a click binding matter as much as screen size.

For a configuration-only change, back up display/control configs and relevant saves, then edit only understood layout options. Preserve emulator binaries, cheat databases, state directories and classification. If the user only asked for research, provide the alternatives and their tradeoffs before changing DS behavior.

## PortMaster

PortMaster downloads and manages native Linux game ports on compatible handheld software. Some entries are ready to run, sometimes with demo data; commercial ports can require files from the user's purchased game. Follow the port's current instructions and verify firmware/device support. A directory bearing a game name is not proof that its assets are complete or it launches.

Before updating an installed port, locate its saves and note any engine migration warnings. Prefer the supported application install route. Keep “explain PortMaster” separate from permission to update/install ports or change OS. It does not supply a universal library of GBA/PS1 ROMs.
