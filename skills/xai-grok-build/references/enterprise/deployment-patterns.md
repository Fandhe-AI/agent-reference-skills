---
source: https://docs.grok.com/build/agents-window/enterprise/deployment-patterns
---

# Deployment patterns

How to deploy Grok Build to developer machines in your organization. Most organizations deploy both surfaces: the Agents Window for daily development and the Grok Build TUI (`grok`) for automation, CI, and scripting.

## Signature / Usage

On the other surface: Grok Build TUI deployment, sign-in, and managed policy are in Enterprise Deployments (https://docs.grok.com/build/enterprise). For SCM integrations such as Bugbot and Cloud Agents, see their own pages. To deploy the Grok Bot desktop app, see Deploy Grok Bot to your organization (https://docs.grok.com/grok-bot/deployment). Editor (Agents Window) deployment with MDM is covered in [Editor deployment with MDM](https://docs.grok.com/build/agents-window/enterprise/deployment-patterns).

### Grok Build TUI deployment

The Grok Build TUI (`grok`) runs Grok Build agents from a shell, so you can install it on developer machines, build servers, Kubernetes clusters, and CI runners. It reaches whatever the host can reach: your VPN, internal APIs, and private package registries.

Install it with the shell installer (macOS, Linux, and WSL):

Adapted (not in the official docs): the official one-liner pipes a remote script into `bash`; split into download, inspect, run.

```bash
# macOS, Linux, and WSL
curl -fsSL https://x.ai/cli/unified/install.sh -o install.sh
less install.sh
bash install.sh
```

Adapted (not in the official docs): the official one-liner pipes a remote script into `iex`; split into download, inspect, run.

```powershell
# Windows PowerShell
irm https://x.ai/cli/unified/install.ps1 -OutFile install.ps1
Get-Content install.ps1
.\install.ps1
```

On Linux, the TUI needs glibc 2.28 or later, so it doesn't run on Alpine or other musl-based images. Use a glibc base image, such as Debian or Ubuntu 20.04 or later, for containers and CI runners.

For scripts and CI, authenticate with an API key and run a prompt headlessly:

```bash
export XAI_API_KEY="xai-..."
grok -p "Review this diff" --output-format json --always-approve
```

To run Cloud Agents on your own build servers or Kubernetes clusters, install `cursor-agent` from `https://cursor.com/install` and run `cursor-agent worker` rather than `grok`. See Self-Hosted Machines (https://docs.grok.com/build/agents-window/cloud-agent/self-hosted).

The Grok Build TUI has its own sign-in, managed policy file (`/etc/grok/requirements.toml`), and data guarantee. Enterprise Deployments (https://docs.grok.com/build/enterprise) covers all three, and Headless and scripting (https://docs.grok.com/build/cli/headless-scripting) covers output formats and CI use. The enterprise overview (https://docs.grok.com/build/agents-window/enterprise#controls-by-surface) compares its controls with the Agents Window's.

### Network considerations

User machines need the Agents Window hosts in the combined network allowlist (https://docs.grok.com/build/agents-window/enterprise#network-allowlist), and the Grok Build TUI hosts too if you deploy `grok`. When the `UpdateMode` policy is `none`, you can block the update hosts and keep the rest.

The Agents Window inherits the machine's network configuration, including VPN access, internal service endpoints, and private package registries, so agents running in it can reach whatever the user can reach. See [Network configuration](https://docs.grok.com/build/agents-window/enterprise/network-configuration) for proxy and firewall requirements.

### Minimum versions

Grok Build maintains two minimum version floors:

- **Minimum supported version**: users on older versions see a dismissable warning asking them to upgrade.
- **Minimum allowed version**: users on older versions see an undismissable error and must upgrade. This marks the end of life for that release line.

As a general rule of thumb, a release becomes eligible to be the minimum supported version about 2 months after its GA date, and eligible to be the minimum allowed version about 3 months after its GA date. Bumps also depend on adoption of newer releases. You can estimate when a release will age out by combining this guidance with Grok Build's published GA and changelog dates.

When managing Grok Build deployments for your organization, Grok Build recommends updating it regularly (for example, via MDM) so users stay on supported versions. For what users see when their version ages out and how they update, see Minimum version policy (https://docs.grok.com/build/agents-window/help/troubleshooting/minimum-version).

### Troubleshooting

- Proxy configuration problems (see [Network configuration](https://docs.grok.com/build/agents-window/enterprise/network-configuration))
- Model access issues (check [Model and integration management](https://docs.grok.com/build/agents-window/enterprise/model-and-integration-management) or your team dashboard)
- Spending limit reached (see Spend Limits, https://docs.grok.com/x-subscription/spending-caps)

## Options / Props

| Floor | User experience | Eligible after GA |
| --- | --- | --- |
| Minimum supported version | Dismissable warning asking users to upgrade | About 2 months |
| Minimum allowed version | Undismissable error; users must upgrade (end of life for that release line) | About 3 months |

## Notes

- Windows and macOS installers, Group Policy, configuration profiles, and the Linux policy file are on [Editor deployment with MDM](https://docs.grok.com/build/agents-window/enterprise/deployment-patterns), which this skill split out of the same official page (its MDM sections), so both pages carry the same `source:` URL.
- The `cursor-agent` command and `cursor.com` URLs are kept verbatim from the source.
- Grok Build deployment is separate from Claude Code deployment (anthropic-claude-code-deploy), OpenAI Codex (openai-codex), and OpenCode (opencode-usage); the `grok` TUI is a different product from those CLIs.
- Source: https://docs.grok.com/build/agents-window/enterprise/deployment-patterns (retrieved 2026-12-07)
- Adapted from the official docs: the piped one-line installers (`curl ... | bash` / `curl ... | sh` / `irm ... | iex`) are split into download, inspect, run so the script can be reviewed before it executes.

## Related

- Editor deployment with MDM (https://docs.grok.com/build/agents-window/enterprise/deployment-patterns; added to this skill in a later split PR)
- Network configuration (https://docs.grok.com/build/agents-window/enterprise/network-configuration; added to this skill in a later split PR)
- Identity and access management (https://docs.grok.com/build/agents-window/enterprise/identity-and-access-management; added to this skill in a later split PR)
- Model and integration management (https://docs.grok.com/build/agents-window/enterprise/model-and-integration-management; added to this skill in a later split PR)
