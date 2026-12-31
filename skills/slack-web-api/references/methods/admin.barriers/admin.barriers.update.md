---
source: https://docs.slack.dev/reference/methods/admin.barriers.update
---

# admin.barriers.update

Updates an existing information barrier.

## Signature / Usage

```http
POST https://slack.com/api/admin.barriers.update
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.barriers.update` |
| JavaScript (Bolt) | `app.client.admin.barriers.update` |
| Python (Bolt) | `app.client.admin_barriers_update` |
| Java (Bolt) | `app.client().adminBarriersUpdate` |

Example success response:

```json
{
  "ok": true,
  "barrier": {
    "id": "Ba03T70KB2H3",
    "enterprise_id": "E03055H6DAS",
    "primary_usergroup": {
      "id": "S03TZK4A9H6",
      "name": "Company That Pays Contracting Teams"
    },
    "barriered_from_usergroups": [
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
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.barriers:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `barrier_id` | — | yes | — | ID of the barrier to modify. |
| `primary_usergroup_id` | — | yes | — | ID of the primary IDP group. |
| `barriered_from_usergroup_ids` | array | yes | — | IDs of the IDP groups that the primary usergroup is to be barred from. |
| `restricted_subjects` | array | yes | — | Interaction types the barrier blocks. Version 1 supports only the full set of three: `im, mpim, call`. Values: `im`, `mpim`, `call`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `barrier_already_exists` | A barrier already restricts activity between two or more of the requested usergroups. |
| `barrier_not_found` | The barrier to be updated wasn't found. |
| `barriered_from_usergroups_not_found` | Some IDs in `barriered_from_usergroup_ids` couldn't be found. |
| `feature_not_enabled` | Information barriers are not enabled; contact your CSM. |
| `invalid_restricted_subjects` | The restricted subjects are invalid or unsupported at present. |
| `not_an_admin` | An org admin token is required; this one is not associated with one. |
| `primary_usergroup_not_found` | The ID given in `primary_usergroup_id` was not found. |

## Notes

- As with `admin.barriers.create`, `restricted_subjects` is required and currently must contain all three of `im,mpim,call`.
- The response includes the enterprise ID and barrier ID.
- An error is returned if information barriers are not enabled; contact your CSM.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.barriers methods](./README.md)
- [Scopes](../../scopes/README.md)
