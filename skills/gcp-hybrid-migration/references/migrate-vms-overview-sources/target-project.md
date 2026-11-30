---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/get-started/target-project
---

# Adding a target project (5.0)

A target project is the destination project for Compute Engine instances running migrated VMs; the host project can be used as a target project. You typically add target projects only when you are ready to deploy migrated workloads (Migrate to Virtual Machines documentation version 5.0).

## Signature / Usage

The steps are: identify and configure the target project, set required permissions, add the target project (and optionally remove it later).

### Enable services on the target project

List the enabled services on the target project (replace `TARGET_PROJECT_ID` with the target project ID) and enable any that are missing. The source sets the default project to the target project with `gcloud config set project PROJECT_ID`; the commands below name the project with `--project` instead, so the default stays on the host project that [enable-services.md](./enable-services.md) sets and later commands without `--project` still run against the host project.

Adapted (not in the official docs): `gcloud config set project PROJECT_ID` is replaced by `--project=TARGET_PROJECT_ID` on each command.

```bash
gcloud services list --project=TARGET_PROJECT_ID
```

Adapted (not in the official docs): `--project=TARGET_PROJECT_ID` is added.

```bash
gcloud services enable servicemanagement.googleapis.com servicecontrol.googleapis.com iam.googleapis.com cloudresourcemanager.googleapis.com compute.googleapis.com --project=TARGET_PROJECT_ID
```

### Permissions to add a target project

Grant the user account you use to sign in to the Google Cloud console `vmmigration.admin` on the host project and `resourcemanager.projectIamAdmin` on the target project.

```bash
gcloud projects add-iam-policy-binding HOST_PROJECT_ID --member=user:USER_EMAIL_ADDRESS --role=roles/vmmigration.admin
```

```bash
gcloud projects add-iam-policy-binding TARGET_PROJECT_ID --member=user:USER_EMAIL_ADDRESS --role=roles/resourcemanager.projectIamAdmin
```

If you cannot be given `resourcemanager.projectIamAdmin` on the target project, assign `vmmigration.serviceAgent` on the target project to the Migrate to Virtual Machines default service account. Its email is shown in an information box on the Targets tab of the Migrate to Virtual Machines page, in the form `service-HOST_PROJECT_NUMBER@gcp-sa-vmmigration.iam.gserviceaccount.com`.

```bash
gcloud projects add-iam-policy-binding TARGET_PROJECT_ID \
   --member=serviceAccount:service-HOST_PROJECT_NUMBER@gcp-sa-vmmigration.iam.gserviceaccount.com \
   --role=roles/vmmigration.serviceAgent
```

### Permissions to configure target details

Grant `compute.viewer` on the target project and `iam.serviceAccountUser` on the target project's service account that the migrated instance runs as (see [target-service-account-shared-vpc.md](./target-service-account-shared-vpc.md)). The source grants `iam.serviceAccountUser` on the whole target project, which gives access to every service account in the project, including ones created later. In a Shared VPC environment only, also grant `compute.viewer` on the Shared VPC host project.

```bash
gcloud projects add-iam-policy-binding TARGET_PROJECT_ID --member=user:USER_EMAIL_ADDRESS --role=roles/compute.viewer
```

Adapted (not in the official docs): `roles/iam.serviceAccountUser` is granted on the target service account `TARGET_SA_EMAIL` instead of on the target project.

```bash
gcloud iam service-accounts add-iam-policy-binding TARGET_SA_EMAIL --project=TARGET_PROJECT_ID --member=user:USER_EMAIL_ADDRESS --role=roles/iam.serviceAccountUser
```

Not confirmed: whether the Console target details list a service account that you can use only through this per-account binding; if the list is empty, the source's project-level grant (`gcloud projects add-iam-policy-binding TARGET_PROJECT_ID ... --role=roles/iam.serviceAccountUser`) is the form it documents.

```bash
gcloud projects add-iam-policy-binding VPC_HOST_PROJECT_ID --member=user:USER_EMAIL_ADDRESS --role=roles/compute.viewer
```

