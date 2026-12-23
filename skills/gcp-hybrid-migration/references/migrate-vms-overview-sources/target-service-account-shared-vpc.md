---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/get-started/shared-vpc
---

# Shared VPC and the target service account (5.0)

Migrate to Virtual Machines creates a default service account on the host project when you enable the Migrate to Virtual Machines API. When target Compute Engine instances use a Shared VPC subnet or run as a service account from the target project, that default service account needs extra permissions (documentation version 5.0).

## Signature / Usage

### Grant `compute.networkUser` for a Shared VPC

To deploy a Compute Engine instance to a target project that uses a Shared VPC, add `compute.networkUser` on the subnetworks in the Shared VPC host project to the default service account. Email form: `service-M4CE_HOST_PROJECT_NUMBER@gcp-sa-vmmigration.iam.gserviceaccount.com`, where `M4CE_HOST_PROJECT_NUMBER` is the number of the Migrate to Virtual Machines host project (the same account that [target-project.md](./target-project.md) writes as `service-HOST_PROJECT_NUMBER@...`; shown in an information box on the Targets tab of the Migrate to Virtual Machines page). The command below grants access to all subnets in the Shared VPC host project.

```bash
gcloud projects add-iam-policy-binding VPC_HOST_PROJECT_ID \
   --member=serviceAccount:service-M4CE_HOST_PROJECT_NUMBER@gcp-sa-vmmigration.iam.gserviceaccount.com \
   --role=roles/compute.networkUser
```

### Assign a target-project service account to the migrated instance

By default no service account is attached to a migrated Compute Engine instance on a target project or to an imported machine image; if the target resource doesn't need one, leave the service account field empty. If it needs access to Google Cloud services and APIs, create a service account in the target project with the necessary permissions and specify it in the target details or in the machine image import.

Before you can attach it (including disk migrations that create and attach to a new VM), **both** of these principals need the Service Account User role (`roles/iam.serviceAccountUser`, which includes `iam.serviceAccounts.actAs`) on the target service account (or on the project that owns it):

- The calling principal: the user account or automation service account that configures target details, starts a test-clone or cut-over job, or creates a machine image import.
- The Migrate to Virtual Machines service agent (default service account) on the host project.

Grant the role on the specific target service account rather than on the entire project that owns it.

To grant the service agent the role in the Console: copy its email (`service-HOST_PROJECT_NUMBER@gcp-sa-vmmigration.iam.gserviceaccount.com`, shown on the **Targets** tab of the Migrate to Virtual Machines page), open the **Service Accounts** page, select the project that owns the target service account, click its email, open the **Permissions** tab, and if the service agent isn't listed, click **Grant access**, enter its email as a new principal, select **Service Accounts > Service Account User**, and save. Grant the calling principal the same role the same way; for the gcloud CLI command see [target-project.md](./target-project.md).

Migrate to Virtual Machines verifies that the calling principal has `iam.serviceAccounts.actAs` on the target service account when a service account is specified in any of these operations: create or update target details (`CreateMigratingVm`, `UpdateMigratingVm`), create a test-clone or cut-over job (`CreateCloneJob`, `CreateCutoverJob`), or create a machine image import (`CreateImageImport`). In the API, specify the full service account email address or leave the field empty; `default` and full resource paths aren't accepted. If the service account belongs to a different project than the target project, the `constraints/iam.disableCrossProjectServiceAccountUsage` organization policy constraint must not be enforced on the project that owns it.

## Options / Props

### Example environments in the source

| Project | Role in the Shared VPC example |
|---|---|
| Project A | Migrate to Virtual Machines host project |
| Project B | Shared VPC host project and subnet definitions |
| Project C | Migrate to Virtual Machines target project and Shared VPC service project |

### Permissions to configure target details with a Shared VPC subnet (3-project setup)

| Role | On |
|---|---|
| Compute Network User (`roles/compute.networkUser`) | Shared VPC host project (or specifically the target subnet) |
| Compute Network Viewer (`roles/compute.networkViewer`) | Migrate to Virtual Machines target project |

### Options to give the default service account access

| Option | Scope |
|---|---|
| Service Project Admin with access to only some subnets | Grant `compute.networkUser` only for some subnets of the Shared VPC host project (see "Service Project Admins for some subnets" in https://docs.cloud.google.com/vpc/docs/provisioning-shared-vpc#networkuseratsubnet). |
| Service Project Admin with access to all subnets | Grant `compute.networkUser` on the Shared VPC host project; the service account then has access to all existing and future subnets. |

## Notes

- Applies to Migrate to Virtual Machines documentation version 5.0.
- Terminology: both Migrate to Virtual Machines and Shared VPC use the term host project. For Migrate to Virtual Machines the host project performs migrations; for Shared VPC the host project defines the VPC network. Project C must already be configured as a service project of Project B (https://docs.cloud.google.com/vpc/docs/provisioning-shared-vpc#create-shared) before you deploy the Compute Engine instance.
- Without the two roles above you cannot view or select Shared VPC subnets in the target configuration UI, even if you have permissions to create standalone VMs using those subnets.
- The command above grants `compute.networkUser` on the whole Shared VPC host project (all existing and future subnets); the source offers the per-subnet option as the granular alternative.
- This page names Compute Network User on the Shared VPC host project and Compute Network Viewer on the target project for Shared VPC subnets; the target project page (see [target-project.md](./target-project.md)) says the principal also requires `roles/compute.viewer` on the Shared VPC host project.
- Source inconsistency: the Shared VPC source says "A default service account is created on the host project during the creation of the first migration"; the target-service-account source says it is created "when you enable the Migrate to Virtual Machines API on the host project". Both are kept as written.
- The target-service-account page gives Console steps and links to the IAM documentation for the gcloud CLI and REST forms; the Console steps are summarized above. Try permission changes in a disposable project first.
- Distance: Shared VPC and VPC design are covered by `gcp-networking`; service accounts and IAM by `gcp-foundation`.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/get-started/shared-vpc (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/get-started/target-sa-compute-engine (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [target-project.md](./target-project.md)
- [enable-services.md](./enable-services.md)
- [architecture-lifecycle.md](./architecture-lifecycle.md)
