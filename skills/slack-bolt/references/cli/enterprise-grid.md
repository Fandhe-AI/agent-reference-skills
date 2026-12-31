---
source: https://docs.slack.dev/tools/slack-cli/guides/using-slack-cli-on-an-enterprise-grid-organization
---

# Slack CLI on Enterprise Grid

Organization-wide login, admin approval and workspace access grants.

## Signature / Usage

```text
slack run --org-workspace-grant <team_id>
slack deploy --org-workspace-grant <team_id>
```

## Options / Props

| Topic | Behaviour |
| --- | --- |
| Minimum version | CLI v2.9.0; older versions cannot log in to an organization |
| Login | `slack login` signs in to the whole organization; team IDs start with `E` and the level is Organization |
| Legacy login | Workspace-level authorization (pre v2.9.0) still works but is no longer granted |
| Admin approval | On by default for Grid organizations; the request carries OAuth scopes and outgoing domains |
| Workspace access | An org install does not mean access to every workspace; choose one or all on run or deploy |

## Notes

- Approval flow: install attempt, request sent, an Org Admin approves, Slackbot notifies you, install again. Without admin approval enabled, the first install succeeds.
- Apps made under a legacy workspace authorization remain manageable by owners or collaborators with organization authorization, if the workspace belongs to the organization.
- Org Admins change grants later under Manage Organization, Integrations, Installed Apps, the app page, Manage.
- The source prose writes the flag with a single dash (`-org-workspace-grant`); its commands use two.

## Related

- [app](./app.md)
- [authorization](./authorization.md)