## Options / Props

### Services required on the target project

| Name | Title |
|---|---|
| `servicemanagement.googleapis.com` | Service Management API |
| `servicecontrol.googleapis.com` | Service Control API |
| `iam.googleapis.com` | Identity and Access Management (IAM) API |
| `cloudresourcemanager.googleapis.com` | Cloud Resource Manager API |
| `compute.googleapis.com` | Compute Engine API |

### Roles

| Action | Role | Project |
|---|---|---|
| Add a target project | `vmmigration.admin` | Host |
| Add a target project | `resourcemanager.projectIamAdmin` | Target |
| Add a target project (workaround, for the default service account) | `vmmigration.serviceAgent` | Target |
| Configure target details | `compute.viewer`; `iam.serviceAccountUser` (on the target service account) | Target |
| Configure target details (Shared VPC only) | `compute.viewer` | Shared VPC host project |

## Notes

- Applies to Migrate to Virtual Machines documentation version 5.0.
- `resourcemanager.projectIamAdmin` is a project IAM administration role and lets the holder change IAM policy on the target project. Without it (or when you are forbidden from adding it) you can still add the target project, but a warning icon appears next to the project name and you cannot deploy Compute Engine instances on the target project; the source gives the `vmmigration.serviceAgent` assignment above as a workaround.
- Source: "Adding a target project adds permissions to the default Migrate to Virtual Machines service account to perform operations on the target project."
- Depending on project security configuration you might be prompted to select an IAM condition; source: "Often selecting the option of **None** is correct, but confirm that with your security team."
- You can configure a single user to perform both permission sets, or two separate users. In a Shared VPC environment the user only requires `compute.viewer` on the Shared VPC host project (source note).
- Source inconsistency: this source says "the user account only requires the `compute.viewer` role on the **Shared VPC host project**"; the Shared VPC page (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/get-started/shared-vpc, see [target-service-account-shared-vpc.md](./target-service-account-shared-vpc.md)) names **Compute Network User** (`roles/compute.networkUser`) on the Shared VPC host project and **Compute Network Viewer** (`roles/compute.networkViewer`) on the Migrate to Virtual Machines target project. Both are kept as written.
- Removing a target project (Console: Targets tab, select projects, Remove Projects, confirm): you can no longer test-clone or cut over using that project; Compute Engine instances already running migrated VMs are not affected. Migrate to Virtual Machines attempts to remove the permissions it added on the service account; if that fails the target project is still removed and you can update the service account manually.
- The source also shows the Console steps for adding and removing target projects and for selecting the project (omitted here). Try IAM changes in a disposable project first.
- Distance: `gcp-foundation` holds IAM in general and service accounts; `gcp-networking` holds Shared VPC.
- Adapted from the official docs: the source grants `gcloud projects add-iam-policy-binding TARGET_PROJECT_ID --member=user:USER_EMAIL_ADDRESS --role=roles/iam.serviceAccountUser` ("The role `compute.viewer` and the role `iam.serviceAccountUser` on the **target** project"). Granted at project level, Service Account User gives "Access to all service accounts in the project, including ones created in the future."; granted on a specific service account (recommended) it gives access only to that account (https://docs.cloud.google.com/compute/docs/access/iam, `gcp-compute`). The example grants it on the target service account with `gcloud iam service-accounts add-iam-policy-binding` (gcloud 593.0.0 help, `gcp-foundation`).
- Adapted from the official docs: the source runs `gcloud config set project PROJECT_ID` with the target project and then `gcloud services list` and `gcloud services enable ...` without `--project`. That leaves the target project as the default for later commands, while [enable-services.md](./enable-services.md) sets the default to the host project; the example passes `--project=TARGET_PROJECT_ID` (a gcloud-wide flag, gcloud 593.0.0 help) instead.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/get-started/target-project (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [enable-services.md](./enable-services.md)
- [target-service-account-shared-vpc.md](./target-service-account-shared-vpc.md)
- [architecture-lifecycle.md](./architecture-lifecycle.md)
