---
source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/storage
---

# Configure storage for Distributed Cloud connected clusters

Google Distributed Cloud connected nodes don't expose their local storage directly to workloads. Rakuten Symcloud Storage, a third-party local storage abstraction layer (the supported and managed CSI solution) runs on each node and makes local storage available to workloads on all nodes in the cluster. This page covers enabling Symcloud Storage, its storage classes, volume examples, local storage schemas, the default static local PersistentVolumes, and troubleshooting. The source page states that the release ships with and supports Symcloud Storage 6.1.2-59; no other version is supported in that release (see Notes). VM-specific storage setup (`robin-block-immediate`, `VirtualMachineDisk`) is on [virtual-machines-disks-images.md](./virtual-machines-disks-images.md).

## Signature / Usage

### Enable Symcloud Storage

Since Distributed Cloud connected 1.14, Symcloud Storage is integrated into the connected software: you don't obtain a license or manage secrets yourself, and Distributed Cloud connected installs the license automatically. Prerequisites: upgrade the target cluster to release 1.14 or later, configure logging and monitoring for the project, and configure Distributed Cloud networking so Pods can reach the Google Cloud data center.

**Read before you enable it.** Enabling Symcloud Storage:

- is possible only on a 3-machine zone;
- takes over and **wipes all unused local persistent volumes** on each node;
- **cannot be undone**: to revert to local persistent volume storage you must delete and recreate the cluster.

On a cluster that already has a Symcloud Storage installation, migrating to the integration keeps the existing configuration and volumes.

Creating or modifying a cluster requires the Edge Container Admin role (`roles/edgecontainer.admin`) in your Google Cloud project.

For a new cluster, use one of these options:

- Console: when ordering hardware or creating or editing a 3-machine zone before turnup begins, select **Create a cluster for this zone**, then **Enable Robin CNS** in **Cluster details**.
- gcloud CLI: `gcloud alpha edge-cloud container clusters create` with the `--enable-robin-cns` flag.
- API: set `systemAddonsConfig.robinCloudNativeStorage.enable` to `true`.

For an existing cluster, use `gcloud alpha edge-cloud container clusters update` with `--enable-robin-cns`, or the API by setting `systemAddonsConfig.robinCloudNativeStorage.enable` to `true` and including it in `updateMask`.

Adapted (not in the official docs): reduced from the update command on the clusters page (https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/clusters) to the flag, with the `alpha` track that the flag requires.

```bash
gcloud alpha edge-cloud container clusters update CLUSTER_ID \
    --project=PROJECT_ID \
    --location=REGION \
    --enable-robin-cns
```

The command prompts you to confirm before proceeding. The default is no, so passing `--quiet` cancels the update.

If Symcloud Storage was previously enabled from Google Cloud Marketplace, the cluster is switched to the integrated license: it stops reporting usage to Cloud Marketplace and Symcloud Storage is billed as part of the Distributed Cloud connected order. The switch does not cancel your Cloud Marketplace subscription; before you switch, contact your Google account team to confirm that your order includes Symcloud Storage.

Verify the `RobinCluster` service and Symcloud Storage nodes:

```bash
kubectl describe robinclusters -n robinio
```

In the command output, verify that `Phase` is `Ready`.

Set a Symcloud Storage class as the default (`STORAGE_CLASS` is one of the classes in the table below):

```bash
kubectl patch storageclass STORAGE_CLASS -p '{"metadata": {"annotations":{"storageclass.kubernetes.io/is-default-class":"true"}}}'
```

### The `robin-repl-3` storage class

An RWO storage class with three replicas that span multiple Distributed Cloud nodes:

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
    name: robin-repl-3
    labels:
        app.kubernetes.io/instance: robin
        app.kubernetes.io/managed-by: robin.io
        app.kubernetes.io/name: robin
provisioner: robin
reclaimPolicy: Delete
allowVolumeExpansion: true
volumeBindingMode: WaitForFirstConsumer
parameters:
    replication: "3"
    faultdomain: host
