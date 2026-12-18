# Complete source bundle

The application source, 19 original prompt files, four workflow definitions, tests, and setup scripts are included in the eight Base64 parts in this directory.

The parts are split only to fit GitHub's file upload limits. They are not separate downloads and must be reassembled in numeric order.

From the repository root, run:

```powershell
python scripts/restore_source_archive.py
```

The script validates the reconstructed archive against its expected SHA-256 before extracting it to:

`source/atomic_workflow_hub/`

Then open that extracted folder in your editor. The source archive intentionally excludes Git metadata, Python virtual environments, caches, and the original PDF diagram; the source playbook Markdown is included.

Do not edit the Base64 part files. Make changes in the extracted source directory and commit those project files normally in your own development repository.
