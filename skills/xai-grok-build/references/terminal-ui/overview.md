---
source: https://docs.grok.com/build/overview
---

# Terminal UI overview

The Grok Build TUI runs Grok Build in your terminal as the `grok` command. Use it interactively, headlessly in scripts or bots, or through the Agent Client Protocol (ACP) in other apps.

## Signature / Usage

Install: run the command for your system. It downloads the latest stable release and adds `grok` to your `PATH`.

Adapted (not in the official docs): the official one-line installers pipe a remote script straight into a shell (`curl ... | bash` / `irm ... | iex`); split into download, inspect, run.

```bash
# macOS / Linux
curl -fsSL https://x.ai/cli/unified/install.sh -o install.sh
less install.sh
bash install.sh

# Windows (PowerShell)
irm https://x.ai/cli/unified/install.ps1 -OutFile install.ps1
Get-Content install.ps1
.\install.ps1
```

Start Grok in your project folder:

```bash
cd your-project
grok
```

If your shell can't find `grok`, open a new terminal.

On first launch, Grok opens your browser to sign in, and keeps you signed in after that. If there is no browser, use another method:

| Where you're working | Sign in with | Command |
| -------------------- | ------------ | ------- |
| Your own machine | Browser | `grok` |
| SSH or a remote machine | Device code | `grok login --device-auth` |
| CI and scripts | API key | `export XAI_API_KEY="xai-..."` |

First question, at the prompt (works in any repository):

```text
Explain this repo.
```

Then point it at a file with `@`:

```text
@src/main.rs Walk me through this file.
```

In a session, `/usage` shows your credit usage.

Run headlessly (ideal for scripts, automations, or integration into other apps):

```bash
grok -p "Explain this codebase"
grok -p "Explain the architecture" --output-format streaming-json
```

Update (one command updates Grok for both interactive and headless use):

```bash
grok update
```

## Notes

- Requirements: macOS (Apple silicon or Intel) or Linux (x86_64 or arm64) with glibc 2.28 or later. Alpine and other musl-based distributions aren't supported. On Windows, use PowerShell or WSL. A terminal, a project folder to run Grok in, and a SpaceXSI account to sign in with, or an API key.
- Grok reads the files it needs, shows each step as it runs, and answers with a summary of the codebase. Once you see that, the install, sign-in and project are all working.
- Features linked from the official page: plugins, skills and MCP servers; Agent Dashboard (every session at a glance, and which agents need input); Modes and Commands (switch modes with Shift+Tab, slash commands); CLI Reference (the `grok` subcommands and common flags).
- Next (from the official page): Custom Models via `~/.grok/config.toml` (see the settings reference pages), Grok 4.7 on the API, Enterprise Deployments, Grok Bot.
- Grok Build is a separate product from Claude Code, OpenAI Codex and OpenCode; its skills, MCP servers, hooks, subagents, plugins and permissions are not interchangeable with those tools' (see the anthropic-claude-code-*, openai-codex and opencode-usage skills). It is also unrelated to the inference service Groq; the Grok API itself is covered by the xai-grok-api skill.
- Source: https://docs.grok.com/build/overview (retrieved 2026-12-07)
- Adapted from the official docs: the piped one-line installers (`curl ... | bash` / `curl ... | sh` / `irm ... | iex`) are split into download, inspect, run so the script can be reviewed before it executes.

## Related

- [Headless and scripting](./headless-scripting.md)
- [CLI reference](./cli-reference.md)
- [Modes](./modes.md)
- [Slash commands](./slash-commands.md)
- [Enterprise authentication](./enterprise-authentication.md)
- [Agents Window](./agents-window-overview.md)
