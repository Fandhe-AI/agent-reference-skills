---
source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/virtual-machines
---

# Prepare storage, VM images and VM disks

Storage preparation for virtual machines on Google Distributed Cloud connected clusters that run VM Runtime on Google Distributed Cloud (VM Runtime on GDC): configure Symcloud Storage for VMs, create a Cloud Storage bucket for VM images with Workload Identity Federation, and create `VirtualMachineDisk` resources from an image or as empty disks. Creating the VMs themselves is on [virtual-machines.md](./virtual-machines.md).

## Signature / Usage

### Configure Symcloud Storage for virtual machines

Satisfy the prerequisites and enable Symcloud Storage on the target cluster as described in [storage.md](./storage.md) (release 1.14 or later, 3-machine zone). Enabling it **permanently erases the data on all unused local persistent volumes** and cannot be undone.

Verify that Symcloud Storage is up and running:

Adapted (not in the official docs): `-n robinio` is added, as in the verification command on the storage page.

```bash
kubectl describe robincluster -n robinio
```

Create the `robin-block-immediate` storage class (the `blocksize` parameter is mandatory and must be `512`):

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: robin-block-immediate
parameters:
  faultdomain: host
  replication: "3"
  blocksize:   "512"
provisioner: robin
reclaimPolicy: Delete
volumeBindingMode: Immediate
allowVolumeExpansion: true
```

Create the `robin-snapshotclass` volume snapshot class:

```yaml
apiVersion: snapshot.storage.k8s.io/v1
kind: VolumeSnapshotClass
metadata:
  name: robin-snapshotclass
  labels:
    app.kubernetes.io/instance: robin
    app.kubernetes.io/managed-by: robin.io
    app.kubernetes.io/name: robin
  annotations:
    snapshot.storage.kubernetes.io/is-default-class: "true"
driver: robin
deletionPolicy: Delete
```

Modify the `storageprofile` for `robin-block-immediate`.

Adapted (not in the official docs): the list markers `--` were replaced with `-` (the source writes `-- accessModes:` and `-- ReadWriteMany`, which YAML reads as plain text, not as a list), and `volumeMode: Block` is moved into the `claimPropertySets` item next to `accessModes`.

```yaml
apiVersion: cdi.kubevirt.io/v1beta1
kind: StorageProfile
metadata:
  name: robin-block-immediate
spec:
  claimPropertySets:
  - accessModes:
    - ReadWriteMany
    volumeMode: Block
```

### Create a Cloud Storage bucket for VM images

Create the bucket (see Create buckets in the Cloud Storage documentation), then create a Kubernetes ServiceAccount in the VM's namespace:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export VM_NAMESPACE=NAMESPACE
export KUBERNETES_SERVICEACCOUNT=KUBERNETES_SERVICEACCOUNT
kubectl create serviceaccount "${KUBERNETES_SERVICEACCOUNT}" -n "${VM_NAMESPACE}"
```

Find the cluster's workload identity pool and identity provider:

```bash
gcloud container fleet memberships describe MEMBERSHIP_ID \
    --project=FLEET_PROJECT_ID \
    --format="table(authority.identityProvider,authority.workloadIdentityPool,name)"
```

Restrict access to this cluster with an IAM condition file. Set `IDENTITY_PROVIDER` to the cluster's identity provider and write the condition file.

Adapted (not in the official docs): `IDENTITY_PROVIDER` is set from `authority.identityProvider` of the same `memberships describe` command and checked for an empty value before the heredoc runs (the source sets it nowhere); the `> ` shell-prompt prefixes on the `expression:` and `EOF` lines were removed (the source leaves them inside the heredoc, which would write `> ` into the YAML file).

```bash
export IDENTITY_PROVIDER="$(gcloud container fleet memberships describe MEMBERSHIP_ID \
    --project=FLEET_PROJECT_ID \
    --format="value(authority.identityProvider)")"
: "${IDENTITY_PROVIDER:?IDENTITY_PROVIDER is empty}" &&
cat <<EOF > iam_condition.yaml
expression: request.auth.claims.google.providerId == '$IDENTITY_PROVIDER'
title: allow_only_this_cluster
EOF
```

Grant `roles/storage.objectViewer` on the bucket to the Kubernetes ServiceAccount with that condition file.