```

### Volumes for workloads

Replace `STORAGE_CLASS` with one of the Symcloud Storage classes. An `ext4` RWO volume in file system mode:

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: rwo-fs-pvc
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 10Gi
  storageClassName: STORAGE_CLASS
```

An RWO volume in block mode:

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: rwo-block-pvc
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 10Gi
  storageClassName: STORAGE_CLASS
  volumeMode: Block
```

Change an existing volume's configuration with annotations (an `xfs` volume; `robin.io/compression: LZ4` gives an LZ4 compressed volume):

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: rwo-xfs-pvc
  annotations:
    robin.io/fstype: xfs
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 10Gi
  storageClassName: STORAGE_CLASS
```

### Reference a storage class in a StatefulSet

Uses the pre-configured `robin-repl-3` class (volumes replicated across three worker nodes), a Headless Service matching `serviceName`, and Pod anti-affinity so Pods land on separate nodes:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: nginx
  labels:
    app: nginx
spec:
  ports:
  - port: 80
    name: web
  clusterIP: None
  selector:
    app: nginx
---
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: web
spec:
  serviceName: "nginx"
  replicas: 2
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      affinity:
        podAntiAffinity:
          requiredDuringSchedulingIgnoredDuringExecution:
          - labelSelector:
              matchExpressions:
              - key: app
                operator: In
                values:
                - nginx
            topologyKey: "kubernetes.io/hostname"
      containers:
      - name: nginx
        image: registry.k8s.io/nginx-slim:0.8
        volumeMounts:
        - name: www
          mountPath: /usr/share/nginx/html
  volumeClaimTemplates: # Reference the storage class in this specification
  - metadata:
      name: www
    spec:
      accessModes: [ "ReadWriteOnce" ]
      resources:
        requests:
          storage: 10Gi # Symcloud Storage classes support dynamic volume expansion if more storage is needed
      storageClassName: robin-repl-3 # References the Symcloud storage class
