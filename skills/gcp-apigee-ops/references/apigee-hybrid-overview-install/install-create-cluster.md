---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-cluster
---

# Create a cluster for Apigee hybrid (v1.17)

Step 1 of the Apigee hybrid v1.17 installation: create the Kubernetes cluster that runs Apigee hybrid, with the two node pools `apigee-data` and `apigee-runtime`, on GKE, Google Distributed Cloud on VMware, Google Distributed Cloud on bare metal, AKS, EKS or OpenShift. The code in the source is for GKE; the other platforms follow their own cluster-creation guides.

## Signature / Usage

Before you begin, review: Minimum cluster configurations; Configuring dedicated node pools; Configure Cassandra for production; Configuring authentication for Cassandra; StorageClass configuration; Secure ports usage. If you are upgrading to Apigee hybrid version 1.17.5, see "Upgrading Apigee hybrid" instead; for a new installation continue here.

### GKE: environment variables used by the gcloud commands

```bash
export CLUSTER_NAME="YOUR_CLUSTER_NAME"
export CLUSTER_LOCATION="YOUR_CLUSTER_LOCATION"
export PROJECT_ID="YOUR_PROJECT_ID"
```

### GKE: verify the node pools (regional cluster)

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud container node-pools list \
  --cluster="${CLUSTER_NAME}" \
  --region="${CLUSTER_LOCATION}" \
  --project="${PROJECT_ID}"
```

### GKE: make the cluster the default for kubectl (regional cluster)

`get-credentials` and `kubectl` need the `gke-gcloud-auth-plugin`; if it is not installed, install it first (for example with `gcloud components install gke-gcloud-auth-plugin`; see "Install kubectl and configure cluster access" in `gcp-gke`).

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud container clusters get-credentials "${CLUSTER_NAME}" \
  --region "${CLUSTER_LOCATION}" \
  --project "${PROJECT_ID}"
```

### GKE and Google Distributed Cloud on VMware: persistent SSD StorageClass for Cassandra

Get the current default StorageClass, then describe `standard-rwo` (its type is `pd-balanced`):

```bash
kubectl get sc
```

```bash
kubectl describe sc standard-rwo
```

Create `storageclass.yaml` (the new class is named `apigee-sc`; you can use any name; the storage type is `pd-ssd`):

```yaml
---
kind: StorageClass
apiVersion: storage.k8s.io/v1
metadata:
  name: "apigee-sc"
provisioner: kubernetes.io/gce-pd
parameters:
  type: pd-ssd
  replication-type: none
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

```bash
kubectl apply -f storageclass.yaml
```

Change the default StorageClass:

```bash
kubectl patch storageclass standard-rwo \
-p '{"metadata": {"annotations":{"storageclass.kubernetes.io/is-default-class":"false"}}}'
```

```bash
kubectl patch storageclass apigee-sc \
-p '{"metadata": {"annotations":{"storageclass.kubernetes.io/is-default-class":"true"}}}'
```

Verify that the new default StorageClass is called `apigee-sc`:

```bash
kubectl get sc
```

### GKE: enable Workload Identity Federation for GKE (regional cluster)

This operation can take up to 30 minutes:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud container clusters update "${CLUSTER_NAME}" \
  --workload-pool="${PROJECT_ID}.svc.id.goog" \
  --project "${PROJECT_ID}" \
  --region "${CLUSTER_LOCATION}"
```

The node pools `apigee-data` and `apigee-runtime` already exist at this point, and the command above does not change them. If you use the Workload Identity Federation for GKE authentication method, also enable it on each node pool, as the v1.17 "Enabling Workload Identity Federation for GKE" page does (this can take up to 30 minutes for each node):

Adapted (not in the official docs): this page enables Workload Identity Federation for GKE on the cluster after the node pools exist and does not update them; the node pool commands are taken from the v1.17 Workload Identity Federation for GKE page, with the default node pool names and this page's variable quoting.

