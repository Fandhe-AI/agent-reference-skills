---
source: https://geminicli.com/docs/cli/checkpointing
---

# Checkpointing

Gemini CLI automatically saves a snapshot of the project state before AI-powered tools modify files, so you can revert with `/restore`.

## Signature / Usage

Checkpointing is disabled by default. Add this to `settings.json`:

```json
{
  "general": {
    "checkpointing": {
      "enabled": true
    }
  }
}
```

List checkpoints for the current project:

```text
/restore
```

Restore a specific checkpoint:

```text
/restore <checkpoint_file>
```

For example:

```text
/restore 2025-06-22T10-00-00_000Z-my-file.txt-write_file
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `general.checkpointing.enabled` | boolean | Enables checkpoint creation. Disabled by default. |

## Notes

- When you approve a tool that modifies the file system (like `write_file` or `replace`), a checkpoint is created containing: a Git snapshot (a commit in a shadow Git repository at `~/.gemini/history/<project_hash>`, which does not interfere with your project's own Git repository), the conversation history up to that point, and the tool call about to be executed.
- Restoring a checkpoint reverts all project files to the snapshot, restores the conversation history, and re-proposes the original tool call so you can run it again, modify it, or ignore it.
- All checkpoint data is stored locally. The conversation history and tool calls are saved in a JSON file in the project's temporary directory, typically `~/.gemini/tmp/<project_hash>/checkpoints`.
- Checkpoint file names are typically composed of a timestamp, the name of the file being modified, and the name of the tool that was about to be run.
- The `--checkpointing` command-line flag was removed in version 0.11.0. Checkpointing can only be enabled through `settings.json`.
- Gemini CLI checkpointing is distinct from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage) checkpoint/undo features.
- Source: https://geminicli.com/docs/cli/checkpointing (v0.72.1, retrieved 2026-12-07)

## Related

- [Rewind](./rewind.md)
- [Git worktrees](./git-worktrees.md)
