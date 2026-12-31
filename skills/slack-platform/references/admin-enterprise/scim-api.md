---
source:
  - https://docs.slack.dev/admins/scim-api
  - https://docs.slack.dev/reference/scim-api
  - https://docs.slack.dev/reference/scim-api/scim-api
  - https://docs.slack.dev/reference/scim-api/rate-limits
---

# SCIM API

REST API (SCIM 1.1 and 2.0) to provision users and groups; Business+ and Enterprise plans only.

## Signature / Usage

Base URL `https://api.slack.com/scim/VERSION/` (`v1` or `v2`). Send JSON bodies with `Content-Type: application/json` on `POST`, `PUT`, `PATCH`.

```http
 GET /scim/VERSION/Users?count=1000 HTTP/1.1
 Host: api.slack.com
 Accept: application/json
 Authorization: Bearer xoxp-...
```

SCIM 2.0 error shape:

```json
{
    "schemas": [
        "urn:ietf:params:scim:api:messages:2.0:Error"
    ],
    "detail": "missing_schema_element",
    "status": 400
}
```

## Options / Props

Endpoints:

| Endpoint | v1.1 | v2.0 | Result |
| --- | --- | --- | --- |
| Service config | `GET /ServiceProviderConfigs` | `GET /ServiceProviderConfig` | Supported operations |
| Resource types | — | `GET /ResourceTypes` | Available resource types |
| All schemas | — | `GET /Schemas` | Supported schemas |
| User and group schemas | `GET /Schemas/Users`, `GET /Schemas/Groups` | same | Current supported attributes |
| Users | `GET /Users`, `GET /Users/<id>`, `POST /Users`, `PATCH`/`PUT`/`DELETE /Users/<id>` | same | See [SCIM users](./scim-users.md) |
| Groups | `GET /Groups`, `GET /Groups/<id>`, `POST /Groups`, `PATCH`/`PUT`/`DELETE /Groups/<id>` | same | See [SCIM groups](./scim-groups.md) |

SCIM 2.0 differences from 1.1: base path `/scim/v2`, different URN namespaces, `PATCH` bodies use `Operations` (`add`, `replace`, `remove`, per RFC 7644), `ResourceTypes` exists, errors have a different structure.

Org-wide rate limits (shared by all SCIM apps in the org):

| Endpoint set | Requests per minute | Burst |
| --- | --- | --- |
| Writes: `POST`, `PUT`, `PATCH`, `DELETE` | 600 | 180 |
| Reads: `GET` | 1000 | 1000 |

Additional per-endpoint limits (`/scim/VERSION/...`):

| Endpoint | Requests per minute | Burst |
| --- | --- | --- |
| `GET Users/<id>` | 300 | 300 |
| `POST Users` | 180 | 20 |
| `PUT` or `PATCH Users/<id>` | 180 | 20 |
| `DELETE Users/<id>` | 180 | 20 |
| `GET Groups/<id>` | 300 | 300 |
| `POST Groups` | 180 | 20 |
| `PUT` or `PATCH Groups/<id>` | 180 | 80 |
| `DELETE Groups/<id>` | 180 | 20 |

## Notes

- Requires an OAuth token with the `admin` scope, sent as `Authorization: Bearer`. The token holder must remain an Owner or Admin.
- Business+: Owners and Admins can generate tokens. Enterprise: Owners and Admins can use SCIM, but only Org Owners install the app.
- A token acts only on accounts of equal or lower permission (an Admin token cannot touch Owners).
- Enterprise: operations are org-wide, so install on the organization (select it in the installer), not a workspace. Public distribution must be activated. SCIM groups become IdP groups.
- Optional IP allowlist, set on a privately distributed app, for its tokens: up to 10 entries (address or CIDR); no local addresses or IPv6.
- On `429`, wait for `Retry-After`. Only one write per user or group runs at a time; overlapping writes also get `429`.
- The guide also mentions "Plus and Enterprise" in one place, while the banner and error text say Business+.
- Deprovisioning can remove an entire workspace or org's accounts; test scripts first.
- Users cannot be permanently deleted, only deactivated. A duplicate email (even of a deactivated user) fails; change the old email in Slack first.
- An invalid custom profile value on create drops all profile fields. Max 50 custom profile fields.
- Single-channel guests cannot be fully provisioned (create as full user, then restrict in admin). Group mention handles cannot be set; auto-generated subteams such as `Team Admins` cannot be updated.
- `addresses.type` is only used to pick the primary address and is not stored. Usernames share a namespace with channel names.

## Related

- [SCIM users](./scim-users.md)
- [SCIM user PATCH (2.0)](./scim-users-patch-v2.md)
- [SCIM groups](./scim-groups.md)
- [SCIM errors](./scim-errors.md)
