---
source: https://firebase.google.com/docs/projects/iam/roles-basic
---

# Basic roles

Owner, Editor, and Viewer apply to all Firebase and Google Cloud resources of the project. They were formerly called "primitive" roles.

## Signature / Usage

See who has a basic role:

Snippet taken from https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access

```bash
gcloud projects get-iam-policy my-project --format json
```

Look for `roles/owner`, `roles/editor`, and `roles/viewer`.

## Options / Props

| Role | Permissions |
| --- | --- |
| Viewer (`roles/viewer`) | Read resources and data |
| Editor (`roles/editor`) | Viewer, and change resources; create and **delete** resources of most products |
| Owner (`roles/owner`) | Editor, and manage roles, set up billing, delete or restore the project |

## Notes

- Every project needs a current Owner. Often only Owners can assign roles and manage Analytics properties, and often only Owners receive, by default, notices about billing, legal changes, and deprecations. Firebase Support handles administrative requests only from Owners.
- To send the notices to other people too, set [essential contacts](https://cloud.google.com/resource-manager/docs/managing-notification-contacts).
- An organization administrator can do many Owner tasks, but may have to assign the Owner role to themselves for some of them.
- Prefer [predefined roles](./iam-roles-predefined-category.md) for daily work.
- Source: https://firebase.google.com/docs/projects/iam/roles-basic (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [IAM overview](./iam-overview.md)
- [Roles for all products](./iam-roles-predefined-all-products.md)
