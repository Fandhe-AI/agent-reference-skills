---
source: https://firebase.google.com/docs/projects/iam/roles
---

# Choose and manage roles

Select the role type for a project member, and check or remove an assignment.

## Signature / Usage

Start with the narrowest role that covers the task: a product role, then a category role, then an all-products role. Use a custom role when no predefined role fits. Do not grant basic roles in a production environment unless there is no alternative.

Look at the permissions of a role before you assign it:

Snippet taken from https://docs.cloud.google.com/iam/docs/creating-custom-roles

```bash
gcloud iam roles describe ROLE_ID
```

`ROLE_ID` of a predefined role includes the prefix, for example `roles/firebase.developViewer`.

Remove a role. Check the member and the project first: removing the last Owner or the role of a service account that an app uses can lock people out or stop the app.

Adapted (not in the official docs): the command of the Google Cloud page [Manage access](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access), with Firebase values.

```bash
gcloud projects remove-iam-policy-binding PROJECT_ID \
    --member="user:dev@example.com" --role="roles/firebase.developViewer"
```

## Options / Props

| Where | Can assign |
| --- | --- |
| Firebase console, **Users and permissions** | Basic roles, Firebase Admin and Viewer, product-category roles |
| Google Cloud console, **IAM** | All roles, custom roles, roles for service accounts |

## Notes

- The official page repeats most of the [overview](./iam-overview.md); this page keeps the parts about the choice of a role.
- Assigning roles needs the Owner role or `resourcemanager.projects.setIamPolicy`.
- Source: https://firebase.google.com/docs/projects/iam/roles (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [IAM overview](./iam-overview.md)
- [Permissions](./iam-permissions.md)
- [Custom roles](./iam-roles-custom.md)
