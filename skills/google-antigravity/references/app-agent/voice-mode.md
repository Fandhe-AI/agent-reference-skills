---
source: https://antigravity.google/docs/voice-mode
---

# Voice mode

Talk with the agent out loud, and hear it answer in real time. Voice mode, enabled by Gemini Live, lets you give a task, steer the work while it runs, and answer permission prompts without clicking.

## Signature / Usage

In the Antigravity CLI, start voice mode (CLI version 1.5.0 and later):

```text
/voice live
```

Or press F6. In the Antigravity App, click **Start Voice mode** in the message box while it is empty.

## Options / Props

| | Voice mode | Voice dictation (App) | Voice dictation (CLI) |
| --- | --- | --- | --- |
| What it does | Holds a spoken conversation with the agent. | Types what you say into the message box. | Types what you say into the prompt box. |
| How to start | App: click **Start Voice mode**. CLI: `/voice live`, or F6. | Click the microphone in the message box, or press Ctrl + M. | `/voice dictate` or `/record`, or press F5. |
| How the agent answers | Out loud, while its work appears in the conversation. | In writing, after you send the message. | In writing, after you send the prompt. |
| When to use it | You want to work hands-free, or talk a task through while the agent works. | You want to review and edit a prompt before you send it. | — |

Voice on Antigravity Mobile: two-way real-time **Voice mode** (Gemini Live) is not supported on Antigravity Mobile. Both Android and iOS / iPadOS include a built-in composer voice dictation button, and Android also adds a **Voice run** Quick Settings tile for starting dictated runs from anywhere.

Permission answers by voice:

| Answer | Say, for example |
| --- | --- |
| Allow once | "Allow it just this once." |
| Allow for this conversation | "Allow it for this conversation." |
| Allow for this project | "Allow it for this project." |
| Allow globally | "Always allow this." |
| Deny | "No." To deny and suggest an alternative, say something like "No, run the tests first." |

Spoken progress updates:

| To | Say, for example |
| --- | --- |
| Turn on updates | "Keep me posted" or "Update me." |
| Hear more updates | "Update me more often" or "Tell me every step." |
| Hear fewer updates | "Update me less often" or "That's a bit much." |
| Set an interval | "Update me once a minute." |
| Turn off updates | "Work quietly" or "Just tell me when it's done." |

## Notes

- Available on: Antigravity App, Antigravity CLI. Voice mode (`/voice live`) isn't available in remote CLI sessions yet. Voice dictation (`/voice`, `/voice dictate`, `/record`) is supported there according to the Remote Agents page (https://antigravity.google/docs/remote-agents) and the CLI 1.5.24 changelog (https://antigravity.google/docs/changelog), although the voice mode page still says it isn't.

### Start voice mode

- Antigravity App: you can start in a new or existing conversation (voice mode continues that conversation by voice). With the message box empty, click **Start Voice mode** (the round button with sound bars next to the dictation microphone; when the agent is idle it appears in place of **Send**). Allow microphone access if asked. The first time, the **Choose Antigravity's Voice** dialog plays a sample voice; use the arrows or ← and → to hear others, and click **Use** or press Enter to choose. A panel shows **Connecting…**, a chime plays when ready, the call bar shows whose turn it is and elapsed time, and the panel reads **Listening. Ask anything.** The conversation shows a **Started voice chat** marker with the time.
- Antigravity CLI: run `/voice live`, or press F6. The CLI needs a microphone and a speaker. In an SSH session, run `agy mic-serve` on your own computer and set `ANTIGRAVITY_MIC`, as for voice dictation. The conversation shows a **Started voice chat** line, and a status row below the prompt shows **Live**, how long voice mode has been on, and whether the agent is listening, thinking, or speaking. To choose what `/voice` on its own starts, go to `/settings` > **Voice Mode**; the default, **auto**, starts voice mode when it's available and your computer has a microphone and a speaker, and dictation otherwise.

### Talk to the agent

- Give a task, steer a task ("Just check it, don't change anything yet."), ask what's happening, stop a task ("Stop," "Cancel that," "Never mind"), pause the agent ("Wait," "Hold on," "I'm reading"; you can also interrupt at any time by talking), put something on screen (a table or a diagram, explained out loud), hear it word for word, type instead (the agent acknowledges it out loud), or share files (the agent tells you it received the file).
- Voice mode continues the conversation you're in, so the agent has the context of earlier messages, including typed ones. The agent works quietly by default; it responds right away to small talk and questions about something it already said, and anything that needs your code, files, tools, or current information becomes work in the conversation.
- App: your words appear in the panel above the message box and fade a moment after you stop; the agent's reply is lit up word by word. What you and the agent say isn't added to the conversation, but you can open a transcript after voice mode ends. The panel's transcript can mishear words, but the agent hears your voice directly.
- CLI: what you and the agent say appears in the conversation. By default your microphone is muted while the agent speaks, so to interrupt by talking, first run `/voice duplex on`. Use headphones, so that the agent doesn't hear itself.

### Answer permission prompts and questions by voice

- When the agent needs your approval or asks a question, it reads the request out loud and waits. The agent confirms with a short "Done." or "Denied." Some risky actions can be allowed only once. While a permission prompt is waiting, saying "Stop" or "Cancel that" denies it. To answer a question, say the option you want, such as "the first one," or give your own answer.
- Caution: you can't approve destructive actions by voice, such as commands that delete files (for example, `rm`), run with elevated privileges (for example, `sudo`), or force-push to a Git remote. To run one, click **Allow** on screen. You can still deny it by voice.

### Spoken progress updates

By default, the agent works quietly and speaks only when it has an answer or needs your input. When spoken updates are on, the agent gives a short update about every 30 seconds, unless you ask for a different interval. Spoken updates turn off when voice mode ends, so voice mode always starts quietly.

### How voice mode works

- Your voice: Antigravity streams your microphone's audio to Google servers, where the Gemini Live model recognizes what you say and generates the agent's spoken replies. When the agent works on something that you asked for, the request includes the audio of what you said.
- Access: the Gemini Live model can reach only the conversation that you started voice mode in. Work on your files, commands, and tools happens in the conversation, under your usual permissions.
- Transcripts: in the App, what you and the agent say appears in the voice mode panel while on, and in the **Voice transcript** card (saved on your computer) after it ends. In the CLI, spoken lines appear in the conversation.

### Limitations

- In the App, voice mode is available only in local conversations; not in Remote Control sessions or conversations that run in the cloud. The App v2.43.0 changelog lists voice dictation and Live Voice as added to Remote Agents on the web for personal Google Accounts.
- Voice mode can be on in only one conversation at a time.
- You can't start voice mode in a subagent's conversation or in a side question.
- In the CLI, voice mode isn't available in print mode or in sessions with a remote agent.
- **Start Voice mode** appears only when you can send a message (for example, not when signed out or at your usage limit).
- Source: https://antigravity.google/docs/voice-mode (retrieved 2026-12-26)

## Related

- [voice-mode-controls-settings.md](./voice-mode-controls-settings.md)
- [remote-agents-permissions-limits.md](./remote-agents-permissions-limits.md)
- Antigravity docs (plain text, other scopes): Voice dictation in the CLI (https://antigravity.google/docs/cli/commands/voice), Feature overview (https://antigravity.google/docs/features), Agent permissions (https://antigravity.google/docs/permissions)
