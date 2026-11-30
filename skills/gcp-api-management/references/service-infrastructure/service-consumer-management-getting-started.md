---
source: https://docs.cloud.google.com/service-infrastructure/docs/service-consumer-management/getting-started
---

# Getting started with the Service Consumer Management API

The steps to complete before using the Service Consumer Management API: activate it on the service producer project, generate its service identity, and grant that identity folder and billing permissions so it can create tenant projects. Assumes a Google Cloud project with a managed service (for example one created with Cloud Endpoints) and an understanding of tenancy units.

## Signature / Usage

### Activate the service

The Service Consumer Management API is itself a service, so enable it for the project that hosts your managed service (the service producer project). The simplest way is the Google Cloud console; it can also be enabled from the command line or programmatically (see Enabling and Disabling Services in the Service Usage documentation).

### Set permissions

Actions are executed by a service account owned by the Service Consumer Management API, in this format (`PROJECT_NUMBER` is the project number of the service producer project that activated the service; the rest of the source calls it `GCM_SA`):

```text
service-PROJECT_NUMBER@service-consumer-management.iam.gserviceaccount.com
```

Generate the service identity. First log in with your user account:

```bash
gcloud auth login
```

Then generate the service identity:

```bash
gcloud beta services identity create --service=serviceconsumermanagement.googleapis.com --project=PROJECT_ID
```

### Set folder permissions

1. Have a folder for holding tenant projects (an Organization is required to create folders; see Creating and Managing Folders). The folder has an integer `FOLDER_ID`.
2. On the folder, assign the **Project Creator** and **Project Deleter** roles (the source writes "Project Creator/Deleter") to `GCM_SA`.

### Set billing account permissions

1. Have a billing account that can be shared for tenant projects (create one if needed).
2. Add the **Billing Account User** role to `GCM_SA`.

## Options / Props

### Permissions to grant to `GCM_SA`

| Where | Role |
|---|---|
| The folder that holds tenant projects | Project Creator and Project Deleter |
| The shared billing account | Billing Account User |

## Notes

- Resource requirements: the Service Consumer Management API creates tenant projects on your behalf, so ensure you have enough quota to create them; see the project limits documentation for how many projects can be created by default and how to request increases.
- What the grants open: `GCM_SA` can create and delete projects in the chosen folder and attach the shared billing account to them; use a dedicated folder and billing account for tenant projects.
- `gcloud beta services identity create` is a beta-track command in gcloud 593.0.0; the source also shows the service enabled through the console.
- Boundary: the Service Usage API / `gcloud services` enablement, service identities in general, and the generated Service Consumer Management REST and IAM pages are covered by `gcp-foundation`.
- Source: https://docs.cloud.google.com/service-infrastructure/docs/service-consumer-management/getting-started (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [manage-tenancy-units.md](./manage-tenancy-units.md)
- [manage-consumer-quota.md](./manage-consumer-quota.md)
- [overview.md](./overview.md)
