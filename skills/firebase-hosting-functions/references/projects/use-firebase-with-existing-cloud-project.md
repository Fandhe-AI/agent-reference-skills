---
source: https://firebase.google.com/docs/projects/use-firebase-with-existing-cloud-project
---

# Use Firebase with an existing Google Cloud project

"Add Firebase" to a Google Cloud project to enable the Firebase configuration and services in it.

> [!CAUTION]
> This **cannot be undone** completely. Check the project ID before you confirm.

## Signature / Usage

Log in with an account that has access to the project, and check that the ID in the list is the right one:

Adapted (not in the official docs): the project ID argument of `firebase-tools` 16.0.1 and the check with `gcloud`. Without the argument, the command asks you to select a project.

```bash
firebase login
gcloud projects describe PROJECT_ID
```

Then add Firebase:

```bash
firebase projects:addfirebase PROJECT_ID
```

In the Firebase console, click the button to create a project, then **Add Firebase to Google Cloud project** at the bottom of the page. For code, see the [Management REST API](./api-workflow_set-up-and-manage-project.md); for Terraform, enable `firebase.googleapis.com` and use the [`google_firebase_project`](https://firebase.google.com/docs/projects/terraform/get-started) resource.

## Options / Props

### Requirements

| Requirement | Details |
| --- | --- |
| Permissions | `firebase.projects.update`, `resourcemanager.projects.get`, `serviceusage.services.enable`, `serviceusage.services.get`. Editor and Owner have them |
| [Firebase Terms of Service](https://firebase.google.com/terms) | Accepted once for your Google Account, only in the Firebase console, for example with the [acceptance workflow](https://console.firebase.google.com/?forceCheckTos=true) |

### What Firebase adds

| Item | Details |
| --- | --- |
| Label | `firebase:enabled`. Adding only the label does not add Firebase |
| API key | A "Browser" key, restricted to the [Firebase-related APIs](./api-keys.md) |
| Service accounts | `service-PROJECT_NUMBER@gcp-sa-firebase.iam.gserviceaccount.com`, `firebase-adminsdk-random5chars@PROJECT_ID.iam.gserviceaccount.com` |
| APIs | App Engine Admin, Cloud Pub/Sub, Cloud Resource Manager, Cloud Runtime Configuration, Cloud Testing, Firebase Cloud Messaging, Firebase Dynamic Links, Firebase Hosting, Firebase Installations, Firebase Management, Firebase Remote Config, Firebase Remote Config Realtime, Firebase Rules, Identity Toolkit, Token Service |

### Shared between Firebase and Google Cloud

| Item | Effect |
| --- | --- |
| IAM | A role applies on both sides |
| Billing | If billing is enabled, the project is on the [Blaze plan](./billing-firebase-pricing-plans.md) |
| Identifiers and resource hierarchy | Same project ID, project number, organization, and folders |
| Deletion | Deleting the project, a resource, or data deletes it on both sides |

## Notes

- `403 PERMISSION_DENIED` when you add Firebase means that a permission is missing or that you have not accepted the Terms.
- `PERMISSION_DENIED` when APIs are enabled or API keys are created, although you are Owner or Editor, can come from an inherited [IAM deny policy](https://cloud.google.com/iam/docs/deny-overview) or a [VPC Service Controls](https://cloud.google.com/vpc-service-controls/docs/overview) perimeter.
- You can disable the APIs and delete the label, the key, and the service accounts manually, but apps and other Google Cloud features can depend on them and stop working.
- You cannot block adding Firebase to a project. Limit who has `firebase.projects.update`.
- With access to thousands of projects, the console may not list them all. Use the CLI, the REST API, or Terraform.
- Source: https://firebase.google.com/docs/projects/use-firebase-with-existing-cloud-project (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Permissions](./iam-permissions.md)
- [Set up and manage a project with the REST API](./api-workflow_set-up-and-manage-project.md)
- [General best practices for projects](./dev-workflows-general-best-practices.md)
