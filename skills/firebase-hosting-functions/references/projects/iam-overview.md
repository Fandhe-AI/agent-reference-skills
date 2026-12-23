---
source: https://firebase.google.com/docs/projects/iam/overview
---

# Firebase IAM overview

Who can do what in a Firebase project: project members, roles, and permissions.

## Signature / Usage

A **project member** (called a *principal* in Google Cloud) gets a **role**, and a role is a set of **permissions**. Members are Google accounts, service accounts, or Google groups. Grant only the access that is needed.

### Assign a role

You must be an Owner, or have `resourcemanager.projects.setIamPolicy`.

- Firebase console > **Settings** > **Users and permissions**: basic roles, Firebase Admin and Viewer, and product-category roles.
- Google Cloud console > **IAM & Admin** > **IAM**: all roles, custom roles, and service accounts.

With the gcloud CLI, list the current policy, then add one role:

Adapted (not in the official docs): commands of the Google Cloud page [Manage access](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access), with a Firebase role.

```bash
gcloud projects get-iam-policy PROJECT_ID --format=json
```

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="user:dev@example.com" --role="roles/firebase.developViewer"
```

## Options / Props

| Role type | Scope | Page |
| --- | --- | --- |
| Basic | Owner, Editor, Viewer for the whole project | [Basic roles](./iam-roles-basic.md) |
| Predefined, all products | `roles/firebase.admin`, `roles/firebase.viewer` | [All products](./iam-roles-predefined-all-products.md) |
| Predefined, category | Analytics, Develop, Quality, Grow | [Categories](./iam-roles-predefined-category.md) |
| Predefined, product | One product | [Official page](https://firebase.google.com/docs/projects/iam/roles-predefined-product) |
| Custom | Permissions that you choose | [Custom roles](./iam-roles-custom.md) |

## Notes

- The Firebase console lists only members with a basic role or a Firebase predefined role, and no service accounts. The IAM page of the Google Cloud console lists all members.
- Changes can take several minutes to [take effect everywhere](https://cloud.google.com/iam/docs/access-change-propagation).
- A project in a Google Cloud organization can have no Owner. Ask the organization administrator to assign one. For a project without an organization, contact [Firebase Support](https://firebase.google.com/support/troubleshooter/contact).
- Source: https://firebase.google.com/docs/projects/iam/overview (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Roles](./iam-roles.md)
- [Permissions](./iam-permissions.md)
