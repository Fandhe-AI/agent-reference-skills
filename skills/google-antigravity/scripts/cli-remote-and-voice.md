---
source: https://antigravity.google/docs/remote-control
---

# Remote Control, Remote Agents, and Voice

Commands for Remote Control sessions and the headless daemon, Remote Agent sessions, and serving a local microphone to a remote CLI session.

## Signature / Usage

### Start a CLI session with Remote Control

```bash
agy --remote-control
```

### Run the Remote Control headless daemon

Registers an always-on instance as an OS service (a systemd user service on Linux, a LaunchAgent on macOS, or a Scheduled Task on Windows):

```bash
agy remote-control start
```

Manage the daemon:

```text
agy remote-control start     Register and start the daemon
agy remote-control status    Show the daemon's status and instance name
agy remote-control stop      Stop the daemon and unregister it
```

Name the machine (re-running `start --name` with a new value renames it):

```bash
agy remote-control start --name "my-workstation"
```

### Run a session on Remote Agents

Requires Antigravity CLI `1.4.12` or later (`agy update` installs the latest version) and a personal Google Account (any plan). Eligible work accounts need `1.5.28` or later and **Hosted remote agents** enabled by an administrator.

```bash
agy --remote-agent
```

Common variants:

```bash
agy --remote-agent --project="My project"
```

```bash
agy --remote-agent --new-project
```

```bash
agy --remote-agent -c
```

```bash
agy --remote-agent --conversation=<conversation_id>
```

### Serve your microphone to a remote CLI session

Run on your local machine and keep it running while you use voice mode or dictation:

```bash
agy mic-serve
```

Bind to a custom port if `4713` is occupied:

```bash
agy mic-serve --addr 127.0.0.1:<UNUSED_PORT>
```

> **Warning**: Keep `mic-serve` on `127.0.0.1`. It is intended for local connections forwarded through SSH tunnels; binding it to a non-loopback address would let other devices on your network access the audio stream.

Open a reverse tunnel to the remote machine:

```bash
ssh -R 24713:127.0.0.1:4713 <remote-machine>
```

Run the tunnel in the background without an interactive shell:

```bash
ssh -f -N -R 24713:127.0.0.1:4713 <remote-machine>
```

In the remote SSH session, start the CLI with `ANTIGRAVITY_MIC` set to the forwarded port:

```bash
ANTIGRAVITY_MIC=127.0.0.1:24713 agy
```

On a Windows remote host with PowerShell:

```powershell
$env:ANTIGRAVITY_MIC = "127.0.0.1:24713"; agy
```

On a Windows remote host with Command Prompt:

```cmd
set "ANTIGRAVITY_MIC=127.0.0.1:24713" && agy
```

Check that audio streams across the reverse tunnel (about 32 kB/s means it works):

```bash
timeout 5 nc 127.0.0.1 24713 > /tmp/mic.raw
```

## Notes

- Interactive Remote Control is tied to the running `agy` terminal process; the daemon is independent of any terminal.
- On Windows, registering the daemon to start at boot requires an Administrator prompt; `status` and `stop` work from a normal prompt.
- To rename by editing settings, change `cliRemoteControlHostname` (not `remoteControlHostname`, which is the editor) in `~/.gemini/config/config.json`, then run `agy remote-control start` again.
- Remote Control and Remote Agents are Antigravity features, separate from Claude Code Remote Control / web sessions (anthropic-claude-code-surfaces) and OpenAI Codex cloud tasks (openai-codex).
- Source: https://antigravity.google/docs/remote-control (retrieved 2026-12-23); https://antigravity.google/docs/remote-agents and https://antigravity.google/docs/cli/commands/voice (retrieved 2026-12-23)

## Related

- [CLI flags and subcommands](../references/cli/reference-flags-subcommands.md)
- [CLI launch, modes, and flags](./cli-launch-and-flags.md)
- [Troubleshooting](./troubleshooting.md)
