---
source: https://firebase.google.com/docs/reference/rules/rest/v1/projects.rulesets
---

# projects.rulesets

A `Ruleset` is an immutable copy of rules with a generated name.

## Signature / Usage

Base URL: `https://firebaserules.googleapis.com`.

```http
POST /v1/{name=projects/*}/rulesets
GET /v1/{name=projects/*}/rulesets
GET /v1/{name=projects/*/rulesets/*}
DELETE /v1/{name=projects/*/rulesets/*}
```

`Ruleset`, also the body of `create`:

```text
{
  "name": string,
  "source": {
    object (Source)
  },
  "createTime": string,
  "metadata": {
    object (Metadata)
  },
  "attachment_point": string
}
```

`File`, an item of `source.files[]`:

```text
{
  "content": string,
  "name": string,
  "fingerprint": string
}
```

## Options / Props

| Field | Description |
| --- | --- |
| `name` | Output only. `projects/{project_id}/rulesets/{ruleset_id}` |
| `source.files[].content` | Rules text, with `\n` for line breaks |
| `source.files[].name` | File name |
| `source.files[].fingerprint` | Base64 string, for example of a commit hash |
| `createTime` | Output only |
| `metadata.services[]` | Output only. Services of the ruleset, for example `cloud.firestore` |
| `attachment_point` | Intended resource, `firestore.googleapis.com/projects/<project number>/databases/<uuid>`. Empty for the default release |

| `list` parameter | Description |
| --- | --- |
| `filter` | On `name` and `createTime`, for example `createTime > date("2017-01-01T00:00:00Z") AND name=UUID-*` |
| `pageSize` | 10 by default, 100 at most. The service can return fewer |
| `pageToken` | Token of the next page |

## Notes

- `create` rejects rules with syntax or semantic errors and returns the first error. It does not enforce the rules; a release does.
- `list` returns metadata only. Use `get` for the text of the rules.
- `delete` fails while a release refers to the ruleset.
- Source: https://firebase.google.com/docs/reference/rules/rest/v1/projects.rulesets/create (create, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rest/v1/projects.rulesets/delete (delete, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rest/v1/projects.rulesets/get (get, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rest/v1/projects.rulesets/list (list, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rest/v1/projects.rulesets (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Firebase Rules REST API](./rest.md)
- [projects.releases](./rest-projects-releases.md)
- [Manage and deploy](../rules/manage-deploy.md)
