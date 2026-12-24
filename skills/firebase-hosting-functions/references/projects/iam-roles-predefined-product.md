---
source: https://firebase.google.com/docs/projects/iam/roles-predefined-product
---

# Product-level predefined roles

Roles for one Firebase product. Assign them in the Google Cloud console or with the gcloud CLI.

## Signature / Usage

A member who deploys Hosting with the Firebase CLI needs two roles:

Adapted (not in the official docs): the command of the Google Cloud page [Manage access](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access), with the two roles of this page.

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="user:developer@example.com" --role="roles/firebasehosting.admin"
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="user:developer@example.com" --role="roles/serviceusage.apiKeysViewer"
```

## Options / Props

### Admin and Viewer pairs

Admin has full read and write access. Viewer is read-only.

| Product | Admin | Viewer |
| --- | --- | --- |
| A/B Testing (beta) | `roles/firebaseabt.admin` | `roles/firebaseabt.viewer` |
| AI Logic | `roles/firebasevertexai.admin` | `roles/firebasevertexai.viewer` |
| App Check | `roles/firebaseappcheck.admin` | `roles/firebaseappcheck.viewer` |
| App Distribution | `roles/firebaseappdistro.admin` | `roles/firebaseappdistro.viewer` |
| App Hosting | `roles/firebaseapphosting.admin` | `roles/firebaseapphosting.viewer` |
| Authentication | `roles/firebaseauth.admin` | `roles/firebaseauth.viewer` |
| Cloud Messaging API | `roles/firebasecloudmessaging.admin` | `roles/firebasecloudmessaging.viewer` |
| Crashlytics | `roles/firebasecrashlytics.admin` | `roles/firebasecrashlytics.viewer` |
| Firebase ML (beta) | `roles/firebaseml.admin` | `roles/firebaseml.viewer` |
| Hosting | `roles/firebasehosting.admin` | `roles/firebasehosting.viewer` |
| In-App Messaging (beta) | `roles/firebaseinappmessaging.admin` | `roles/firebaseinappmessaging.viewer` |
| Messaging campaigns | `roles/firebasemessagingcampaigns.admin` | `roles/firebasemessagingcampaigns.viewer` |
| Performance Monitoring | `roles/firebaseperformance.admin` | `roles/firebaseperformance.viewer` |
| Realtime Database | `roles/firebasedatabase.admin` | `roles/firebasedatabase.viewer` |
| Remote Config | `roles/cloudconfig.admin` | `roles/cloudconfig.viewer` |

### Other roles

| Role | Access |
| --- | --- |
| `roles/firebaseapphosting.developer` | Read and write App Hosting backends, builds, and releases |
| `roles/firebaseapphosting.computeRunner` | Minimum to build and run App Hosting backends; for service accounts |
| `roles/firebaseappcheck.tokenVerifier` | Verify App Check tokens |
| `roles/firebaseextensionspublisher.extensionsAdmin`, `.extensionsViewer` (beta) | Publish extensions, or view their metrics |
| `roles/cloudmessaging.editor` | Same Cloud Messaging API permissions as the Admin role |

### Roles in the Google Cloud documentation

| Product | Roles |
| --- | --- |
| Cloud Firestore | [Datastore IAM roles](https://cloud.google.com/datastore/docs/access/iam) |
| Cloud Storage | [Storage IAM roles](https://cloud.google.com/storage/docs/access-control/iam-roles) |
| Cloud Functions | [Functions IAM roles](https://cloud.google.com/functions/docs/reference/iam/roles) |
| SQL Connect | [SQL Connect IAM roles](https://cloud.google.com/iam/docs/roles-permissions/firebasedataconnect) |

## Notes

- To edit or deploy Security Rules of Firestore or Cloud Storage, the member needs `firebaserules.*` permissions in a [custom role](./iam-roles-custom.md).
- **Messaging campaigns Admin can send notifications to all users of your app.** Give it only to people who should do this. The console also needs a viewer role, such as Firebase Viewer.
- `roles/firebasenotifications.admin` and `roles/firebasenotifications.viewer` are deprecated. Use the Cloud Messaging API and messaging campaigns roles.
- Every product-level role includes `firebase.clients.get`, `firebase.clients.list`, `firebase.projects.get`, `resourcemanager.projects.get`, and `resourcemanager.projects.list`.
- The complete permission lists are on the source page.
- Source: https://firebase.google.com/docs/projects/iam/roles-predefined-product (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Predefined roles](./iam-roles-predefined.md)
- [Permissions](./iam-permissions.md)
- [IAM overview](./iam-overview.md)
