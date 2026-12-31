---
source:
  - https://docs.slack.dev/app-management/add-to-slack
  - https://docs.slack.dev/app-management/add-to-slack/getting-started
  - https://docs.slack.dev/app-management/add-to-slack/technical-considerations
  - https://docs.slack.dev/app-management/add-to-slack/security
  - https://docs.slack.dev/app-management/add-to-slack/marketplace-guidelines
  - https://docs.slack.dev/app-management/add-to-slack/faq
---

# Add to Slack (manager and managed apps)

A manager app provisions, installs and maintains one managed Slack app per agent built on your platform.

## Signature / Usage

Flow: create with `apps.manifest.create` (manager user token), optionally set access with `apps.managed.permissions.set`, then `apps.managedInstall` (bot scopes only) or OAuth via `oauth_authorize_url`.

Managed install settings in the manifest:

```json
{
    "settings": {
        "managed_app_settings": {
            "is_install_from_slack_disabled": true,
            "external_app_management_url": "https://your-platform.com/agents/abc123"
        }
    }
}
```

## Options / Props

| Scope | User token | Bot token |
| --- | --- | --- |
| `app_configurations:read` | Read config and collaborators | Read config (bot must be a collaborator) |
| `app_configurations:write` | Create, update, delete, connect, set permissions | Update, delete, icons, validate with `app_id` (collaborator); disconnect and permissions without |
| `managed_apps:install` | Install and revoke workspace access | Reinstall and revoke; first install needs a user token |

| API method or event | Purpose |
| --- | --- |
| `apps.manifest.create` / `update` / `delete` / `validate` / `export` | Manage app configuration |
| `apps.collaborators.list` / `add` / `remove` | Collaborators (user token only) |
| `apps.icon.set` | Custom icon |
| `apps.managedInstall` | Install for the manager app |
| `apps.managed.teamAccess.revoke` | Revoke access to named workspaces |
| `apps.managed.permissions.set` | Limit who can use it before install |
| `apps.connectManager` | Adopt an existing app with owner consent (own org only) |
| `apps.disconnectManager` | Release a managed app |
| `managed_app_deleted` (event) | A managed app was deleted |

| Limit | Value |
| --- | --- |
| Active managed apps | 10,000 per org or workspace, connected apps included |
| Rate limits | One shared Web API bucket per workspace or org install for all managed apps; Events API 30,000 per 60 minutes, also shared |
| Distribution | Managed apps cannot be distributed; multi-workspace use only in an Enterprise org with org-ready apps |

## Notes

- Distributed (Marketplace) manager apps are invitation-only via a [partner form](https://forms.gle/dmHQquAqGX6QEht36); undistributed apps can use it in their own workspace.
- `apps.managedInstall` never bypasses admin approval. Automation rules (including a **Manager App ID** rule, created when an admin approves the manager with **Allow this app to install managed agent apps**, or `admin.apps.approve` with `allow_child_auto_install=true`) enable auto-install; an earlier "review" rule overrides broader ones. Failed installs return `oauth_authorize_url`; `request_approval: true` files the approval request.
- `apps.managed.permissions.set` can be called once by the manager, before install; then only org admins can change it. It works only in Enterprise orgs (`enterprise_only_feature` otherwise).
- With `is_install_from_slack_disabled`, tokens, client ID and secrets, verification token and app-level tokens are hidden from owners, redirect URLs are read-only for them, and `developer.apps.credentials.info`, `developer.apps.secret.regenerate`, `apps.secret.revokePrevious`, `developer.apps.appLevelTokens.*` and slash command token methods return `restricted_action`; `slack run` cannot install them. Only the manager app can set these settings.
- `apps.manifest.create` returns `credentials.signing_secret`, client ID and secret and verification token (app-level token with `generate_app_token`): store them then. `apps.connectManager` returns the signing secret only to approved managers.
- Slack does not add the manager bot as collaborator; do it with a user token right after creation. A deactivated creator's token is revoked, but installs keep working.
- Uninstalling or deleting the manager app leaves managed apps running but unmanageable; disconnect them first.
- Users may still edit managed apps in settings; compare `apps.manifest.export` output key by key (it has only configured keys).
- Event subscription changes on managed apps need a [reinstall](./reinstall.md). The Slack MCP server (`"is_mcp_enabled": true`) needs per-user `xoxp-` tokens from OAuth.
- Slash command names are not namespaced; the latest install wins, so use unique names. Only users who authorize via OAuth get user tokens; design shared agents around the bot token.
- Omit empty-field assumptions: treat `response_metadata` and its fields as optional; `invalid_manifest` and `invalid_app` carry an `errors` array.
- Security: encrypt `xoxp` tokens at rest, never log or commit them, rotate (periodic reauthorization; token rotation on), monitor usage, least privilege. On suspected compromise notify feedback@slack.com at once with manager app ID, affected orgs or workspaces, timeline and remediation. Slack revokes user tokens (bot token calls still work), may pause app creation, and developers must reauthorize.
- Marketplace manager apps: submit example workflows, explain the feature on the landing page, submit an incident response runbook, enable token rotation, and make the three scopes optional where possible (not needed if in a separate OAuth URL; make the two `app_configurations` scopes required if the feature is the only one).
- Managed apps from Marketplace managers: minimal justified scopes, working user auth, a specific `description`, and no `admin.*`, `identity.*`, `search:read`, `workflow.steps:execute`, `triggers:*` or `app_configurations:*`.

## Related

- [App manifests](./app-manifests.md)
- [Reinstall rules](./reinstall.md)
- [Marketplace guidelines](./marketplace-guidelines.md)
