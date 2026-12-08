---
source: https://docs.grok.com/build/features/worktrees
---

# Terminal UI worktrees and plan mode

Run parallel agents in isolated git worktrees and plan before editing.

## Signature / Usage

```bash
grok -w
grok --worktree=feat "refactor module X" # = keeps the prompt out of the name
grok -w --ref main "fix the flaky test"  # clean checkout of the ref
grok -w -r <session-id>                  # resume in a fresh worktree
```

Disable automatic garbage collection of old session worktrees in `$GROK_HOME/config.toml`:

```toml
[worktree.auto_gc]
enabled = false
```

Enter plan mode and review the plan in the TUI:

```text
/plan
/plan <description>
/view-plan
```

## Options / Props

| Command | What it does |
| --- | --- |
| `grok worktree list` | List tracked worktrees |
| `grok worktree show <id>` | Show details for one worktree |
| `grok worktree rm <ids...>` | Remove worktrees (`--dry-run` to preview) |
| `grok worktree gc` | Remove entries whose directory is gone; `--max-age 7d` also expires idle worktrees not in use by a running process |

## Notes

- Worktrees require a git repository, live under `~/.grok/worktrees/<repo>/<name>`, and start from your current HEAD, including uncommitted changes.
- Automatic cleanup runs at session start (at most once every six hours) and removes session worktrees older than seven days, keeping any that still hold work.
- Plan mode: `/plan` takes effect on your next prompt; `/plan <description>` enters and starts a turn. Only Markdown files may be edited until you approve, and plan mode gates edit tools, not the shell.
- Plan review shortcuts: `a` approve, `s` request changes, `c` comment, `q` quit plan mode.
- Source: https://docs.grok.com/build/features/worktrees (retrieved 2026-12-07)
- Source: https://docs.grok.com/build/features/plan-mode (retrieved 2026-12-07)

## Related

- [Agents Window worktree setup](./agents-window-worktree-setup.md)
- [worktrees reference](../references/terminal-features/worktrees.md)
- [plan-mode reference](../references/terminal-features/plan-mode.md)
