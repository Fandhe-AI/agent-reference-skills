---
source: https://docs.slack.dev/reference/methods/files.revokePublicURL
---

# files.revokePublicURL

Turns off public/external sharing for a file.

## Signature / Usage

```http
POST https://slack.com/api/files.revokePublicURL
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api files.revokePublicURL` |
| JavaScript (Bolt) | `app.client.files.revokePublicURL` |
| Python (Bolt) | `app.client.files_revokePublicURL` |
| Java (Bolt) | `app.client().filesRevokePublicURL` |

Example success response:

```json
{
  "ok": true
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `files:write` |
| User token scopes | `files:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `file` | string | yes | — | File whose public access should be revoked. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `file_not_found` | The `file` value is invalid. |

## Notes

- Returns the file object. It also works on tombstoned files, returning a redacted object with `hidden_by_limit`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [files methods](./README.md)
- [Scopes](../../scopes/README.md)
