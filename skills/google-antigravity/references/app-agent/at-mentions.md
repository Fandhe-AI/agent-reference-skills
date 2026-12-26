---
source: https://antigravity.google/docs/at-mentions
---

# Mentions and quoting

Type `@` to point the agent at specific files, folders, rules, or past conversations, or quote text that you select, so the agent starts from the right context instead of searching for it. You can also send a message straight to a subagent.

## Signature / Usage

In the Antigravity CLI, start your prompt with `@` followed by the subagent's name and your message:

```text
@research:API-Key-Header-Researcher Also check whether the tests cover a missing X-API-Key header.
```

## Options / Props

| Context | Antigravity App | Antigravity Mobile | Antigravity CLI |
| --- | --- | --- | --- |
| Files and folders | Type `@` and part of the name | Type `@` on Android and iOS | Type `@` and part of the path |
| Rules | Type `@`, then choose **Rules** | Type `@` on Android and iOS | Not available |
| Past conversations | Type `@`, then choose **Conversation** | Type `@` on Android and iOS | Not available |
| Selected text | Select the text, then click **Quote** | Select response text, then tap **Quote** | Not available |
| Subagent messages | Open the subagent and use its message box | Read-only subagent transcript and **Stop** control | Start your prompt with `@` and the subagent’s name |

What the agent receives (in the Antigravity CLI you can add only files and directories):

| You add | The agent receives |
| --- | --- |
| A file or folder | Its full path. The agent reads it when it needs to. |
| A line range | The file path and line numbers, not the selected text. The agent reads those lines when it needs to. |
| A rule | The rule's full text. |
| A past conversation | The conversation's title and ID. The agent reads that conversation's saved transcript when it needs details. |
| Quoted text | The text that you quoted. |
| Terminal output | The output that you selected (up to the last 8 KB) and the terminal's name. |

CLI suggestion-list keys:

| Key | Action |
| --- | --- |
| ↑ | Move to the previous suggestion. |
| ↓ | Move to the next suggestion. |
| Enter | Insert the highlighted path, followed by a space. |
| Tab | Insert the highlighted path. For a directory, the list then shows what's inside it. |
| Esc | Close the suggestions and keep what you typed. |

## Notes

- Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE.
- Subagents here are Antigravity subagents; this is a separate product from Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).

### Antigravity App

- Mention files and folders: type `@` in the message box, followed by part of a file or folder name. A bare `@` lists only the **Rules** and **Conversation** categories. As you type, the menu narrows to matching categories, files, and folders from your project, and to matching artifacts in the current conversation. Matching is fuzzy, so `@bkmk` finds `bookmarks.js`. Press ↑ or ↓ to highlight a result, then Enter or Tab to select it, or click it. To start a mention without typing `@`, click **Add Context** (**+**) and select **Mentions**. The agent receives the full path of each file or folder.
- Attach a rule: choose **Rules** in the `@` menu, or type `@rules:`, to list all your workspace and global rules, whatever their trigger. Select a rule to add its full text. Mentioning a rule is how you apply rules that use the `manual` trigger, which Antigravity never loads on its own.
- Reference a past conversation: choose **Conversation** in the `@` menu, or type `@conversation:`, to list recent conversations. Keep typing to search by title and by what you and the agent wrote, for example `@conversation:rate limiter`. Press Esc to close the list. The selected conversation is added as a chip with its title.
- Quote a selection: select text in an agent response, click **Quote** in the popup, or press Cmd + L or Cmd + I on macOS, or Ctrl + L or Ctrl + I on Windows and Linux. The quoted text appears as a chip and the agent receives the full quoted text.
- Quote from files, diffs, and artifacts: selecting text shows **Comment** and **Quote**. For files and diffs the chip shows the file name and line range, such as `bookmarks.js #L13-17` (the agent receives the file path and line numbers); for artifacts it shows the artifact name and the start of the selected text (the agent receives the selected text). Click **Comment** to leave a review comment instead.
- Quote terminal output: select output in the integrated terminal and click **Quote** to add it as a terminal chip, such as `terminal:bash`.
- Message a subagent: select the subagent in the conversation to open it in the side panel, then type in the subagent's own message box. Your message goes to that subagent instead of the parent agent. Subagents don't appear in the `@` menu, and you can't message a subagent that was killed.

### Antigravity Mobile

- On both Android and iOS / iPadOS, type `@` in the composer to reference files, folders, rules, and past conversations.
- Quote a selection: select any passage in an agent response and tap **Quote** to stage the quoted snippet above your composer.

### Antigravity CLI

- Mention files and directories: type `@` in the prompt box and keep typing to filter. Matching is fuzzy, so `@bkjs` finds `src/routes/bookmarks.js`. Each suggestion shows its path relative to the workspace, whether it's a **File** or a **Directory**, and its full path. If the conversation has subagents, they're listed first when `@` starts your prompt.
- A picked path stays in your prompt as text, such as `@src/routes/bookmarks.js`, and the agent also receives the item's full path. A path that you type or edit yourself is sent as plain text.
- To mention a path outside your workspace, start the query with `~/` or `/`, for example `@~/Develop/`. Mentioning a path doesn't grant access to it: your permission settings still decide whether the agent can read files outside your workspace.
- Message a subagent: the suggestions list shows each running or finished subagent by its `<type>:<role>` name, followed by its status, such as `[running]` or `[done]`, and the start of its task. Press Enter to send. The CLI confirms with **Sent message to** followed by the subagent's name and your message. A subagent that already finished picks up the message and continues with the context from its earlier work. The name must match a listed subagent exactly (case doesn't matter); otherwise, the CLI sends the prompt to the parent agent. If you send only the name, the CLI asks you to enter a message.

- Source: https://antigravity.google/docs/at-mentions (retrieved 2026-12-26)

## Related

- [swarm.md](./swarm.md)
- [side-panel.md](./side-panel.md)
- Antigravity docs (plain text, other scopes): Rules (https://antigravity.google/docs/rules), Custom subagents (https://antigravity.google/docs/subagents), /agents panel (https://antigravity.google/docs/cli/commands/agents), Prompting and interaction (https://antigravity.google/docs/cli/prompting), Context windows and tokens (https://antigravity.google/docs/learn/context-and-tokens), Slash commands (https://antigravity.google/docs/slash-commands)