```

### Troubleshoot pending claims and failed attachments

Check the `volumeBindingMode` first: pre-configured classes use `WaitForFirstConsumer`, so claims stay `Pending` until the Pod is scheduled. Otherwise verify the control plane (`Phase` is `Ready`):

```bash
kubectl describe robinclusters -n robinio
```

Verify that all node-level storage daemon Pods are `Running` (a workload scheduled on a node with a failing daemon hangs on volume attachment regardless of the `RobinCluster` status):

```bash
kubectl get pods -n robinio
```

## Options / Props

### Symcloud Storage classes

| Class | Mode | Binding | Notes |
|---|---|---|---|
| `robin` | RWO, single replica | `WaitForFirstConsumer` | `reclaimPolicy: Delete`, `allowVolumeExpansion: true`. Can lose data on node failure. |
| `robin-immediate` | Same as `robin` | `Immediate` | Persistent volume is created immediately after the claim. Can lose data on node failure. |
| `robin-repl-3` | RWO, three replicas across nodes | `WaitForFirstConsumer` | `replication: "3"`, `faultdomain: host`. |

`robin-rwx` and custom-configured RWX file system mode volumes are not supported.

### Default local storage schemas

| Schema | Partitions |
|---|---|
| `default_control_plane_node` | A 100GB local volume partition in file system mode; a persistent volume partition in block mode that occupies the remaining free disk space. |
| `default_worker_node` | A 410GB persistent volume partition in block mode. |

### Default static local PersistentVolumes

| Name | Description |
|---|---|
| `anthos-system` (97GiB) | Pre-provisioned static local volume storage class in file system mode. |
| `local-shared` (97GiB) | Pre-provisioned static local volume storage class in file system mode. |
| `local-disks` | Pre-provisioned static local volume storage class in file system mode, on single-node deployments for customer workload storage; backed by dedicated physical partitions and not logically overcommitted. |
| `local-block` | Unbound raw block device partition reserved for workload storage and Symcloud Storage volumes; sized to the remaining disk space after system partitions (typically control plane nodes reserve 200 GiB: 100 GiB system and 100 GiB etcd; worker nodes reserve 100 GiB for the system partition). Layout and boundaries are fixed and immutable. |

### Local storage schema partition properties

| Property | Values |
|---|---|
| Size | A size in binary bytes, or all remaining space on the local disk. |
| Type | A Kubernetes persistent volume (PV) or a Linux local volume on the local disk. |
| Mode | Block volume or file system volume. PV partitions use storage class `local-block` or `local-disks` respectively; local volume partitions can specify bind and mount points. |

## Notes

- Warning (source): the single-replica classes `robin` and `robin-immediate` do not provide redundancy in case of node failure and can result in loss of data; the source strongly recommends a class with at least three replicas.
- Symcloud Storage is a third-party solution integrated into the Distributed Cloud connected software since release 1.14; its updates are included in Distributed Cloud connected software updates. On releases before 1.14 it was a Cloud Marketplace add-on with a license you applied yourself; upgrade to 1.14 or later to use the integration.
- Source inconsistency: the storage page says the release ships Symcloud Storage 6.1.2-59, while the release notes entry for patch release 1.14.1 (2026-12-18) says Symcloud Storage was updated to 6.1.2-81 (https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/release-notes, retrieved 2026-12-24).
- High availability requires a cluster with three or more Distributed Cloud connected nodes. Replicas live on worker nodes: removing a node makes the volume data stored on it unavailable. When tearing down the whole cluster, remove workloads and their Symcloud Storage persistent volumes first; when removing specific nodes, migrate the data off those nodes first (the source links Evacuating volumes from a disk).
- Local storage schemas: to create one, request it from Google Support with the size, type, mode and optional mount and bind points of each partition; Google tests and creates it. A schema can't be modified after it is applied: request deletion and then a replacement. Apply with `--control-plane-node-storage-schema` when creating the cluster or `--node-storage-schema` when creating a node pool.
- Don't use `local-shared` PVs for production workloads: they share the system disk (about 105 GB, mounted at `/dev/mapper/shared_lpvs_encrypted`) with `anthos-system`, which are logically overcommitted. If it runs out of space, Google-managed platform services and monitoring Pods crash, the node enters a hard `DiskPressure` state and Kubernetes evicts all Pods from the node. Use Symcloud Storage classes for production.
- The Symcloud Storage CLI client is a `robincli` Deployment built from the `RobinCluster` image path; its login credentials come from the `default-admin-user` secret in the `robinio` namespace (randomized password). The source also shows that Deployment and the commands that print the admin username and password (decoded from the secret); they are not reproduced here. Also omitted: the `StorageClass` blocks for `robin` and `robin-immediate`, and the LZ4 compression PVC example (annotation `robin.io/compression: LZ4`). If the `RobinCluster` is not `Ready` or a storage daemon Pod is not `Running`, the source says to contact Google Support with the outputs of the troubleshooting commands.
- Source inconsistency: this page describes `robinclusters -n robinio`, while the virtual-machines page writes `kubectl describe robincluster` without a namespace; virtual-machines-disks-images.md uses this page's form.
- Adapted from the official docs: the `gcloud alpha edge-cloud container clusters update` example reduces the update command with all flags on the clusters page to `--enable-robin-cns` (with `CLUSTER_ID`, `--project` and `--location`) and adds the `alpha` track.
- Distance lines: Cloud Storage, Filestore and Backup and DR are covered by `gcp-storage`; the GKE side by `gcp-gke`; networking by `gcp-networking`.
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/storage (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/clusters (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/release-notes (release notes; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [virtual-machines-disks-images.md](./virtual-machines-disks-images.md)
- [compute-configurations.md](./compute-configurations.md)
- [services.md](./services.md)
