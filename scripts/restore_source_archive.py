from __future__ import annotations

import hashlib
import tarfile
from pathlib import Path, PurePosixPath

REPO_ROOT = Path(__file__).resolve().parents[1]
DIST = REPO_ROOT / "dist"
PARTS = sorted(DIST.glob("source-part-*.part"))
EXPECTED_SHA256 = "f8eec121840398904f63ec10cc7a9478f504c772c127d538c7202ee6d9946c09"


def main() -> None:
    expected_names = [f"source-part-{number:02d}.part" for number in range(1, 9)]
    actual_names = [part.name for part in PARTS]
    if actual_names != expected_names:
        raise SystemExit(f"Expected eight ordered source parts; found {actual_names}")

    archive_bytes = b"".join(part.read_bytes() for part in PARTS)
    actual_hash = hashlib.sha256(archive_bytes).hexdigest()
    if actual_hash != EXPECTED_SHA256:
        raise SystemExit(f"Archive integrity check failed: expected {EXPECTED_SHA256}, got {actual_hash}")

    archive_path = DIST / "atomic-workflow-hub-source.tar.xz"
    archive_path.write_bytes(archive_bytes)
    output_root = REPO_ROOT / "source"
    output_root.mkdir(exist_ok=True)

    with tarfile.open(archive_path, mode="r:xz") as bundle:
        members = bundle.getmembers()
        for member in members:
            name = PurePosixPath(member.name)
            if name.is_absolute() or ".." in name.parts:
                raise SystemExit(f"Unsafe archive path rejected: {member.name}")
            if member.issym() or member.islnk() or not (member.isfile() or member.isdir()):
                raise SystemExit(f"Unsupported archive member rejected: {member.name}")
            if not name.parts or name.parts[0] != "atomic_workflow_hub":
                raise SystemExit(f"Unexpected archive root rejected: {member.name}")
        bundle.extractall(path=output_root, members=members)

    print(f"Verified archive: {archive_path}")
    print(f"Extracted source to: {output_root / 'atomic_workflow_hub'}")


if __name__ == "__main__":
    main()
