---
source: https://docs.slack.dev/reference/scim-api
---

# SCIM groups

Groups (IdP groups on Enterprise) with `displayName` and `members`.

## Signature / Usage

Create (`POST /scim/v2/Groups`):

```json
{
    "schemas": [
        "urn:ietf:params:scim:schemas:core:2.0:Group"
    ],
    "displayName": "Some Group Name",
    "members": [
        {
            "value": "U123ABC456"
        }
    ]
}
```

Remove members (SCIM 2.0 `PATCH`):

```json
{
    "schemas": [
        "urn:ietf:params:scim:api:messages:2.0:PatchOp"
    ],
    "Operations": [
        {
            "op": "remove",
            "path":"members",
            "value": [{"value": "U123ABC456"}, {"value": "U456ABC789"}]
        }
    ]
}
```

SCIM 1.1 `PATCH` (`operation: "delete"` removes; `add` is the default):

```json
{
    "schemas": [
        "urn:scim:schemas:core:1.0"
    ],
    "members": [
        {
            "value": "U111AAA111"
        },
        {
            "value": "U222BBB222",
            "operation": "delete"
        }
    ]
}
```

## Options / Props

| Attribute | Type | Required |
| --- | --- | --- |
| `displayName` | String | Yes |
| `members` | Multi-valued (`value` = user ID, `display` in responses) | Yes |

| Request | Behaviour |
| --- | --- |
| `GET /Groups?startIndex=&count=` | 10 per page by default, `count` max 1000 |
| `GET /Groups/<id>` | One group |
| `POST /Groups` | Create; regular and multi-channel guest members allowed |
| `PATCH /Groups/<id>` | Add, replace or remove members |
| `PUT /Groups/<id>` | Overwrite all values, including the whole member list |
| `DELETE /Groups/<id>` | Delete the group (users are kept) |

2.0 member removal forms: `path` `members` (all), `members[value eq U123ABC456]`, or `members` with a `value` array. `op: replace` on `members` sets the list.

## Notes

- Up to 15,000 users per call; batches of 5,000 or fewer are recommended.
- Deleting an IdP group linked to workspaces does not remove its members from them; disconnect in the Org Dashboard first.
- Source inconsistencies: the filter `members[value eq U123ABC456]` has no quotes; the 2.0 delete section shows a `PatchOp` body removing members.

## Related

- [SCIM API](./scim-api.md)
- [SCIM errors](./scim-errors.md)
- [Channel allowlists](./channel-and-user-management.md)
