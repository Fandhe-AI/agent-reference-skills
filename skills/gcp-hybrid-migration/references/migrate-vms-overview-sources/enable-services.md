---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/get-started/enable-services
---

# Enabling Migrate to Virtual Machines services (5.0)

Before a migration you must choose a host project, install the gcloud CLI and enable the Migrate to Virtual Machines service plus the other Google Cloud services it requires on the host project (documentation version 5.0).

## Signature / Usage

### Install and authorize the gcloud CLI

Install and initialize the gcloud CLI, then update it and authorize it. A new browser tab opens and you are prompted to choose an account.

```bash
gcloud components update
```

```bash
gcloud auth login
```

### Enable the required services on the host project

Set the default project to the host project (replace `PROJECT_ID` with the host project ID), list enabled services, and enable any that are missing.

```bash
gcloud config set project PROJECT_ID
```

```bash
gcloud services list
```

```bash
gcloud services enable vmmigration.googleapis.com servicemanagement.googleapis.com servicecontrol.googleapis.com iam.googleapis.com cloudresourcemanager.googleapis.com compute.googleapis.com
```

You should then be able to open the Migrate to Virtual Machines page in the Google Cloud console (https://console.cloud.google.com/compute/mfce).

## Options / Props

### Services required on the host project

| Name | Title |
|---|---|
| `vmmigration.googleapis.com` | Migrate to Virtual Machines API |
| `servicemanagement.googleapis.com` | Service Management API |
| `servicecontrol.googleapis.com` | Service Control API |
| `iam.googleapis.com` | Identity and Access Management (IAM) API |
| `cloudresourcemanager.googleapis.com` | Cloud Resource Manager API |
| `compute.googleapis.com` | Compute Engine API |

### Predefined roles

| Role | Title | Description |
|---|---|---|
| `roles/vmmigration.admin` | VM Migration Administrator | Allows users to create new Migrate to Virtual Machines sources and perform all other migration operations. Doesn't include `iam.serviceAccounts.actAs`; attaching a service account to a migrated VM or imported machine image also requires `roles/iam.serviceAccountUser` on the target service account. |
| `roles/vmmigration.viewer` | VM Migration Viewer | Allows users to retrieve information about Migrate to Virtual Machines in the Google Cloud console. Intended for users who monitor migrations but don't perform them. |

### Project types

| Project | Requirement | Purpose |
|---|---|---|
| Host project | Required | Controls the migration process and optionally hosts the Compute Engine instances running your migrated workloads. |
| Target project | Optional | Destination project for a Compute Engine instance running a migrated VM. The host project can be used as a target project; other projects must be added as target projects. |

## Notes

- Applies to Migrate to Virtual Machines documentation version 5.0.
- To let a user view a migration without performing one, grant `roles/vmmigration.viewer`. `roles/vmmigration.admin` allows creating sources and performing all other migration operations.
- If you attach a service account to a migrated Compute Engine instance or an imported machine image, both the calling principal and the Migrate to Virtual Machines service agent also require `roles/iam.serviceAccountUser` on the target service account (see [target-service-account-shared-vpc.md](./target-service-account-shared-vpc.md)).
- Source: the page also shows Console steps for selecting or creating the host project (omitted here; note the project name and ID).
- Next step in the source: install the Migrate Connector (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrate-connector).
- Distance: `gcp-foundation` holds IAM in general and Service Usage; this page covers only what Migrate to Virtual Machines needs.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/get-started/enable-services (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [target-project.md](./target-project.md)
- [architecture-lifecycle.md](./architecture-lifecycle.md)
- [create-a-vmware-source.md](./create-a-vmware-source.md)
