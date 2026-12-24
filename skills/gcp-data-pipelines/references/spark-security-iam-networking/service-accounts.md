---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/service-accounts
---

# Managed Service for Apache Spark cluster service accounts

Service accounts and VM access scopes used by cluster VMs: the VM service account (data plane identity, default `project_number-compute@developer.gserviceaccount.com`), the Service Agent service account (control plane identity, `service-project_number@dataproc-accounts.iam.gserviceaccount.com`), and how to create a cluster with a custom VM service account in the same or another project.

## Signature / Usage

### Grant the custom VM service account the Worker role

```bash
gcloud projects add-iam-policy-binding CLUSTER_PROJECT_ID \
    --member=serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com \
    --role="roles/dataproc.worker"
```

### Create a cluster with a custom VM service account

```bash
gcloud dataproc clusters create CLUSTER_NAME \
    --region=REGION \
    --service-account=SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com \
    --scopes=SCOPE
```

### Custom VM service account from another project

Grant the user who creates the cluster Service Account User on the service account project:

```bash
gcloud projects add-iam-policy-binding SERVICE_ACCOUNT_PROJECT_ID \
    --member=USER_EMAIL \
    --role="roles/iam.serviceAccountUser"
```

Or at the service account level:

```bash
gcloud iam service-accounts add-iam-policy-binding VM_SERVICE_ACCOUNT_EMAIL \
    --member=USER_EMAIL \
    --role="roles/iam.serviceAccountUser"
```

Grant the custom VM service account the Worker role on the cluster project:

```bash
gcloud projects add-iam-policy-binding CLUSTER_PROJECT_ID \
    --member=serviceAccount:SERVICE_ACCOUNT_NAME@SERVICE_ACCOUNT_PROJECT_ID.iam.gserviceaccount.com \
    --role="roles/dataproc.worker"
```

Grant the Service Agent service account of the cluster project Service Account User and Service Account Token Creator on the service account project:

```bash
gcloud projects add-iam-policy-binding SERVICE_ACCOUNT_PROJECT_ID \
    --member=serviceAccount:service-CLUSTER_PROJECT_NUMBER@dataproc-accounts.iam.gserviceaccount.com \
    --role="roles/iam.serviceAccountUser"
```

```bash
gcloud projects add-iam-policy-binding SERVICE_ACCOUNT_PROJECT_ID \
    --member=serviceAccount:service-CLUSTER_PROJECT_NUMBER@dataproc-accounts.iam.gserviceaccount.com \
    --role="roles/iam.serviceAccountTokenCreator"
```

The same at the VM service account level:

```bash
gcloud iam service-accounts add-iam-policy-binding VM_SERVICE_ACCOUNT_EMAIL \
    --member=serviceAccount:service-CLUSTER_PROJECT_NUMBER@dataproc-accounts.iam.gserviceaccount.com \
    --role="roles/iam.serviceAccountUser"
```

```bash
gcloud iam service-accounts add-iam-policy-binding VM_SERVICE_ACCOUNT_EMAIL \
    --member=serviceAccount:service-CLUSTER_PROJECT_NUMBER@dataproc-accounts.iam.gserviceaccount.com \
    --role="roles/iam.serviceAccountTokenCreator"
```

Grant the Compute Engine Service Agent service account of the cluster project Service Account Token Creator on the service account project:

```bash
gcloud projects add-iam-policy-binding SERVICE_ACCOUNT_PROJECT_ID \
    --member=serviceAccount:service-CLUSTER_PROJECT_NUMBER@compute-system.iam.gserviceaccount.com \
    --role="roles/iam.serviceAccountTokenCreator"
```

Or at the VM service account level:

