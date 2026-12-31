---
source:
  - https://docs.slack.dev/enterprise/organization-ready-apps
  - https://docs.slack.dev/enterprise/migrating-to-organization-wide-deployment
  - https://docs.slack.dev/enterprise/developing-for-enterprise-orgs
---

# Organization-ready apps

Apps installed once at the org level with a single token, then added to chosen workspaces.

## Signature / Usage

App manifest after opting in:

```json
{
    "settings": {
        "org_deploy_enabled": true
    }
}
```

## Options / Props

Enable:

| Step | Action |
| --- | --- |
| Bot scope | Add one under OAuth & Permissions (required for the next step) |
| Opt in | Org Level Apps, then Opt-In |
| Distribution | Private Distribution is then enabled |
| Collaborators | Add an Org Admin |

Minimum Bolt versions:

| SDK | Version |
| --- | --- |
| Bolt for JavaScript | `3.0.0` |
| Bolt for Python | `1.1.0` |
| Bolt for Java | `1.4.0` |

Installation routes: app settings UI (token generated automatically), OAuth (handshake needed), CLI. The token behaves the same.

## Notes

- Org installation adds the app to no workspace and grants no extra privilege. Org Admins choose workspaces (admin dashboard, Integrations, Installed apps, Add to more workspaces).
- Workspace access also limits who can use the app's custom steps and workflows built with them.
- Apps with Workflow Builder custom steps must opt in and can only be installed org-wide. Deno Slack SDK apps are org-ready automatically.
- An installation request sends the Org Admin a DM to approve.
- Benefits: one-time user authorization, auto-install on new workspaces for pre-approved apps, organization app policies.
- Token storage: one token now covers many installations; key rows by `enterprise_id`.
- Existing user tokens keep working; new and reauthorizing users get an org-wide user token, and the org-wide bot token reaches workspaces that already had the bot.
- Scopes from the org install are inherited by workspace installs, even if a later OAuth redirect asks for others.
- `chat.postMessage` with a channel name fails for org-ready apps; use channel IDs.
- Admin APIs (Audit Logs, SCIM, Admin APIs) only need org-level installation, not org-wide deployment.
- Turn User ID translation off and convert stored IDs with `migration.exchange`.
- Apps in Enterprise orgs should cope with shared channels, `W` IDs, duplicate delivery and large responses.

## Related

- [Developing for Enterprise orgs](./enterprise-orgs.md)
- [App approvals](./app-management.md)
