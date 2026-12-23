---
source: https://docs.grok.com/build/overview
---

# Install and update

Install, update, and roll back the Grok Build CLIs: `grok` (TUI), `cursor-agent` (self-hosted worker), `origin` (Origin CLI), and `agent-sdk` (Agent SDK CLI).

## Signature / Usage

### Install the grok TUI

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

Check which CLI you have; a version that starts with `2.` is the new CLI:

```bash
grok --version
```

### Update the grok TUI

```bash
grok update
```

If you used the legacy Grok CLI, move to the new one with `grok update --channel unified`. If you used the legacy `agent` CLI, run `cursor-agent update --channel grok`.

### Go back to the legacy CLI

> **Warning**: this switches the installed CLI to an earlier release channel. Settings, sessions, and sign-ins stay on disk, but organization-managed teams should ask their admin first.

If you got the new CLI by updating the legacy Grok CLI:

```bash
grok update --legacy-stable
```

If you installed with the install script on macOS or Linux:

Adapted (not in the official docs): the official command pipes a remote script into `bash`; split into download, inspect, run, then the official follow-up command.

```bash
curl -fsSL https://x.ai/cli/install.sh -o install.sh
less install.sh
bash install.sh
grok update --legacy-stable
```

If you updated the legacy `agent` CLI, run `cursor-agent update --channel cursor`. If `grok update --legacy-stable` fails with `unexpected argument`, run `grok update --stable`.

### Install cursor-agent (self-hosted worker CLI)

Adapted (not in the official docs): the official one-liner pipes a remote script into a shell; split into download, inspect, run.

```bash
curl -fsS -o cursor-install.sh https://cursor.com/install
less cursor-install.sh
bash cursor-install.sh
```

Windows PowerShell, split the same way.

Adapted (not in the official docs): the official one-liner pipes a remote script into `iex`; split into download, inspect, run.

```powershell
irm 'https://cursor.com/install?win32=true' -OutFile cursor-install.ps1
Get-Content cursor-install.ps1
./cursor-install.ps1
```

Confirm the CLI is available:

```bash
cursor-agent --version
```

### Install the Origin CLI

Adapted (not in the official docs): the official one-liner pipes a remote script into `sh`; split into download, inspect, run.

```bash
curl -fsSL https://downloads.cursor.com/origin/install.sh -o origin-install.sh
less origin-install.sh
sh origin-install.sh
```

If your shell says `command not found: origin`, add `~/.local/bin` to your `PATH`. For zsh:

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

For bash:

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

In PowerShell (native Windows, not WSL):

Adapted (not in the official docs): the official one-liner pipes a remote script into `iex`; split into download, inspect, run.

```powershell
irm https://downloads.cursor.com/origin/install.ps1 -OutFile origin-install.ps1
Get-Content origin-install.ps1
./origin-install.ps1
```

Verify and update:

```bash
origin --version
origin update
```

### Install the Agent SDK CLI

Needs Node 22.13 or newer.

```bash
npm install -g @grok/agent-sdk
```

Upgrade a recognized global or project install:

```text
agent-sdk update
```

Print the installed version:

```text
agent-sdk --version
```

## Notes

- Source: https://docs.grok.com/build/overview (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)
- Source: https://docs.grok.com/build/whats-new (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)
- Source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/worker-reference (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)
- Source: https://docs.grok.com/build/agents-window/origin/cli (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)
- Source: https://docs.grok.com/build/agents-window/agent-sdk/quickstart and https://docs.grok.com/build/agents-window/agent-sdk/reference/cli (retrieved 2026-12-07)
- Install `cursor-agent` with its own installer (see "Install cursor-agent" above). Don't swap in `grok worker`: which worker it starts depends on your `grok` build. The Origin CLI (`origin`) is separate from `grok`.
- Organization-managed teams: an admin has to unify plans before the legacy CLIs can move to the new CLI.
- Grok Build is a separate product from Claude Code, OpenAI Codex and OpenCode (see the anthropic-claude-code-*, openai-codex and opencode-usage skills). It is also unrelated to the inference service Groq.
- Adapted from the official docs: the piped one-line installers (`curl ... | bash` / `curl ... | sh` / `irm ... | iex`) are split into download, inspect, run so the script can be reviewed before it executes.

## Related

- [Terminal UI overview](../references/terminal-ui/overview.md)
- [What's new](../references/terminal-ui/whats-new.md)
- [Origin CLI install](../references/origin/cli-install.md)
- [Self-hosted worker reference](../references/cloud-agents/self-hosted-worker-reference.md)
- [Agent SDK CLI reference](../references/agent-sdk/reference-cli.md)
