---
source: https://docs.grok.com/build/agents-window/agent/voice-chat
---

# Voice chat

Voice chat is a realtime spoken conversation with an agent: you talk, the agent talks back, and you can hand it coding work without typing. It works in the Agents Window, the IDE, on web, and in Grok Build for iOS.

## Signature / Usage

Start: open an agent chat, clear the chat input while the agent is idle, then click the waveform button labeled **Start voice chat** and allow microphone access. Dictation (separate) uses the microphone button; in the Agents Window hold this to talk:

```text
Ctrl M
```

## Options / Props

### Voice chat and dictation

| | Voice chat | Dictation |
|---|---|---|
| Button | Waveform, **Start voice chat** | Microphone: **Start voice input** in the Agents Window, **Voice Input** in the IDE, **Record voice** on iOS |
| What you get | A spoken reply from the agent | Text in the chat input |
| Who sends the prompt | The voice agent hands off work | You review and send |
| Shortcut | None | `Cmd Shift Space` / `Ctrl Shift Space` in the IDE. Hold `Ctrl M` to talk in the Agents Window. |

## Notes

- Speech-to-speech. During a call the voice agent can hand off work to the coding agent in the current chat, answer questions about your work (read-only), search this agent's history, switch Project workers, and hang up. The call transcript appears in the chat; cloud agent transcripts sync to your other devices while the call is live, unless Privacy Mode is on.
- Models: runs on Grok Voice; the coding agent keeps using the model you picked. Pick a default voice in the **Voice** or **Agent Voice** settings (named voices include Ara, Eve, Leo, Rex, and Sal); you can also change the voice during a call, which sticks to that agent.
- Requirements: a supported surface (Agents Window, IDE, web, Grok Build iOS app); a signed-in account (sessions authenticated with an API key can't start voice chat); microphone permission.
- Turn off: team admins use **Enable voice chat** in Team Settings (separate from the text model allowlist). Voice chat is automatically unavailable when an organization uses a custom LLM Gateway, enforces Private Inference, or restricts access to first-party models only. On web, turn off **Voice chat** in Voice settings; dictation keeps working.
- iOS: say "Hey Siri, call Grok Build" to start a call with a new agent (iPhone unlocked); Live Activity shows the call on the Lock Screen and in the Dynamic Island.
- Call limits: by default a call hangs up after about 10 minutes of silence while the agent has no work in progress; there is a daily limit on voice calls.
- Privacy: runs on Grok Voice with SpaceXAI as an authorized subprocessor under Grok Build's zero data retention (ZDR) agreement; Privacy Mode applies.
- The Start voice chat button is hidden in subagents and Project workers, archived chats, Claude Code chats, chats owned by another teammate, and in the cases above; in the IDE also for cloud agents that are still streaming and when dictation is turned off. A call fails with "Realtime voice requires sign-in" when signed out or using an API key.
- Earlier releases called dictation Voice Mode.
- The source text still contains Cursor names and URLs (trust.cursor.com, cursor.com/terms/dpa).
- Distinct from Claude Code, OpenAI Codex, and OpenCode voice features; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/agent/voice-chat (retrieved 2026-12-07)

## Related

- [Prompting](./prompting.md)
- [Agents Window](./agents-window.md)
- [Projects](./projects.md)
