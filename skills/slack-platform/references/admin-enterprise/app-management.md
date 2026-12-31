---
source:
  - https://docs.slack.dev/admins/managing-app-approvals
  - https://docs.slack.dev/admins/managing-apps-workflows-and-connector-permissions
---

# App approvals and app, workflow, connector permissions

Admin APIs that let an app approve, restrict and govern apps, workflows and functions across an Enterprise org (Enterprise plan only).

## Signature / Usage

Adapted (not in the official docs): `team_id` is added to the `admin.apps.restrict` request.

```bash
curl -F token=xoxp-... -F team_id=T9876 -F request_id=1234 https://slack.com/api/admin.apps.approve
curl -F token=xoxp-... -F team_id=T9876 -F request_id=1234 https://slack.com/api/admin.apps.restrict
curl -F token=xoxp-... -F team_id=T9876 https://slack.com/api/admin.apps.requests.list
```

Approve only a subset of optional scopes (all required scopes must be included):

```bash
curl -X POST https://slack.com/api/admin.apps.approve \
  -H "Authorization: Bearer xoxp-..." \
  -H "Content-Type: application/json" \
  -d '{
    "app_id": "A12345",
    "team_id": "T9876",
    "bot_scopes": "commands,chat:write",
    "user_scopes": "search:read"
  }'
```

## Options / Props

Approval scopes and event:

| Item | Purpose |
| --- | --- |
| `admin.apps:read` | List install requests, subscribe to `app_requested` |
| `admin.apps:write` | Approve and restrict install requests |
| `app_requested` event | Fires when any user in the org requests an app |

Fields of `app_request` in the event:

| Field | Meaning |
| --- | --- |
| `id`, `manager_app_id` | Request and managing app IDs |
| `app` | `id`, `name`, `description`, `help_url`, `privacy_policy_url`, `app_homepage_url`, `app_directory_url`, `is_app_directory_approved`, `is_internal`, `developer_type`, `additional_info` |
| `previous_resolution` | Earlier approve or restrict decision |
| `user`, `team` | Requester and target workspace |
| `scopes` | Scopes the install grants; each has `is_optional` |
| `developer_type` | `internal`, `third_party` or `slack` |

App methods:

| Method | Action |
| --- | --- |
| `admin.apps.activities.list` | Logs for org or team |
| `admin.apps.approve` | Approve install in a workspace |
| `admin.apps.clearResolution` | Undo approve or restrict |
| `admin.apps.restrict` | Restrict install in a workspace |
| `admin.apps.uninstall` | Uninstall from workspaces or the whole org |
| `admin.apps.approved.list` | Approved apps |
| `admin.apps.restricted.list` | Restricted apps |
| `admin.apps.requests.list` | Pending requests |
| `admin.apps.requests.cancel` | Cancel a team's request |
| `admin.apps.config.lookup` | Connector app config by ID |
| `admin.apps.config.set` | Set connector app config |
| `admin.apps.permissions.list` | Permission type and granted entities |
| `admin.apps.permissions.set` | Set who can access an app |
| `admin.apps.permissions.add` | Grant entity access (`named_entities` type) |
| `admin.apps.permissions.remove` | Revoke entity access (`named_entities` type) |
| `admin.apps.mcp.servers.list` | Approved third-party app MCP servers |
| `admin.apps.mcp.servers.permissions.list` | An app's MCP servers and access control |
| `admin.apps.mcp.servers.permissions.set` | Who can use an MCP server |

Workflow and function methods:

| Method | Action |
| --- | --- |
| `admin.workflows.search` | Search workflows in team or org |
| `admin.workflows.permissions.lookup` | Permissions for a set of workflows |
| `admin.workflows.unpublish` | Unpublish workflows |
| `admin.workflows.collaborators.add` | Add collaborators |
| `admin.workflows.collaborators.remove` | Remove collaborators |
| `admin.functions.list` | Functions for a set of apps |
| `admin.functions.permissions.lookup` | Visibility of functions, with named users |
| `admin.functions.permissions.set` | Set visibility; users or workspaces for `named_entities` |

## Notes

- Workspace and Org Admins can also do this in the admin dashboard; the API suits bulk work. Methods take a user token with the method's scope.
- A management app needs `admin.apps:write` and the `app_requested` subscription. Installing it turns on "Approve apps" for every workspace, routes requests to it and replaces the App Management UI.
- With Socket Mode, subscribing is enough; no verified Request URL is needed. Reinstall after adding the subscription.
- `admin.*` scopes: the OAuth install must be started by an org admin or owner and target the org, not a workspace.
- Corrected from the official docs: the `restrict` sample omits the `team_id` that the same guide calls required.
- `approve` and `restrict` take `request_id` or `app_id`; the guide also states `team_id` is required.
- Omitting `bot_scopes` / `user_scopes` grants every requested scope, optional ones included.
- `admin.apps.requests.list` returns only unresolved requests, shaped like the event's `app_request`.
- Deno Slack SDK apps have their own [admin approval](https://docs.slack.dev/tools/deno-slack-sdk/guides/controlling-permissions-for-admins); workflows added later must respect the approved scopes.

## Related

- [Channels and users](./channel-and-user-management.md)
- [Organization-ready apps](./organization-ready-apps.md)
