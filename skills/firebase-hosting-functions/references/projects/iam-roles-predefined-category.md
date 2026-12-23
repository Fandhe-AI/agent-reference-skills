---
source: https://firebase.google.com/docs/projects/iam/roles-predefined-category
---

# Predefined roles for product categories

Full or read-only access to a group of products: Analytics, Develop, Quality, or Grow.

## Signature / Usage

Adapted (not in the official docs): the command of the Google Cloud page [Manage access](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access), with a Firebase role.

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="user:dev@example.com" --role="roles/firebase.developAdmin"
```

List the exact permissions of a role:

Adapted (not in the official docs): the command of the Google Cloud page [Create custom roles](https://docs.cloud.google.com/iam/docs/creating-custom-roles), with a Firebase role.

```bash
gcloud iam roles describe roles/firebase.developAdmin
```

## Options / Props

| Category | Admin (read and write) | Viewer (read) | Products |
| --- | --- | --- | --- |
| Analytics | `roles/firebase.analyticsAdmin` | `roles/firebase.analyticsViewer` | Google Analytics |
| Develop | `roles/firebase.developAdmin` | `roles/firebase.developViewer` | Analytics, App Check, App Hosting, Authentication, Realtime Database, Firestore, Storage, Hosting, Cloud Functions, Firebase ML, SQL Connect |
| Quality | `roles/firebase.qualityAdmin` | `roles/firebase.qualityViewer` | Analytics, App Distribution, Crashlytics, Performance Monitoring |
| Grow | `roles/firebase.growthAdmin` | `roles/firebase.growthViewer` | Analytics, A/B Testing, messaging campaigns, Cloud Messaging, In-App Messaging, Remote Config, Dynamic Links |

## Notes

- Develop Admin is broad: it includes all permissions of `firebaseauth.*`, `datastore.*`, `storage.*`, `cloudfunctions.*`, and `firebaserules.*`, so it can read and delete production data.
- Develop Admin alone is not enough to deploy functions; see [permissions for Cloud Functions](./iam-permissions.md).
- Develop Viewer can read user data in Authentication, Firestore, Realtime Database, and Storage.
- The Quality roles do not include [Test Lab](https://firebase.google.com/docs/projects/iam/permissions#test-lab).
- Source: https://firebase.google.com/docs/projects/iam/roles-predefined-category (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Roles for all products](./iam-roles-predefined-all-products.md)
- [Permissions](./iam-permissions.md)
