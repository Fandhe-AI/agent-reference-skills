---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/get-started
---

# Training clusters: get started

Prerequisites for deploying a first cluster on Gemini Enterprise Agent Platform training clusters: project allowlisting (by invitation), GPU capacity, enabled APIs, VPC network and storage (Filestore for `/home`, optional Managed Lustre), and IAM roles.

## Signature / Usage

### Enable APIs

Compute Engine API:

```bash
gcloud services enable compute.googleapis.com
```

Service networking (Filestore must be deployed before creating the cluster):

```bash
gcloud services enable servicenetworking.googleapis.com
```

Cloud Storage API:

```bash
gcloud services enable storage.googleapis.com
```

Lustre API (if using Lustre):

```bash
gcloud services enable lustre.googleapis.com
```

HCS API:

```bash
gcloud services enable hypercomputecluster.googleapis.com
```

Gemini Enterprise API:

```bash
gcloud services enable aiplatform.googleapis.com
```

Cloud Resource Manager API:

```bash
gcloud services enable cloudresourcemanager.googleapis.com
```

## Options / Props

### Roles for the user or service account that manages clusters

| Role Name | Role ID |
|---|---|
| Compute Instance Admin (v1) | `roles/compute.instanceAdmin.v1` |
| Logs Writer | `roles/logging.logWriter` |
| Monitoring Metric Writer | `roles/monitoring.metricWriter` |
| Service Account User | `roles/iam.serviceAccountUser` |
| Service Networking Admin | `roles/servicenetworking.networksAdmin` |

### SSH access to Slurm login nodes

| Permissions | Descriptions | Purpose |
|---|---|---|
| Compute OS Login | Sign in to a VM as a standard (non-administrator) user. If `sudo` is needed then use Compute OS Admin Login instead. | SSH to the deployed login node |
| IAP-secured Tunnel User | Access Tunnel resources which use Identity-Aware Proxy. | SSH to the deployed login node |

### Roles for the cluster service account

| Role Name | Role ID | Purpose |
|---|---|---|
| Logs Writer | `roles/logging.logWriter` | Required. Writes cluster and workload logs. |
| Monitoring Metric Writer | `roles/monitoring.metricWriter` | Required. Writes cluster and node metrics. |
| Storage Object User | `roles/storage.objectUser` | Optional. Grant on the specific Cloud Storage buckets the cluster uses rather than on the project. Lets nodes read from and write to those buckets using Cloud Storage FUSE. |
| Artifact Registry Reader | `roles/artifactregistry.reader` | Optional. Grant on the specific Artifact Registry repositories the cluster pulls from rather than on the project. Lets nodes pull container images from those repositories. |

## Notes

- Prerequisites, in order: allowlist your project by contacting your sales representative; obtain capacity for GPU clusters in supported regions; enable the Compute Engine, Filestore, Cloud Storage, Managed Lustre (optional), Hypercomputer Configuration Service and Agent Platform APIs; configure networking (an existing network that meets specific conditions such as Google Private Access and firewall rules, or a new VPC network and subnetwork); configure storage (a zonal or regional Filestore instance for the `/home` directory, optionally a Google Cloud managed Lustre instance); grant IAM permissions for cluster management, storage access and SSH access to cluster nodes.
- Supported regions: `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-south1`, `us-west1`, `us-west4`, `asia-southeast1`, `europe-west1`, `europe-west4`, `europe-north1`, `asia-south2`, `me-central1`. Issuing a request to any region not on this list causes an API error. Accelerator availability varies by region and zone; see https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations#accelerators.
- Users: grant `roles/aiplatform.admin` to users who will manage training clusters and `roles/aiplatform.viewer` to users who only need to view clusters and their configurations.
- SSH permissions by role ID: Compute OS Login is `roles/compute.osLogin`, Compute OS Admin Login is `roles/compute.osAdminLogin`, IAP-secured Tunnel User is `roles/iap.tunnelResourceAccessor`.
- Access is by invitation only. Previously Vertex AI Training Clusters (VTC); the source also says "Gemini Enterprise Agent Platform training clusters".
- Permissive: the source names `roles/aiplatform.admin` for cluster managers; the role (Agent Platform Administrator) grants full access to all resources in Agent Platform, not only training clusters.
- If `runtime_spec.service_account` is unset, the Compute Engine default service account is attached; it might hold project-wide roles such as `roles/editor`, which lets any user or job on the cluster modify other project resources. Create a dedicated user-managed service account in the same project with only the roles above. If nodes fail to initialize with a custom service account on a previously onboarded project, contact your account team to update the project's service account allowlist.
- Grant `roles/iam.serviceAccountUser` on the cluster's service account to users who create or update clusters, or connect to login nodes.
- `runtime_spec.service_account` can't be changed after creation. To move off an over-privileged account, create a new cluster with a dedicated account and delete the existing one. If you can't recreate: grant the minimum roles to the attached account, review IAM role recommendations and audit other workloads using that account, then revoke broad roles such as `roles/editor`.
- Caution: if the cluster uses the Compute Engine default service account, other VMs and services in the project might share it; revoking `roles/editor` from it affects all workloads using it.
- Deleting the existing cluster to replace its service account is destructive; try it in a disposable project first.
- The source's closing section sends detailed cluster creation guidance to your sales representative.
- IAM in general, service accounts and quotas are covered by the `gcp-foundation` skill; Filestore and Managed Lustre by `gcp-storage`; VPC by `gcp-networking`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/get-started (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [training-clusters-overview.md](./training-clusters-overview.md)
- [training-clusters-create-cluster.md](./training-clusters-create-cluster.md)
