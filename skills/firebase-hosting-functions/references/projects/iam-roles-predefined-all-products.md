---
source: https://firebase.google.com/docs/projects/iam/roles-predefined-all-products
---

# Predefined roles for all products

Firebase Admin and Firebase Viewer give full or read-only access to all Firebase products.

## Signature / Usage

Adapted (not in the official docs): the command of the Google Cloud page [Manage access](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access), with a Firebase role.

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="group:support@example.com" --role="roles/firebase.viewer"
```

## Options / Props

| Role | Includes | More permissions |
| --- | --- | --- |
| Firebase Admin (`roles/firebase.admin`) | `firebase.analyticsAdmin`, `firebase.developAdmin`, `firebase.qualityAdmin`, `firebase.growthAdmin`, `cloudtestservice.testAdmin`, `cloudtestservice.testViewer` | Create, change, and delete apps and links; change the billing plan; **delete the project**; manage extensions |
| Firebase Viewer (`roles/firebase.viewer`) | `firebase.analyticsViewer`, `firebase.developViewer`, `firebase.qualityViewer`, `firebase.growthViewer`, `cloudtestservice.testViewer` | View extensions |

## Notes

- The roles work only in a project that already has Firebase. To [add Firebase](./use-firebase-with-existing-cloud-project.md) to a Google Cloud project, you need the Editor or Owner role.
- For less access, use a [category role](./iam-roles-predefined-category.md) or a [product role](https://firebase.google.com/docs/projects/iam/roles-predefined-product).
- Source: https://firebase.google.com/docs/projects/iam/roles-predefined-all-products (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Basic roles](./iam-roles-basic.md)
- [IAM overview](./iam-overview.md)
