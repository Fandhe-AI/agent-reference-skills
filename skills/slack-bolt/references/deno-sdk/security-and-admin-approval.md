---
source:
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/following-security-best-practices
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/controlling-permissions-for-admins
---

# Security and admin approval

Access control, input validation, and secret handling for workflow apps, plus the Admin-Approved Apps flow.

## Signature / Usage

Admin app-approval API responses carry `domains` (outgoing domains) next to `scopes`:

Adapted (not in the official docs): the `domains` value uses double quotes.

```json
"scopes": [
  {
    "name": "app_mentions:read",
    "description": "View messages that directly mention @your_slack_app in conversations that the app is in",
    "token_type": "bot"
  }
],
"domains": ["slack.com"],
```

## Options / Props

| Admin API method | `domains` field |
| --- | --- |
| `admin.apps.approved.list`, `admin.apps.restricted.list`, `admin.apps.requests.list` | String array in the response |
| `admin.apps.approve`, `admin.apps.restrict` | Optional string array in the request; if empty, the app's domains are looked up |

| Practice | What to do |
| --- | --- |
| Access control | Restrict who runs a workflow with `slack trigger access`, and who builds with a function in Workflow Builder with `slack function access`; add only trusted collaborators |
| Input | Validate function inputs; build datastore queries with `expression_values` and `expression_attributes` |
| Authorization | Check that the acting user may perform the operation and read the data |
| Metadata events | Filter on `app_id` to accept only specific apps |
| Secrets | Store with `slack env set`, not in code; keep values out of shell history (omit them to be prompted) |
| Egress | List only required `outgoingDomains` |
| Tokens | Send function tokens only to Slack API endpoints; never log or forward them |
| Scopes | Request only what functions need |

## Notes

- Keep `.env` out of source control; do not collect or log passwords or PII, since values can reach later steps, exports, and activity logs.
- `~/.slack/credentials.json` holds CLI tokens. Never share login tokens or challenge codes, and never send a `/slackauthticket` command someone else gave you.
- Install the Slack CLI only as its docs describe, keep CLI and SDKs updated, and patch your dependencies.
- With Admin-Approved Apps, a Workspace Admin must approve before deploy. Workspace owners can still `slack deploy` and `slack run`; standalone workspaces are exempt.
- Admins see requested OAuth scopes and outgoing domains (`outgoingDomains` in `manifest.ts`). Outgoing domains do not restrict ports.
- After `slack deploy`, the CLI asks `y`/`n` to send an approval request, possibly with a description; Slackbot reports the result.
- A new scope or domain needs re-approval and redeploy; the existing installation keeps working without it.
- Corrected from the official docs: the permissions guide prints the `domains` array with single quotes, which JSON does not allow.
- Corrected from the official docs: the security guide names `slack env add`; the CLI command reference lists `slack env set`, which prompts for a missing name or value.

## Related

- [Connector functions](./connector-functions.md)
- [Deployment, collaboration, environment variables](./deployment.md)
- [Triggers](./triggers.md)
