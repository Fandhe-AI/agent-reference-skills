<!-- source: https://code.claude.com/docs/en/checkpointing / last verified: 2026-10-16 -->
# Checkpointing

Claude Code automatically captures the state of your code before each user prompt, so you can undo changes or rewind the conversation and code to a previous point with `/rewind`.

## Signature / Usage

```text
/rewind
```

Or press `Esc` twice with an empty prompt input to open the rewind menu. Select a prior prompt, then choose an action.

## Options / Props

| Name | Description |
|------|-------------|
| Restore code and conversation | Revert both code and conversation to the selected point |
| Restore conversation | Rewind the conversation while keeping current code |
| Restore code | Revert file changes while keeping the conversation |
| Summarize from here | Compress the conversation from this point forward into a summary |
| Summarize up to here | Compress the conversation before this point, keeping later messages intact |
| Never mind | Return to the message list without changes |

## Notes

- Every user prompt creates a checkpoint; Claude Code keeps snapshots for the 100 most recent checkpoints per session, and checkpoints persist with the conversation across resumes (deleted after `cleanupPeriodDays`, default 30 days).
- The two code-restore options appear only if the checkpoint has tracked file changes; otherwise the menu offers only conversation restore, summarize options, and Never mind.
- If you ran `/clear` earlier in the same process, the rewind menu shows a `/resume <session-id> (previous session)` entry to get back to the pre-clear conversation.
- **Not tracked**: files that only Bash commands changed (once Claude has edited a file with its editing tools, rewinding also undoes later Bash changes to it), most subagent edits (rewinding restores only the files Claude had already edited in your conversation, and the subagent's edits to other files stay, so use git to revert them; this includes a forked skill that runs in the background, the default, and a background `/code-review --fix` run; a foreground-forked skill via `context: fork` with `background: false` edits your working tree during your own turn, so rewinding restores its edits as usual), files that Claude's editing tools didn't touch, and symlinked or hard-linked paths (restore skips these with a `Restored the code, but skipped N files` warning).
- Summarize keeps you in the same session and compresses context, like a targeted `/compact`. To branch off and try a different approach while preserving the original session intact, use `/branch` or `claude --continue --fork-session` instead.
- Checkpointing is session-level recovery, not a replacement for version control — use git for permanent history and collaboration.
- VS Code: **Rewind session to here** replaces the session with a copy that ends before the message while keeping code changes; the original stays under Archived sessions. Requires v2.1.339 or later with the New Look setting on. Source: https://code.claude.com/docs/en/checkpointing (retrieved 2026-12-10)
- External changes can be lost: restoring code can discard changes you or another session made, after the selected checkpoint, to a file Claude had edited. Commit or copy such a file first.
- A message typed while Claude was still working can be marked **No code restore**; select the prompt that started the turn to revert the whole turn's edits.
- VS Code rewind also offers **Rewind code to here**, **Fork session from here**, and **Fork session and rewind code**.
- Changelog 2.1.354: `/rewind` keeps the current permission mode when you pick a prompt from before a resume or `/branch`; a plan mode prompt still turns plan mode on.
- Source: https://code.claude.com/docs/en/checkpointing.md (retrieved 2026-12-23; only the items above that changed were re-checked, so `last verified` is unchanged)
- Source: https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md (retrieved 2026-12-23)

## Related

- [Manage sessions](./sessions.md): `/clear`, `/compact`, and `/branch` for other ways to manage session state
- [Worktrees](./worktrees.md): isolate file edits across parallel sessions
