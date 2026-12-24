---
source: https://dev.meta.ai/docs/muse-code
---

# Muse Code Overview

Muse Code is Meta's coding agent for the terminal and CI, built for Muse Spark. Run it in a project and it plans, edits, and runs commands to do a task, with approvals and an OS sandbox on from the first run.

## Signature / Usage

Run `muse` in any project directory to start an interactive session. On first entry Muse Code asks whether to trust the workspace (which loads its skills, rules, and hooks) and prompts you to authenticate with a browser sign-in or an API key. The default model is `muse-spark-1.2`.

```bash
cd /path/to/your/project
muse
```

Reopen the sign-in options any time from an interactive session with `/login`. For a non-interactive environment such as CI, set `META_API_KEY` instead. To run against Muse models in your own Google Cloud project or Microsoft Azure resource, see [Cloud Providers](./cloud-providers.md).

### Interactive or headless

The same binary runs two ways:

- **Interactive**: `muse` opens a terminal UI for a back-and-forth session with slash commands, approvals, and live status.
- **Headless**: `muse exec "<prompt>"` runs one prompt to completion for scripts and CI.

### Platform support

Muse Code runs on macOS, Linux, and Windows from one codebase. A few capabilities work differently on Windows:

- **PowerShell replaces Bash.** Agent-run commands use PowerShell syntax and Windows command-line tools.
- **The sandbox may prompt for administrator approval.** Windows can show a User Account Control (UAC) prompt the first time the sandbox initializes. Normal use does not require running as administrator.
- **Voice input is unavailable** on Windows.
- **Session messaging is unavailable** on Windows. It is supported on macOS and Linux.

### Drive it from your own program

Beyond the CLI, you can drive a Muse Code session from your own program over a stable, versioned session protocol. `muse serve` runs the protocol, and `muse schema` prints its JSON schema. The TypeScript SDK wraps the protocol: install it with `npm install @muse-code/sdk`. A quickstart, cookbook recipes, and a generated API reference are in the Muse Code SDK docs (https://meta-models.github.io/muse-code-sdk).

## Notes

- Muse Code and the Model API are two ways to use the same model. Call the API directly when you build your own agent or app. Run Muse Code when you want a ready-made coding agent at the command line or in a pipeline.
- Workflows coordinate parallel and staged agent work when the installed build includes the workflow engine and the rollout is enabled. They are not available on every build or platform.
- Session messaging lets independent live sessions exchange handoffs, review requests, and status updates.
- Muse Code is Meta's product and is distinct from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex skill), and OpenCode (opencode-usage skill).
- Source: https://dev.meta.ai/docs/muse-code (retrieved 2026-12-24)

## Related

- [Install](./install.md)
- [Authentication](./authentication.md)
- [Subscriptions](./subscriptions.md)
- [Cloud Providers](./cloud-providers.md)
