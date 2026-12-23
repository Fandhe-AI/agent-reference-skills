---
source: https://firebase.google.com/docs/app-distribution/add-remove-testers
---

# Add and remove testers

Manage testers and groups in the console, with the Firebase CLI, or with the REST API.

## Signature / Usage

Snippet taken from https://firebase.google.com/docs/app-distribution/ios/distribute-cli

```bash
firebase appdistribution:testers:add anothertester@email.com moretesters@email.com
```

```bash
firebase appdistribution:group:create "QA team" qa-team
```

```bash
firebase appdistribution:testers:add --group-alias=qa-team anothertester@email.com moretesters@email.com
```

Remove testers from the group only:

```bash
firebase appdistribution:testers:remove --group-alias=qa-team anothertester@email.com moretesters@email.com
```

## Options / Props

| Command | Effect |
| --- | --- |
| `appdistribution:testers:add [emails...]` | Add to the project; with `--group-alias` also to the group |
| `appdistribution:testers:remove [emails...]` | Remove from the **project**; with `--group-alias` only from the group |
| `appdistribution:testers:list [group]` | List testers |
| `appdistribution:groups:create <displayName> [alias]` | Create a group |
| `appdistribution:groups:delete <alias>` | Delete a group |

| REST method (`firebaseappdistribution.googleapis.com`) | Request |
| --- | --- |
| `testers.batchAdd` | `POST /v1/projects/{project}/testers:batchAdd`, body `emails` |
| `testers.batchRemove` | `POST /v1/projects/{project}/testers:batchRemove`, body `emails` |

| Limit | Value |
| --- | --- |
| Testers per project | 500 |
| Testers per group | 200 |

## Notes

- Without `--group-alias`, `testers:remove` takes away access to all releases of the project.
- Removing a tester from a group, or deleting the group, ends access to releases that the tester had only through that group. This can take a while.
- Adding a tester to a group gives access to all releases distributed to it.
- `--file <path>` reads the email addresses from a file. `group:create` is an alias of `groups:create`.
- The console can request a higher tester limit at no cost.
- The **Testers & Groups** tab has a search by name or email address.
- Invite links (**Invite links** tab) let testers add themselves. A link to a group gives access to all releases of the group; a link without a group only to the latest distributed release of the app.
- **Restrict invitation acceptance to recipient's email** is off by default. If it is on, invite links also need a domain restriction.
- Commands were checked against `firebase-tools` 16.0.1, REST paths against the v1 discovery document; neither was run.
- Source: https://firebase.google.com/docs/app-distribution/add-remove-testers (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/app-distribution/add-remove-search-testers (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/app-distribution/create-invite-links (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Import testers from CSV files](./import-testers-csv-files.md)
- [Overview](./overview.md)
