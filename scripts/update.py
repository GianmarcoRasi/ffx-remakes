"""Check every project in registry.json for updates, and fetch them if asked.

    python scripts/update.py                    say what has newer source code, change nothing
    python scripts/update.py --apply            also move those projects to the newest version
    python scripts/update.py --apply NAME ...   only these (our name or the official one)

--apply also clones a registered project that is missing, looks for new builds, and rewrites
catalogue/builds.json and README.md. It never commits, and it skips a project that has local changes.
fetch_builds.py then downloads new builds. Looking for builds needs the GitHub command line tool (gh), signed in.
"""
import argparse, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

import readme
from readme import ROOT, load, source

ENV = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
WINDOWS_BUILD = re.compile(r"win(dows-x)?64\.zip$", re.I)


def run(*cmd):
    p = subprocess.run(cmd, capture_output=True, encoding="utf-8", errors="replace", env=ENV)
    if p.returncode:
        raise RuntimeError((p.stderr or p.stdout).strip()[-300:])
    return p.stdout.strip()


def git(path, *args):
    return run("git", "-c", "core.longpaths=true", "-C", str(path), *args)


def check(p):
    """Return (state, newest commit); state is current, new, missing or an error."""
    try:
        newest = run("git", "ls-remote", p["url"], "HEAD").split()[0]
        if not (source(p) / ".git").exists():
            return "missing", newest
        return ("current" if git(source(p), "rev-parse", "HEAD") == newest else "new"), newest
    except (RuntimeError, IndexError) as e:
        return f"ERROR {e}", None


def move(p, state, newest):
    path = source(p)
    try:
        if state == "missing":
            run("git", "clone", "-q", "-c", "core.longpaths=true", p["url"], str(path))
        elif git(path, "status", "--porcelain", "--untracked-files=no"):
            return "SKIPPED, it has local changes"
        elif git(path, "branch", "--show-current"):
            git(path, "pull", "-q", "--ff-only")
        else:
            git(path, "fetch", "-q", "origin")
            git(path, "checkout", "-q", "--detach", newest)
        if (path / ".gitmodules").exists():
            git(path, "submodule", "update", "--init", "--depth", "1")
        return "cloned" if state == "missing" else "updated"
    except RuntimeError as e:
        return f"ERROR {e}"


def build(p):
    """The newest release's Windows build as a list of one, an empty list, or None if it couldn't be read."""
    try:
        found = json.loads(run("gh", "api", f"repos/{p['official']}/releases?per_page=1"))
    except (RuntimeError, OSError) as e:
        print(f"ERROR builds of {p['name']}: {e}")
        return None
    return [{"project": p["name"], "tag": r["tag_name"], "published": r["published_at"][:10], "name": a["name"], "size": a["size"],
             "sha256": a["digest"].removeprefix("sha256:"), "url": a["browser_download_url"]}
            for r in found for a in r["assets"] if WINDOWS_BUILD.search(a["name"]) and a.get("digest")][:1]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*")
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    projects = load("registry.json")["projects"]
    if unknown := [n for n in a.names if not any(n in (p["name"], p["official"]) for p in projects)]:
        sys.exit("Not in registry.json: " + ", ".join(unknown))
    chosen = [p for p in projects if not a.names or p["name"] in a.names or p["official"] in a.names]
    with ThreadPoolExecutor(4) as ex:
        states = list(ex.map(check, chosen))
        todo = [(p, s, n) for p, (s, n) in zip(chosen, states) if s in ("new", "missing")]
        results = list(ex.map(lambda t: move(*t), todo)) if a.apply else [s for _, s, _ in todo]
        lines = [f"{p['name']}: {s}" for p, (s, _) in zip(chosen, states) if s.startswith("ERROR")]
        lines += [f"{p['name']}: {r}" for (p, _, _), r in zip(todo, results)]
        print(*lines, f"{len(chosen)} checked, {len(todo)} with something new", sep="\n")
        failed = any(": ERROR" in line for line in lines)
        if a.apply:
            found = dict(zip((p["name"] for p in chosen), ex.map(build, chosen)))
            failed |= None in found.values()
            old = {b["project"]: [b] for b in load("catalogue/builds.json")}
            builds = [b for p in projects for b in (old.get(p["name"], []) if found.get(p["name"]) is None else found[p["name"]])]
            (ROOT / "catalogue" / "builds.json").write_text(json.dumps(builds, indent=1) + "\n", encoding="utf-8", newline="\n")
            readme.write()
    sys.exit(failed)


if __name__ == "__main__":
    main()
