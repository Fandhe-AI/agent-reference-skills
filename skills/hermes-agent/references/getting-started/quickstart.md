# Quickstart

Go from install to a verified working chat with Hermes Agent: install, choose a provider, run a first chat, verify sessions, then layer on gateway, cron, skills, voice, or routing.

## Signature / Usage

Adapted (not in the official docs): the official one-liners pipe the remote script straight into the shell (`curl ... | bash`, `iex (irm ...)`); here they are split into download, inspect, run.

```bash
# Install (Linux / macOS / WSL2)
curl -fsSL -o install.sh https://hermes-agent.nousresearch.com/install.sh
less install.sh   # inspect before running
bash install.sh

# Install (Windows PowerShell)
irm https://hermes-agent.nousresearch.com/install.ps1 -OutFile install.ps1
Get-Content install.ps1   # inspect before running
.\install.ps1

# Configure provider
hermes model

# Start chatting
hermes
# or with terminal UI
hermes --tui
```

## The fastest path

| Goal | Do this first | Then do this |
|------|---------------|--------------|
| Hermes working on my machine | `hermes setup` | Run a real chat and verify it responds |
| I already know my provider | `hermes model` | Save the config, then start chatting |
| A bot or always-on setup | `hermes gateway setup` after CLI works | Connect Telegram, Discord, Slack, or another platform |
| A local or self-hosted model | `hermes model` → custom endpoint | Verify the endpoint, model name, and context length |
| Multi-provider fallback | `hermes model` first | Add routing and fallback only after the base chat works |

Rule of thumb: if Hermes cannot complete a normal chat, do not add more features yet.

## 1. Install Hermes Agent

- Recommended on macOS or Windows: download the Hermes Desktop installer from the Hermes website; it installs both the command-line and desktop applications.
- Without Desktop: run `install.sh` (Linux / macOS / WSL2) or `install.ps1` (Windows native), then reload your shell (`source ~/.bashrc` or `source ~/.zshrc`).
- aarch64 Android devices use the separate Termux APT package.
- Desktop first launch (v0.22.0): on a computer that has never used Hermes, the desktop app starts a short guided setup chat on the free trial model `nous/welcome` (once per OS user). **Skip setup** ends it; **Settings → Run onboarding again** brings it back.

## 2. Choose a Provider

```bash
hermes model
hermes setup --portal    # Nous Portal: 300+ models plus Tool Gateway
```

On a fresh install `hermes setup` asks one question, "How do you want to power Hermes?", then gives everything else its recommended default and prints where to go next:

- **Free, start now**: no account and no API key. Runs on the free `nous/welcome` model, once per OS user, when you answer setup yourself in a terminal (never in a container, CI or a scripted run). Shown only when it is available.
- **Sign in to Nous Portal**: OAuth login, 300+ models plus the Tool Gateway tools, billed to your Nous Portal subscription.
- **Use my own API key or a subscription**: the `hermes model` picker, including ChatGPT/Codex and OpenCode Go subscription logins, Claude, OpenRouter, local models and every other provider.
- **Full Setup**: walk through every provider, tool, and option yourself.
- **Blank Slate**: everything off except provider and model, the File Operations toolset, and the Terminal toolset. Writes an explicit `platform_toolsets.cli` list plus `agent.disabled_toolsets`. Re-enable with `hermes tools`, seed skills with `hermes skills opt-in --sync`, or tune with `hermes setup agent`.

After an agent import that brought a working model, the first choice keeps it. The first three choices skip the terminal backend, messaging and service screens; add them later with `hermes setup terminal`, `hermes setup gateway` and `hermes tools`.

Models must have at least 64,000 tokens of context (for local models, e.g. `--ctx-size 65536` for llama.cpp, or an Ollama model created from a Modelfile containing `PARAMETER num_ctx 65536`, see Local Ollama Setup). The full provider catalog with env vars and setup steps is on the Providers page (integrations/providers). You can switch providers at any time with `hermes model` or `/model`.

### How settings are stored

- Secrets and tokens go to `~/.hermes/.env`; non-secret settings go to `~/.hermes/config.yaml`.
- `hermes config set` routes the value to the right file:

```bash
hermes config set model anthropic/claude-opus-4.6
hermes config set terminal.backend docker
hermes config set OPENROUTER_API_KEY sk-or-...
```

## 3. Run Your First Chat

```bash
hermes            # classic CLI
hermes --tui      # modern TUI (recommended)
```

Both interfaces share sessions, slash commands, and config. Success looks like: the banner shows your model/provider, Hermes replies without error, it can use a tool if needed, and the conversation continues for more than one turn.

## 4. Verify Sessions Work

```bash
hermes --continue    # Resume the most recent session (short: hermes -c)
```

If it does not bring back the last session, check you are in the same agent and that the session was saved.

