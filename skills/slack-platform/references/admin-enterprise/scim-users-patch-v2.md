---
source: https://docs.slack.dev/reference/scim-api
---

# SCIM 2.0 user PATCH

`PATCH /scim/v2/Users/<id>` takes a `PatchOp` body listing `Operations` with `op` and `path`.

## Signature / Usage

```json
{
    "schemas": [
        "urn:ietf:params:scim:api:messages:2.0:PatchOp"
    ],
    "Operations": [
        {
            "path": "active",
            "op": "replace",
            "value": true
        }
    ]
}
```

Replace the secondary email:

```json
{
    "schemas": [
        "urn:ietf:params:scim:api:messages:2.0:PatchOp"
    ],
    "Operations": [
        {
            "path": "emails[primary eq false]",
            "op": "replace",
            "value": {
                "value": "some_other_replaced@email.com",
                "type": "work"
            }
        }
    ]
}
```

Convert a member to a multi-channel guest with expiry (Enterprise only):

```json
{
    "schemas": [
        "urn:ietf:params:scim:api:messages:2.0:PatchOp"
    ],
    "Operations": [
        {
            "path": "urn:ietf:params:scim:schemas:extension:slack:guest:2.0:User",
            "op": "add",
            "value": {
                "type": "multi",
                "expiration": "2024-11-30T23:59:59Z"
            }
        }
    ]
}
```

## Options / Props

| Goal | `op` | `path` |
| --- | --- | --- |
| Deactivate or reactivate | `replace` | `active` |
| Username or nickname (each updates the other) | `replace` | `userName`, `nickName` |
| Profile text | `replace` | `displayName`, `title`, `userType`, `preferredLanguage`, `locale`, `timezone` |
| Add emails (array or one object) | `add` | `emails` |
| Remove secondary email | `remove` | `emails[primary eq false]`, `emails[value eq "..."]`, or `emails` |
| Add phone numbers | `add` | `phoneNumbers` |
| Change one number | `replace` | `phoneNumbers[value eq "333-333-3333"].value` |
| Delete numbers | `remove` | `phoneNumbers[value eq "..."]` or `phoneNumbers` |
| Photo | `add` | `photos` |
| Address | `add` / `remove` | `addresses` |
| Role (objects or strings) | `add` / `remove` | `roles` |
| All name parts | `add` | `name` |
| One name part | `replace` / `remove` | `name.givenName`, `name.honorificPrefix` |
| Enterprise attributes | `add` / `replace` / `remove` | `urn:ietf:params:scim:schemas:extension:enterprise:2.0:User` |
| Manager removal | `remove` | `urn:ietf:params:scim:schemas:extension:enterprise:2.0:User.manager.managerId` |
| Guest to member | `remove` | `urn:ietf:params:scim:schemas:extension:slack:guest:2.0:User` |
| Clear guest expiry | `remove` | `urn:ietf:params:scim:schemas:extension:slack:guest:2.0:User.expiration` |

## Notes

- Emails: only primary and secondary are kept; primary is picked by `primary: true`, else `type: "work"`, else order. Deleting the primary without a replacement gives `missing_primary_email`.
- Phones: `primary: true` sets the primary phone; `type: "work"` sets the mobile phone.
- One photo, address and role are stored; `primary: true` picks it, otherwise the first element.
- A `manager` value needs `managerId` (Slack ID, primary email or `userName`).
- Guest conversions reactivate deactivated users. A start date can be set with a body that lists the profile URN and its object.
- Source inconsistencies: one sample removes path `address` (elsewhere `addresses`); an enterprise sub-attribute is addressed with `:` in one sample and `.` in another.

## Related

- [SCIM users](./scim-users.md)
- [SCIM API](./scim-api.md)
