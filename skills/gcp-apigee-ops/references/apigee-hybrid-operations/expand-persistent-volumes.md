---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/expand-persistent-volumes
---

# Expand Cassandra persistent volumes

This page applies to Apigee hybrid v1.17. The persistent volume size of the `cassandra` component is defined at installation and initial configuration; this initial size is immutable. New nodes use the same initial persistent volume size. You can increase existing persistent volumes by changing the PersistentVolumeClaim; this procedure also lets new nodes use the larger size.

## Signature / Usage

### Check the storage class

`STORAGE_CLASS_NAME` is the StorageClass of the Cassandra PVCs (the `STORAGECLASS` column of `kubectl get pvc -n APIGEE_NAMESPACE`; `apigee-sc` if you created it as in install-create-cluster.md). Expansion needs `"allowVolumeExpansion": true` in the output.

Adapted (not in the official docs): the command read the StorageClass `standard` and only its `provisioner`; it now reads the class used by the Cassandra PVCs, also shows `allowVolumeExpansion`, and drops `-n` (a StorageClass is not namespaced).

```bash
kubectl get sc STORAGE_CLASS_NAME -o json | grep -E 'provisioner|allowVolumeExpansion'
```

### Expand the volumes

Update the volume size, then check the capacity:

```bash
kubectl -n APIGEE_NAMESPACE edit pvc
```

```bash
kubectl get pvc -n APIGEE_NAMESPACE
```

Back up, delete (orphaning the pods) and recreate the statefulset with the new storage size:

```bash
kubectl -n APIGEE_NAMESPACE get sts apigee-cassandra-default -o yaml > apigee-cassandra-default.yaml
```

```bash
kubectl -n APIGEE_NAMESPACE delete sts --cascade=orphan apigee-cassandra-default
```

```bash
kubectl get sts -n APIGEE_NAMESPACE
```

In `apigee-cassandra-default.yaml`, set the new storage size (it must match the size you apply in your `overrides.yaml`). Because the StatefulSet is re-created from this exported file, also remove the fields that the API server set on the old object (`metadata.resourceVersion`, `metadata.uid`, `metadata.creationTimestamp`, `metadata.managedFields` and the `status` section) before you apply it:

```text
resources:
   requests:
     storage: 500Gi
```

```bash
kubectl apply -f apigee-cassandra-default.yaml
```

```bash
kubectl get sts -n APIGEE_NAMESPACE
```

### Update the overrides file and apply it

```yaml
cassandra:
  storage:
    storageSize: 500Gi
```

Run the `helm` command from your `APIGEE_HELM_CHARTS_HOME` directory (the directory where you downloaded the Apigee Helm charts), because the chart path `apigee-datastore/` is relative.

```bash
helm upgrade datastore apigee-datastore/ \
--namespace APIGEE_NAMESPACE \
--atomic \
-f OVERRIDES_FILE.yaml
```

### Verify the new size

Adapted (not in the official docs): the statefulset name was `apigee-cassandra`, but every earlier step names it `apigee-cassandra-default`.

```bash
kubectl get sts -n APIGEE_NAMESPACE apigee-cassandra-default -o yaml |grep storage
```

```bash
kubectl exec -n APIGEE_NAMESPACE -it apigee-cassandra-default-0 -- df -h|grep "/opt/apigee/data"
```

## Options / Props

| Item | Description |
|------|-------------|
| Storage class (`STORAGE_CLASS_NAME`) | The StorageClass of the Cassandra PVCs. Must support PersistentVolume expansion (see the Allow Volume Expansion list in the Kubernetes documentation); the `apigee-sc` class from install-create-cluster.md sets `allowVolumeExpansion: true`. The `provisioner` output (for example `kubernetes.io/gce-pd`) identifies the storage class type. |
| `cassandra.storage.storageSize` | New volume size in the overrides file (example `500Gi`); the source links to `cassandra.storage.capacity` in the configuration property reference for details. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/expand-persistent-volumes (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the storage class check read `kubectl -n APIGEE_NAMESPACE get sc standard -o json | grep 'provisioner'`; the install step of v1.17 (install-create-cluster.md) creates the class `apigee-sc` and makes it the default, so the class name is now a placeholder.
- Removing server-set fields before re-applying is not in the source. The GKE documentation lists `status`, `resourceVersion`, `uid`, `creationTimestamp` and `managedFields` among the fields to strip from exported objects before reapplying them (https://docs.cloud.google.com/kubernetes-engine/docs/deprecations/policy-controller, retrieved 2026-11-16; `gcp-gke`).
- Corrected from the official docs: the verification command read `kubectl get sts -n APIGEE_NAMESPACE apigee-cassandra -o yaml |grep storage`.
- This process only applies to Kubernetes storage classes that support PersistentVolume expansion. `gce-pd` is an abbreviation for the gcePersistentDisk storage class.
- Deleting the statefulset with `--cascade=orphan` removes the StatefulSet object and keeps its pods; back up the configuration first as shown, and try the procedure in a disposable cluster first. The source shows the expected `No resources found in apigee namespace.` output for the delete check and `apigee-cassandra-default   3/3` after recreation.
- `kubectl edit pvc` edits the PVCs in the namespace; the source's sample output shows three PVCs `cassandra-data-apigee-cassandra-default-0` to `-2` at `500Gi`.
- If `helm upgrade` fails with `Error: UPGRADE FAILED: "datastore" has no deployed releases`, replace `upgrade` with `install` and try again.
- Source inconsistency: the overrides example uses `cassandra.storage.storageSize`, while the property link points to `cassandra.storage.capacity`.
- The `text` block for the statefulset fragment keeps the relative indentation of the source.
- Distance: Cassandra backup and scaling are separate hybrid pages; Kubernetes storage classes are documented by Kubernetes and your platform (`gcp-gke` for GKE).

## Related

- [scale-and-autoscale.md](./scale-and-autoscale.md)
- [decommission-org.md](./decommission-org.md)
