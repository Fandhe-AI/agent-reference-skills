---
source: https://docs.slack.dev/reference/scim-api
---

# SCIM users

User attributes, create, read, replace, delete and filtering; SCIM 1.1 `PATCH` semantics.

## Signature / Usage

Create a user (SCIM 2.0, `POST /scim/v2/Users`):

```json
{
    "schemas": [
        "urn:ietf:params:scim:schemas:core:2.0:User",
        "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User",
        "urn:ietf:params:scim:schemas:extension:slack:profile:2.0:User"
    ],
    "userName": "some_fake_username",
    "emails": [
        {
            "value": "some_fake_user@email.com",
            "type": "work",
            "primary": true
        }
    ],
    "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User": {
        "department": "Tour Operations",
        "manager": {
            "managerId": "U123ABC456"
        }
    },
    "urn:ietf:params:scim:schemas:extension:slack:profile:2.0:User": {
        "startDate": "2024-04-10T00:00:00+0000"
    }
}
```

Multi-channel guest (Enterprise only):

```json
{
    "schemas": [
        "urn:ietf:params:scim:schemas:core:2.0:User",
        "urn:ietf:params:scim:schemas:extension:slack:guest:2.0:User"
    ],
    "userName": "guestUser",
    "displayName": "TestGuestUser",
    "emails": [
        {
            "value": "some_guest_email@fake.com"
        }
    ],
    "urn:ietf:params:scim:schemas:extension:slack:guest:2.0:User": {
        "type": "multi"
    }
}
```

## Options / Props

Profile field mapping:

| Slack field | SCIM attribute | Kind | Notes |
| --- | --- | --- | --- |
| Username | `userName` | Singular | Required. v1.1: max 21 chars; other special characters than `.` `_` `-` become `_` |
| Full Name | `name` (`familyName`) | Singular | |
| Nickname | `nickName` | Singular | |
| Display Name | `displayName`, `userName` | Singular | `displayName` wins; max 80 chars; other specials become `_` |
| Email | `emails[0]['value']` | Multi | Required |
| Profile URL | `profileUrl` | Singular | |
| Profile Photo | `photos[0]['values']` | Multi | |
| Groups | `groups` | Multi | |
| Title | `title` | Singular | |
| Timezone | `timezone` | Singular | |
| Active | `active` | Singular | Not shown in profile |
| Password | `password` | Singular | Never returned; sets initial password without an identity manager |
| Start Date | `profile.startDate` | Singular | ISO 8601; include the Slack profile schema |

Custom profile fields are created from:

| Field | SCIM attribute |
| --- | --- |
| Addresses (multi) | `addresses` |
| City / Country / Zip Code | `addresses[primary]['locality']` / `['country']` / `['postalCode']` |
| Cost Center, Department, Division | `enterprise.costCenter`, `enterprise.department`, `enterprise.division` |
| Employee ID, Organization | `enterprise.employeeNumber`, `enterprise.organization` |
| Manager | `enterprise.manager.managerId` |
| Honorific Prefix | `name.honorificPrefix` |
| Locale, Preferred Language | `locale`, `preferredLanguage` |
| Phone (multi), Roles (multi) | `phoneNumbers[0]['values']`, `roles` |
| Title, UserType | `title`, `userType` |

Schema URNs:

| Schema | v1.1 | v2.0 |
| --- | --- | --- |
| Core | `urn:scim:schemas:core:1.0` | `urn:ietf:params:scim:schemas:core:2.0:User` |
| Enterprise | `urn:scim:schemas:extension:enterprise:1.0` | `urn:ietf:params:scim:schemas:extension:enterprise:2.0:User` |
| Slack profile | `urn:scim:schemas:extension:slack:profile:1.0` | `urn:ietf:params:scim:schemas:extension:slack:profile:2.0:User` |
| Slack guest | `urn:scim:schemas:extension:slack:guest:1.0` | `urn:ietf:params:scim:schemas:extension:slack:guest:2.0:User` |

