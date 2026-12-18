# Atomic Workflow Hub

A local-first Windows workflow manager that integrates the prompts and scenario flows from your Local-First AI Development Workflow Playbook with Atomic Chat's OpenAI-compatible local API.

## Get the complete application source

The complete app, 19 prompt files, tests, workflows, setup scripts, and source playbook Markdown are stored in eight binary parts under dist/. From the repository root, run:

    python scripts/restore_source_archive.py

The script verifies the archive SHA-256 and extracts the complete source to source/atomic_workflow_hub/. See dist/README.md.

## What is included

- 19 prompts imported from your playbook: C1–C5, A1–A11, and S1–S3.
- Four installed workflows: new project, bug fix, feature, and read-only quality audit.
- Editable prompt files with local version history in SQLite.
- Local Atomic prompt critiques that produce editable candidate revisions; no prompt is overwritten without review.
- Editable YAML workflow definitions; new tasks use the current version.
- Local repository/worktree registry and task tracking.
- Atomic Chat model discovery and chat-completions integration.
- A constrained custom agent loop using OpenAI-compatible tool calls.
- Read-only repository tools: Git identity/status/diff, safe file listing/reading, and text search.
- Human approval queue for every proposed file edit and shell command.
- Explicit-allowlist Claude handoff packet builder with path exclusions, size limits, and best-effort secret redaction.
- Manual Plan.md import with a backup of any pre-existing Plan.md.
- SQLite event history, pending approvals, and task progress.

## Important boundary

Atomic Chat's API provides model inference. The Hub supplies a small tool loop so a model with compatible function/tool calling can inspect the selected repository. It does not assume that every Atomic-served model can call tools reliably. If tool calling is unsupported or malformed, the app reports that error rather than pretending the task ran.

Agent file edits are exact-match proposals and are not applied until you approve them. Agent shell commands are displayed and are not executed until you approve them. Claude handoffs are generated locally; the Hub never uploads or sends them to Claude.

The Hub does not commit, push, run migrations, or silently install dependencies. Use actual test/build output and inspect diffs before committing. Prompt/workflow automation runs one bounded agent turn at a time; you choose or advance the next workflow step rather than running a long chain unattended.

## Requirements and installation

- Windows 10/11, Python 3.11+, Git for Windows, Atomic Chat, and a loaded local model.
- Restore the source archive using the command above.
- Open the extracted source/atomic_workflow_hub folder.
- Run setup_windows.ps1, start Atomic Chat's Local API Server on 127.0.0.1, then run start_windows.bat.
- The app binds to 127.0.0.1:8501 and is not exposed to your LAN.

## Prompt and workflow customization

Prompt Studio edits the prompt files and stores prior versions in SQLite. It can ask the local Atomic model to critique a prompt and produce an editable candidate; candidate changes require explicit review and saving.

Workflow Studio edits workflows/workflows.yaml. The four installed scenarios are new project, bug fix, feature, and read-only quality audit. Conditional branches remain a deliberate user choice.

## Security

- Keep Atomic API bound to loopback and disable cloud fallback for local-only work.
- The app excludes common secret paths and files from repository inspection.
- Claude handoff packets use an explicit file allowlist and are never transmitted automatically. Redaction is best effort; inspect every packet.
- File-edit proposals and shell commands require explicit approval.
- The local web app has no login and should remain bound to 127.0.0.1.

## Development checks

Install pytest, then run python -m pytest -q. Run python -m compileall src app.py for syntax checks.
