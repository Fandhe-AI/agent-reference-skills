---
source: https://geminicli.com/docs/cli/git-worktrees
---

# Git worktrees (experimental)

Use Git worktrees to give each Gemini session its own copy of the codebase, so concurrent tasks do not collide.

## Signature / Usage

Enable the experimental feature with `/settings` (set **Enable Git Worktrees** to `true`) or in `settings.json`:

```json
{
  "experimental": {
    "worktrees": true
  }
}
```

Start with a specific name (becomes both the directory name within `.gemini/worktrees/` and the branch name):

```bash
gemini --worktree feature-search
```

Start with a random name (for example, `worktree-a1b2c3d4`):

```bash
gemini --worktree
```

Resume a session in a worktree:

```bash
cd .gemini/worktrees/feature-search
gemini --resume <session_id>
```

Manual management with Git directly (clean up a preserved worktree):

Adapted (not in the official docs): removed `--force` from `git worktree remove` and changed `git branch -D` to `git branch -d`, so Git refuses to discard uncommitted changes or unmerged commits.

```bash
git worktree remove .gemini/worktrees/feature-search
git branch -d worktree-feature-search
```

```bash
git worktree add ../project-feature-search -b feature-search
cd ../project-feature-search && gemini
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `--worktree`, `-w` | string (optional) | Creates an isolated worktree and starts Gemini CLI in it. Name is optional. |
| `--resume` | session ID | Resumes a session; run from the worktree directory. |
| `experimental.worktrees` | boolean | Enables the feature. |

## Notes

- Experimental feature under active development.
- Initialize your development environment in each new worktree (for example `npm install`, `yarn`, virtual environments, or your project's build process).
- On exit (`/quit` or `Ctrl+C`), Gemini leaves the worktree intact, including uncommitted changes and new commits. It does not automatically delete the worktree or branch; you clean up manually. On exit it displays instructions to resume or remove the worktree.
- Adapted from the official docs: the source's cleanup example uses `git worktree remove ... --force` and `git branch -D`, which discard uncommitted changes and unmerged commits; the example here uses the non-forcing forms. If Git refuses, review the uncommitted changes and unmerged commits, commit or back them up, and only then use `--force` / `-D`.
- Source inconsistency: the source says the `--worktree` value becomes both the directory name and the branch name (for example `feature-search`), but its cleanup example deletes the branch `worktree-feature-search`; confirm the actual branch name before deleting it.
- Git worktrees are a Git feature (https://git-scm.com/docs/git-worktree). This is distinct from the worktree features of Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/cli/git-worktrees (v0.72.1, retrieved 2026-12-07)

## Related

- [Checkpointing](./checkpointing.md)
- [Rewind](./rewind.md)