Guest extension: `type` (mandatory, only `"multi"`), `expiration` (optional ISO 8601 date time).

Operations:

| Request | Behaviour |
| --- | --- |
| `GET /Users?startIndex=&count=` | Paginated, 10 per page by default; use `count` of 1,000 or less |
| `GET /Users/<id>` | `<id>` is a Slack ID starting `U` or `W` |
| `POST /Users` | Needs `userName` and at least one email; an email as `userName` is converted |
| `PUT /Users/<id>` | Replaces everything; omitted attributes become blank; `active: true` re-enables; `externalId` cannot change |
| `DELETE /Users/<id>` | Deactivates (v2 responds `204`) |

v1.1 `PATCH /Users/<id>`: omitted attributes are unchanged; `" "` clears a field; `password`, `externalId`, `profileUrl` cannot be updated.

```json
{
    "schemas": [
        "urn:scim:schemas:core:1.0"
    ],
    "meta": {
        "attributes": [
            "roles",
            "name.familyName",
            "urn:scim:schemas:extension:enterprise:1.0.department"
        ]
    }
}
```

| Attribute | v1.1 PATCH behaviour |
| --- | --- |
| `active` | `false` deactivates, `true` re-enables |
| `userName`, `nickName` | Update each other; cannot be empty |
| `displayName`, `title`, `userType`, `preferredLanguage`, `locale`, `timezone` | Send the new value |
| `emails` | Primary and secondary only; primary chosen by `primary: true`, else `type: "work"`, else order. Delete secondary with `"operation": "delete"` or `meta.attributes` |
| `phoneNumbers` | `primaryPhone` and `mobilePhone`; delete with `"operation": "delete"` or `meta.attributes` |
| `photos` | One photo; URL or data URL; updates appear after a delay |
| `addresses` | One; `streetAddress`, `locality`, `region`, `postalCode`, `country` only; delete needs all five to match |
| `roles` | One; objects or plain strings |
| `name` | `familyName`, `givenName`, `honorificPrefix`; remove via `meta.attributes` |
| Enterprise extension | `manager` needs `managerId` (Slack ID, primary email or `userName`) |
| Guest extension | Add to convert member to guest; remove via `meta.attributes` to make full member (both reactivate deactivated users) |
| `meta.attributes` | Removes listed attributes or sub-attributes |

In v1.1 phone requests, `"type": "mobile"` sets `primaryPhone` (in responses it labels `mobilePhone`), `"type": "work"` sets `mobilePhone`, and `primary: true` sets `primaryPhone`.

v1.1 `PATCH` combinations accepted for each phone (a dash means the field is left out):

| Goal | `primaryPhone` entry | `mobilePhone` entry |
| --- | --- | --- |
| Only `primaryPhone` | neither field, or `primary: true`, or `primary: false`, or `type: "mobile"` | - |
| Only `mobilePhone` | - | `type: "work"` |
| Both, option 1 | `primary: true` | `primary: false` |
| Both, option 2 | `type: "mobile"` | `type: "work"` |
| Both, option 3 | `primary: true` | neither field |

v1.1 list filtering (not available in v2.0):

```text
filter=userName Eq "Carly"
filter=username eq "carly"
```

| Filter element | Values |
| --- | --- |
| Attributes | `username`, `email`, `restricted` (multi-channel guest), `ultra_restricted` (single-channel guest) |
| Operators | `eq`, `co`, `sw`, `pr`, `gt`, `ge`, `lt`, `le`, `and`, `or` |

Names and operators are case insensitive; group with `( )`; string literals are JSON strings.

## Notes

- Multi-channel guest provisioning is Enterprise only.
- Some synced attributes become locked in Slack (they can be hidden, not edited).
- Large user lists require pagination.
- The v1.1 `PATCH` section heading says `extension:enterprises:1.0` although the URN used is `enterprise:1.0`.

## Related

- [SCIM API](./scim-api.md)
- [SCIM 2.0 user PATCH](./scim-users-patch-v2.md)
- [SCIM errors](./scim-errors.md)
