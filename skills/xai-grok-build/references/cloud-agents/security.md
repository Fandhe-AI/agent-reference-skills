---
source: https://docs.grok.com/build/agents-window/cloud-agent/security
---

# Cloud Agents security overview

How Cloud Agents run in isolated VMs in Grok Build's cloud: run lifecycle, access model, isolation, encryption, data handling, and the controls at each stage.

## Signature / Usage

Files and settings referenced as controls:

```text
.cursorignore
```

## Options / Props

Data stored:

| Data | What it holds | Where it lives | Retention |
| :--- | :--- | :--- | :--- |
| **Runtime workspace** | The checked-out repository, build artifacts, and tool-execution context for a live run | The isolated Cloud Agent VM | Recycled automatically after the run goes idle; the timer refreshes when you send follow-up prompts |
| **VM snapshots** | Point-in-time copies of the VM disk (including cloned code) used to start and resume without recloning | Snapshot and cache layer outside the active VM, encrypted | Rolling 30 days of inactivity; each start or resume extends it, then automatic deletion |
| **Conversation state** | Prompts, model responses, tool calls, diff context, and demo artifacts that make up the transcript | Grok Build backend, encrypted with per-agent keys | Kept indefinitely by default so you can revisit and resume runs; deletable on demand |
| **Secrets and tokens** | Cloud Agent secrets, OAuth tokens, and API credentials you configure | Encrypted credential stores in Grok Build's backend | Kept until you delete or remove them |

Risks and mitigations:

| Risk | Mitigation |
| :--- | :--- |
| **Full codebase in the cloud** | Isolated per-agent VMs, AES-256 encryption, and automatic VM and snapshot deletion on lifecycle timers. |
| **Third-party or insider access** | No Grok Build employee access to code in agent VMs, with monitored access attempts. VMs run in a separate AWS account from other Grok Build services. |
| **Agent autonomy** | Scope bounded by the repository and the triggering user's access. External reach is limited to configured tools and terminal commands, gated by network egress controls and reviewed through pull requests. |
| **Network access and exfiltration** | Internet access is on by default but can be restricted to allowlisted domains, down to allowlist-only, and locked org-wide. |
| **Secret exposure** | Encrypted secret storage, redacted runtime secrets kept out of the model, HTTP secrets injected at the egress proxy, build-only secrets scoped to the Docker build, and OIDC tokens for short-lived cloud federation. |

Data deletion:

| Mechanism | What it removes | How |
| :--- | :--- | :--- |
| **Archive** | Hides an agent from the dashboard | Archive from the dashboard |
| **Delete Agent API** | An agent's conversation transcript and artifacts (snapshots can't be deleted on demand; they follow the 30-day inactivity window) | Delete Agent API |
| **Snapshot expiry** | VM snapshots and cached code | Automatic after 30 days of inactivity |
| **Retention policy (Enterprise)** | Conversations older than your chosen window | Retention policies |
| **Account deletion** | The account and its associated data | Delete account |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/security (retrieved 2026-12-24)
- Trust Center: https://trust.cursor.com/. Grok Build is SOC 2 Type 2 compliant and commits to at-least-annual penetration testing. Nothing here overrides the MSA, DPA, or other binding contractual terms.
- Run lifecycle: Start (web app, IDE, CLI, API, Slack, or linked issue / PR) → Provision (isolated VM, clone authorized repo) → Run → Persist (conversation state, metadata, artifacts to managed storage) → Hand off (push branch, open PR; ready for review unless you ask for a draft) → Recycle (hibernate then delete on lifecycle timers).
- Access: admins install the Cursor GitHub or GitLab App on your Git organization for chosen repositories; each user connects their own Git account (a second per-user layer). Access is inherited, never widened: an agent only reaches repositories the triggering user could already reach. Protected Git Scopes can lock a Git organization to your Grok Build organization. Grok Build employees do not have access to code inside Cloud Agent VMs.
- Isolation: per-agent VMs on Firecracker-based microVM infrastructure; Cloud Agent VMs run in a separate AWS account from the rest of Grok Build's production infrastructure.
- Encryption: TLS 1.2 or higher in transit; AES-256 at rest with per-agent keys; Enterprise teams can map a customer-managed KMS key (CMEK/BYOK).
- Privacy: Cloud Agents run in Privacy Mode; with it on, Grok Build never trains on code or prompts and responses; most models run under zero-data-retention agreements. Legacy Privacy Mode is not supported.
- Autonomy and prompt injection: agents auto-run terminal commands. Containment layers: network egress controls; redacted Runtime Secrets; proxy-injected HTTP secrets (the VM holds only a placeholder, see [http-secrets.md](./http-secrets.md)); file exclusion via `.cursorignore`; human-in-the-loop PR review; HSM-backed signed commits. Pair with hooks, Bugbot, or Security Review. These controls are Grok Build's; they are separate from Claude Code and Codex security models (skills `anthropic-claude-code-admin`, `openai-codex`).
- Auditability: session logging on the dashboard; attributed, signed commits and PRs; audit logs streamable to a SIEM, webhook, or S3 (Enterprise); run diagnostics via the Cloud MCP (see [cloud-mcp.md](./cloud-mcp.md)).
- FAQ highlights: Cloud Agents carry a different, not worse, risk profile; Grok Build doesn't store a repository permanently (snapshots deleted after 30 days of inactivity); a Cloud Agent cannot access repositories the triggering developer can't; secrets are encrypted at rest with KMS and in transit and injected as environment variables; keep secrets out of the repository, and add sensitive files to `.cursorignore`.

## Related

- [security-network.md](./security-network.md)
- [identity-oidc.md](./identity-oidc.md)
- [egress-ip-ranges.md](./egress-ip-ranges.md)
