---
source: https://firebase.google.com/docs/reference/rules/rest
---

# Firebase Rules REST API

Service `firebaserules.googleapis.com`: create, release and test rules for Cloud Firestore and Cloud Storage.

## Signature / Usage

```http
POST /v1/{name=projects/*}/rulesets
```

```http
PATCH /v1/{name=projects/*/releases/**}
```

## Options / Props

| Term | Meaning |
| --- | --- |
| `Source` | Rules text for a service and its paths |
| `Ruleset` | Immutable copy of a `Source` with a generated name |
| `Release` | Named reference to a `Ruleset`. The service enforces the ruleset of the release |

| Method | HTTP request | Page |
| --- | --- | --- |
| `projects.test` | `POST /v1/{name=projects/**}:test` | [rest-projects-test.md](./rest-projects-test.md) |
| `projects.releases.create` | `POST /v1/{name=projects/*}/releases` | [rest-projects-releases.md](./rest-projects-releases.md) |
| `projects.releases.delete` | `DELETE /v1/{name=projects/*/releases/**}` | Same |
| `projects.releases.get` | `GET /v1/{name=projects/*/releases/**}` | Same |
| `projects.releases.getExecutable` | `GET /v1/{name=projects/*/releases/**}:getExecutable` | Same |
| `projects.releases.list` | `GET /v1/{name=projects/*}/releases` | Same |
| `projects.releases.patch` | `PATCH /v1/{name=projects/*/releases/**}` | Same |
| `projects.rulesets.create` | `POST /v1/{name=projects/*}/rulesets` | [rest-projects-rulesets.md](./rest-projects-rulesets.md) |
| `projects.rulesets.delete` | `DELETE /v1/{name=projects/*/rulesets/*}` | Same |
| `projects.rulesets.get` | `GET /v1/{name=projects/*/rulesets/*}` | Same |
| `projects.rulesets.list` | `GET /v1/{name=projects/*}/rulesets` | Same |

| Scope | Allows |
| --- | --- |
| `https://www.googleapis.com/auth/cloud-platform` | All methods |
| `https://www.googleapis.com/auth/firebase` | All methods |
| `https://www.googleapis.com/auth/firebase.readonly` | `test`, `get`, `getExecutable`, `list` |

## Notes

- To change the rules, create a ruleset, then create or patch the release that points to it. The new rules apply to production as soon as the release changes. Test them in the emulator first.
- For normal work, the Firebase CLI and the Admin SDK are simpler. See [Manage and deploy](../rules/manage-deploy.md).
- Realtime Database rules have another REST endpoint. See [REST app management](../database/rest-app-management.md).
- Google recommends its client libraries. The discovery document is `https://firebaserules.googleapis.com/$discovery/rest?version=v1`.
- Source: https://firebase.google.com/docs/reference/rules/rest/v1/projects (methods, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rest (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [projects.rulesets](./rest-projects-rulesets.md)
- [projects.releases](./rest-projects-releases.md)
- [projects.test](./rest-projects-test.md)
