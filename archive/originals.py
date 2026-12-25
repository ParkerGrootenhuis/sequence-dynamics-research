"""Get the original working archives out of the git history. Standard library and git only.

  python3 archive/originals.py                 list them
  python3 archive/originals.py NAME [FOLDER]   write one archive (part of the name is enough) into FOLDER, default: the current folder
  python3 archive/originals.py all [FOLDER]    write all ten (122 MB)

They are stored under the tag v0.1.0-rg44-nc2. A shallow clone does not have it; the script then fetches it (about 122 MB, once).
Every file is checked against the size and SHA-256 digest in ORIGINALS.tsv before it is written. Existing files are never overwritten.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAG = "v0.1.0-rg44-nc2"
COMMIT = "3730a2a14ddbff9df7ebe15e2d603ea16ba6c85d"


def git(*args):
    return subprocess.run(["git", "-C", str(HERE), *args], capture_output=True)


def rows():
    for line in (HERE / "ORIGINALS.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        name, size, digest, paths = line.split("\t")
        yield name, int(size), digest, paths.split(" ")


def ensure_history():
    if git("cat-file", "-e", COMMIT + "^{tree}").returncode == 0:
        return
    print("Fetching the tag", TAG, "...")
    r = git("fetch", "--depth", "1", "origin", "tag", TAG, "--no-tags")
    if git("cat-file", "-e", COMMIT + "^{tree}").returncode:
        raise SystemExit("The tag %s is not available: %s" % (TAG, r.stderr.decode(errors="replace")))


def main(argv):
    if not argv:
        for name, size, digest, paths in rows():
            print("%12s  %s" % (format(size, ","), name))
        return
    chosen = [r for r in rows() if argv[0] == "all" or argv[0].lower() in r[0].lower()]
    if not chosen:
        raise SystemExit("No archive matches " + argv[0])
    folder = Path(argv[1] if len(argv) > 1 else ".")
    folder.mkdir(parents=True, exist_ok=True)
    ensure_history()
    for name, size, digest, paths in chosen:
        data = b"".join(git("cat-file", "blob", COMMIT + ":" + p).stdout for p in paths)
        if len(data) != size or hashlib.sha256(data).hexdigest() != digest:
            raise SystemExit("Digest mismatch: " + name)
        target = folder / name
        if target.exists():
            if target.read_bytes() != data:
                raise SystemExit("A different file already exists at %s" % target)
        else:
            target.write_bytes(data)
        print("verified", target)


if __name__ == "__main__":
    main(sys.argv[1:])
