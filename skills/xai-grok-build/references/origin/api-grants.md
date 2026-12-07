---
source: https://docs.grok.com/build/agents-window/api/origin/grants-api
---

# Origin Grants API

A grant binds one principal to one repository or namespace with one permission. The grants API lists the grants held directly on a resource, upserts the grant a principal holds, and deletes it. Writes record `repository.access_changed` and `namespace.access_changed` audit events.

## Signature / Usage

Six endpoints in the Grants group of the Origin API reference: List/Upsert/Delete Repository Grant and List/Upsert/Delete Namespace Grant.

```text
repository.access_changed
namespace.access_changed
```

## Options / Props

Principals (each grant names exactly one):

| Principal | Field | Identifies |
| --- | --- | --- |
| `user` | `user.id` | A Grok Build user, by the encoded `user_…` id the organization API uses. |
| `group` | `group.id` | A Grok Build group, by its public `grp_…` id: a group the owner's team owns, or a group in that team's organization (returned as `publicId` by the Organization API). The `g_…` `id` those routes take is a different identifier. |
| `teamGroup` | `teamGroup.kind` | One of the owning team's built-in groups: `members` (every team member) or `admins` (team admins). |

Permissions:

| Resource | `permission` values |
| --- | --- |
| Repository | `read`, `write`, `admin` |
| Namespace | `PERMISSION_READ`, `PERMISSION_CONTRIBUTOR`, `PERMISSION_WRITE`, `PERMISSION_ADMIN` |

Scopes: `repository:settings:read`, `repository:settings:write` (repository grants); `namespace:settings:read`, `namespace:settings:write` (namespace grants).

## Notes

- A team-group grant is the floor every member of that built-in group holds: on a namespace it is the team's namespace floor; on a repository it is the per-repository override, and deleting it returns the repository to the namespace floor.
- Users must be active members of the owner's team or its organization; write endpoints answer nonexistent and out-of-organization principals identically. List responses omit principals that no longer resolve.
- List responses report `custom` / `PERMISSION_CUSTOM` for custom-policy grants; upserts reject those values with `InvalidArgument` (HTTP 400). `PERMISSION_READ`/`CONTRIBUTOR`/`WRITE` apply to the namespace's internal repositories; `PERMISSION_ADMIN` administers the namespace.
- Installations can hold all four scopes; user credentials work too. A `:write` scope also grants the `:read` scope. List costs 1 point, writes 5.
- Upsert is a `POST` that creates or replaces (one grant per principal per resource). Delete names the principal in the body and returns `204 No Content`. A namespace always keeps at least one admin (`FailedPrecondition`, HTTP 400).
- Source: https://docs.grok.com/build/agents-window/api/origin/grants-api (retrieved 2026-12-07)

## Related

- [Custom access policies](./access-policies.md)
- [Scopes](./api-scopes.md)