Adapted (not in the official docs): the `--condition="IAM_CONDITION"` line was removed because the gcloud help marks `--condition` and `--condition-from-file` as mutually exclusive, and `--condition-from-file` reads the `iam_condition.yaml` written above (as in the source's second binding command). Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export BUCKET_PROJECT_ID=BUCKET_PROJECT_ID
export FLEET_PROJECT_NUMBER=FLEET_PROJECT_NUMBER
export KUBERNETES_SERVICEACCOUNT=KUBERNETES_SERVICEACCOUNT
export VM_NAMESPACE=NAMESPACE
export WI_POOL=WORKLOAD_IDENTITY_POOL
gcloud storage buckets add-iam-policy-binding "gs://${BUCKET_PROJECT_ID}-vm-images" \
   --member="principal://iam.googleapis.com/projects/${FLEET_PROJECT_NUMBER}/locations/global/workloadIdentityPools/${WI_POOL}/subject/ns/${VM_NAMESPACE}/sa/${KUBERNETES_SERVICEACCOUNT}" \
   --role="roles/storage.objectViewer" \
   --project="${BUCKET_PROJECT_ID}" \
   --condition-from-file="iam_condition.yaml"
```

### Create a virtual machine disk from an image in Cloud Storage

Adapted (not in the official docs): the source indents every line of this manifest by one space; the indentation is removed, and the shell variable `${BUCKET_PROJECT_ID}` in `url` is written as the placeholder `BUCKET_PROJECT_ID` (`kubectl apply -f` does not expand shell variables in a manifest).

```yaml
apiVersion: vm.cluster.gke.io/v1
kind: VirtualMachineDisk
metadata:
  name: DISK_NAME
  namespace: NAMESPACE
spec:
  source:
    gcs:
      url: gs://BUCKET_PROJECT_ID-vm-images/IMAGE_FILE_PATH
      serviceAccount: KUBERNETES_SERVICEACCOUNT
  size: DISK_SIZE
  storageClassName: robin-block-immediate
```

For `http`, `https`, `S3` or an image registry, use `url` and an optional `secretRef`:

```text
source:
    http/s3/registry:
       url:
       secretRef: "SECRET_NAME" # optional
```

### Create an empty disk

Adapted (not in the official docs): the source indents every line of this manifest by one space; the indentation is removed.

```yaml
apiVersion: vm.cluster.gke.io/v1
kind: VirtualMachineDisk
metadata:
  name: DISK_NAME
  namespace: NAMESPACE
spec:
  size: DISK_SIZE
  storageClassName: robin-block-immediate
```

## Options / Props

| Placeholder | Meaning |
|---|---|
| `MEMBERSHIP_ID` | The cluster's fleet membership name, typically the cluster name. |
| `FLEET_PROJECT_ID` | The ID of the fleet host Google Cloud project. |
| `FLEET_PROJECT_NUMBER` | The project number of the fleet host project. |
| `WORKLOAD_IDENTITY_POOL` | The pool name, in the format `FLEET_PROJECT_ID.svc.id.goog`. |
| `BUCKET_PROJECT_ID` | The ID of the Google Cloud project that hosts the bucket. |
| `IMAGE_FILE_PATH` | Full path and name of the image file (Console: **Copy gsutil URI**). |
| `DISK_SIZE` | Target size; must be larger than the image's `virtual-size`, read with `qemu-img info`. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Symcloud Storage is a third-party solution integrated into the Distributed Cloud connected software since release 1.14; its updates are included in Distributed Cloud connected software updates. Cluster-level storage details: [storage.md](./storage.md).
- If you've configured artifact caching on the cluster (Preview), you can create a disk from a locally cached virtual disk image; see the artifact-caching source below.
- If `storageClassName` is omitted, the default in the `VMRuntime` resource is used. For an empty disk the source describes `DISK_SIZE` in gibibytes.
- Without IAM conditions, every cluster in the fleet that has the same Kubernetes ServiceAccount in the same namespace can read the bucket (identity sameness risk). The source recommends the fleet Workload Identity Federation best practices and also describes a legacy method that uses a secret generated from a Google service account's active key.
- Adapted from the official docs: this page writes `kubectl describe robincluster` without a namespace; the command above adds `-n robinio` as the storage page (https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/storage, retrieved 2026-12-24) writes it (`kubectl describe robinclusters -n robinio`). The source's sample output of `kubectl describe robincluster` shows `Namespace:` empty for the `RobinCluster` named `robin`; kubectl ignores `-n` for a resource that is not namespaced, so the added `-n robinio` does not change the result.
- Corrected from the official docs: the StorageProfile block is quoted as `-- accessModes:` / `-- ReadWriteMany` with `volumeMode: Block` at the level of `claimPropertySets` (directly under `spec`); in the CDI `StorageProfile` API (`cdi.kubevirt.io/v1beta1`) `volumeMode` belongs to each `claimPropertySets` item together with `accessModes`, and `spec` has no `volumeMode`; the IAM binding example is quoted as using both `--condition="IAM_CONDITION"` and `--condition-from-file="IAM_CONDITION_FILE"`; the heredoc example is quoted as `> expression: ...` and `> EOF`.
- Corrected from the official docs: the source grants the role (with an optional `IAM_CONDITION_FILE`) before the section that writes `iam_condition.yaml`, and its heredoc expands `$IDENTITY_PROVIDER` although no step sets that variable (the `memberships describe` command only prints `authority.identityProvider`). The steps above set `IDENTITY_PROVIDER`, stop if it is empty, write `iam_condition.yaml`, and then grant the role with `--condition-from-file="iam_condition.yaml"`, as the source's second binding command in the IAM-conditions section does.
- Corrected from the official docs: the `VirtualMachineDisk` manifest writes `url: gs://${BUCKET_PROJECT_ID}-vm-images/IMAGE_FILE_PATH`; `kubectl apply -f` does not expand shell variables in a manifest file, so the example writes the placeholder `BUCKET_PROJECT_ID`, as the Windows page writes `gs://BUCKET_PROJECT_ID-vm-images/windows.iso` (see [virtual-machines-windows-access.md](./virtual-machines-windows-access.md)).
- The expected output of `kubectl describe robincluster -n robinio` shows `Phase: Ready`. The source also shows the Console steps; its second IAM-condition `gcloud` command is merged into the binding step above.
- Distance lines: GKE fleet membership and Workload Identity Federation are covered by `gcp-gke` and `gcp-foundation`; Cloud Storage buckets and IAM bindings by `gcp-storage`.
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/virtual-machines (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/artifact-caching (artifact caching; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the two `VirtualMachineDisk` manifests (from a Cloud Storage image, and empty) are indented by one space on every line in the source; the indentation is removed.

## Related

- [virtual-machines.md](./virtual-machines.md)
- [storage.md](./storage.md)
- [compute-configurations.md](./compute-configurations.md)
