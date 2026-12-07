---
source: https://docs.grok.com/build/agents-window/configuration/worktrees
---

# Agents Window worktrees

Worktrees let Agent work in isolated Git checkouts. Each task gets its own files, dependencies, and changes while your main checkout stays untouched. This page covers the Agents Window; for the Terminal UI see Worktrees in the Terminal UI (https://docs.grok.com/build/features/worktrees).

## Signature / Usage

Setup is customized with `.cursor/worktrees.json`:

Adapted (not in the official docs): the `$ROOT_WORKTREE_PATH` source path is quoted.

```json
{
  "setup-worktree": [
    "npm ci",
    "cp \"$ROOT_WORKTREE_PATH/.env\" .env"
  ]
}
```

IDE commands:

```text
/worktree fix the failing auth tests and update the login copy
```

```text
/best-of-n sonnet,opus,composer fix the flaky logout test
```

## Options / Props

### `worktrees.json` keys

| Key | Type | Description |
| --- | --- | --- |
| `setup-worktree-unix` | array of shell commands, or string filepath | Commands or a script path for macOS and Linux. Takes precedence over `setup-worktree` on Unix systems. |
| `setup-worktree-windows` | array of shell commands, or string filepath | Commands or a script path for Windows. Takes precedence over `setup-worktree` on Windows. |
| `setup-worktree` | array of shell commands, or string filepath | Generic fallback for all operating systems. |

| Value form | Behavior |
| --- | --- |
| Array of shell commands | Executed sequentially in the worktree. |
| String filepath | Path to a script file relative to `.cursor/worktrees.json`. |

### Cleanup settings (machine-scoped)

| Setting | Description |
| --- | --- |
| `cursor.worktreeCleanupIntervalHours` | How often Grok Build checks for old worktrees. Catches up after restarts by scheduling a delayed cleanup if the last successful run is older than this interval. |
| `cursor.worktreeMaxCount` | Maximum number of worktrees kept before cleaning up older ones. Default cap is 25 per machine; all workspaces count toward the same limit. |

## Notes

- Grok Build checks `.cursor/worktrees.json` when it creates a worktree in the Agents Window, the IDE, or the Grok Build TUI, looking first in the worktree path, then in the project root.
- Examples from the source:

Python project with virtual environment:

Adapted (not in the official docs): the `$ROOT_WORKTREE_PATH` source path is quoted.

```json
{
  "setup-worktree": [
    "python -m venv venv",
    "source venv/bin/activate && pip install -r requirements.txt",
    "cp \"$ROOT_WORKTREE_PATH/.env\" .env"
  ]
}
```

Project with database migrations:

Adapted (not in the official docs): the `$ROOT_WORKTREE_PATH` source path is quoted.

```json
{
  "setup-worktree": [
    "npm ci",
    "cp \"$ROOT_WORKTREE_PATH/.env\" .env",
    "npm run db:migrate"
  ]
}
```

Build and link dependencies:

Adapted (not in the official docs): the `$ROOT_WORKTREE_PATH` source path is quoted.

```json
{
  "setup-worktree": [
    "pnpm install",
    "pnpm run build",
    "cp \"$ROOT_WORKTREE_PATH/.env.local\" .env.local"
  ]
}
```

Script files (place scripts in the `.cursor/` directory next to `worktrees.json`):

```json
{
  "setup-worktree-unix": "setup-worktree-unix.sh",
  "setup-worktree-windows": "setup-worktree-windows.ps1",
  "setup-worktree": [
    "echo 'Using generic fallback. For better support, define OS-specific scripts.'"
  ]
}
```

`setup-worktree-unix.sh` (Unix and macOS):

```bash
#!/bin/bash
set -e

# Install dependencies
npm ci

# Copy environment file
cp "$ROOT_WORKTREE_PATH/.env" .env

# Run database migrations
npm run db:migrate

echo "Worktree setup complete!"
```

`setup-worktree-windows.ps1` (Windows):

```powershell
$ErrorActionPreference = 'Stop'

# Install dependencies
npm ci

# Copy environment file
Copy-Item "$env:ROOT_WORKTREE_PATH\.env" .env

# Run database migrations
npm run db:migrate

Write-Host "Worktree setup complete!"
```

OS-specific configurations:

Adapted (not in the official docs): the `$ROOT_WORKTREE_PATH` and `%ROOT_WORKTREE_PATH%` source paths are quoted.

```json
{
  "setup-worktree-unix": [
    "npm ci",
    "cp \"$ROOT_WORKTREE_PATH/.env\" .env",
    "chmod +x scripts/*.sh"
  ],
  "setup-worktree-windows": [
    "npm ci",
    "copy \"%ROOT_WORKTREE_PATH%\\.env\" .env"
  ]
}
```

- Grok Build does not recommend symlinking dependencies into the worktree (can cause issues in the main worktree); use a fast package manager such as `bun`, `pnpm`, or `uv`.
- Debugging: open the Output panel in the editor and select `Worktrees Setup`.
- Discovery: Grok Build 3.5 keeps a modified-time checkpoint for the machine worktree root and each workspace subdirectory, and re-scans on startup unless timestamps prove nothing changed. This eliminates the older `worktree.discoveryComplete` flag.
- Cleanup (Grok Build 3.5 and later) covers the Agents Window worktree root. Terminal UI worktrees live under `~/.grok/worktrees/<repo>/<name>` and are collected by the TUI's own housekeeping; nothing here reaps a worktree created with `grok -w`. Cleanup example:

```json
{
  "cursor.worktreeCleanupIntervalHours": 6,
  "cursor.worktreeMaxCount": 25
}
```

- Cleanup skips a worktree while it was created in the last 10 minutes, another Grok Build window is holding it, or a running agent is attached. It does not read git status, so uncommitted changes, untracked files, or unpushed commits are removed like any other once outside the cap. Worktrees created outside the manager (`/worktree` skills, `git worktree add`) are also eligible.
- IDE `/worktree` runs the rest of a chat in a separate checkout; use `/apply-worktree` to bring changes into the main checkout and `/delete-worktree` when done. List worktrees with:

```bash
git worktree list
```

- `/best-of-n` runs the same task across multiple models, each in its own worktree; it compares runs only and does not merge changes back.
- The UI-native worktrees feature is only available in the Agents Window; in the IDE use the worktree skills commands. The source text still contains Cursor names and paths.
- Distinct from Claude Code, OpenAI Codex, and OpenCode worktree features; this page describes Grok Build only.
- Adapted from the official docs: the source `worktrees.json` examples run `cp $ROOT_WORKTREE_PATH/.env .env` (and `.env.local`) and `copy %ROOT_WORKTREE_PATH%\\.env .env` with the path unquoted; the path is quoted here (`\"...\"` inside the JSON string) so a root worktree path containing spaces or glob characters is passed as one argument. The script-file examples already quote it in the source and are unchanged.
- Source: https://docs.grok.com/build/agents-window/configuration/worktrees (retrieved 2026-12-07)

## Related

- [Agents Window](./agents-window.md)
- [Subagents](./subagents.md)
