---
source: https://docs.grok.com/build/agents-window/enterprise/controls-by-surface
---

# Controls by surface

Grok Build has two surfaces: the Agents Window (the desktop app, cloud agents, and the Grok Dashboard) and the Grok Build TUI (`grok`). Each has its own sign-in, policy file, and network hosts. This table lists where each control lives on each surface. To deploy the Grok Build TUI, see [Enterprise Deployments](https://docs.grok.com/build/enterprise).

## Signature / Usage

Sign-in command for the Grok Build TUI, from the table below:

```bash
grok login
```

## Options / Props

| Control | Agents Window | Grok Build TUI |
| --- | --- | --- |
| Sign-in | Grok Build account, with [SSO (SAML or OIDC)](../account/sso.md) | [`grok login`](https://docs.grok.com/build/enterprise#authentication): browser OIDC, device code, enterprise OIDC, external auth provider, or API key |
| User provisioning | [SCIM](../account/scim.md) and [organization groups](./organization-groups.md) | Through your identity provider |
| Keep sign-in on your team | MDM `AllowedTeamId` policy ([identity and access](./identity-and-access-management.md#mdm-policies)) | [`force_login_team_uuid`](https://docs.grok.com/build/enterprise#restricting-login-methods) in `requirements.toml` |
| Managed policy | [MDM policies and `permissions.json`](https://docs.grok.com/build/agents-window/enterprise/deployment-patterns) | [`/etc/grok/requirements.toml`](https://docs.grok.com/build/enterprise#system-level-policy-for-mdm-and-managed-deployments) |
| Data guarantee | [Privacy Mode](./privacy-and-data-governance.md#privacy-mode-enforcement) | [Zero Data Retention](https://docs.grok.com/build/enterprise#zero-data-retention) |
| Sandbox and approvals | [Run modes and sandboxing](./llm-safety-and-controls.md), enforced from the dashboard | [Sandbox](../terminal-features/sandbox.md) and [permissions](../terminal-features/permissions.md), pinned in `requirements.toml` |
| Audit and telemetry | [Audit logs](https://docs.grok.com/build/agents-window/enterprise/compliance-and-monitoring#audit-logs) and [OpenTelemetry export](./opentelemetry-export.md) | Local session history in `~/.grok/` |
| Network hosts | [Combined network allowlist](./network-configuration.md#combined-network-allowlist) | [Network requirements](https://docs.grok.com/build/enterprise#network-requirements), and the same combined allowlist |

## Notes

- Source: https://docs.grok.com/build/agents-window/enterprise/controls-by-surface (retrieved 2026-12-23)

## Related

- [enterprise index](./README.md)
