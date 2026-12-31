---
source: https://docs.slack.dev/reference/methods/slackLists.download.start
---

# slackLists.download.start

Starts a job that exports a List's contents.

## Signature / Usage

```http
POST https://slack.com/api/slackLists.download.start
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackLists.download.start` |
| JavaScript (Bolt) | `app.client.slackLists.download.start` |
| Python (Bolt) | `app.client.slackLists_download_start` |
| Java (Bolt) | `app.client().slackListsDownloadStart` |

Example success response:

```json
{
  "ok": true,
  "job_id": "LeF1234567"
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `lists:read` |
| User token scopes | `lists:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Authentication token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `list_id` | string | yes | — | ID of the List being exported. Example: `F1234567`. |
| `include_archived` | boolean | no | — | Include archived items in the export. |
| `format` | — | no | `csv` | Export format; the default `csv` keeps backward compatibility, while `json` gives a complete hierarchical export. |
| `include_threads` | boolean | no | — | Adds each item's conversation thread to the export (`json` format only). |
| `include_attachments` | boolean | no | — | Adds attachment metadata and access paths to the export (`json` format only). |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `list_not_found` | No such List was found. |
| `permission_denied` | The bot is not permitted to do this. |
| `unknown_method` | The feature is not enabled for this team. |

## Notes

- Lists require a paid Slack plan.
- Fetch the result with `slackLists.download.get`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackLists methods](./README.md)
- [Scopes](../../scopes/README.md)
