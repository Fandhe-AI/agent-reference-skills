---
source: https://antigravity.google/docs/voice-mode#use-the-controls
---

# Voice mode controls, settings, and troubleshooting

Controls, keyboard shortcuts, settings, and troubleshooting for voice mode in the Antigravity App and the Antigravity CLI.

## Signature / Usage

In the Antigravity CLI, change the voice with `/voice speaker` followed by a voice name:

```text
/voice speaker Arlo
```

## Options / Props

### Antigravity App call bar

| Control | What it does |
| --- | --- |
| Speaker | Shows whose turn it is: **You** with a microphone while you talk, and **Antigravity** with sound bars the rest of the time. |
| Elapsed time | Shows how long voice mode has been on. |
| **Mute mic** | Mutes your microphone. The button turns red while you're muted. To unmute, click **Unmute mic**. |
| **Mute Antigravity** | Mutes the agent's voice without ending voice mode. The agent's replies still appear in the panel. To hear the agent again, click **Unmute Antigravity**. The agent's voice is back on the next time you start voice mode. |
| **Voice speed** | Sets how fast the agent speaks. Click it, and then drag the **Voice speed** slider to a speed from 0.75x to 2x. Your choice applies right away and the next time you use voice mode. |
| **Minimize** | Collapses the panel to just the call bar until voice mode ends. To show the whole panel again, click **Expand**. |
| **End** | Ends voice mode. |

### Antigravity CLI commands and keys

| To | Do this |
| --- | --- |
| Mute or unmute your microphone | Press F6 or Shift + F6, or run `/voice mute`. |
| End voice mode | Press Esc with an empty prompt while the agent is idle, press F7, or run `/voice stop`. |
| Change the voice | Run `/voice speaker` followed by a voice name, such as `/voice speaker Arlo`. |
| Change the volume | Run `/voice volume` with a value from 0 to 100. |
| Change the speed | Run `/voice speed` with a value from 0.5 to 3. |
| Let yourself interrupt the agent | Run `/voice duplex on`. Use headphones, so that the agent doesn't hear itself. |

### Keyboard shortcuts (Antigravity App)

| Action | macOS | Windows and Linux |
| --- | --- | --- |
| Mute or unmute your microphone in voice mode | Option + M | Alt + M |
| Mute or unmute the agent's voice in voice mode | Shift + Option + M | Alt + Shift + M |
| Hear the previous or next voice in the voice dialog | ← or → | ← or → |
| Use the voice that's playing in the voice dialog | Enter | Enter |
| Move the dock, with its orb selected | Option + ↑ / ↓ / ← / → | Alt + ↑ / ↓ / ← / → |
| Open Settings | Cmd + , | Ctrl + , |

### Keyboard shortcuts (Antigravity CLI)

| Action | Key |
| --- | --- |
| Start voice mode, or mute or unmute your microphone | F6 |
| Mute or unmute your microphone | Shift + F6 |
| End voice mode | F7, or Esc with an empty prompt while the agent is idle |
| Dictate a prompt | F5 |

## Notes

- Available on: Antigravity App, Antigravity CLI.
- App mute shortcuts work while you type in the message box, but not while the cursor is in a terminal. While muted, the App sends silence instead of your microphone's audio. In **Settings** > **Shortcuts** they are listed as **Mute Voice Mic** and **Mute Voice Speaker** under **Conversation**.

### Keep talking in another conversation (App)

When you switch conversations while voice mode is on, a floating dock appears: click the pencil to type a message or add files for the conversation you're talking in; click the glowing orb to go back to it (its tooltip shows the title); mute your microphone, or click **×** to end voice mode. Drag the dock to move it, or press Tab until the orb is selected and then Option (macOS) or Alt (Windows and Linux) with an arrow key. Voice mode can be on in only one conversation at a time.

### End voice mode and read the transcript (App)

- End with **End** in the call bar, **×** in the dock, or by saying "Bye" or "End the call." Voice mode also ends when you close or reload the window; any task the agent is still working on keeps running. The window doesn't play notification sounds while voice mode is on.
- When it ends, the conversation shows a **Stopped voice chat** marker and a **Voice transcript** card. Click **Open** to read it; **Copy transcript** copies it. The transcript is saved on your computer and deleted when you delete the conversation.

### CLI: ending voice mode

To dictate a prompt instead, end voice mode first, and then run `/voice dictate`. Voice mode also ends when you switch to another conversation or quit the CLI.

### Voice settings

- Antigravity App: **Settings** (Cmd + , on macOS or Ctrl + , on Windows and Linux) > **General** > **Voice mode**: **Change** next to **Voice** (then **Use**), the **Microphone** list (default **System default**; voice dictation uses the same microphone), and the **Volume** slider. Change voice speed with the call bar controls.
- Antigravity CLI: `/settings` has **Voice Mode** (what `/voice` on its own starts: **auto**, **live**, or **dictation**) and **Live Mode** > **Voice**, **Full Duplex**, **Volume**, and **Playback Speed** (the same as `/voice speaker`, `/voice duplex`, `/voice volume`, `/voice speed`). If you haven't chosen a voice or volume in the CLI, it uses the ones from the Antigravity App.

### Troubleshooting

- App, **Start Voice mode** doesn't appear: clear the message box, including attached files, and make sure voice mode isn't on in another conversation; check that you're signed in and haven't reached your usage limit. It might not be available for your account yet.
- App, "Microphone blocked. Allow mic access.": allow microphone access in the OS privacy settings (macOS: **System Settings** > **Privacy & Security** > **Microphone**; Windows: **Settings** > **Privacy & security** > **Microphone**, with **Let desktop apps access your microphone** on).
- App, **No audio from** your microphone's name, or **No mic audio detected**: click **Switch mic** and choose another microphone, or choose one in **Settings** > **General** > **Voice mode** > **Microphone**.
- App, "Couldn't connect" or "Disconnected": click **Try again**; it might not be available for your account yet. "Usage limit reached": you've reached a usage limit for your plan.
- CLI, "Live mode isn't available in this session.": make sure you're using CLI version 1.5.0 or later; it might not be available for your account yet.
- CLI, "This is an SSH session, so live mode needs your workstation's mic and speaker.": run `agy mic-serve` on your own computer, and start the CLI with `ANTIGRAVITY_MIC` set.
- Source: https://antigravity.google/docs/voice-mode (retrieved 2026-12-07)

## Related

- [voice-mode.md](./voice-mode.md)
- Antigravity docs (plain text, other scopes): Voice dictation in the CLI (https://antigravity.google/docs/cli/commands/voice), Plans (https://antigravity.google/docs/plans)
