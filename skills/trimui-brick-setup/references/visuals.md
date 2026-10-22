# Themes, bezels and bright filters

Treat frontend theme, decorative overlay, shader, viewport, and panel brightness as separate controls. Ask only when the desired appearance is unclear. If the user likes the current image size, record its effective settings and preserve it while changing decoration or color.

## Identify effective settings

Read the global config, core override, content-directory override and game override. RetroArch applies increasingly specific `.cfg` overrides. Shader presets have their own specificity and automatic-loading switch. A GB and GBC emulator binary may expose the same `Gambatte` core name, so a core-wide bezel cannot distinguish them. Use content-directory overrides; mixed franchise folders may need per-game overrides.

Inspect PNG dimensions and alpha transparency before using a bezel. A filename containing “768P” does not prove that its viewport matches the hardware. Check full-screen overlay behavior, scale, offsets, opacity, gamepad hiding and actual image paths. Preserve the author's original assets and attribution.

## Observed 1024 × 768 example

Both original Brick and Brick Pro are documented with 1024 × 768 panels; still verify the active render size and selected resource directory. Smart Pro resources can target a different resolution.

| Content | Integer content size | Centered position |
| --- | --- | --- |
| GBA, 240 × 160 | 960 × 640 (4×) | x=32, y=64 |
| GB/GBC, 160 × 144 | 800 × 720 (5×) | x=112, y=24 |

Use these only when the selected asset has a matching window and the user wants this scale. The observed `66的768P遮罩-NEO2026` card assets had matching GBA/GBC windows; its GB frame included a partially transparent inner-edge tint. These assets are not bundled with this skill.

RetroArch 1.21 uses aspect index `23` for Custom and `22` for Core Provided; verify the installed version before hard-coding an enum. Explicit custom viewport dimensions with integer scaling disabled can still produce exact integer pixel sizes. Turning off an overlay alone does not restore an earlier viewport—restore that separately if the user requests it.

## Bright LCD example

Prefer shaders already installed on the card. In the observed `gl` setup, GLSL presets were appropriate. A two-pass candidate used original `zfast_lcd.glsl`, then `image-adjustment.glsl`:

- First pass scales to the viewport; `BORDERMULT=6`, `GBAGAMMA=0` for a light grid without the shader's GBA darkening.
- Second pass keeps black level/contrast neutral; `ia_target_gamma=1.9`, `ia_monitor_gamma=2.2`, `ia_saturation=1.05`, `ia_luminance=1.0` to lift midtones.
- Provide a one-pass image-adjustment alternative for a clear, bright image without grid.

Verify these parameter names in the installed source. This is a candidate recipe, not a measured performance guarantee. It adds brightness, not bloom. Do not stack a grid PNG and a grid shader unintentionally. Preserve a preset that can be switched off and require a real-device check for GPU compilation, crop, text readability and frame pacing.

Current case preference was GBA without a decorative frame, GB/GBC with frames. Treat that as a case example, not a universal default.

## Frontend themes

Inspect the installed theme format and resolution; a theme for another OS may be incompatible. Add distinct theme folders with a working fallback, verify config paths and PNG decoding, and check font coverage for Chinese. Record original author/source and license before redistributing assets. Popularity requires current, comparable evidence; call a theme a curated choice when that evidence is absent.

In RetroArch, shaders can be changed in Quick Menu → Shaders and saved per game, directory or core. Overlay settings may be under Settings → On-Screen Display → On-Screen Overlay. Verify the local frontend's route to RetroArch instead of inventing a universal button combination.
