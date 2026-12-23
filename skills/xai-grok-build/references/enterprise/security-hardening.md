---
source: https://docs.grok.com/build/agents-window/enterprise/security-hardening
---

# Security and privacy hardening

A control-by-control hardening checklist for a Grok Build deployment. Each control has a recommendation and a link to the doc where it is configured.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/enterprise/security-hardening (inline code spans of the page, one per line):

```text
x-cursor-allowed-tenants
"*": true
UpdateMode
failClosed
.cursorignore
```

### Shared responsibility

- Grok Build handles platform security, encryption, infrastructure, certifications, and the contractual commitments in the Trust Center (https://trust.cursor.com/).
- You configure identity, privacy enforcement, agent controls, extensibility trust, and monitoring.
- Layer controls: pair best-effort guardrails (Auto-review, allowlists, `.cursorignore`) with deterministic ones (approvals, hooks, sandboxing).
- Most enforcement levers (org-wide policies, MDM, SIEM streaming) are Enterprise features set in the team dashboard or through MDM. Per-user controls such as `.cursorignore` and Run Mode defaults apply more broadly.

### Admin quickstart

1. Enforce Privacy Mode org-wide so members can't disable it or its zero data retention commitments for Grok Build-routed models.
2. Set the org Run Mode policy to Auto-review (not Run Everything) and enable sandboxing.
3. Distribute hooks for enforcement and logging across the team.
4. Apply network allowlisting and exclude Grok Build domains from SSL inspection. For Grok Bot, apply those exclusions on every proxy profile. Set Cloud Agent network egress if you use Cloud Agents.
5. Set a Rules baseline for steering, knowing rules are non-deterministic.
6. Govern plugins and MCP servers by reviewing what they install and approving trusted sources.
7. Add `.cursorignore` entries for secrets and regulated paths.
8. Lock identity with SSO, SCIM, and Allowed Team IDs (MDM); restrict extensions, set an install cooldown (and optional signature verification), and keep clients on a supported version.
9. Decide which models your organization allows and restrict the rest; restrict personal API keys (BYOK) if you rely on ZDR agreements.
10. Periodically review and stream audit logs to your SIEM.
11. Enable CMEK when your compliance program requires it (Cloud Agent data).
12. If you use Grok Bot, apply its recommended configuration: an allowlist network policy with Apply to MCP servers, Enforce Auto-review with team rules, Execution on Local Computer set to Never allow, and Action Recording.

## Options / Props

### Identity and access

| Control | Recommendation |
| :--- | :--- |
| SSO and SCIM | Centralize authentication and automate user deprovisioning. |
| Member sessions | Review where members are signed in and use Sign out everywhere to end all of a member's sessions during offboarding or an incident. |
| Fine-grained API keys | Give each key only the permissions its job needs and set an expiry. Replace legacy keys that carry broad access. |
| Allowed Team IDs | Block personal accounts on corporate devices via MDM so Privacy Mode always applies. |
| Tenancy restriction | Send `x-cursor-allowed-tenants` from a TLS-terminating proxy so this network only accepts listed organizations and teams. |
| Allowed Extensions | Allowlist trusted publishers; any entry blocks the rest unless you add `"*": true`. |
| Extension install cooldown | Defer extension installs and updates until a marketplace version has been public for a set number of hours (enforced fleet-wide), with optional signature verification. |
| Supported version | Keep clients current and manage updates with the `UpdateMode` MDM policy. |
| Workspace Trust | Enforce through MDM so untrusted folders open in restricted mode; use it for truly untrusted trees, not day-to-day repos. |

### Privacy and data

| Control | Recommendation |
| :--- | :--- |
| Privacy Mode | Enforce org-wide; on by default for Enterprise. See exceptions under BYOK and models with provider retention. |
| Personal API keys (BYOK) | Restrict them; with your own keys, zero data retention is subject to your own agreement with the model provider. |
| CMEK | Encrypt Cloud Agent data with your own key when required. |
| Model access | Approve specific models for use by your organization. Non-ZDR models require admin approval. |
| Repository blocklist | Keep sensitive repos out of Grok Build entirely. |
| Protected Git Scopes | Add an organization-level lock on top of the per-user Git check so only your teams use those repos with Cloud Agents, automations, and Bugbot. |

### Data retention and deletion

| Mechanism | What it covers | How |
| :--- | :--- | :--- |
| Individual account deletion | That user's account and associated data; removed within 30 days. Does not by itself complete enterprise tenant offboarding. | My Settings (https://grok.com/dashboard/my-settings) → Danger zone → Delete account |
| Data subject requests | Personal Data access, correction, or deletion requests (DSAR). | Email support@x.ai |
| Shared chats and canvases | Published share links. | Delete from the dashboard (https://grok.com/dashboard/shared-resources/chats, https://grok.com/dashboard/shared-resources) |
| Shared transcript retention (Enterprise) | Team's shared transcripts older than the chosen period (30 to 365 days); links stop working. Off by default. | Team Settings → Sharing → Shared transcript retention |
| Cloud Agent deletion | An agent's conversation transcript and artifacts, on demand. | Delete Agent API |
| Automatic expiry | Cloud Agent snapshots (30 days inactivity). | Automatic |
| Enterprise retention windows | Cap Cloud Agent data retention (Indefinite or 90 days). | Cloud Agent retention; contact sales for other windows |
| Contract termination (Enterprise) | Return or deletion of personal data for the enterprise engagement. | Governed by the DPA (https://cursor.com/terms/dpa) |

### Agent runtime and deterministic controls

| Control | Recommendation |
| :--- | :--- |
| Auto-review (Run Mode) | Prefer it over Run Everything; it runs allowlisted calls, sandboxes shell commands when it can, and routes the rest through a best-effort classifier, so combine it with hooks. |
| Network allowlisting | Allowlist Grok Build domains and set per-server MCP network policy; exclude those domains from SSL inspection. |
| Cloud Agent network egress | Restrict outbound access with Default + allowlist or Allowlist-only modes; Enterprise admins can lock the policy org-wide. |
| Cloud Agent OIDC tokens | Federate Cloud Agent VMs into AWS, GCP, Azure, or custom OIDC verifiers with short-lived JWTs instead of long-lived cloud keys. |
| Private connectivity | Reach private source control through PrivateLink or Cloudflare Tunnel, and align traffic with endpoint security (AV/EDR/DLP). |
| Hooks | Enforce and observe at agent lifecycle points; distribute by MDM or cloud and set `failClosed` for critical hooks. |
| Integrate your own tools | Call your SIEM, DLP, allowlist, or policy APIs from hooks. |
| `.cursorignore` | Block agent read and context for secrets and regulated trees; terminal and MCP tools can't honor it, so pair with approvals and file permissions. |
| Other protections | Keep Browser, File-Deletion, External-File, and `.cursor` directory protection enabled. |

### Steering and extensibility

| Control | Recommendation |
| :--- | :--- |
| Rules | Steer behavior org-wide with Team Rules, but treat them as suggestions and pair them with deterministic controls. |
| Plugins | A plugin can bundle MCP servers, skills, subagents, rules, and hooks; review what it installs and favor private team marketplaces. Use Allow Members to Publish on the Default marketplace to limit who can share personal skills. |
| Skills | Members can publish personal skills to the team marketplace or sync `~/.cursor/skills/` for their own Cloud Agents. Both have admin opt-outs. |
| MCP | Approve servers with the allowlist, restrict per-server tools, and apply network modes; review each server before enabling. |

### Monitor and respond

| Practice | Recommendation |
| :--- | :--- |
| Pre-production review | Have Bugbot and Security Agents review generated code before it ships. |
| Audit logs | Periodically review them and stream to SIEM, webhooks, or S3. |
| API key activity | Check Last used on the API Keys page and remove unused keys; use View audit logs on a key's row. |
| OpenTelemetry Export | Stream usage and activity telemetry to your own collector over OTLP; separate from audit-log SIEM streaming. |
| Compliance logging | Use hooks to capture development-activity metadata beyond audit logs. |
| Responsible disclosure | Report vulnerabilities through the public bug bounty program (https://hackerone.com/spacexsi). |

### Grok Bot

Grok Bot controls live on the Grok Bot page of the dashboard (https://grok.com/dashboard/grok-bot). The organization-wide enable switch, Network Controls, Enforce Auto-review, Auto-review rules, Inference Hooks, Team Setup Scripts, Team Secrets, Allow Sudo on Bot Computers, Allow Local Egress Routing, Action Recording, and computer management are Enterprise only.

| Control | Recommendation |
| :--- | :--- |
| Enable and group access | On Enterprise, turn Grok Bot on and scope it with Manage Group Access before members start. |
| Identity and sign-in | Grok Bot uses your Grok Build SSO and SCIM; assign the Agents Window to the people who need access and add a sign-in rule for the computer's browser. |
| Gateway and TLS inspection | Allow `*.cursor.sh`, `*.cursorvm.com`, and `*.*.cursorvm.com`, exempt them from TLS inspection, and apply the rules to every profile, including off-network. |
| Network Controls | Pick an allowlist mode; teams without a policy default to allow-all. Turn on Apply to MCP servers and lock the team policy. |
| Connector policy | Audit the Team Marketplace before enabling Grok Bot; any permitted connector is available to every Bot a member runs. |
| Egress and private networks | Hosted computers use shared static egress ranges; reach private services through a member's desktop or Team Setup Scripts. |
| Enforce Auto-review | Turn it on before relying on team Auto-review rules; keep approvals and the network policy beside it. |
| Auto-review rules | Add Ask first rules for production deployments, external email, payments, and legal terms. Keep Allow automatically rules narrow. |
| Team Rules | Keep them short and few; use Auto-review rules for approval behavior. |
| Execution on Local Computer | Set Never allow unless Bots have a specific reason to work on member machines. |
| Cloud Agents | Turn off Cloud Agent delegation if not needed. |
| Template sharing | Keep sharing team-only if you don't want templates shared outside your team. |
| Sudo and local egress routing | Both on by default; decide whether Bots may run as root and whether members may route Bot traffic through their desktops. |
| Inference hooks | Have your own AI security server screen each model request; start in Shadow mode, then move to Allow the Request or Block the Request. |
| Endpoint tooling | Install security or networking tools on every team computer with Team Setup Scripts. |
| Team Setup Scripts and Team Secrets | Scripts run as the computer user with `sudo`, on start and roughly daily; verify on a pilot computer first. Keep secret values out of the manifest and store them as Team Secrets. |
| Group settings | Tighten controls on the Grok Bot page and widen them per group; except for network policy, group settings only widen. |
| Action Recording | Turn it on (off by default); configure OpenTelemetry Export to receive events, since they don't appear on the Audit Log page. |
| Audit logs | Filter the Audit Log by application to review Grok Bot control-plane events and stream them to your SIEM. |
| Privacy Mode | Enforce it; your team's setting governs Grok Bot. |
| Computer lifecycle | Set Retention Period for Computers so a member's computer and files are deleted after inactivity. Deleting a computer doesn't remove access; remove the member or revoke their IdP sessions. |
| Data retention and deletion | Set retention periods for inactive Bots and old messages under Data Retention; Enterprise admins use Manage Member Computers and Data to delete computers or all Grok Bot data. |
| Desktop deployment | Deploy the tested installer version through MDM and move devices to the current release regularly. |

Member guidance (share at rollout): state boundaries in the request; store logins and cards in Vault or 1Password and add secrets through the secure secret card; prefer Allow once over Always allow; check the audience before a Bot shares data; sign out of browser accounts a Bot no longer needs; start new roles read-only; regularly review connected apps and routines and remove sensitive files from `/workspace` when work completes.

## Notes

- Platform commitments: Trust Center (https://trust.cursor.com/), Master Services Agreement (https://cursor.com/terms/msa), Data Processing Agreement (https://cursor.com/terms/dpa), Grok Bot Terms (https://cursor.com/terms/grok-bot). Subscribe in the Trust Center for subprocessor changes; a confirmation email must be verified first.
- Further reading: Cloud Agent security overview; https://cursor.com/blog/agent-autonomy-auto-review; https://cursor.com/blog/agent-sandboxing; https://cursor.com/blog/hooks-partners.
- Hooks, rules, plugins, MCP servers, skills, sandboxing, and approvals here are Grok Build features, distinct from Claude Code (anthropic-claude-code-extend, anthropic-claude-code-admin), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/enterprise/security-hardening (retrieved 2026-12-24)

## Related

- [Enterprise overview](./overview.md)
- [Identity and access management](./identity-and-access-management.md)
- [Privacy and data governance](./privacy-and-data-governance.md)
- [Network configuration](./network-configuration.md)
- [Compliance and monitoring](./compliance-and-monitoring.md)
- [LLM safety and controls](./llm-safety-and-controls.md)
- [Model and integration management](./model-and-integration-management.md)
