---
source: https://firebase.google.com/docs/projects/learn-more
---

# Understand Firebase projects

Projects, apps, and resources; the relationship with Google Cloud; identifiers, configuration objects, and limits.

## Signature / Usage

A Firebase project **is a Google Cloud project** with extra Firebase configuration. All apps of a project share its databases, functions, Hosting sites, users, and Analytics property.

List your projects with their IDs and numbers:

```bash
firebase projects:list
```

Select the project for one command:

Adapted (not in the official docs): the `deploy` command with the `--project` flag and the alias `staging`, which the official [CLI page](../cli/overview.md) describes.

```bash
firebase deploy --project=staging
```

## Options / Props

### Identifiers

| Identifier | Unique | Can change | Use |
| --- | --- | --- | --- |
| Project name | No | Yes | Display name in the consoles and the CLI. Not public |
| Project ID | Yes | **No**, after the resources are created | CLI, default URLs. Public |
| Project number | Yes | **No** | Recommended for API calls and integrations |

### Public names with the project ID

| Resource | Default name |
| --- | --- |
| Hosting | `PROJECT_ID.web.app`, `PROJECT_ID.firebaseapp.com` |
| Realtime Database | `PROJECT_ID-default-rtdb.firebaseio.com`, `PROJECT_ID-default-rtdb.REGION_CODE.firebasedatabase.app` |
| Cloud Storage | `PROJECT_ID.appspot.com` for older default buckets, `PROJECT_ID.firebasestorage.app` for newer ones |

### Limits

| Item | Limit |
| --- | --- |
| Projects per Google Account, Spark | Usually about 5 to 10 |
| Projects per Google Account, Blaze | Can be higher with a billing account in good standing |
| Apps per project | 30 |
| Hosting sites per project | 36 |

### Required fields of the web configuration

| Field | Description |
| --- | --- |
| `apiKey` | [Firebase API key](./api-keys.md), which routes requests to the project |
| `projectId` | Project ID |
| `appId` | ID of the web app, with the form `1:PROJECT_NUMBER:web:HASH` |

## Notes

- **Deleting a project deletes it in Firebase and Google Cloud**, with all resources and data. The deletion takes 30 days, and the project counts toward the quota until then. An owner can [restore the project](https://docs.cloud.google.com/resource-manager/docs/delete-restore-projects) within the 30 days, but some services, such as Cloud Storage and Pub/Sub, can delete data much sooner, and you must link the billing account again. The ID and the number can never be used for another project.
- IAM roles and billing are also shared. If the Google Cloud project has a billing account, the Firebase project is on the [Blaze plan](./billing-firebase-pricing-plans.md).
- The configuration file or object of an app is public. Protect data with Security Rules, not by hiding it.
- In open source projects, do not commit your configuration, so that each user connects to an own project.
- Register only variants of one application in a project. See [best practices](./dev-workflows-general-best-practices.md).
- The official page also shows an example value for `apiKey`. It is omitted here, because it has the format of a real key and would match the secret check of this repository.
- Corrected: the official page lists only `PROJECT_ID.appspot.com` as the default bucket. New default buckets use [`firebasestorage.app`](https://firebase.google.com/docs/storage/faqs-storage-changes-announced-sept-2024).
- Source: https://firebase.google.com/docs/projects/learn-more (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Firebase CLI](../cli/overview.md)
- [Management REST API](./api-workflow_set-up-and-manage-project.md)
- [Multiple projects in one app](./multiprojects.md)
