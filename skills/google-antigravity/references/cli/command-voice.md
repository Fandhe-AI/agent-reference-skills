---
source: https://antigravity.google/docs/cli/commands/voice
---

# /voice

Talk with the agent out loud, or speak your prompt instead of typing it.

## Signature / Usage

Start voice dictation with F5, or type one of these in the prompt box and press Enter (`/voice live`, or F6, starts a spoken two-way voice mode instead):

```text
/voice dictate
/record
```

While recording, the status line below the prompt shows the elapsed time and shortcuts:

```text
● Recording 0:07  enter or f5 to insert · esc to discard
```

Voice over SSH. On your local machine, serve the microphone:

```bash
agy mic-serve
```

Bind to a custom port if `4713` is occupied:

```bash
agy mic-serve --addr 127.0.0.1:<UNUSED_PORT>
```

Open a reverse tunnel from your local machine:

```bash
ssh -R 24713:127.0.0.1:4713 <remote-machine>
```

Run the tunnel in the background:

```bash
ssh -f -N -R 24713:127.0.0.1:4713 <remote-machine>
```

On the remote host, start the CLI with `ANTIGRAVITY_MIC` set:

```bash
ANTIGRAVITY_MIC=127.0.0.1:24713 agy
```

Windows remote host with PowerShell:

```powershell
$env:ANTIGRAVITY_MIC = "127.0.0.1:24713"; agy
```

Windows remote host with Command Prompt (`cmd.exe`):

```cmd
set "ANTIGRAVITY_MIC=127.0.0.1:24713" && agy
```

The local `mic-serve` process logs a confirmation when the CLI initiates an audio connection:

```text
Recording for 127.0.0.1:54134.
```

Verify the tunnel by capturing a raw audio sample on the remote host:

```bash
timeout 5 nc 127.0.0.1 24713 > /tmp/mic.raw
```

## Options / Props

Dictation controls (all other keystrokes are ignored during recording):

| Key | Action |
| --- | --- |
| Enter (or F5) | Stop recording and insert the transcript into the prompt. |
| Esc | Discard the recording and restore previous prompt contents. |
| Ctrl + \_ _(after)_ | Revert the entire dictation as a single undo operation. |

Entry points:

| Entry point | Description |
| --- | --- |
| `/voice live`, F6 | Voice mode: a spoken, two-way conversation with the agent. |
| `/voice dictate`, `/record`, F5 | Voice dictation: streams real-time transcripts into the prompt box. |
| `/voice` | Starts whichever is chosen in `/settings` > **Voice Mode**. |

SSH settings:

| Name | Description |
| --- | --- |
| `--addr` | `agy mic-serve` flag; by default `mic-serve` listens on `127.0.0.1:4713`. |
| `ANTIGRAVITY_MIC` | Environment variable for the CLI set to the forwarded tunnel port. |

## Notes

- Available on: Antigravity CLI.
- Voice dictation writes text into the prompt box and does not automatically submit it. When you stop recording, the transcript remains as if you had typed it. If the prompt box already contained text, the transcript is appended.
- Before first use, sign out and back in: dictation requires an updated authentication permission granted at sign-in. If your session was authenticated before dictation became available, transcription fails; run `/logout`, sign in again, and retry.
- The F5 key is remappable: use `/keybindings` to bind `voice.start_dictation` to a different shortcut; the on-screen hint updates accordingly.
- Availability: dictation requires an interactive TUI session and is disabled in non-interactive print mode (`--print`); it is supported on personal accounts and on Gemini Enterprise plans managed in the Gemini Admin Console (CLI `v1.6.0+`), but not for Gemini Team plans, Google Workspace pay-as-you-go, or Google Cloud console–managed Gemini Enterprise accounts.
- Voice over SSH: the remote environment lacks direct access to local audio hardware, so `mic-serve` streams your local microphone over a local loopback socket forwarded through a reverse SSH tunnel. The Antigravity CLI must be installed on both the local machine and the remote host. Keep `mic-serve` running during voice mode or dictation (in voice mode it also plays the agent's voice locally); it can run in a background job, a `tmux` pane, or a separate terminal. Keep it bound to `127.0.0.1` so external devices on your network can't access the audio stream.
- If `/tmp/mic.raw` accumulates data at approximately 32 kB/s, audio streaming across the reverse tunnel is operating properly.
- Troubleshooting: a permissions message means stored credentials predate dictation support (`/logout`, sign in again). Silent recording means the terminal process (the one running the CLI locally, or `agy mic-serve` for SSH) lacks OS microphone permission (macOS: System Settings > Privacy & Security > Microphone, then restart the terminal with Cmd + Q; Windows: Settings > Privacy & Security > Microphone, with **Let desktop apps access your microphone** enabled). Immediate connection failure over SSH means nothing is listening on the forwarded port (check `agy mic-serve` and the `ssh -R` tunnel). "Microphone server closed the connection" means the server terminated or the tunnel dropped. The wrong microphone means `mic-serve` uses the system default input device. A choppy transcript means audio is streamed uncompressed over the tunnel and high latency or bandwidth saturation can drop packets.
- This is Antigravity CLI voice input; it is distinct from Claude Code voice dictation (anthropic-claude-code) and the OpenAI Realtime API voice features (openai-realtime-audio).
- Source: https://antigravity.google/docs/cli/commands/voice (retrieved 2026-12-23)

## Related

- [voice-mode.md](../app-agent/voice-mode.md)
- [voice-mode-controls-settings.md](../app-agent/voice-mode-controls-settings.md)
- [reference-keybindings.md](./reference-keybindings.md)
- [prompting.md](./prompting.md)
- [reference-slash-commands.md](./reference-slash-commands.md)
