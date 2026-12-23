---
source: https://antigravity.google/docs/commands/btw
---

# /btw

Ask a quick side question while the agent keeps working. The side question can read files and search your workspace, and nothing it does is added to the main conversation.

## Signature / Usage

```text
/btw Which port and timeouts does server.go configure? Read the file to check.
```

App example:

```text
/btw Where's the retry logic for API calls, and what's the max retry count?
```

Reopen the most recent CLI card, and copy its answer:

```text
/btw
```

```text
/copy btw
```

## Options / Props

Surface differences:

| Behavior | Antigravity App | Antigravity CLI |
| --- | --- | --- |
| Where the answer appears | A **Side Question** tab in the side panel. | A `/btw` card above the prompt box. |
| Tool calls | Appear as steps in the tab, like in a conversation. | Appear as live lines on the card, then one summary line. |
| Tool calls that need approval | The approval request appears in the tab. | Denied automatically, because the card can’t show approval prompts. |
| Follow-up questions | Send more messages in the tab. | Not supported. Each `/btw` starts a new fork. |
| Keep or discard | Promote the side question to a conversation, or delete it. | Dismiss the card. Answers stay in the card’s history for the session. |

CLI card keys:

| Key | Action |
| --- | --- |
| Tab | Expand a truncated answer or collapse an expanded card. |
| ↑ / ↓ | Scroll up or down by one line inside an expanded card when the answer exceeds the viewport height. Otherwise, these keys keep their usual prompt-history behavior. |
| PgUp / PgDn | Scroll up or down by one page inside an expanded card. |
| ← / → | Cycle through previous and next `/btw` responses in the current session. |
| Esc | Dismiss the `/btw` card, or cancel a side question that’s still running. |
| Enter | Dismiss the `/btw` card, or cancel a running side question, when the prompt box is empty. If you’ve typed a prompt, Enter submits it as usual. |

## Notes

- Available on: Antigravity App, Antigravity CLI, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE.
- How it works: forks the conversation (copy of history; nothing written back); asks the model to stay read-only (read files, search code, read external context; no edits or subagents/workflows/background tasks unless you ask); keeps the same model, permission settings, terminal sandbox, MCP servers, and administrator policies (read-only is an instruction, not a sandbox, so `/btw fix that typo` can make a change within your permissions); runs one agentic turn with no time limit.
- App (`v2.32.0+`): opens a **Side Question** tab in the side panel after at least one message was sent; also via **New Tab** (**+**) > **Side Question**, or selecting text and clicking **Ask /btw**. **Stop Side Question** halts it; **Continue as a New Conversation** promotes a finished one (not while running, or if asked in a subagent's conversation); **Delete Side Question** is permanent. In remote conversations and App versions before `v2.32.0`, side questions can't call tools and the answer opens in a floating panel.
- CLI (`v1.5.0+`): one question per card (each starts a fresh fork); one at a time (a second asks you to wait or press Esc); no approval prompts (an unapproved tool call is denied; if a side question ends up waiting for approval it stops and tells you to ask in the main conversation); interactive sessions only (not headless `-p`/`--print` or remote agent sessions; the CLI 1.6.0 release notes, however, add single-shot `/btw` answers without tool calls to `--remote-agent` sessions on consumer accounts: https://github.com/google-antigravity/antigravity-cli/releases/tag/1.6.0). Bare `/btw` with no prior question shows `Usage: /btw <question>`.
- Side questions often search with read-only commands such as `grep` or `find`; add allow rules such as `command(grep)` and `command(find)` to your permission settings so they can finish.
- Source: https://antigravity.google/docs/commands/btw (retrieved 2026-12-23)

## Related

- [command-compact.md](./command-compact.md)
- [conversations.md](./conversations.md)
