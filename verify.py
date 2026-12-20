"""Check the catalog, fixture hashes and notices in this checkout."""

import csv
import hashlib
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    with (root / "catalog.tsv").open(encoding="utf-8", newline="") as stream:
        entries = list(csv.DictReader(stream, delimiter="\t"))
    paths = {entry["path"] for entry in entries}
    samples = {
        file.relative_to(root).as_posix()
        for file in (root / "samples").rglob("*")
        if file.is_file() and (file.name != ".DS_Store" or file.relative_to(root).as_posix() in paths)
    }
    ids = {entry["id"] for entry in entries}
    if "" in ids or len(entries) != len(ids):
        raise SystemExit("Every sample needs a unique, nonempty ID.")
    if len(entries) != len(paths) or paths != samples:
        raise SystemExit("Each sample must have exactly one catalog row.")

    manifest = set()
    for entry in entries:
        path = entry["path"]
        data = (root / path).read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if entry["size"] != str(len(data)) or entry["sha256"] != digest:
            raise SystemExit(f"Catalog size or hash differs for {path}")
        notice = entry["notice"]
        if notice != "LICENSE" and not notice.startswith("notices/"):
            raise SystemExit(f"Invalid notice path for {path}")
        if ".." in Path(notice).parts or not (root / notice).is_file():
            raise SystemExit(f"Missing notice for {path}")
        manifest.add(f"{digest}  {path}")

    lines = (root / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    if len(lines) != len(entries) or set(lines) != manifest:
        raise SystemExit("SHA256SUMS differs from the verified catalog.")
    print(f"Verified {len(entries)} samples, IDs, hashes and notice paths.")


if __name__ == "__main__":
    main()
