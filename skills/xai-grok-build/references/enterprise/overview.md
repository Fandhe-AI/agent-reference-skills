---
source: https://docs.grok.com/build/agents-window/enterprise
---

# Enterprise overview

Grok Build has two surfaces: the Agents Window (the desktop app, cloud agents, and the Grok Dashboard) and the Grok Build TUI (`grok`). Each has its own sign-in, policy file, and network hosts.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/enterprise/controls-by-surface (inline code spans of the page, one per line):

```text
grok login
force_login_team_uuid
/etc/grok/requirements.toml
AllowedTeamId
```

### Controls by surface

| Control | Agents Window | Grok Build TUI |
| --- | --- | --- |
| Sign-in | Grok Build account, with SSO (SAML or OIDC) | `grok login`: browser OIDC, device code, enterprise OIDC, external auth provider, or API key |
| User provisioning | SCIM and organization groups | Through your identity provider |
| Keep sign-in on your team | MDM `AllowedTeamId` policy | `force_login_team_uuid` in `requirements.toml` |
| Managed policy | MDM policies and `permissions.json` | `/etc/grok/requirements.toml` |
| Data guarantee | Privacy Mode | Zero Data Retention |
| Sandbox and approvals | Run modes and sandboxing, enforced from the dashboard | Sandbox and permissions, pinned in `requirements.toml` |
| Audit and telemetry | Audit logs and OpenTelemetry export | Local session history in `~/.grok/` |

### Network allowlist

All traffic is HTTPS on port 443. Exclude these hosts from TLS inspection, or streaming responses stall.

| Hosts | Surface | Used for |
| --- | --- | --- |
| `*.cursor.sh` | Agents Window | API, agent, Tab, and codebase search requests. Without wildcards, allow `api2.cursor.sh`, `api3.cursor.sh`, `api4.cursor.sh`, `api5.cursor.sh`, `agent.api5.cursor.sh`, `agentn.api5.cursor.sh`, `agent.us.api5.cursor.sh`, `agentn.us.api5.cursor.sh`, `agent.global.api5.cursor.sh`, `agentn.global.api5.cursor.sh`, `repo42.cursor.sh`, `us-asia.gcpp.cursor.sh`, `us-eu.gcpp.cursor.sh`, `us-only.gcpp.cursor.sh`, and `adminportal42.cursor.sh` |
| `authenticate.cursor.sh`, `authenticator.cursor.sh`, `authentication.cursor.sh`, `prod.authentication.cursor.sh`, `accounts.spacexsi.com`, `accounts.x.ai` | Agents Window | Sign-in and token issuance |
| `cursor.com`, `*.cursor.com`, `downloads.cursor.com` | Agents Window | `cursor.com/dashboard` links, cloud agents, code review, and app downloads |
| `grok.com` | Agents Window | The Grok Dashboard at `grok.com/dashboard` |
| `*.cursorapi.com`, `marketplace.cursorapi.com`, `cursor-cdn.com`, `*.cursor-cdn.com`, `anysphere-binaries.s3.us-east-1.amazonaws.com` | Agents Window | App updates and the extension marketplace |
| `*.cursorvm.com`, `*.*.cursorvm.com` | Agents Window | Hosted computers; both patterns, because the hostnames are nested |
| `agent-stores.s3.us-east-1.amazonaws.com`, `agent-stores.s3.amazonaws.com` | Agents Window | Syncing skills and agent files |
| `cursor.blob.core.windows.net` | Agents Window | Remote SSH server download for Windows remote hosts |
| `cli-chat-proxy.grok.com` | Grok Build TUI | Inference proxy and settings (required) |
| `auth.x.ai` | Grok Build TUI | OAuth2 and OIDC sign-in (required) |
| `api.x.ai` | Grok Build TUI | Direct API-key requests |
| `code.grok.com` | Grok Build TUI | Remote session sync, sharing, and the WebSocket relay |
| `assets.grok.com` | Grok Build TUI | Profile images and UI assets |
| `x.ai`, `storage.googleapis.com` | Grok Build TUI | `grok` binary install and `grok update` |
| `docs.grok.com`, `media.x.ai` | Documentation | This documentation and its screenshots, after the move from `cursor.com/docs` |
| `*.mux.com`, `image.mux.com` | Documentation | Videos embedded in the documentation. Block them and the pages still read, without the videos |
| Your identity provider | Both | Enterprise SSO or OIDC sign-in, e.g., `login.microsoftonline.com` |

## Notes

- The official Enterprise landing page is now an index: the controls table above comes from https://docs.grok.com/build/agents-window/enterprise/controls-by-surface and the network allowlist is the Combined network allowlist section of https://docs.grok.com/build/agents-window/enterprise/network-configuration.
- In the Agents Window, Privacy Mode is a team setting, on by default for Enterprise, that routes requests under zero-data-retention agreements with model providers. In the Grok Build TUI, Zero Data Retention is enforced at the team level: no prompts, code, or responses persist at the inference layer. Neither covers requests sent with your own API keys.
- The documentation rows are the hosts that are new at launch, when these pages move from `cursor.com/docs`, `cursor.com/help` and `cursor.com/learn` to `docs.grok.com`.
- Agents Window administration starts with the admin setup guide and the security hardening checklist. For a security review, see the Trust Center (https://trust.cursor.com/) and the Data Processing Agreement (https://cursor.com/terms/dpa).
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Grok Build TUI deployment details are at https://docs.grok.com/build/enterprise (covered outside this category).
- Source: https://docs.grok.com/build/agents-window/enterprise, https://docs.grok.com/build/agents-window/enterprise/controls-by-surface and https://docs.grok.com/build/agents-window/enterprise/network-configuration (retrieved 2026-12-24)

## Related

- [Admin setup guide](./admin-setup-guide.md)
- [Security and privacy hardening](./security-hardening.md)
- [Identity and access management](./identity-and-access-management.md)
- [Network configuration](./network-configuration.md)
- [Privacy and data governance](./privacy-and-data-governance.md)
