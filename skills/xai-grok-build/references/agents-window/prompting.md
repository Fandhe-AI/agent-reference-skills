---
source: https://docs.grok.com/build/agents-window/agent/prompting
---

# Prompting agents

Direct Agent with text prompts in the chat input. You can attach context, images, and voice, and switch models at any point.

## Signature / Usage

```text
@auth.ts
```

```text
@src/components/
```

## Options / Props

### @ mentions

| Mention | Description |
| --- | --- |
| `@auth.ts` or `@src/components/` | Include files or folders (type `/` after selecting a folder to navigate deeper) |
| `@Terminals` | Include terminal output as context |
| `@Chats` | Reference context from a previous conversation |
| `@Commit (Diff of Working State)` | Uncommitted changes |
| `@Branch (Diff with Main)` | Full branch diff |
| `@Browser` | Attach context from the built-in browser |

### Context usage breakdown

| Category | Description |
| --- | --- |
| System prompt | Grok Build's built-in instructions for the model |
| Tools | Definitions of every tool available to the agent |
| Rules | Project and user rules included in the prompt |
| Skills | Skill descriptions injected into the system context |
| MCP | Instructions and catalog from connected MCP servers |
| Subagents | Documentation for subagent types the agent can launch |
| Summarized conversation | Compressed summaries of earlier turns |
| Conversation | Your messages, the agent's replies, and tool results |

## Notes

- Use @ mentions when you know which files are relevant; otherwise Agent finds relevant files through its own search.
- Custom modes: type `/` in the chat input to invoke a skill. `Enter` attaches the skill to one message, and it fades as the conversation moves on. Pick the skill from the `/` menu and press `Option+Enter` / `Alt+Enter` (Mac) or `Alt+Enter` (Windows), or select **Use as Mode**, to keep it in context on every turn until you exit the mode. Available in the Agents Window and the Grok Build TUI. Any skill with a valid frontmatter block can back a mode; the optional `icon` and `color` frontmatter fields style the mode's badge. Example given: `/tdd`.
- Image input: drag and drop an image file into the chat input, or paste from clipboard with `Cmd+V` / `Ctrl+V`, including screenshots.
- Voice input: click the microphone icon. In the IDE press `Cmd Shift Space` / `Ctrl Shift Space`; in the Agents Window hold `Ctrl M` while you talk. Dictation does not talk back; for a spoken conversation start a voice chat from the waveform button.
- Context ring: when the window nears full, Grok Build compresses older parts of the conversation into a summary. Click the ring next to the prompt input to open the breakdown tray.
- Changing models: use the model picker dropdown at the top of the chat input, or press `Cmd /` / `Ctrl /` to cycle. The change applies to the current conversation going forward. Set a default in **Settings > Models**.
- Distinct from Claude Code, OpenAI Codex, and OpenCode prompting and skills; "skill" here is a Grok Build skill.
- Source: https://docs.grok.com/build/agents-window/agent/prompting (retrieved 2026-12-07)

## Related

- [Skills](./skills.md)
- [Voice chat](./voice-chat.md)
- [Models and pricing](./models-and-pricing.md)
