"""Download and unpack the ready-to-run builds listed in catalogue/builds.json into remakes/ (git-ignored).

    python scripts/fetch_builds.py              every build that isn't there yet
    python scripts/fetch_builds.py NAME ...     only these projects

A build that is already there is left alone, and nothing is ever started.
"""
import hashlib, shutil, sys, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor

from readme import ROOT, load

REMAKES = ROOT / "remakes"


def fetch(b):
    dest = REMAKES / b["project"] / b["tag"].replace("/", "_")
    if dest.exists():
        return f"{b['project']} {b['tag']}: already there"
    tmp = REMAKES / ".downloading" / b["project"]
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    try:
        archive, sha = tmp / b["name"], hashlib.sha256()
        with urllib.request.urlopen(b["url"], timeout=60) as r, open(archive, "wb") as f:
            while chunk := r.read(1 << 20):
                f.write(chunk)
                sha.update(chunk)
        if sha.hexdigest() != b["sha256"]:
            return f"ERROR {b['project']}: the checksum of {b['name']} doesn't match, so it was thrown away"
        with zipfile.ZipFile(archive) as z:
            z.extractall(tmp / "files")
        dest.parent.mkdir(parents=True, exist_ok=True)
        (tmp / "files").rename(dest)
        return f"{b['project']} {b['tag']}: downloaded, checksum matches"
    except (OSError, zipfile.BadZipFile) as e:
        return f"ERROR {b['project']}: {e}"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    builds, names = load("catalogue/builds.json"), set(sys.argv[1:])
    if names & {"-h", "--help"}:
        sys.exit(__doc__)
    if unknown := names - {b["project"] for b in builds}:
        sys.exit("No build listed for: " + ", ".join(sorted(unknown)))
    with ThreadPoolExecutor(3) as ex:
        results = list(ex.map(fetch, [b for b in builds if not names or b["project"] in names]))
    if (REMAKES / ".downloading").exists():
        shutil.rmtree(REMAKES / ".downloading", ignore_errors=True)
    print(*results, sep="\n")
    sys.exit(any(r.startswith("ERROR") for r in results))


if __name__ == "__main__":
    main()
