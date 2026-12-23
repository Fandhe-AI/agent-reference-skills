---
source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted
---

# Self-hosted machines

Self-Hosted Machines moves Cloud Agent tool execution to a machine you manage. Grok Build runs the agent loop, inference, and planning; your worker performs file edits and terminal commands, computer-use tools, and local MCP servers.

## Signature / Usage

Install `cursor-agent` on each worker machine.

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

Live workspace (Linux workers; off by default):

```bash
# My Machines
cursor-agent worker --connect-workspace start

# Pools
cursor-agent worker --pool my-pool --connect-workspace start
```

Pool authentication and My Machines login:

```bash
export CURSOR_API_KEY="<team service-account API key>"
```

```bash
cursor-agent login
```

Linux computer-use desktop packages, installed on each Linux machine that runs a worker (this changes that machine's system packages):

```bash
sudo apt-get install -y --no-install-recommends \
  dbus-x11 ffmpeg tigervnc-standalone-server \
  x11-utils x11-xserver-utils xdotool xfce4
```

## Options / Props

Terms:

| Term | Definition | Example |
| :--- | :--- | :--- |
| **Worker** | A machine you own, registered to Grok Build with `cursor-agent`. The place where the agent gets work done: editing files, running commands, and accessing code. | A Linux VM in your AWS account, or a Mac mini on your desk. |
| **Pool** | A routing target you can select in the Grok Build client UI. Chats wait in the pool until a worker claims them. Once a worker claims a chat, all activity in that chat is forwarded to the worker. | A `gpu` pool routes requests that need GPUs, served only by machines with GPUs. An `ios` pool is served only by Macs for chats related to iOS development. |
| **Controller** | Code you run that adjusts worker capacity based on demand. | A request arrives on a pool with no idle workers. Your controller notices and starts a new machine. |

Environment settings on self-hosted machines:

| Environment setting | Self-hosted equivalent |
| :--- | :--- |
| Install script and startup commands | A `sessionStart` hook in `.cursor/hooks.json`, `--on-session-start` on pool workers, or the worker image |
| Terminals and ports | A hook or your own process manager |
| Dockerfile, image, snapshot, and user | The machine or worker image, running as the worker's OS user |
| Builds | A prepared worker image, or warm workers from the worker controller |
| Network access settings | The machine's firewall or HTTPS proxy |
| Environment-scoped secrets | Secrets on the machine, or team and user secrets through Secret sync |
| MCP server limits in `environment.json` | Your team's MCP servers, available to every run with no per-environment limit |
| `.cursor/environment.json` in the repository | `.cursor/hooks.json` in the worker directory |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted (retrieved 2026-12-24)
- Self-hosted workers here are Grok Build's `cursor-agent worker`; they are unrelated to Claude Code self-hosted runners (skill `anthropic-claude-code-deploy`) and Codex local environments (`openai-codex`).
- Managed Cloud Agents are the recommended path for most teams. Use self-hosted when you have strict network requirements, custom hardware (GPU, Macs for iOS), or custom images difficult to save as a Build. For private source control or registries, start with managed agents and private connectivity.
- What leaves your network: the checkout, build cache, and machine-local credentials stay on your machine; the worker sends file contents, terminal output, diffs, screenshots, local MCP results, and routing metadata. Artifacts upload to managed storage; keep secrets out of tool output and artifacts. Privacy Mode also applies.
- Outbound HTTPS needed: `api2.cursor.sh` and `api2direct.cursor.sh` (agent session), `api3.cursor.sh` (worker metrics), `downloads.cursor.com` (CLI installer and updates), `agent-stores.s3.us-east-1.amazonaws.com` (agent store sync and artifact uploads), `cloud-agent-artifacts.s3.us-east-1.amazonaws.com` (artifact uploads when the agent's store isn't available). No inbound ports, public IPs, or VPN tunnels; set `HTTPS_PROXY` or `https_proxy` if you use a proxy. To disable artifact uploads, block both artifact hosts. Up to 10,000 workers per user and per team.
- How it works: `cursor-agent worker start` opens a long-lived outbound HTTPS connection; Grok Build never connects into your network. Two configurations: **My Machines** (personal; see [self-hosted-my-machines.md](./self-hosted-my-machines.md)) and **Pools** (teams and enterprises; one agent per machine; see [self-hosted-pool.md](./self-hosted-pool.md)).
- A self-hosted run uses only the environment's repositories. Pool workers started with `--sync-dashboard-secrets` get team and user secrets once a team admin turns on **Secret sync**, plus `envVars` passed to Create An Agent; environment-scoped secrets and Build Secrets never reach a worker; My Machines workers get no dashboard secrets. An any-repo pool worker started with `--clone-git-repos` checks out every repository; repo-backed pool and My Machines workers use existing checkouts, and the `sessionStart` hook receives every repository as `repo_urls` and `repos`.
- Live workspace: Linux only (on macOS and Windows the worker logs `--connect-workspace requires a Linux worker`); Grok Build 3.25 or later (otherwise "Update Grok Build to 3.25 or later to open this workspace."); the worker downloads the server build from `downloads.cursor.com` (fallback `cursor.blob.core.windows.net`) into `~/.cursor-server/bin/<commit>/` and runs it on `127.0.0.1`. The live workspace runs as the worker's OS user; anyone who can open one of the worker's agents gets a terminal and file access as that user (the owner, plus teammates when a team admin turns on **Allow VM sharing**; on a restricted pool each of them also needs to be on the pool's list). Troubleshooting: "Worker offline" means restart the worker; "To use the terminal, restart the worker with the --connect-workspace flag"; confirm the flag with `--verbose` and look for `cursor-server enabled (--connect-workspace)`; unsigned or mismatching server downloads install and run nothing; Grok Build provides no mirror.
- Deployment patterns: personal machines, persistent hosts or containers (`systemd`, `launchd`, Docker), dynamic infrastructure (worker controller or Cloud Agents API), Kubernetes (template `anysphere/k8s-workers`), and partner hosts (see [self-hosted-integrations.md](./self-hosted-integrations.md)). You own the worker image, infrastructure, secrets, scaling policy, and production validation. Cost: you also pay for and operate your machines.
- Requirements: My Machines needs a personal credential (browser login or personal user API key) and, on a team, **Allow personal machines** or **Enable self-hosted machines** turned on by a team admin (https://grok.com/dashboard/cloud-agents/machines). **Allow personal machines** is the team's Remote Control setting; while both are off, Cloud Agents can't run on members' machines, and turning it off stops every run (including automations) on machines registered with a personal login. **Require self-hosted and personal machines** keeps every Cloud Agent run on self-hosted or personal machines. Pools need a Grok Build Enterprise plan and a service account API key; personal logins and other key types can't start pool workers. Computer use (optional): a macOS worker with a signed-in desktop session (installs **Cursor Computer Use**; grant **Accessibility** and **Screen Recording**), an x64 Windows worker started from PowerShell in a signed-in desktop session (same helper app, no permissions to grant), or a Linux worker with the desktop packages (see [self-hosted-computer-use.md](./self-hosted-computer-use.md)). The Grok Build TUI installer doesn't install `cursor-agent`.
- Adapted from the official docs: the piped one-line installers (`curl ... | bash` / `curl ... | sh` / `irm ... | iex`) are split into download, inspect, run so the script can be reviewed before it executes.

## Related

- [self-hosted-choose-runtime.md](./self-hosted-choose-runtime.md)
- [self-hosted-my-machines.md](./self-hosted-my-machines.md)
- [self-hosted-pool.md](./self-hosted-pool.md)
- [self-hosted-worker-reference.md](./self-hosted-worker-reference.md)
- [self-hosted-integrations.md](./self-hosted-integrations.md)
- [self-hosted-kubernetes.md](./self-hosted-kubernetes.md)
- [self-hosted-computer-use.md](./self-hosted-computer-use.md)
