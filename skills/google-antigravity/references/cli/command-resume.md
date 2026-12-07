---
source: https://antigravity.google/docs/cli/commands/resume
---

# /resume

Browse, search, and resume past conversation threads, or recover your last session instantly from the command line.

## Signature / Usage

Open the interactive conversation picker (aliases `/switch`, `/conversation`):

```text
/resume
```

Jump directly to a specific thread by conversation ID (or any unique prefix, such as the short ID shown in the status line):

```text
/resume a1b2c3d4
```

Set the picker's default grouping in `~/.gemini/antigravity-cli/settings.json`:

```json
{
    "pickerGrouping": "grouped"
}
```

Resume from the host shell. Most recent conversation for the active workspace:

```bash
agy -c
```

Resume a specific conversation by its unique ID:

```bash
agy --conversation <conversation-id>
```

Session cache file format:

```json
{
    "/usr/local/google/home/username/Develop/my-project": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
    "/usr/local/google/home/username/Develop/another-repo": "f9e8d7c6-b5a4-3210-fedc-ba9876543210"
}
```

## Options / Props

Conversation picker controls:

| Control | Action |
| --- | --- |
| Type text | Filter conversations by title, the first line of the first prompt, or conversation ID. |
| ↑ / ↓ | Scroll through the filtered list. |
| ← / → | Page backward and forward through older history blocks. |
| Ctrl + F | Toggle between a flat chronological list (**Conversation View**) and conversations grouped by workspace (**Grouped View**) until you close the picker. |
| Ctrl + E | In **Grouped View**, expand or collapse the workspace group under the cursor. |
| Enter | Load the highlighted session. |
| F2 | Rename: the title becomes an editable field prefilled with the current title; Enter saves, Esc cancels. |
| F4 | Delete: a `[Delete? (y/n)]` prompt appears; Enter (or Y) confirms, Esc (or N) cancels. |
| Tab | Switch between the **CLI** tab and the **Other** tab (conversations started in the Antigravity App). |
| Esc | Clear the search; if the search is empty, close the picker and return to the prompt. |

Settings:

| Setting | Values | Description |
| --- | --- | --- |
| `pickerGrouping` | `grouped`, `none` | `grouped` groups by workspace; `none` is a flat list ordered most recent to oldest. Also available in `/config` (or `/settings`) as **Conversation Picker Grouping**. |

Command-line flags:

| Flag | Description |
| --- | --- |
| `-c` / `--continue` | Resume the single most recent conversation associated with your active workspace. |
| `--conversation <conversation-id>` | Load a specific conversation directly by its unique ID. |

## Notes

- Available on: Antigravity CLI.
- The picker lists past conversations sorted by recency (newest first). If no conversation matches the ID passed to `/resume`, or a short prefix matches more than one conversation, the CLI reports an error instead of opening the picker.
- Ctrl + F lasts until you close the picker; the next `/resume` opens in your default view.
- To import a conversation started in the Antigravity App: press Tab to switch to the **Other** tab, highlight the conversation, press Enter, and confirm the `[Import this conversation? (y/n)]` prompt with Enter (or Y). The CLI clones the history, context, and tool trajectories into your terminal session.
- Session cache used by `-c` / `--continue`: `~/.gemini/antigravity-cli/cache/last_conversations.json`, a JSON map from absolute workspace directory paths to their most recently active conversation ID. Resolution: you run `agy -c` from `/path/to/workspace`; the CLI looks up that key; if an ID is found, it queries the backend to verify the conversation still exists; if verified it loads the session, and if the conversation was deleted or the key is missing it starts a fresh session for that workspace.
- This is the Antigravity CLI conversation picker; it is distinct from Claude Code `/resume` (anthropic-claude-code), OpenAI Codex resume (openai-codex), and OpenCode sessions (opencode-usage).
- Source: https://antigravity.google/docs/cli/commands/resume (retrieved 2026-12-07)

## Related

- [conversations.md](./conversations.md)
- [conversations-subcommand.md](./conversations-subcommand.md)
- [reference-slash-commands.md](./reference-slash-commands.md)
- [reference-settings.md](./reference-settings.md)
- [reference-flags-subcommands.md](./reference-flags-subcommands.md)
