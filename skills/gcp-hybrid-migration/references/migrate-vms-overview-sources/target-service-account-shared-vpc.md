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

By default the Compute Engine instance on a target project has no service account. If it needs access to Google Cloud services and APIs, create a service account in the target project with the necessary permissions and assign it when you configure the target details. Because all configuration is done from the Migrate to Virtual Machines host project, add the default service account to the `Service Account User` role on the target service account (Console: Service Accounts page, select the target project and the target service account, Manage Access, expand Service Account User, Add Principal with the default service account email, select Service Accounts \> Service Account User, Save).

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
- Source inconsistency: this page names Compute Network User on the Shared VPC host project and Compute Network Viewer on the target project; the target project page (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/get-started/target-project, see [target-project.md](./target-project.md)) says "the user account only requires the `compute.viewer` role on the **Shared VPC host project**". Both are kept as written.
- Source inconsistency: the Shared VPC source says "A default service account is created on the host project during the creation of the first migration"; the target-service-account source says it is created "when you enable the Migrate to Virtual Machines API on the host project". Both are kept as written.
- The target-service-account steps in the source are Console-only (no command); they are summarized above. Try permission changes in a disposable project first.
- Distance: Shared VPC and VPC design are covered by `gcp-networking`; service accounts and IAM by `gcp-foundation`.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/get-started/shared-vpc (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/get-started/target-sa-compute-engine (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [target-project.md](./target-project.md)
- [enable-services.md](./enable-services.md)
- [architecture-lifecycle.md](./architecture-lifecycle.md)
