# Realistic Backfire Flames (FH3)

Reworked exhaust backfire flames for **Forza Horizon 3** (Xbox One build running on **Azimuth**).
A port of our Forza Horizon 6 fire mod.

🎬 **Showcase video:** https://youtu.be/TP7c0FpMn50

📥 **Download:** [Releases](https://github.com/TheBlackHand666/FH3-Realistic-Backfire-Flames/releases/latest)

## Features
- **Blue flash, then an orange fireball** with a yellow core. No more pink tail or white blowout from vanilla.
- **Longer flame:** 0.6 s instead of 0.15–0.2 s.
- **Bigger, rounder fireball** (about 2x), more particles.
- **Ground glow:** warm orange and soft, no overexposure.
- **Flame texture** ported from our FH6 fire mod.
- ⚠️ **Includes "no wheel blur":** wheels don't blur at speed. It lives in the same file as the flame length (`GlobalCarAttributes.xml`).

Works on every car that has backfire.

## Requirements
- Forza Horizon 3, Xbox One build 1.0.125, running on Azimuth.
- Nothing else: no DLLs, no loaders.

## Install
1. Download `Realistic_Backfire_Flames_FH3_v1.0.0.zip` from **Releases** (right side of the repo page), not the green **Code** button.
2. Close the game.
3. Copy the `mediaoverride` folder from the archive into your FH3 `Mount` folder
   (the one that contains `media`, e.g. `...\Opus_1.0.125.0_x64__8wekyb3d8bbwe\Mount\`).
   If `mediaoverride` already exists, merge the folders.
4. Start the game.

## Uninstall
Delete these files from `Mount\mediaoverride`:
```
fxparticles\xboxone\ParticlesLibrary.fxb
Particles\Materials\backfire.materialbin
Particles\Materials\backfire_blue.materialbin
Particles\Materials\backfire_purple.materialbin
Particles\Textures\fire\Swatches\FIRE_Single_Frames_DIFF_909d0b21-c9ed-459f-854c-aecbfe2b9752.swatchbin
cars\_library\GlobalCarAttributes.xml
```

## Compatibility
- Conflicts with other mods that replace the same files, such as `ParticlesLibrary.fxb` (tyre smoke / dust mods) or `GlobalCarAttributes.xml`. Whichever file was copied last wins.
- Prefer the stock FH3 flame texture? Skip the `...\Swatches\FIRE_Single_Frames_DIFF_...swatchbin` file.
- Multiplayer not tested. The mod is visual only and changes local files only.

## For modders
`tools/patches.json` lists every edit (offset, vanilla value, new value). `tools/build_release.py` builds the mod from **your own** vanilla files
and aborts if any vanilla value doesn't match. Use it to merge the flames into your own `ParticlesLibrary.fxb` alongside other edits:
```
python tools/build_release.py "<path>\Mount" out [flame_atlas.swatchbin]
```

## Credits
- Mod by **TheBlackHand666**.
- Made together with the AI agent **Claude Code (Claude Opus 5.5, Anthropic)**: fxb/materialbin format and backfire shader research, patches.
- Flame texture ported from our FH6 fire mod (reworked from the vanilla FH6 texture), converted to FH3's format. Forza Horizon 3/6 and their original assets belong to Playground Games / Xbox Game Studios.
- Azimuth by the Azimuth team (azimuthforza.com).

## License
The scripts in `tools/` are MIT (see `LICENSE`). Game-derived files are shared for modding purposes only.
