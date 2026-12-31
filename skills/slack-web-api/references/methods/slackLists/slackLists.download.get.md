---
source: https://docs.slack.dev/reference/methods/slackLists.download.get
---

# slackLists.download.get

Gets the download URL produced by a List export job.

## Signature / Usage

```http
POST https://slack.com/api/slackLists.download.get
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackLists.download.get` |
| JavaScript (Bolt) | `app.client.slackLists.download.get` |
| Python (Bolt) | `app.client.slackLists_download_get` |
| Java (Bolt) | `app.client().slackListsDownloadGet` |

Example success response:

```json
{
  "ok": true,
  "status": "COMPLETED",
  "download_url": "https://files.com/files-pri/1234567890-F12345678/csv/list?origin_team=T1234567890"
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
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Authentication token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `list_id` | string | yes | — | ID of the List being exported. Example: `F1234567`. |
| `job_id` | string | yes | — | ID of the export job recently started. Example: `Le48SKT566`. |
| `format` | — | no | `csv` | Export format, `csv` by default; must equal the `format` given to `slackLists.download.start`. |
| `include_threads` | boolean | no | — | Must equal the value given to `slackLists.download.start`; it is carried in `download_url` so the served file matches. Applies only to `format` `json`. |
| `include_attachments` | boolean | no | — | Must equal the value given to `slackLists.download.start`; it is carried in `download_url` so the served file matches. Applies only to `format` `json`. |
| `include_archived` | boolean | no | — | Must equal the value given to `slackLists.download.start`; it is carried in `download_url` so requested archived items appear in the served file. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `job_not_found` | No export job has that ID. |
| `list_not_found` | No such List was found. |
| `permission_denied` | The bot is not permitted to do this. |
| `unknown_method` | The feature is not enabled for this team. |

## Notes

- Lists require a paid Slack plan.
- Start the job with `slackLists.download.start`, and pass matching export options here.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackLists methods](./README.md)
- [Scopes](../../scopes/README.md)
