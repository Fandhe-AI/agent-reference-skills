---
source: https://docs.slack.dev/reference/methods/admin.barriers.list
---

# admin.barriers.list

Lists all information barriers in your organization.

## Signature / Usage

```http
GET https://slack.com/api/admin.barriers.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.barriers.list` |
| JavaScript (Bolt) | `app.client.admin.barriers.list` |
| Python (Bolt) | `app.client.admin_barriers_list` |
| Java (Bolt) | `app.client().adminBarriersList` |

Example success response:

```json
{
  "ok": true,
  "barriers": [
    {
      "id": "Ba03T70KB2H3",
      "enterprise_id": "E03055H6DAS",
      "primary_usergroup": {
        "id": "S03TZK4A9H6",
        "name": "Company That Pays Contracting Teams"
      },
      "barriered_from_usergroups": [
        {
          "id": "S03TNHF56UR",
          "name": "External Contracting Team"
        },
        {
          "id": "S03TNHGAUGZ",
          "name": "Another External Contracting Team"
        }
      ],
      "restricted_subjects": [
        "im",
        "mpim",
        "call"
      ],
      "date_update": 1660224825
    }
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.barriers:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `limit` | integer | no | `100` | Maximum number of items returned, from 1 to 1000 inclusive. Example: `100`. |
| `cursor` | string | no | — | Pass the previous call's `next_cursor` to get the next page. Example: `5c3e53d5`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `feature_not_enabled` | The feature is not enabled. |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |
| `not_an_admin` | The token has no associated org admin. |

## Notes

- The optional `filter_by_usergroup_name` returns only barriers with a matching name; it appears in the usage text but not in the argument list.
- Results include usergroups, restricted subjects and last update time.
- Cursor-paginated: the usage text asks for a `limit` under `1000` (no more than `200` recommended), although the argument list allows `1000`. Pass `response_metadata.next_cursor` back as `cursor`.
- An error is returned if information barriers are not enabled; contact your CSM.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.barriers methods](./README.md)
- [Scopes](../../scopes/README.md)
