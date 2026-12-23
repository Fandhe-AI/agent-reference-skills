---
source: https://docs.grok.com/build/agents-window/cloud-agent/security-network
---

# Secrets and network

Secret types, signed commits, data retention, and network access controls for Cloud Agents. Cloud Agents are available in Privacy Mode; Grok Build never trains on your code and retains code only to run the agent.

## Signature / Usage

Use a Build Secret within your Dockerfile from a `RUN` step with a Docker secret mount (https://docs.docker.com/build/building/secrets/#secret-mounts):

```text
RUN --mount=type=secret,id=MY_TOKEN,env=MY_TOKEN,required=true \
    ./scripts/install-private-deps.sh
```

## Options / Props

Network access modes:

| Mode | Behavior |
| :--- | :------- |
| **Allow all network access** | Cloud Agents can reach any external host. No domain restrictions apply. |
| **Default + allowlist** | Cloud Agents can reach the default domains plus any domains you add to your allowlist. |
| **Allowlist only** | Cloud Agents can only reach the domains you explicitly add to your allowlist. |

Environment-level inheritance options:

| Mode | Behavior |
| :--- | :------- |
| **Inherit settings** | Uses the applicable user or team network access setting. |
| **Inherit settings + environment allowlist** | Uses the applicable user or team setting and adds domains from the environment allowlist. |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/security-network (retrieved 2026-12-24)
- Privacy Mode (Legacy) is not supported: legacy privacy mode blocks cloud data storage, which Cloud Agents need. Switch to Privacy Mode from Dashboard → Cloud Agents first. If privacy mode is disabled, Grok Build collects prompts and dev environments to improve the product; disabling it when starting a run and enabling it later keeps it disabled until that agent completes.
- Egress IP ranges are in [egress-ip-ranges.md](./egress-ip-ranges.md); the overall architecture is in [security.md](./security.md).

### Secret protection

Secrets are encrypted at rest and in transit and are not visible to anyone other than the Cloud Agent user. Types:

- **Environment Variable**: visible to the cloud agent; best for non-sensitive configuration such as flags or public URLs.
- **Runtime Secret** (previously Redacted Secrets): still loaded as environment variables, but contents are redacted from tool call results, chat transcript, commits, and commit messages and replaced with `[REDACTED]`. Still visible to users interacting with the agent's environment via the Terminal.
- **Build Secret**: only available to the Docker build process (if you configured one) and not exposed to the running agent's environment; for private package registries or build-time credentials.
- **HTTP secret**: the VM holds only an inert placeholder; the egress proxy outside the VM injects the real credential on HTTPS requests to the configured host (see [http-secrets.md](./http-secrets.md)).

Environment-scoped secrets apply to every repo in that environment, are not available to other environments, and never reach Self-Hosted Machines.

For cloud roles and internal APIs, prefer short-lived OIDC tokens (see [identity-oidc.md](./identity-oidc.md)) over long-lived keys.

### Signed commits and commit author

Cloud Agents sign every commit with an HSM-backed Ed25519 key; on GitHub these show a "Verified" badge and satisfy branch protection that requires signed commits, with no setup. On GitHub, Cloud Agents author and commit as `Cursor Agent <cursoragent@cursor.com>`, not as the person who started the agent; on GitLab, as the project access token's bot user. When Grok Build can look up the person who started the agent, it adds a `Co-authored-by` trailer (not for service-account agents such as automations). Team admins can lock a Git organization to your Grok Build organization with Protected Git Scopes.

### What you should know

1. Grant the Cursor GitHub App read-write access to the repos you want to edit.
2. Code runs in isolated VMs on Grok Build's AWS infrastructure and is stored on VM disks while the agent is accessible.
3. The agent has internet access by default; configure network egress controls to restrict domains.
4. The agent auto-runs all terminal commands, unlike the foreground agent. This introduces data exfiltration risk via prompt injection (see https://platform.openai.com/docs/codex/agent-network#risks-of-agent-internet-access).

### Data retention

- **Conversation history** is kept indefinitely by default.
- **Environment snapshots** (encrypted point-in-time copies of the VM disk) are stored for a maximum of 30 days of inactivity; each start or resume extends expiry another 30 days, then they are deleted automatically regardless of plan or policy.
- The Delete Agent API removes the conversation transcript and its artifacts, not environment snapshots.
- Enterprise team admins can cap conversation retention in **Team Settings** on the Cloud Agents dashboard: **Indefinite** or **90 days**. With 90 days a background job deletes older conversations; snapshots keep the rolling 30-day window; applies to every agent run the team owns, including API runs. Switching back to **Indefinite** doesn't restore removed data. Custom windows: contact sales.

### Network access

Settings are on the Cloud Agents dashboard for individual users, saved environments, and team admins, and apply to managed Cloud Agents; runs on Self-Hosted Machines use the machine's own network, firewall, and proxy.

- **Private network access**: use Tailscale userspace networking, Cloudflare Tunnel, or a similar client (see [setup-network-recipes.md](./setup-network-recipes.md)); Enterprise teams can use private connectivity (see [private-connectivity.md](./private-connectivity.md)). For private TCP targets such as databases, use a tunnel client that exposes a local TCP listener.
- Even in **Allowlist only** mode, a small set of domains remain accessible (Grok Build's own services and source control providers).
- **Artifact uploads** go to `cloud-agent-artifacts.s3.us-east-1.amazonaws.com`; add that exact host to your allowlist. Don't broaden to `*.s3.us-east-1.amazonaws.com` (opens egress to every bucket in the region). Blocking the host disables uploads; sessions keep working.
- **User-level**: configure from the dashboard under the **Security** header; applies to all Cloud Agents you create.
- **Environment-level**: saved environments can have their own mode and allowlist; you can also set an environment directly to any of the three modes.
- **Team-level**: admins set a default; precedence: an environment that defines its own mode wins; if an environment inherits and a user has a setting, the user setting wins; otherwise the team default applies. The team allowlist is the same as the sandbox default network allowlist (one allowlist controls both).
- **Locking (Enterprise)**: **Lock Network Access Policy** applies the team setting to every member; users can't override; it also overrides a saved environment that sets its own mode (the environment's mode and allowlist can't open access the team setting blocks); it doesn't reach Self-Hosted Machines, including runs routed there by **Require self-hosted and personal machines**.
- These network settings are Grok Build's; they are separate from Claude Code sandbox / permissions (skills `anthropic-claude-code-admin`) and Codex sandbox (`openai-codex`).

## Related

- [security.md](./security.md)
- [egress-ip-ranges.md](./egress-ip-ranges.md)
- [identity-oidc.md](./identity-oidc.md)
- [settings.md](./settings.md)
