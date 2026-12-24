---
source: https://firebase.google.com/docs/sql-connect/iam-configuration
---

# IAM roles

Roles for people and service accounts that manage SQL Connect. They do not apply to app users, who are limited by `@auth`.

## Signature / Usage

A role for direct SQL access is granted separately:

Snippet taken from https://firebase.google.com/docs/sql-connect/manage-services-and-databases

```bash
firebase dataconnect:sql:grant --role writer --email EMAIL_ADDRESS
```

## Options / Props

| Role | Access |
| --- | --- |
| `roles/firebasedataconnect.admin` | Everything, data included, **and administrator access to Cloud SQL databases in the same project and region** |
| `roles/firebasedataconnect.viewer` | Reads services, schemas and connectors; no data |
| `roles/firebasedataconnect.dataAdmin` | Reads and writes data, runs any GraphQL, impersonates users |
| `roles/firebasedataconnect.dataViewer` | Reads data |

| Permission | Allows |
| --- | --- |
| `firebasedataconnect.services.executeGraphql` | Any query or mutation |
| `firebasedataconnect.services.executeGraphqlRead` | Any query |
| `firebasedataconnect.connectors.impersonateQuery`, `...impersonateMutation` | Deployed operations as another user |
| `firebasedataconnect.schemas.migrate` | Schema migration |

| Broad role | Includes |
| --- | --- |
| Owner, Editor, Firebase Admin, Firebase Develop Admin | `admin`, `dataAdmin`, `dataViewer`, `viewer` |
| Viewer, Firebase Viewer, Firebase Develop Viewer | `viewer` only |

## Notes

- The administrator role reaches Cloud SQL without any Cloud SQL role. This also covers instances that have nothing to do with SQL Connect.
- To protect such instances, put them in another project, or restrict the admin role and the service and schema write permissions, for example with an IAM deny policy. Disable the API in projects that do not use it.
- Backups, restarts and deletion of instances are still controlled by Cloud SQL roles.
- For a server that only reads, use `dataViewer` instead of `admin`.
- Source: https://firebase.google.com/docs/sql-connect/manage-services-and-databases (command, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/iam-configuration (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Services and databases](./manage-services-and-databases.md)
- [Cloud Audit Logs](./cloud-audit-logs.md)
- [Admin SDK](./admin-sdk.md)
