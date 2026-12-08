---
source: https://docs.grok.com/build/features/sessions
---

# Sessions, worktrees, and cloud send

Resume, export, and delete `grok` sessions, run sessions in git worktrees, and hand work to a cloud agent from the shell.

## Signature / Usage

### Resume a session

```bash
grok --resume <session-id>   # a specific session
grok --resume                # the most recent for this directory
grok -c                      # shorthand: continue the most recent
```

### List, search, export, and import sessions

```text
grok sessions list
grok sessions search <query>
grok export <id> [file]
grok import [targets...]
```

`grok export` writes a transcript as Markdown (`--clipboard` copies it). `grok import` imports sessions from Claude Code.

### Delete a session

> **Warning**: `grok sessions delete` permanently deletes a session.

```text
grok sessions delete <id>
```

### Start a session in a worktree

```bash
grok -w
grok --worktree=feat "refactor module X" # = keeps the prompt out of the name
grok -w --ref main "fix the flaky test"  # clean checkout of the ref
grok -w -r <session-id>                  # resume in a fresh worktree
```

### Manage worktrees

```text
grok worktree list
grok worktree show <id>
grok worktree gc
```

> **Warning**: `grok worktree rm` removes worktrees, including any uncommitted work in them. Preview first with `--dry-run`.

```text
grok worktree rm <ids...>
```

To manage worktrees entirely by hand, turn the automatic garbage-collection pass off in `$GROK_HOME/config.toml`:

```toml
[worktree.auto_gc]
enabled = false
```

### Send work to a cloud agent from the shell

Run inside a git repository with an `origin` remote. Grok pushes your local changes there on a new branch, including unpushed commits and uncommitted files, so check that none of them hold secrets.

```bash
# A new agent, from a message
grok cloud send -m "Fix the flaky checkout test"

# A saved session, with a message
grok cloud send --session <session-id> -m "Open the pull request"
```

List your cloud agents with their status and branch, and see one agent's pull request link:

```text
grok cloud list --format text
grok cloud get <id> --format text
```

> **Warning**: the temporary branch that `grok cloud send` pushes stays on `origin`. The next command deletes a remote branch; check the branch name first.

```text
git push origin --delete <branch>
```

## Options / Props

| Flag | What it does |
| ---- | ------------ |
| `-m`, `--message <text>` | The agent's first message. Required without `--session` |
| `--session <id>` | The session to send, by the ID `grok --resume` uses |
| `--model <name>` | The agent's model. Defaults to the session's, then your default model |
| `--push` | Push the current branch first if `origin` doesn't have it |

## Notes

- Source: https://docs.grok.com/build/features/sessions (retrieved 2026-12-07)
- Source: https://docs.grok.com/build/features/worktrees (retrieved 2026-12-07)
- Source: https://docs.grok.com/build/features/cloud-send (retrieved 2026-12-07)
- Source: https://docs.grok.com/build/cli/reference (retrieved 2026-12-07)
- `-s, --session-id` names a new session with a UUID you supply; it does not resume. Add `--fork-session` to branch a resumed session.
- `grok worktree gc` removes entries whose directory is gone; `--max-age 7d` also expires idle worktrees not in use by a running process. Worktrees live under `~/.grok/worktrees/<repo>/<name>`.
- `grok cloud send` refuses a detached HEAD, and a branch that isn't on `origin` unless you pass `--push`. The Options table above lists its flags.
- `grok memory clear` (with `--workspace`, `--global`, or `--all`) clears cross-session memory files; see the CLI reference.
- Grok Build sessions and worktrees are separate from Claude Code, OpenAI Codex and OpenCode sessions (see the anthropic-claude-code-*, openai-codex and opencode-usage skills).

## Related

- [Sessions](../references/terminal-features/sessions.md)
- [Worktrees](../references/terminal-features/worktrees.md)
- [Cloud send](../references/terminal-features/cloud-send.md)
- [CLI reference](../references/terminal-ui/cli-reference.md)
