# Complete source bundle

The application source, 19 prompt files, four workflow definitions, tests, setup scripts, and source playbook Markdown are included in eight raw binary fragments in this directory.

The files are split only to fit GitHub upload limits. They are binary parts of one XZ-compressed TAR archive and must be concatenated in numeric order. Do not edit or open them as text.

From the repository root, run:

    python scripts/restore_source_archive.py

The script checks the reconstructed archive against its expected SHA-256 before extracting it to source/atomic_workflow_hub/.

The archive excludes Git metadata, Python virtual environments, caches, and the original PDF diagram. The source playbook Markdown is included.

Do not edit the binary part files. Make changes in the extracted source directory and commit those project files normally in your own development repository.