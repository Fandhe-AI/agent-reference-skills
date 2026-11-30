---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cassandra-production
---

# Configure Cassandra for production (Apigee hybrid v1.17)

Required and recommended Cassandra settings for an Apigee hybrid v1.17 production installation: three availability zones, per-pod storage, CPU, memory and heap settings, SSD StorageClass, and a daily backup schedule.

## Signature / Usage

Run the `helm` commands on this page from your Helm charts directory (`APIGEE_HELM_CHARTS_HOME`, set when you downloaded the charts; see the `apigee-hybrid-install-config` category), because the chart paths such as `apigee-datastore/` are relative to it.

### Storage and heap settings

Add the following to your overrides file and apply it. All Cassandra storage settings in the overrides file are per pod.

```text
cassandra:
  ...
  replicaCount: 3
  storage:
    storageclass: your-preferred-ssd-storage #If not using default storage for your cluster
    capacity: 500Gi
  resources:
    requests:
      cpu: 7
      memory: 15Gi
  maxHeapSize: 8192M
  heapNewSize: 1200M
```

The source names the size key both `cassandra.storage.storageSize` (in its recommendations) and `capacity` (in this example); the cassandra-csi-backup-restore page documents `cassandra.storage.capacity`. Check the configuration property reference for your version before you set it.

Adapted (not in the official docs): the namespace is the `NAMESPACE` placeholder instead of the literal `apigee`, as in the checks of this procedure.

```bash
helm upgrade datastore apigee-datastore/ \
--namespace NAMESPACE \
--atomic \
-f OVERRIDES_FILE.yaml
```

### Check the current settings

```bash
kubectl get storageclass
```

```bash
kubectl get pvc -n NAMESPACE cassandra-data-apigee-cassandra-default-0 -o=jsonpath="{['.spec.storageClassName', '.metadata.annotations.volume\.beta\.kubernetes\.io/storage-class']}"
```

```bash
kubectl get pvc -n NAMESPACE cassandra-data-apigee-cassandra-default-0 -o=jsonpath='{.spec.resources.requests.storage}'
```

```bash
kubectl get pods -n NAMESPACE apigee-cassandra-default-0 -o=jsonpath='{.spec.containers[].resources.requests.cpu}'
```

```bash
kubectl get pods -n NAMESPACE apigee-cassandra-default-0 -o=jsonpath='{.spec.containers[].resources.requests.memory}'
```

```bash
kubectl get sts -n NAMESPACE apigee-cassandra-default -o=jsonpath='{.spec.template.spec.containers[].env[?(@.name=="MAX_HEAP_SIZE")]}'
```

```bash
kubectl get sts -n NAMESPACE apigee-cassandra-default -o=jsonpath='{.spec.template.spec.containers[].env[?(@.name=="HEAP_NEWSIZE")]}'
```

## Options / Props

| Property | Recommendation | Description |
|---|---|---|
| `replicaCount` | must be a multiple of `3` | Estimate proxy traffic, load test and predict CPU utilization. Can differ per region and can be expanded later in the overrides file. |
| `storageclass` | must be an SSD StorageClass (production) | Set only if the cluster default is not SSD. Cannot be changed once the cluster and StorageClass are created. |
| `storage.capacity` (the source also writes `storageSize`) | at least `500Gi` | The source gives the default of `cassandra.storage.storageSize` as `10Gi`, which is insufficient for production. |
| `cassandra.resources.requests.cpu` | at least 7 CPUs per pod | Consider traffic volume and the CPU / memory demands of your proxies. |
| `cassandra.resources.requests.memory` | at least `15Gi` per pod | Gibibytes. |
| `maxHeapSize` | `8192M` | Maximum memory heap for Cassandra processes; specified in megabytes, not mebibytes. |
| `heapNewSize` | `1200M` | Amount by which memory is increased; megabytes. Consult your Kubernetes platform provider for optimal heap sizes. |

## Notes

- Applies to Apigee hybrid v1.17.
- High availability: Cassandra needs three availability zones in production. If one zone goes down, the remaining zones keep responding; if two or more zones go down, Cassandra cannot respond until at least two zones are online. Apigee recommends bringing zones back online within three hours to minimize the risk of missing data updates.
- Adapted from the official docs: the source applies the chart with `--namespace apigee` while its checks use the `NAMESPACE` placeholder; the apply step uses `NAMESPACE` too.
- If you see `Error: UPGRADE FAILED: "datastore" has no deployed releases`, replace `upgrade` with `install` and run the command again.
- SSD: the hybrid runtime only supports dynamically created persistent volumes for Cassandra; local SSD drives are not supported. Persistent volumes provisioned on network-attached storage (NAS) systems should not be used. See cassandra-config.md to change the default StorageClass.
- Recommended: configure a daily backup schedule. In the event of a multi-regional Cassandra issue after a misconfiguration, Google will not be able to restore the runtime data, which results in permanent data loss. Monitor backup sizes and frequency and get notified when the backup pipeline fails.
- Recommended: follow the minimal cluster configuration for Cassandra, and treat all customer-facing environments, including "non-prod" ones, as production (same `replicaCount` and region disaster recovery principles).
- Source inconsistency: the source's section is titled `storageSize` and its note refers to `cassandra.storage.storageSize` (default `10Gi`), but its example overrides block sets `capacity: 500Gi` under `cassandra.storage`. Check the Configuration property reference for the exact key.
- Distance line: GKE node pools and cluster setup are in `gcp-gke`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cassandra-production (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [cassandra-config.md](./cassandra-config.md)
- [cassandra-scaling.md](./cassandra-scaling.md)
- [cassandra-backup-overview.md](./cassandra-backup-overview.md)
