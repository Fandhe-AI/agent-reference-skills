---
source: https://docs.slack.dev/reference/methods/apps.collaborators.list
---

# apps.collaborators.list

Lists the collaborators of a managed app, page by page.

## Signature / Usage

```http
POST https://slack.com/api/apps.collaborators.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.collaborators.list` |
| JavaScript (Bolt) | `app.client.apps.collaborators.list` |
| Python (Bolt) | `app.client.apps_collaborators_list` |
| Java (Bolt) | `app.client().appsCollaboratorsList` |

Example success response:

```json
{
  "ok": true,
  "collaborators": [
    {
      "user_id": "U12345678"
    },
    {
      "user_id": "U87654321"
    }
  ],
  "response_metadata": {
    "next_cursor": ""
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `app_configurations:read` |
| Configuration token scopes | `app_configurations:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Manager app user token (only for apps it manages) or configuration token (skips that check; any app its user can manage). Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_id` | string | yes | — | App whose collaborators are listed. |
| `limit` | integer | no | `100` | Maximum items to return, from 1 to 1000 inclusive. |
| `cursor` | string | no | — | Pass the previous call's `next_cursor` to get the next page. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_not_found` | The given app couldn't be located. |
| `app_not_owned_by_manager_app` | The calling manager app doesn't manage the specified app. |
| `cannot_list_collaborators` | The app's collaborators couldn't be listed. |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |

## Notes

- Part of Add to Slack. Entries carry only `user_id`: no name, email or permission level, and readers are not told apart from owners. An added manager bot user is listed too.
- `response_metadata.next_cursor` is always present, unlike most Add to Slack methods; an empty string marks the last page, so test the value, not the key.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
