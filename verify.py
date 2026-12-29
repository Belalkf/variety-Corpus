"""Check the catalog, fixture hashes and notices in this checkout."""

import csv
import hashlib
from pathlib import Path

FIELDS = ("id", "path", "sha256", "size", "structure", "rights", "notice", "provenance", "upstream")


def main():
    root = Path(__file__).resolve().parent
    with (root / "catalog.tsv").open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise SystemExit("The catalog columns are missing or out of order.")
        entries = list(reader)
    for entry in entries:
        if (None in entry or any(not entry[field] or not entry[field].strip() for field in FIELDS)
                or any(entry[field].strip().casefold() in {"unknown", "tbd", "n/a", "none", "-", "—"}
                       for field in ("rights", "provenance"))):
            raise SystemExit("Every sample needs all catalog fields, including rights and provenance.")
    paths = {entry["path"] for entry in entries}
    sample_root = root / "samples"
    sample_files = list(sample_root.rglob("*"))
    if sample_root.is_symlink() or any(file.is_symlink() for file in sample_files):
        raise SystemExit("Samples cannot contain symbolic links.")
    samples = {
        file.relative_to(root).as_posix()
        for file in sample_files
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
        parts = Path(notice).parts
        linked = any(root.joinpath(*parts[:index]).is_symlink() for index in range(1, len(parts) + 1))
        if ".." in parts or linked or not (root / notice).is_file():
            raise SystemExit(f"Missing notice for {path}")
        manifest.add(f"{digest}  {path}")

    lines = (root / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    if len(lines) != len(entries) or set(lines) != manifest:
        raise SystemExit("SHA256SUMS differs from the verified catalog.")
    print(f"Verified {len(entries)} samples, catalog fields, IDs, hashes and notice paths.")


if __name__ == "__main__":
    main()
