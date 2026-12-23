---
source: https://firebase.google.com/docs/projects/service-accounts
---

# Firebase service accounts

Service accounts that Firebase and Google Cloud add to a project, and what they are for.

## Signature / Usage

View them in the Firebase console under **Project settings** > **Service accounts**, or list them:

Snippet taken from https://docs.cloud.google.com/iam/docs/service-accounts-list-edit

```bash
gcloud iam service-accounts list --project=PROJECT_ID
```

The command lists only the accounts that belong to the project (`...@PROJECT_ID.iam.gserviceaccount.com` and the App Engine and Compute Engine default accounts). Google-managed accounts, such as `...@gcp-sa-*.iam.gserviceaccount.com`, appear on the IAM page of the Google Cloud console with **Include Google-provided role grants**.

## Options / Props

### Core and backend

| Service account | Purpose | Added when |
| --- | --- | --- |
| `service-PROJECT_NUMBER@gcp-sa-firebase.iam.gserviceaccount.com` | Manage and link Firebase services. Required for all projects | Firebase is added |
| `firebase-adminsdk-RANDOM@PROJECT_ID.iam.gserviceaccount.com` | Credentials for the Admin SDK | Firebase is added |
| `firebase-app-hosting-compute@PROJECT_ID.iam.gserviceaccount.com` | Build, run, and monitor App Hosting apps | App Hosting is enabled |
| `service-PROJECT_NUMBER@gcf-admin-robot.iam.gserviceaccount.com` | Operate Cloud Functions | The Cloud Functions API is enabled |
| `PROJECT_ID@appspot.gserviceaccount.com` | App Engine resources, 1st gen scheduled functions, default Firestore instance and `appspot` bucket | The App Engine app is created |
| `service-PROJECT_NUMBER@firebase-rules.iam.gserviceaccount.com` | Security Rules for Firestore | The first Firestore instance is created |
| `service-PROJECT_NUMBER@gcp-sa-firebasestorage.iam.gserviceaccount.com` | Cloud Storage for Firebase buckets | The first bucket is created or imported |
| `service-PROJECT_NUMBER@gcp-sa-firebasevertexai.iam.gserviceaccount.com` | Gemini APIs through AI Logic | AI Logic is enabled |
| `ext-EXTENSION_INSTANCE_ID@PROJECT_ID.iam.gserviceaccount.com` | Install and run one extension instance | An extension is installed |

### Export to BigQuery

| Service account | Purpose | Added when |
| --- | --- | --- |
| `firebase-measurement@system.gserviceaccount.com` | Analytics data | A product is linked to BigQuery |
| `crashlytics-exporter@crashlytics-bigquery-prod.iam.gserviceaccount.com` | Crashlytics data | A product is linked to BigQuery |
| `service-PROJECT_NUMBER@gcp-sa-crashlytics.iam.gserviceaccount.com` | Crashlytics streaming export | Streaming export is enabled |
| `exporter@fcm-bq-export-prod.iam.gserviceaccount.com` | Cloud Messaging data | A product is linked to BigQuery |
| `exporter@performance-bq-export-prod.iam.gserviceaccount.com` | Performance Monitoring data | A product is linked to BigQuery |
| `service-PROJECT_NUMBER@gcp-sa-bigquerydatatransfer.iam.gserviceaccount.com` | Import of the data into BigQuery | A product is linked to BigQuery |

## Notes

- Corrected: the official Firebase page writes the AI Logic account with `PROJECT_ID`. The Google Cloud list of [service agents](https://docs.cloud.google.com/iam/docs/service-agents) has `PROJECT_NUMBER`, as for the other service agents.
- Do not delete these accounts or remove their roles while you use the product. The related service stops working.
- If the `gcp-sa-firebase` account is missing, grant it the role `roles/firebase.managementServiceAgent` in the Google Cloud console.
- Older projects can have some accounts from the time when Firebase was added, also without the product.
- Deprecated and not added any more: `PROJECT_NUMBER@cloudservices.gserviceaccount.com`, `firebase-service-account@firebase-sa-management.iam.gserviceaccount.com`, `firebase-storage@system.gserviceaccount.com`, and `firebase-crashreporting-RANDOM@PROJECT_ID.iam.gserviceaccount.com`.
- Avoid exported keys of these accounts. See [Admin SDK setup](../admin-setup/setup.md).
- Source: https://firebase.google.com/docs/projects/service-accounts (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [IAM overview](./iam-overview.md)
- [Export to BigQuery](./bigquery-export.md)
