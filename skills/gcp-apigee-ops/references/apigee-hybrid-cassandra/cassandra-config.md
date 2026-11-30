---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cassandra-config
---

# Configure the Cassandra StorageClass (Apigee hybrid v1.17)

Apigee hybrid v1.17 stores Cassandra data on dynamically created persistent volumes and requires a StorageClass backed by a solid-state drive (SSD). This page creates a new SSD StorageClass and makes it the default class so that Cassandra uses it when it starts.

## Signature / Usage

### Check the current default StorageClass

```bash
kubectl get sc
```

```text
NAME                    PROVISIONER             RECLAIMPOLICY   VOLUMEBINDINGMODE      ALLOWVOLUMEEXPANSION   AGE
premium-rwo             pd.csi.storage.gke.io   Delete          WaitForFirstConsumer   true                   15h
standard                kubernetes.io/gce-pd    Delete          Immediate              true                   15h
standard-rwo (default)  pd.csi.storage.gke.io   Delete          WaitForFirstConsumer   true                   15h
```

```bash
kubectl describe sc standard-rwo
```

The source notes that the type of `standard-rwo` is `pd-balanced`.

### Create an SSD StorageClass

Save the following as `storageclass.yaml`. The name `apigee-sc` can be any name; the storage type is `pd-ssd`. The provisioner `pd.csi.storage.gke.io` and the `pd-ssd` type are GKE (Compute Engine persistent disk) settings; on other platforms, such as Google Distributed Cloud on VMware, create an SSD-backed StorageClass with the storage driver of your platform instead of applying this file.

```yaml
---
kind: StorageClass
apiVersion: storage.k8s.io/v1
metadata:
  name: "apigee-sc"
provisioner: pd.csi.storage.gke.io
parameters:
  type: pd-ssd
  replication-type: none
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
```

```bash
kubectl apply -f storageclass.yaml
```

### Change the default StorageClass

```bash
kubectl patch storageclass standard-rwo \
  -p '{"metadata": {"annotations":{"storageclass.kubernetes.io/is-default-class":"false"}}}'
```

```bash
kubectl patch storageclass apigee-sc \
  -p '{"metadata": {"annotations":{"storageclass.kubernetes.io/is-default-class":"true"}}}'
```

### Verify

```bash
kubectl get sc
```

```bash
kubectl describe sc apigee-sc
```

```bash
kubectl describe sc standard-rwo
```

The source shows `apigee-sc (default)` in the first output, `IsDefaultClass: Yes` for `apigee-sc` and `IsDefaultClass: No` for `standard-rwo`.

## Notes

- Applies to Apigee hybrid v1.17 (the provisioner and parameters shown are for Google Cloud / GKE persistent disks).
- Apigee requires SSD for Cassandra.
- These steps apply only to a new Cassandra installation. If a Cassandra cluster is already installed, you must decommission it to configure the StorageClass; changes to the StorageClass of an existing Cassandra cluster after installation are not supported.
- Destructive: decommissioning an existing cluster removes its data. Apigee recommends deploying hybrid in two or more regions so that one region can be decommissioned and re-installed while the secondary region preserves data; alternatively use a non-CSI hybrid backup to restore data in a single-region installation. Try the procedure in a disposable project first.
- The source also shows the sample outputs of `kubectl describe sc` before and after the change and the final `kubectl get sc` output; these are omitted here.
- Distance line: Kubernetes StorageClass behaviour is documented by Kubernetes; GKE cluster setup belongs to `gcp-gke`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cassandra-config (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [cassandra-production.md](./cassandra-production.md)
- [cassandra-backup-overview.md](./cassandra-backup-overview.md)
