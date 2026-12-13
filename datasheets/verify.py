"""Verify the local ctLab archive and optionally restore missing files."""
import argparse
import csv
import hashlib
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent


def check(path, digest):
    if not path.is_file():
        return False
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() == digest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true", help="download absent PDFs")
    args = parser.parse_args()
    seen = {}
    failed = []
    with (ROOT / "sources.csv").open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            name, digest = row["filename"], row["sha256"]
            target = ROOT / name
            if target.parent != ROOT or target.suffix != ".pdf":
                raise ValueError(name)
            if name in seen:
                if seen[name] != digest:
                    raise ValueError(f"Conflicting digests for {name}")
                continue
            seen[name] = digest
            if args.fetch and row["download_url"] and not target.exists():
                with tempfile.TemporaryDirectory(dir=ROOT) as folder:
                    dest = Path(folder) / name
                    result = subprocess.run([
                        "curl", "--fail", "--location", "--silent", "--show-error",
                        "--proto", "=https", "--max-time", "90", "--max-filesize",
                        "75000000", "--output", str(dest), "--", row["download_url"]
                    ], check=False)
                    if result.returncode == 0 and check(dest, digest):
                        dest.replace(target)
            if not check(target, digest):
                failed.append(name)
                print(f"Missing or different PDF: {name}")
    print(f"{len(seen) - len(failed)} of {len(seen)} PDFs verified")
    return int(bool(failed))


if __name__ == "__main__":
    raise SystemExit(main())