```bash
gcloud container node-pools update apigee-data \
  --cluster="${CLUSTER_NAME}" \
  --region "${CLUSTER_LOCATION}" \
  --project "${PROJECT_ID}" \
  --workload-metadata=GKE_METADATA
gcloud container node-pools update apigee-runtime \
  --cluster="${CLUSTER_NAME}" \
  --region "${CLUSTER_LOCATION}" \
  --project "${PROJECT_ID}" \
  --workload-metadata=GKE_METADATA
```

Verify:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud container clusters describe "${CLUSTER_NAME}" \
  --project "${PROJECT_ID}" \
  --region "${CLUSTER_LOCATION}" | grep -i "workload"
```

The output should look similar to the following:

```text
workloadIdentityConfig:
  workloadPool: my-project.svc.id.goog
```

## Options / Props

### GKE minimum node pool requirements

Select the value for Production or Non-prod (test or demo). Non-prod installations are suitable for testing and demonstration but not sufficient for production traffic. The values are minimums; you can upsize the nodes now or in the future.

| Node pool name | Description | Minimum nodes | Production minimum machine type | Non-prod minimum machine type |
|---|---|---|---|---|
| `apigee-data` | A stateful node pool used for the Cassandra database. | 1 per zone (3 per region) | e2-standard-8 (8 vCPU, 32 GB memory) | e2-standard-4 (4 vCPU, 16 GB memory) |
| `apigee-runtime` | A stateless node pool used by the runtime message processor. | 1 per zone (3 per region) | e2-standard-8 (8 vCPU, 32 GB memory) | e2-standard-4 (4 vCPU, 16 GB memory) |

### Google Distributed Cloud on VMware minimum node pool requirements

| Node pool name | Description | Minimum nodes | Production minimum machine type | Non-prod minimum machine type |
|---|---|---|---|---|
| `apigee-data` | A stateful node pool used for the Cassandra database. | 1 per zone (3 per region) | e2-standard-8 (8 vCPU, 16 GB memory) | e2-standard-4 (4 vCPU, 16 GB memory) |
| `apigee-runtime` | A stateless node pool used by the runtime message processor. | 1 per zone (3 per region) | e2-standard-8 (8 vCPU, 16 GB memory) | e2-standard-4 (4 vCPU, 16 GB memory) |

### Google Distributed Cloud on bare metal, AKS, EKS and OpenShift minimum configuration

The same table appears for all four platforms.

| Configuration | Stateful node pool | Stateless node pool |
|---|---|---|
| Purpose | A stateful node pool used for the Cassandra database. | A stateless node pool used by the runtime message processor. |
| Label name | apigee-data | apigee-runtime |
| Number of nodes | 1 per zone (3 per region) | 1 per zone (3 per region) |
| CPU | 8 (Prod) 4 (Non-prod) | 8 (Prod) 4 (Non-prod) |
| RAM | 32 (Prod) 16 (Non-prod) | 32 (Prod) 16 (Non-prod) |
| Storage | dynamic | Managed with the ApigeeDeployment CRD |
| Minimum disk IOPS | 2000 IOPS with SAN or directly attached storage. NFS is not recommended even if it can support the required IOPS. | 2000 IOPS with SAN or directly attached storage. NFS is not recommended even if it can support the required IOPS. |
| Network bandwidth for each machine instance type | 1 Gbps | 1 Gbps |

### Per-platform steps

| Platform | Source steps |
|---|---|
| GKE | Use a GKE version supported for hybrid version 1.17.5; synchronize clocks with NTP; for private clusters add a firewall rule allowing port 9443 (GKE master to worker nodes and Apigee mutating webhooks; not needed for standard or public clusters); create a standard regional cluster (see Create a regional cluster with a multi-zone node pool); create the two node pools; optionally delete the `default` node pool; configure persistent SSD storage for Cassandra; enable Workload Identity Federation for GKE. |
| Google Distributed Cloud on VMware | Use a supported Google Distributed Cloud version; NTP; create basic clusters; create the two node pools; optionally delete the `default` node pool; configure persistent SSD storage for Cassandra. |
| Google Distributed Cloud on bare metal | Use a supported Google Distributed Cloud version; NTP; review the installation prerequisites overview and Creating clusters: overview; create basic clusters with at least two node pools. |
| AKS | Supported AKS version; NTP; create the cluster with the Azure CLI or Azure Portal and two node pools. |
| EKS | Supported EKS version; NTP; for Kubernetes 1.24 or newer install the Kubernetes CSI driver for Amazon EBS; create a user cluster and two node pools. |
| OpenShift | Supported OpenShift version; NTP; build the OpenShift cluster, install Apigee on your OpenShift user cluster, create two node pools; install and configure the `oc` CLI. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Adapted from the official docs: the source enables Workload Identity Federation for GKE on the cluster only after the two node pools are created and has no node pool step. The node pool update with `--workload-metadata=GKE_METADATA` is taken from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-gke (retrieved 2026-11-30); the GKE documentation says that existing node pools are not changed when Workload Identity Federation is enabled on a Standard cluster (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/workload-identity; `gcp-gke`).
- The `gke-gcloud-auth-plugin` prerequisite is from https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl (`gcp-gke`); the source does not mention it.
- Applies to Apigee hybrid v1.17 (steps refer to hybrid version 1.17.5). Supported platform versions are on [supported-platforms.md](./supported-platforms.md).
- Caution: Apigee does not support GKE Sandbox or gVisor for hybrid installations on GKE. Create a standard cluster instead of an Autopilot cluster: Apigee hybrid does not support Autopilot clusters, because Autopilot clusters do not support custom node pools. Apigee recommends a regional cluster rather than a zonal cluster.
- Persistent SSD only: "We do not support using local SSDs."
- The node pool names `apigee-data` and `apigee-runtime` are recognized by default; with other names, additional configuration is required later (see "Using the default nodeSelectors" in the official dedicated node pools page).
- You can create a dedicated cluster for Apigee hybrid or install it in a cluster running other workloads; the remainder of the instructions assume a dedicated cluster. If you share the cluster you need to upgrade and maintain it at the versions and features required in common.
- Apigee hybrid also offers a separate option to use Workload Identity Federation for GKE to authenticate service accounts; select the WIF for GKE templates when you configure your `overrides.yaml`. Enabling it on the cluster applies to all GKE installations.
- The `apigee-sc` StorageClass uses the in-tree provisioner `kubernetes.io/gce-pd`, as the source writes it. The GKE persistent disk CSI driver page (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/persistent-volumes/gce-pd-csi-driver; `gcp-gke`) says the in-tree `gcePersistentDisk` volume type is "migrated to the CSI driver in 1.22 and later" and its StorageClass examples use `provisioner: pd.csi.storage.gke.io`.
- Source inconsistency: the source's Google Distributed Cloud on VMware section creates the same `apigee-sc` StorageClass with `provisioner: kubernetes.io/gce-pd` and `type: pd-ssd`, which are Compute Engine persistent disk settings; the source names no other provisioner for VMware.
- Source inconsistency: the GKE node pool table gives e2-standard-8 as "8 vCPU, 32 GB memory", while the Google Distributed Cloud on VMware table gives e2-standard-8 as "8 vCPU, 16 GB memory".
- Omitted: the zonal-cluster (`--zone`) variants of the gcloud commands, the Windows `set` variables, the sample `kubectl get sc` and `describe sc` output, the GKE console screenshot note, and Console click-paths. Use the regional commands above, or replace `--region` with `--zone` as the source's zonal tabs do.
- Cluster creation, node pools and Google Distributed Cloud are covered in depth by `gcp-gke`; this page only lists the Apigee-specific requirements. Try the commands in a disposable project first, because clusters and node pools bill while they run.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-cluster (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [prerequisites.md](./prerequisites.md)
- [supported-platforms.md](./supported-platforms.md)
- [install-create-namespace.md](./install-create-namespace.md)
- Download the Helm charts (official): https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-download-charts
- Minimum cluster configurations (official): https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cluster-overview
