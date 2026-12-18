# Atomic Workflow Hub

A local-first Windows workflow manager that integrates the prompts and scenario flows from your **Local-First AI Development Workflow Playbook** with Atomic Chat's OpenAI-compatible local API.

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

## Get the complete application source

The repository's source bundle is split into eight small Base64 files under `dist/` to fit GitHub upload limits. From the repository root, run:

```powershell
python scripts/restore_source_archive.py
```

The script verifies the reconstructed archive's SHA-256 and extracts the complete source to `source/atomic_workflow_hub/`. See [dist/README.md](dist/README.md) for details.

## Important boundary

Atomic Chat's API provides model inference. The Hub supplies a small tool loop so a model with compatible function/tool calling can inspect the selected repository. It does **not** assume that every Atomic-served model can call tools reliably. If tool calling is unsupported or malformed, the app reports that error rather than pretending the task ran.

Agent file edits are exact-match proposals and are not applied until you approve them. Agent shell commands are displayed and are not executed until you approve them. Claude handoffs are generated locally; the Hub never uploads or sends them to Claude.

The Hub does not commit, push, run migrations, or silently install dependencies. Use the actual test/build output and inspect diffs before committing. Prompt/workflow automation runs one bounded agent turn at a time; you choose or advance the next workflow step rather than running a long chain unattended.

## Requirements

- Windows 10/11
- Python 3.11 or newer
- Git installed and available on PATH
- Atomic Chat installed
- A model loaded in Atomic Chat
- Atomic Chat's Local API Server started (default `http://127.0.0.1:1337/v1`)

## Install

1. Extract the source folder somewhere stable, for example `C:\AI-Workflow\AtomicWorkflowHub`.
2. Right-click `setup_windows.ps1` and choose **Run with PowerShell**, or run it from a PowerShell terminal:

   ```powershell
   Set-ExecutionPolicy -Scope Process Bypass
   .\setup_windows.ps1
   ```

3. Open Atomic Chat, load your downloaded model, then open Settings → Local API Server and start it. Keep the host on `127.0.0.1` for local-only use.
4. Double-click `start_windows.bat`.
5. In the Hub, open Settings and click **Test API connection**. Choose the returned model ID if more than one is loaded.
6. Register your repositories under Projects. Register each Git worktree separately.

The browser app is bound to `127.0.0.1:8501`; it is not exposed to your LAN.

## First-run workflow

1. Register a disposable Git repository first; do not begin with your most valuable working tree.
2. Create a Bug task under Tasks & Agent.
3. Run A3 (read-only bug triage). The model should call safe inspection tools as needed.
4. For an isolated change, select A5. For a planned task, import a reviewed Claude Plan.md and run A6.
5. When the agent proposes a file edit or command, open Approvals, inspect the diff/command, and explicitly approve or reject it.
6. Run A7 and review the actual command output/exit code.
7. Build a Claude packet only from explicitly selected files. Review the generated request before you copy it into Claude Desktop.
8. Import a returned Plan.md only after review and explicit confirmation.

## Prompt and workflow customization

- Prompt Studio edits prompt files under `prompts/`. Every save stores the previous version in the local database; restore is available from the version history.
- Prompt Studio can ask the selected Atomic model to critique a prompt and propose a candidate revision. The candidate is editable and must be explicitly saved; you can also download prompts and have Claude or another AI revise them externally.
- Workflow Studio edits `workflows/workflows.yaml`. New tasks use the saved sequence. The existing playbook has conditional branches; the task console lets you choose a different prompt when a branch requires it.
- You can edit prompt Markdown files directly while the app is closed.

## Storage

Application state is stored outside your repositories:

- Windows: `%LOCALAPPDATA%\AtomicWorkflowHub\`
- Database: `workflow_hub.sqlite3`
- Prompt backups: database `prompt_versions` table
- Claude handoffs: `handoffs\<TASK-ID>\`
- Approved edit backups: `backups\<ACTION-ID>\`
- Optional Atomic API key: `.env` in the application state directory

Your repositories are only modified when you explicitly approve file-edit proposals or import a reviewed Plan.md.

## Security notes

- Keep Atomic API bound to loopback. The app rejects non-loopback API URLs.
- Do not enable cloud fallback for a workflow intended to remain local.
- The safe file layer excludes `.env*`, credential/secret directories, private-key extensions, lockfiles, generated folders, binaries, and paths that resolve outside the repository.
- Claude packet creation uses an explicit file allowlist and never collects all Git changes implicitly. Redaction is best effort; always inspect the packet yourself.
- A command can do anything available to your Windows account. Read it before approving; reject commands you do not understand, especially network, deletion, installation, or credential-related commands.
- The local web app has no login; it is intended for the same user's computer only. Do not change its bind address to `0.0.0.0` without adding authentication and network security.

## Troubleshooting

### Atomic connection failed

- Load a model in Atomic Chat.
- Start the Local API Server.
- Check that `http://127.0.0.1:1337/v1/models` opens in your browser.
- Confirm the Hub's API base URL and optional API key match Atomic Chat settings.

### The model responds but doesn't use tools

Tool/function calling is model-dependent. Choose a model with tool calling support. Some small models produce malformed tool calls or stop early. The Hub never treats a plain-text claim as proof that a file was changed or a command passed.

### Git repository validation fails

Install Git for Windows, reopen the terminal, and verify `git --version`. Register the Git worktree root, not an arbitrary parent folder.

### To stop the app

Close the terminal window running Streamlit, or press Ctrl+C in it.

## Development checks

Run the tests from the app directory (after installing the development dependency `pytest`):

```powershell
.\.venv\Scripts\python.exe -m pip install pytest
.\.venv\Scripts\python.exe -m pytest -q
```

Run syntax checks:

```powershell
.\.venv\Scripts\python.exe -m compileall src app.py
```