```bash
gcloud iam service-accounts add-iam-policy-binding VM_SERVICE_ACCOUNT_EMAIL \
    --member=serviceAccount:service-CLUSTER_PROJECT_NUMBER@compute-system.iam.gserviceaccount.com \
    --role="roles/iam.serviceAccountTokenCreator"
```

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/service-accounts (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Formerly Dataproc on Compute Engine (renamed Managed Service for Apache Spark, https://docs.cloud.google.com/managed-spark/docs/release-notes, retrieved 2026-11-28). The gcloud group stays `dataproc`, roles stay `roles/dataproc.*`.
- Placeholders in `gcloud dataproc clusters create`: `CLUSTER_NAME` is the cluster name, which must be unique within a project; it must start with a lowercase letter, can contain up to 51 lowercase letters, numbers, and hyphens, and cannot end with a hyphen; the name of a deleted cluster can be reused. `REGION` is the region where the cluster will be located. `SERVICE_ACCOUNT_NAME` is the service account name. `PROJECT_ID` is the project ID of the project containing your VM service account (the project where the cluster will be created, or another project when you create a cluster with a custom VM service account in another project). `SCOPE` is the access scope(s) for cluster VM instances (for example, `https://www.googleapis.com/auth/cloud-platform`).
- `USER_EMAIL` in the cross-project examples is your user account email address in the format `user:user-name@example.com`.
- REST: in the `GceClusterConfig` of a `clusters.create` request set `serviceAccount` (located in the project where the cluster will be created unless you use a VM service account from a different project) and `serviceAccountScopes` (access scope(s) for cluster VM instances, for example `https://www.googleapis.com/auth/cloud-platform`).
- VM service account: used for data plane operations; the Compute Engine default service account `project_number-compute@developer.gserviceaccount.com` is used unless you specify a custom service account when you create a cluster. It must have the Managed Service for Apache Spark Worker role (`roles/dataproc.worker`).
- Dataproc Service Agent service account: in most cases Managed Service for Apache Spark automatically creates `service-project_number@dataproc-accounts.iam.gserviceaccount.com` and grants it the Dataproc Service Agent role (`roles/dataproc.serviceAgent`); it performs control plane operations such as the creation, update, and deletion of cluster VMs.
- Security requirement beginning August 3, 2020: users are required to have service account `ActAs` permission (the **Service Account User** role contains it) to deploy resources such as creating clusters and submitting jobs. Existing users as of August 3, 2020 can opt in.
- The source advises: use your identity instead of a VM service account; see Personal Cluster Authentication to run interactive workloads as your user identity.
- You can't change the VM service account after the cluster is created, and you can't replace the Service Agent service account with a custom VM service account.
- The VM service account must have access to the staging and temp buckets. If you modify default VM service account permissions or specify a custom one, grant it the `storage.*` permissions included in `roles/dataproc.worker`. As a custom-role alternative to `roles/dataproc.worker`, the source says the role must at least grant `storage.objects.create`, `storage.objects.get` and `storage.objects.update` on the staging and temp buckets and on any additional buckets needed by jobs.
- The Service Agent service account is not listed on the IAM page unless you click "Include Google-provided role grants", and not listed if it doesn't exist or has no roles on the project. If needed, you can create the service agent manually (https://docs.cloud.google.com/iam/docs/create-service-agents, retrieved 2026-12-24).
- Shared VPC: a Shared VPC Admin must grant the Service Agent service account the Network User role (`roles/compute.networkUser`) for the Shared VPC host project.
- Cross-project: in the service account project, enable service accounts to be attached across projects and enable the Dataproc API (`serviceusage.services.enable` is needed to enable APIs). The Service Account User and Service Account Token Creator grants can be made on either the service account project or, for more granular control, the custom VM service account in the service account project; the source shows both forms.
- In clusters created with image versions prior to 2.0.58, 2.1.4, or 2.2.1 (released in 2023), you must also grant the Google APIs Service Agent service account (`PROJECT_NUMBER@cloudservices.gserviceaccount.com`) in the cluster project the Service Account Token Creator role on the service account project or the custom VM service account.
- In the Console, setting a VM service account is not supported; you can only enable the `cloud-platform` scope under Additional configuration, Security, Project access.
- The source also shows Console steps (view VM service account roles) and a list of related pages.

## Related

- [iam.md](./iam.md)
- [principals.md](./principals.md)
- [personal-auth.md](./personal-auth.md)
- [network.md](./network.md)
- [security-best-practices.md](./security-best-practices.md)