## 5. Try Key Features

| Command | What it does |
|---------|--------------|
| `/help` | Show all available commands |
| `/tools` | List available tools |
| `/model` | Switch models interactively |
| `/personality pirate` | Try a fun personality |
| `/save` | Save the conversation |

- Multi-line input: `Alt+Enter`, `Ctrl+J`, or `Shift+Enter` (`Shift+Enter` needs a terminal that sends it as a distinct sequence, e.g. Kitty / foot / WezTerm / Ghostty by default; iTerm2 / Alacritty / VS Code terminal once the Kitty keyboard protocol is enabled). `Alt+Enter` and `Ctrl+J` work everywhere.
- Interrupt: type a new message and press Enter to interrupt the current task and switch to the new instructions. `Ctrl+C` also works.

## 6. Add the Next Layer

Only after the base chat works.

| Layer | How |
|-------|-----|
| Bot or shared assistant | `hermes gateway setup` (Telegram, Discord, Slack, WhatsApp, Signal, Email, Home Assistant plugin, Microsoft Teams) |
| Automation and tools | `hermes tools`, `hermes skills`; cron only after the bot or CLI setup is stable |
| Sandboxed terminal | `hermes config set terminal.backend docker` or `ssh` |
| Voice mode | `hermes tools` → Voice providers, then `/voice on` and `Ctrl+B` to record; PM handles missing supported requirements |
| Skills | `hermes skills browse`, `hermes skills search <q>`, `hermes skills install <source/path>`; every installed skill becomes a slash command |
| MCP servers | `mcp_servers:` in `~/.hermes/config.yaml` |
| Editor integration (ACP) | `hermes acp` (ACP ships with the `all` extra; otherwise `cd ~/.hermes/hermes-agent && python -c "import pm; pm.sync_venv(['acp'], explicit=True)"`) |

For Docker sandboxes the egress credential-injection proxy keeps real API keys out of the sandbox: `hermes egress setup && hermes egress start`. Modal, SSH, Daytona, and Singularity are not wired yet.

```yaml
# ~/.hermes/config.yaml
mcp_servers:
  github:
    command: npx
    args: ["-y", "@modelcontextprotocol/server-github"]
    env:
      GITHUB_PERSONAL_ACCESS_TOKEN: "ghp_xxx"
```

## Common Failure Modes

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| Empty or broken replies | Provider auth or model selection wrong | Run `hermes model` again and confirm provider, model, auth |
| Custom endpoint returns garbage | Wrong base URL, model name, or not OpenAI-compatible | Verify the endpoint in a separate client first |
| Gateway starts but nobody can message it | Bot token, allowlist, or platform setup incomplete | Re-run `hermes gateway setup`, check `hermes gateway status` |
| `hermes --continue` can't find old session | Switched agents or never saved | `hermes sessions list`, confirm agent |
| Odd fallback behavior | Routing or fallback too aggressive | Keep routing off until the base provider is stable |
| `hermes doctor` flags config problems | Missing or stale config | Fix config, retest a plain chat first |

## Recovery Toolkit

In order: `hermes doctor`, `hermes model`, `hermes setup`, `hermes sessions list`, `hermes --continue`, `hermes gateway status`.

## Quick Reference

| Command | Description |
|---------|-------------|
| `hermes` | Start chatting |
| `hermes model` | Choose provider and model |
| `hermes tools` | Configure tools per platform |
| `hermes setup` | Full setup wizard |
| `hermes doctor` | Diagnose issues |
| `hermes update` | Update to latest version |
| `hermes gateway` | Start the messaging gateway |
| `hermes --continue` | Resume last session |

## Notes

- Python dependency commands on the upstream page assume a PM-prepared source checkout; after a dependency change, reactivate the checkout and restart Hermes.
- `hermes backup` migrates your whole setup to another machine (see the FAQ).
- The upstream quickstart (v0.22.2) says "-c 65536 for Ollama", but Ollama has no such flag; set the context via a Modelfile "PARAMETER num_ctx" as in guides/local-ollama-setup.md.
- New in v0.23: coming from OpenClaw, Claude Code, Codex CLI or Cursor, a fresh `hermes setup` that finds one of them first offers to import your setup (it installs the `agent-importers` plugin for that).
- The v0.23.1 provider table no longer lists GitHub Copilot / GitHub Copilot ACP rows on the quickstart page (still see the Providers page for the current catalog).
- Adapted from the official docs: the install one-liners were split into download, inspect and run steps instead of piping the remote script into the shell.
- Source: https://hermes-agent.nousresearch.com/docs/getting-started/quickstart (pinned to v1.0.0, retrieved 2026-12-09)

## Related

- [Local Ollama Setup](../guides/local-ollama-setup.md)
- [Installation](./installation.md)
- [Learning Path](./learning-path.md)
