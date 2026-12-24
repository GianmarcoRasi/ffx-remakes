# FFX remakes

Fan-made ways to play, rebuild and study **Final Fantasy X and X-2**: PC ports, remakes on modern engines, and decompilations, gathered in one place.

Everything here belongs to its authors. This repository links to their work and holds no copies of it, and none of the projects includes the game: you need your own copy.

Looking for mods for the HD Remaster instead? See [ffx-mods](https://github.com/GianmarcoRasi/ffx-mods).

## Which one is for you?

| You want to | Take | You need |
|---|---|---|
| Play the PS2 version on a PC, in higher resolution | [ffx-recomp](https://github.com/Squall1904/ffx-recomp) | A European PS2 disc image |
| Play the HD Remaster with new graphics and a new interface | [ffx-unity](https://github.com/clankercode/ffx-unity) | The Steam version |
| Play the HD Remaster in 64 bits, or edit its data | [ffx-rust](https://github.com/finalpantasy/ffx-rust) | The Steam version |
| Make a remake of your own | [gd-ffx](https://github.com/yutamago/gd-ffx) | The Steam version |
| Read how the game's code works | [final-fantasy-x-decomp](https://github.com/khasinski/final-fantasy-x-decomp) for FFX, [Dressphere](https://github.com/alainlacroix102/Dressphere) for X-2 | A PS2 disc image, to build it |

**[The catalogue](catalogue/remakes.md)** has more on each one: how far along it is, what it needs, how to start it and where it keeps your saves.

## All projects

As they stood on 2026-12-24.

| Project | Kind | What it is | State | Download | Licence |
|---|---|---|---|---|---|
| [ffx-rust](https://github.com/finalpantasy/ffx-rust) by finalpantasy | Port | The HD Remaster rebuilt in Rust as a 64-bit PC program, with modding tools and an editor | Playable, early test build | [v0.1.0-test4](https://github.com/finalpantasy/ffx-rust/releases) | Apache-2.0 |
| [ffx-rust](https://github.com/yutamago/ffx-rust) by yutamago | Port | The Rust rewrite of the HD Remaster that gd-ffx and FFX Unity build on | In progress, for developers | Source code only | Apache-2.0 |
| [gd-ffx](https://github.com/yutamago/gd-ffx) by yutamago | Remake front end | Godot 4 front end for ffx-rust, aimed at a community-made remake | In progress, build it yourself | Source code only | Apache-2.0 |
| [ffx-unity](https://github.com/clankercode/ffx-unity) by clankercode | Remake front end | Unity front end for ffx-rust with new lighting, high frame rates, a new interface and Lua mods | Playable, active development | [v0.1.0](https://github.com/clankercode/ffx-unity/releases) | Unlicense |
| [sin-and-spira-recomp](https://github.com/finalpantasy/sin-and-spira-recomp) by finalpantasy | Test project | Windows graphics and timing tests for the Rust engine | Not a game to play; archived by its author | Source code only | None |
| [ffx-recomp](https://github.com/Squall1904/ffx-recomp) by Squall1904 | Port | Native PC version of the PS2 game, translated from your own disc | Playable, regular releases | [v1.0.12](https://github.com/Squall1904/ffx-recomp/releases) | See project |
| [final-fantasy-x-decomp](https://github.com/khasinski/final-fantasy-x-decomp) by khasinski | Decompilation | The PS2 game's code rewritten in C that compiles to the original | All catalogued functions matched in C | Source code only | MIT |
| [Dressphere](https://github.com/alainlacroix102/Dressphere) by alainlacroix102 | Decompilation | The FFX-2 PS2 game's code rewritten in C that compiles to the original | In progress: 95.6% of functions, 84.5% of code bytes | Source code only | None |

"None" under Licence means GitHub recognises no licence, so ask the author before you reuse or share the files. Smaller projects, such as blitzball recreations, are in [others found](catalogue/others.md).

## Before you play

- **Back up your saves.** `finalpantasy/ffx-rust` uses the same saves and settings as the normal game.
- Most of these are early versions, and none has been tested for this list. A Windows Defender scan of the source code and the Windows builds found no threats on 2026-12-24, but that is no guarantee, and it doesn't cover later versions.

## Getting the whole collection

You need [Git](https://git-scm.com/) and Python 3.9 or newer.

```
git clone https://github.com/GianmarcoRasi/ffx-remakes.git
cd ffx-remakes
git -c core.longpaths=true submodule update --init --jobs 4
git -C submodules/clankercode-ffx-unity submodule update --init --depth 1
python scripts/fetch_builds.py
```

The third command downloads every project's source code with its history, about 3 GB. The fourth gets the two projects FFX Unity is built from. The last one downloads the ready-to-run Windows builds and unpacks them, about 1.1 GB, without starting anything.

| Folder or file | What it holds |
|---|---|
| `submodules/` | Each project's source code, as a git submodule pinned to one version |
| `remakes/` | The Windows builds. It appears once you run `fetch_builds.py`, and isn't part of the repository |
| `catalogue/` | The catalogue, other projects found, and the list of builds |
| `registry.json` | Links each folder's name, `author-name`, to the project's official name and address |
| `scripts/` | Download, update and README scripts |

To see which projects have newer versions, run `python scripts/update.py`. Add `--apply` to fetch them, which also needs the [GitHub CLI](https://cli.github.com/), signed in. A new build goes beside the old one, which is never deleted, as `ffx-recomp` keeps its saves inside its own folder.

## Suggesting a project or a correction

Is a project missing, or a description out of date? [Open an issue](https://github.com/GianmarcoRasi/ffx-remakes/issues). If you're the author of something listed here and want it changed or taken off the list, open one too.

`README.md` is written by `scripts/readme.py`, so pull requests should change `registry.json` or that script.

---

This is an unofficial fan project, not made, endorsed or supported by Square Enix. Final Fantasy is a trademark of Square Enix.
