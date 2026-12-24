# FFX remakes

Fan remakes, engine ports and decompilations of Final Fantasy X and X-2, started on 2026-12-24. The mods are in a repository of their own, `ffx-mods`.

- **`submodules/`** has the source code of all 8 projects, each a git submodule pinned to the version collected. They belong to their authors, under their own licences.
- **`remakes/`** has the ready-to-run Windows builds of the 3 projects that publish one. Git ignores it, so a fresh clone starts without them.
- **[The catalogue](catalogue/remakes.md)** describes each project: what it is, how far along it is, what it needs and how to start it.
- **[Others found](catalogue/others.md)** lists related projects that aren't collected here.

None of them includes the game. Each needs your own copy, and which one differs: see "Needs" below.

## Projects

| Folder | Official name | Kind | What it is | State on 2026-12-24 | Needs | Licence | Build |
|---|---|---|---|---|---|---|---|
| [finalpantasy-ffx-rust](submodules/finalpantasy-ffx-rust) | [finalpantasy/ffx-rust](https://github.com/finalpantasy/ffx-rust) | Port | The HD Remaster rebuilt in Rust as a 64-bit PC program, with modding tools and an editor | Playable, early test build | FFX HD Remaster on Steam | Apache-2.0 | v0.1.0-test4 |
| [yutamago-ffx-rust](submodules/yutamago-ffx-rust) | [yutamago/ffx-rust](https://github.com/yutamago/ffx-rust) | Port | The Rust rewrite of the HD Remaster that gd-ffx and FFX Unity build on | In progress, for developers | FFX HD Remaster on Steam | Apache-2.0 |  |
| [yutamago-gd-ffx](submodules/yutamago-gd-ffx) | [yutamago/gd-ffx](https://github.com/yutamago/gd-ffx) | Remake front end | Godot 4 front end for ffx-rust, aimed at a community-made remake | In progress, build it yourself | FFX HD Remaster on Steam | Apache-2.0 |  |
| [clankercode-ffx-unity](submodules/clankercode-ffx-unity) | [clankercode/ffx-unity](https://github.com/clankercode/ffx-unity) | Remake front end | Unity front end for ffx-rust with new lighting, high frame rates, a new interface and Lua mods | Playable, active development | FFX HD Remaster on Steam | Unlicense | v0.1.0 |
| [finalpantasy-sin-and-spira-recomp](submodules/finalpantasy-sin-and-spira-recomp) | [finalpantasy/sin-and-spira-recomp](https://github.com/finalpantasy/sin-and-spira-recomp) | Test project | Windows graphics and timing tests for the Rust engine | Not a game to play; archived by its author | FFX HD Remaster on Steam, for the game tests | None |  |
| [squall1904-ffx-recomp](submodules/squall1904-ffx-recomp) | [Squall1904/ffx-recomp](https://github.com/Squall1904/ffx-recomp) | Port | Native PC version of the PS2 game, translated from your own disc | Playable, regular releases | PS2 European disc image | See project | v1.0.12 |
| [khasinski-final-fantasy-x-decomp](submodules/khasinski-final-fantasy-x-decomp) | [khasinski/final-fantasy-x-decomp](https://github.com/khasinski/final-fantasy-x-decomp) | Decompilation | The PS2 game's code rewritten in C that compiles to the original | All catalogued functions matched in C | PS2 PAL disc image, SCES_504.90 | MIT |  |
| [alainlacroix102-dressphere](submodules/alainlacroix102-dressphere) | [alainlacroix102/Dressphere](https://github.com/alainlacroix102/Dressphere) | Decompilation | The FFX-2 PS2 game's code rewritten in C that compiles to the original | In progress: 95.6% of functions, 84.5% of code bytes | PS2 USA disc image of FFX-2 | None |  |

## Names and updates

Every folder is named `author-name`, in lowercase with hyphens. [registry.json](registry.json) links each of those names to the official one and its address.

```
python scripts/update.py                  # what has a newer version
python scripts/update.py --apply          # fetch the new source code, and look for new builds
python scripts/fetch_builds.py            # download the builds that aren't in remakes/ yet
```

- `update.py --apply` changes the folders but doesn't commit, so `git status` then shows which projects moved.
- `fetch_builds.py` checks each download against the checksum GitHub publishes, then unpacks it into `remakes/<name>/<version>/`. It never starts anything.
- A new build goes beside the old one, which is never deleted: `squall1904-ffx-recomp` keeps its saves inside its own folder.

## Before running a build

- Windows Defender found no threats in the source code or the builds on 2026-12-24. That lowers the risk but doesn't prove they are safe, and it doesn't cover later versions. None of them has been started or tested here.
- Read the project's own guide first; the catalogue links it. Back up your saves before pointing any of them at your game.

## Getting everything on another PC

```
git -c core.longpaths=true submodule update --init --jobs 4
git -C submodules/clankercode-ffx-unity submodule update --init --depth 1
python scripts/fetch_builds.py
```

The first command downloads about 3 GB, as the projects come with their full history. The second gets the two projects FFX Unity is built from.
