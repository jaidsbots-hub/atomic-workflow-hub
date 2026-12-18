from __future__ import annotations

import base64
import hashlib
import io
import lzma
import tarfile
from pathlib import Path, PurePosixPath

REPO_ROOT = Path(__file__).resolve().parents[1]
DIST = REPO_ROOT / "dist"
PARTS = sorted(DIST.glob("source-part-*.b64"))
EXPECTED_SHA256 = "f8eec121840398904f63ec10cc7a9478f504c772c127d538c7202ee6d9946c09"


def main() -> None:
    if len(PARTS) != 8:
        raise SystemExit(f"Expected 8 source parts; found {len(PARTS)} in {DIST}")

    chunks: list[bytes] = []
    for expected_number, part in enumerate(PARTS, start=1):
        expected_name = f"source-part-{expected_number:02d}.b64"
        if part.name != expected_name:
            raise SystemExit(f"Missing or misordered source chunk: expected {expected_name}, found {part.name}")
        try:
            chunks.append(base64.b64decode(part.read_text(encoding="ascii"), validate=True))
        except Exception as exc:
            raise SystemExit(f"Invalid base64 in {part.name}: {exc}") from exc

    archive_bytes = b"".join(chunks)
    actual_hash = hashlib.sha256(archive_bytes).hexdigest()
    if actual_hash != EXPECTED_SHA256:
        raise SystemExit(
            "Archive integrity check failed. "
            f"Expected SHA256 {EXPECTED_SHA256}, got {actual_hash}."
        )

    archive_path = DIST / "atomic-workflow-hub-source.tar.xz"
    archive_path.write_bytes(archive_bytes)

    output_root = REPO_ROOT / "source"
    output_root.mkdir(exist_ok=True)
    with lzma.open(io.BytesIO(archive_bytes), "rb") as compressed:
        with tarfile.open(fileobj=compressed, mode="r|") as bundle:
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

    source_dir = output_root / "atomic_workflow_hub"
    print(f"Verified archive: {archive_path}")
    print(f"Extracted source to: {source_dir}")
    print("Open that folder in your editor or copy its contents to a separate working directory.")


if __name__ == "__main__":
    main()
