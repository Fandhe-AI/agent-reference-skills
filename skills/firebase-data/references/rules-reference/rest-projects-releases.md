---
source: https://firebase.google.com/docs/reference/rules/rest/v1/projects.releases
---

# projects.releases

A `Release` is a named reference to a `Ruleset`.

## Signature / Usage

Base URL: `https://firebaserules.googleapis.com`.

```http
POST /v1/{name=projects/*}/releases
GET /v1/{name=projects/*}/releases
GET /v1/{name=projects/*/releases/**}
GET /v1/{name=projects/*/releases/**}:getExecutable
PATCH /v1/{name=projects/*/releases/**}
DELETE /v1/{name=projects/*/releases/**}
```

`Release`, also the body of `create`:

```text
{
  "name": string,
  "rulesetName": string,
  "createTime": string,
  "updateTime": string
}
```

Body of `patch`:

```text
{
  "release": {
    object (Release)
  },
  "updateMask": string
}
```

## Options / Props

### Release

| Field | Description |
| --- | --- |
| `name` | `projects/{project_id}/releases/{release_id}` |
| `rulesetName` | Ruleset of the release. It must exist |
| `createTime`, `updateTime` | Output only, RFC 3339 |

### list

| Query parameter | Description |
| --- | --- |
| `filter` | On `name` and `rulesetName`, for example `name=prod* rulesetName=uuid1234` |
| `pageSize` | 10 by default, 100 at most. The service can return fewer |
| `pageToken` | Token of the next page |

The response has `releases[]` and `nextPageToken`.

### getExecutable

| Field | Description |
| --- | --- |
| `executableVersion` (query) | `FIREBASE_RULES_EXECUTABLE_V1` (default) or `FIREBASE_RULES_EXECUTABLE_V2` (CEL) |
| `executable` | Base64 string |
| `language` | `FIREBASE_RULES` or `EVENT_FLOW_TRIGGERS` |
| `rulesetName`, `updateTime`, `executableVersion`, `syncTime` | Source and freshness of the result |

## Notes

- `patch` changes only `rulesetName`. A release cannot be renamed; create another one.
- `delete` and `get` have an empty request body.
- Several releases can be live at the same time, for example `releases/prod` and `releases/prod/v23`.
- Read pages until `nextPageToken` is empty.
- A change of a release takes effect in production. To roll back, patch the release to the previous ruleset.
- Corrected: the official page of `patch` gives `projects/{project_id}` as the format of the path parameter `name`. The request URL needs the release, `projects/{project_id}/releases/{release_id}`, and `firebase-tools` 16.0.1 sends that form.
- Source: https://firebase.google.com/docs/reference/rules/rest/v1/projects.releases/create (create, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rest/v1/projects.releases/delete (delete, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rest/v1/projects.releases/get (get, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rest/v1/projects.releases/getExecutable (getExecutable, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rest/v1/projects.releases/list (list, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rest/v1/projects.releases/patch (patch, retrieved 2026-12-23)
- Source: https://github.com/firebase/firebase-tools/blob/v16.0.1/src/gcp/rules.ts (release name in the patch request, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rest/v1/projects.releases (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Firebase Rules REST API](./rest.md)
- [projects.rulesets](./rest-projects-rulesets.md)
