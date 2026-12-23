---
source: https://firebase.google.com/docs/projects/iam/roles-predefined
---

# Predefined roles

Roles that Firebase maintains. They give more exact access than the [basic roles](./iam-roles-basic.md).

## Signature / Usage

Choose the smallest scope that is enough, then choose Admin (read and write) or Viewer (read-only). A member can have several roles.

Adapted (not in the official docs): the command of the Google Cloud page [Manage access](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access), with a Firebase role.

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="user:developer@example.com" --role="roles/firebase.developViewer"
```

## Options / Props

| Type | Scope | Assign in |
| --- | --- | --- |
| [Firebase-level](./iam-roles-predefined-all-products.md) | All Firebase products | Firebase console |
| [Product category](./iam-roles-predefined-category.md) | A group of products, for example Develop | Firebase console |
| [Product-level](./iam-roles-predefined-product.md) | One product | Google Cloud console |

## Notes

- Predefined roles already include the permissions that every Firebase product needs. A [custom role](./iam-roles-custom.md) needs them explicitly.
- Source: https://firebase.google.com/docs/projects/iam/roles-predefined (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Choose and manage roles](./iam-roles.md)
- [Permissions](./iam-permissions.md)
