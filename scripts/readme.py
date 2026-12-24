"""Write README.md from registry.json and catalogue/builds.json. Edit the text here, not in README.md."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def source(p):
    return ROOT / "submodules" / p["name"]


def cell(s):
    return " ".join((s or "").replace("|", "/").split())


def write():
    projects = load("registry.json")["projects"]
    builds = {b["project"]: b for b in load("catalogue/builds.json")}
    s = f"""# FFX remakes

Fan remakes, engine ports and decompilations of Final Fantasy X and X-2, started on 2026-12-24. The mods are in a repository of their own, `ffx-mods`.

- **`submodules/`** has the source code of all {len(projects)} projects, each a git submodule pinned to the version collected. They belong to their authors, under their own licences.
- **`remakes/`** has the ready-to-run Windows builds of the {len(builds)} projects that publish one. Git ignores it, so a fresh clone starts without them.
- **[The catalogue](catalogue/remakes.md)** describes each project: what it is, how far along it is, what it needs and how to start it.
- **[Others found](catalogue/others.md)** lists related projects that aren't collected here.

None of them includes the game. Each needs your own copy, and which one differs: see "Needs" below.

## Projects

| Folder | Official name | Kind | What it is | State on 2026-12-24 | Needs | Licence | Build |
|---|---|---|---|---|---|---|---|
"""
    for p in projects:
        b = builds.get(p["name"])
        s += (f'| [{p["name"]}](submodules/{p["name"]}) | [{p["official"]}]({p["url"][:-4]}) | {p["kind"]} | {cell(p["description"])} | '
              f'{cell(p["state"])} | {cell(p["needs"])} | {p["licence"]} | {b["tag"] if b else ""} |\n')
    s += """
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
"""
    (ROOT / "README.md").write_text(s, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    write()
