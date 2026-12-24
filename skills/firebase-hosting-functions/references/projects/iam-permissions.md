---
source: https://firebase.google.com/docs/projects/iam/permissions
---

# Permissions

Permissions behind the Firebase roles. Use this page to build a [custom role](./iam-roles-custom.md) or to find why an action is denied.

## Signature / Usage

### Let a member deploy functions

The predefined Firebase roles are not enough to deploy functions. Either an [Owner](./iam-roles-basic.md) deploys (an Editor can deploy if none of the functions is an HTTP function), or a member gets these two roles:

Adapted (not in the official docs): the two roles that the Firebase page names, in the command from the Google Cloud page [Manage access](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access).

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="user:EMAIL" --role="roles/cloudfunctions.admin" --condition=None
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="user:EMAIL" --role="roles/iam.serviceAccountUser" --condition=None
```

> [!CAUTION]
> At the project level, `roles/iam.serviceAccountUser` lets the member act as **every** service account of the project. Read the [security implications](https://cloud.google.com/functions/docs/reference/iam/roles#additional-configuration) first.

## Options / Props

### Required in every custom role

| Prefix | Permissions |
| --- | --- |
| `firebase` | `firebase.clients.get`, `firebase.clients.list`, `firebase.links.list`, `firebase.projects.get` |
| `resourcemanager` | `resourcemanager.projects.get`, `resourcemanager.projects.getIamPolicy`, `resourcemanager.projects.list` |
| `apikeys` | `apikeys.keys.get`, `apikeys.keys.list`, `apikeys.keys.lookup` |
| `serviceusage` | `serviceusage.operations.get`, `serviceusage.quotas.get`, `serviceusage.services.get`, `serviceusage.services.list` |

### Additional permissions for an action

| Action | Permissions |
| --- | --- |
| Run Firebase CLI commands | `runtimeconfig.*` |
| View usage from Cloud Monitoring | `monitoring.timeSeries.list` |
| Use the Slack, Jira, and PagerDuty integrations | `firebaseextensions.configs.*` |
| Change the billing plan | `firebase.billingPlans.update`, `resourcemanager.projects.createBillingAssignment`, `resourcemanager.projects.deleteBillingAssignment` |
| Delete the project | `firebase.projects.delete`, `resourcemanager.projects.delete` |
| Add Firebase to a Google Cloud project | `firebase.projects.update`, `resourcemanager.projects.get`, `serviceusage.services.enable`, `serviceusage.services.get` |
| Rename the project | `firebase.projects.update`, `resourcemanager.projects.update` |
| Delete a [Firebase installation ID](./manage-installations.md) | `firebaseinstallations.instances.delete` |

### Realtime Database instances

| Permission | Allows |
| --- | --- |
| `firebasedatabase.instances.get` | Read the metadata **and the data** of an instance |
| `firebasedatabase.instances.list` | List instances |
| `firebasedatabase.instances.create` | Create instances |
| `firebasedatabase.instances.update` | **Read and write all data**, enable and disable instances, read and change security rules |
| `firebasedatabase.instances.disable`, `firebasedatabase.instances.reenable` | Block or restore access; the data is kept |
| `firebasedatabase.instances.delete` | Delete a disabled instance. The data is permanently deleted after 20 days, and the name cannot be reused |
| `firebasedatabase.instances.undelete` | Restore a deleted instance within the 20 days |

### Permission prefixes of other products

| Product | Prefix |
| --- | --- |
| Apps, links, billing plan, project | `firebase.clients`, `firebase.links`, `firebase.playLinks`, `firebase.billingPlans`, `firebase.projects` |
| App Hosting | `firebaseapphosting.backends`, `.builds`, `.domains`, `.rollouts`, `.traffic` |
| Hosting | `firebasehosting.sites` (not usable in custom roles) |
| Security Rules of Cloud Firestore **and** Cloud Storage | `firebaserules.releases`, `firebaserules.rulesets` |
| Authentication | `firebaseauth.configs`, `firebaseauth.users` |
| App Check | `firebaseappcheck` |
| Firebase AI Logic | `firebasevertexai.configs` |
| Remote Config | `cloudconfig.configs` |
| Cloud Messaging | `cloudmessaging.messages`, `cloudmessaging.topicSubscriptions`, `fcmdata.deliverydata`, `firebasenotifications.messages` |
| Extensions publishing | `firebaseextensionspublisher.extensions` |

## Notes

- Some read permissions expose secrets: `firebaseauth.configs.getHashConfig` returns the password hash configuration and the password hashes of users, and `firebaseauth.configs.getSecret` returns the client secret.
- For Cloud Functions, Cloud Firestore, Cloud Storage, and SQL Connect, see the permission lists of Google Cloud: [Cloud Functions](https://cloud.google.com/functions/docs/reference/iam/permissions), [Cloud Firestore](https://cloud.google.com/datastore/docs/access/iam#permissions), [Cloud Storage](https://cloud.google.com/storage/docs/access-control/iam-permissions), [SQL Connect](https://cloud.google.com/iam/docs/roles-permissions/firebasedataconnect).
- The tables here are a selection. The official page also lists permissions of other Firebase products, including mobile-only ones; for some, such as Cloud Firestore, it links to the Google Cloud documentation.
- Source: https://firebase.google.com/docs/projects/iam/permissions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [IAM overview](./iam-overview.md)
- [Custom roles](./iam-roles-custom.md)
- [Manage functions](../functions/manage-functions.md)
