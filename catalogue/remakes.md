# Catalogue of remakes

What each project is, how far along it is and how to start it, from the projects' own pages as they stood on 2026-12-24. None of them has been tested for this catalogue. [others.md](others.md) lists related projects that aren't collected.

## Which one to pick

| To | Take | Needs |
|---|---|---|
| Play the PS2 version on a PC | [Squall1904/ffx-recomp](#squall1904ffx-recomp) | A European PS2 disc image |
| Play the HD Remaster with new graphics and a new interface | [clankercode/ffx-unity](#clankercodeffx-unity) | The Steam version |
| Play the HD Remaster as it is, in 64 bits, or edit its data | [finalpantasy/ffx-rust](#finalpantasyffx-rust) | The Steam version |
| Make a remake of your own | [yutamago/gd-ffx](#yutamagogd-ffx) | The Steam version |
| Read how the game's code works | [khasinski/final-fantasy-x-decomp](#khasinskifinal-fantasy-x-decomp), or [Dressphere](#alainlacroix102dressphere) for X-2 | A PS2 disc image, to build it |

## How they relate

Five of the eight belong to one family, built on the same Rust rewrite of the HD Remaster:

- `yutamago/ffx-rust` is the rewrite that the others name as their base.
- `finalpantasy/ffx-rust` has the same parts and goal, with player builds and a player guide.
- `yutamago/gd-ffx` shows that game through Godot.
- `clankercode/ffx-unity` shows it through Unity, with code brought over from gd-ffx.
- `finalpantasy/sin-and-spira-recomp` tests it on Windows.

The other three start from the PS2 games: `ffx-recomp`, `final-fantasy-x-decomp` and `Dressphere`.

## Playable

### Squall1904/ffx-recomp

[github.com/Squall1904/ffx-recomp](https://github.com/Squall1904/ffx-recomp)

A native PC version of the PS2 game, with the International content: Dark Aeons, Penance and the Expert Sphere Grid. It translates the game's code on your PC, from your own disc.

- **State:** playable, with regular releases. Version 1.0.12 is from 2026-12-24.
- **Needs:** an `.iso` of the European release, SCES-50490 to SCES-50494 (English, French, German, Italian or Spanish). The USA and Japanese versions don't work. Windows 10 or 11, a processor with AVX2, a graphics card with Vulkan or Direct3D 12, and about 3 GB free.
- **Start:** download the newest version from its [releases](https://github.com/Squall1904/ffx-recomp/releases) and unzip it. Put the `.iso` in `games\ffx` or choose it in the launcher, then run `FFX Recomp.exe` and press Play. The first start builds the game.
- **Adds:** up to 4x resolution, PCSX2 HD texture packs, 50 or 60 Hz, save states, game speed up to 4x, and optional Al Bhed subtitles and cheats.
- **Saves:** in `recompdata`, inside the build's own folder. Keep that folder when you move to a newer build.
- **Licence:** its own. You may read, build and play it; sharing changed versions or builds, or commercial use, needs permission.
- **More:** [README](https://github.com/Squall1904/ffx-recomp/blob/HEAD/README.md), [building it](https://github.com/Squall1904/ffx-recomp/blob/HEAD/BUILDING.md)

### clankercode/ffx-unity

[github.com/clankercode/ffx-unity](https://github.com/clankercode/ffx-unity)

A Unity front end for the HD Remaster. The game runs on ffx-rust, and Unity draws the world, battles, menus and effects.

- **State:** playable and changing daily. Version 0.1.0, from 2026-12-20, is an early test release, and its Windows build is less tested than the Linux one.
- **Needs:** the HD Remaster installed through Steam.
- **Start:** download the Windows or Linux version from its [releases](https://github.com/clankercode/ffx-unity/releases) and run it. It looks for the game in your Steam libraries and asks for the folder if it can't find it.
- **Adds:** a remastered look you can switch with F7, high frame rates, a new interface with mouse support, saving anywhere, skippable cutscenes, first- and third-person cameras, and Lua mods.
- **Saves:** in a folder of its own, `%USERPROFILE%\AppData\LocalLow\ffx-unity\FFX Unity\`. It only reads the game's folder.
- **More:** [README](https://github.com/clankercode/ffx-unity/blob/HEAD/README.md), [modding](https://github.com/clankercode/ffx-unity/blob/HEAD/docs/modding.md)

### finalpantasy/ffx-rust

[github.com/finalpantasy/ffx-rust](https://github.com/finalpantasy/ffx-rust)

The HD Remaster rebuilt as a 64-bit program in Rust, with 14,053 of the game's functions each tested against the original. It comes with FFX Studio, an editor for items, monsters, dialogue, models and more.

- **State:** early test build, `v0.1.0-test4` from 2026-12-18. Its guide says it can be slow in many scenes, that keyboards and controllers haven't been checked on real hardware, and that a start can stop with an error.
- **Needs:** the HD Remaster installed through Steam, and Microsoft's Visual C++ Redistributable (x64). The .NET 10 runtime is needed for its frame rate unlock and code mods.
- **Start:** download the newest version from its [releases](https://github.com/finalpantasy/ffx-rust/releases), unzip it, and run `ffx-rust-launcher.exe`.
- **Saves:** **it uses the same saves and settings as the normal game.** Copy `Documents\Square Enix\FINAL FANTASY X&X-2 HD Remaster` somewhere safe first. With Steam running, it also unlocks achievements on your account.
- **Limits:** FFX only, not X-2, and mods for the normal game don't work in it.
- **More:** [player guide](https://github.com/finalpantasy/ffx-rust/blob/HEAD/docs/player.md), [README](https://github.com/finalpantasy/ffx-rust/blob/HEAD/README.md)

## For developers

### yutamago/ffx-rust

[github.com/yutamago/ffx-rust](https://github.com/yutamago/ffx-rust)

The Rust rewrite that gd-ffx and FFX Unity build on. It reads, and in most cases writes back, the game's archives, tables, scripts, models, textures and motions.

- **State:** last changed on 2026-12-01. It publishes no build.
- **Needs:** the Steam version and Rust.
- **More:** [README](https://github.com/yutamago/ffx-rust/blob/HEAD/README.md), [the plan](https://github.com/yutamago/ffx-rust/blob/HEAD/docs/rewrite-plan.md)

### yutamago/gd-ffx

[github.com/yutamago/gd-ffx](https://github.com/yutamago/gd-ffx)

A Godot 4 front end for ffx-rust, meant as the base for a community remake: maps, characters and effects can be replaced one by one.

- **State:** last changed on 2026-11-18. Menus, battles, sound and saves are reported done, and tools for remastering maps are in progress. It publishes no build.
- **Needs:** the Steam version, Godot 4 with .NET, and Rust.
- **More:** [README](https://github.com/yutamago/gd-ffx/blob/HEAD/README.md), [making a remake](https://github.com/yutamago/gd-ffx/blob/HEAD/docs/remake.md), [exporting](https://github.com/yutamago/gd-ffx/blob/HEAD/docs/exporting.md)

### finalpantasy/sin-and-spira-recomp

[github.com/finalpantasy/sin-and-spira-recomp](https://github.com/finalpantasy/sin-and-spira-recomp)

Tests of ffx-rust on Windows: graphics, frame timing and the Steam save format. It isn't a game to play.

- **State:** archived by its author, last changed on 2026-11-30, so no updates are expected.
- **Licence:** none given.
- **More:** [README](https://github.com/finalpantasy/sin-and-spira-recomp/blob/HEAD/README.md)

## Decompilations

These rewrite the original game's code in C, function by function, until it compiles to the same bytes. They are for studying and building on, and give no playable PC version.

### khasinski/final-fantasy-x-decomp

[github.com/khasinski/final-fantasy-x-decomp](https://github.com/khasinski/final-fantasy-x-decomp)

Final Fantasy X for PS2, PAL version, `SCES_504.90`.

- **State:** all catalogued functions match, 11,416 in the main program and 99,548 across 584 battle effects. Naming and tidying the code goes on.
- **Needs:** your own PAL disc image, Python 3 and Docker.
- **More:** [README](https://github.com/khasinski/final-fantasy-x-decomp/blob/HEAD/README.md), [architecture](https://github.com/khasinski/final-fantasy-x-decomp/blob/HEAD/architecture.md)

### alainlacroix102/Dressphere

[github.com/alainlacroix102/Dressphere](https://github.com/alainlacroix102/Dressphere)

Final Fantasy X-2 for PS2, USA version, `SLUS_206.72`. The only project here about X-2.

- **State:** 12,017 of 12,574 functions, 95.6%, which is 84.5% of the code's bytes. Only 125 functions have verified names so far.
- **Needs:** your own USA disc image, and Linux.
- **Licence:** none given.
- **More:** [README](https://github.com/alainlacroix102/Dressphere/blob/HEAD/README.md), [progress](https://github.com/alainlacroix102/Dressphere/blob/HEAD/PROGRESS.md)
