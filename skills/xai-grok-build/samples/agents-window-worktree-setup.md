---
source: https://docs.grok.com/build/agents-window/configuration/worktrees
---

# Agents Window worktree setup (.cursor/worktrees.json)

Customize how a new Agents Window worktree is prepared with `.cursor/worktrees.json`.

## Signature / Usage

Node.js project:

Adapted (not in the official docs): the `$ROOT_WORKTREE_PATH` source path is quoted.

```json
{
  "setup-worktree": [
    "npm ci",
    "cp \"$ROOT_WORKTREE_PATH/.env\" .env"
  ]
}
```

OS-specific script files:

```json
{
  "setup-worktree-unix": "setup-worktree-unix.sh",
  "setup-worktree-windows": "setup-worktree-windows.ps1",
  "setup-worktree": [
    "echo 'Using generic fallback. For better support, define OS-specific scripts.'"
  ]
}
```

## Options / Props

| Key | Meaning |
| --- | --- |
| `setup-worktree-unix` | Commands or a script path for macOS and Linux; takes precedence over `setup-worktree` on Unix |
| `setup-worktree-windows` | Commands or a script path for Windows; takes precedence over `setup-worktree` on Windows |
| `setup-worktree` | Generic fallback for all operating systems |

## Notes

- Each key accepts an array of shell commands (run sequentially in the worktree) or a string path to a script relative to `.cursor/worktrees.json`.
- Grok Build looks for the file first in the worktree path, then in the project root.
- Symlinking dependencies into the worktree is not recommended; use a fast package manager such as `bun`, `pnpm`, or `uv`.
- This page covers the Agents Window; the Terminal UI uses `grok -w` (see the Terminal UI worktrees sample).
- Adapted from the official docs: the source runs `cp $ROOT_WORKTREE_PATH/.env .env` with the path unquoted; it is quoted here (`\"...\"` inside the JSON string) so a root worktree path containing spaces or glob characters is passed as one argument.
- Source: https://docs.grok.com/build/agents-window/configuration/worktrees (retrieved 2026-12-07)

## Related

- [Terminal UI worktrees and plan mode](./tui-worktrees-and-plan-mode.md)
- [worktrees reference (Agents Window)](../references/agents-window/worktrees.md)
- [plan-mode reference (Agents Window)](../references/agents-window/plan-mode.md)
