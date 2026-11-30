---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cassandra-scaling
---

# Scale Cassandra (Apigee hybrid v1.17)

How to scale Cassandra horizontally (`cassandra.replicaCount`), vertically (new node pool, more CPU and memory), and how to scale the ring down in Apigee hybrid v1.17.

## Signature / Usage

Run the `helm` commands on this page from your Helm charts directory (`APIGEE_HELM_CHARTS_HOME`, set when you downloaded the charts; see the `apigee-hybrid-install-config` category), because the chart paths such as `apigee-datastore/` are relative to it.

### Scale horizontally

Ensure the `apigee-data` node pool has capacity, set `cassandra.replicaCount` (a multiple of `3`) in the overrides file, and apply:

```bash
helm upgrade datastore apigee-datastore/ \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f OVERRIDES_FILE.yaml
```

### Scale vertically (new node pool)

After adding a new node pool following your platform's instructions, verify it:

```bash
kubectl get nodes -l NODE_POOL_LABEL_NAME=NODE_POOL_LABEL_VALUE
```

Point Cassandra at the new node pool and raise the resources in the overrides file (for GKE; on other platforms adjust `apigeeData.key`):

```yaml
nodeSelector:
  requiredForScheduling: true
  apigeeData:
    key: "NODE_POOL_LABEL_NAME"
    value: "NODE_POOL_LABEL_VALUE"

cassandra:
  resources:
    requests:
      cpu: NODE_POOL_CPU_NUMBER
      memory: NODE_POOL_MEMORY_SIZE
```

Apply with the same `helm upgrade datastore apigee-datastore/ --namespace APIGEE_NAMESPACE --atomic -f OVERRIDES_FILE.yaml` command; the Cassandra pods then roll over to the new node pool.

### Scale down

Verify that all pods and nodes are healthy:

```bash
kubectl get pods -n APIGEE_NAMESPACE -l app=apigee-cassandra
```

Adapted (not in the official docs): `--` added before the command and the JMX credentials passed, as in the source's later `nodetool status` check.

```bash
kubectl -n APIGEE_NAMESPACE exec -it apigee-cassandra-default-0 -- nodetool -u JMX_USER -pw JMX_PASSWORD status
```

Set the new count (for example from 9 to 6):

```yaml
cassandra:
  replicaCount: 6 #
```

Apply the change:

```bash
helm upgrade datastore apigee-datastore/ \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f OVERRIDES_FILE.yaml
```

Verify the remaining nodes and that `cassandra.replicaCount` equals the number of nodes that `nodetool status` returns:

```bash
kubectl get pods -n APIGEE_NAMESPACE -l app=apigee-cassandra
```

```bash
kubectl exec apigee-cassandra-default-0 -n APIGEE_NAMESPACE -- nodetool -u JMX_USER -pw JMX_PASSWORD status
```

Verify the PersistentVolumeClaims of the remaining nodes:

```bash
kubectl get pvc -n APIGEE_NAMESPACE
```

After scaling from 9 to 6, `cassandra-data-apigee-cassandra-default-8`, `cassandra-data-apigee-cassandra-default-7` and `cassandra-data-apigee-cassandra-default-6` should no longer appear.

## Notes

- Applies to Apigee hybrid v1.17.
- Corrected from the official docs: the first health check is written `kubectl -n APIGEE_NAMESPACE exec -it apigee-cassandra-default-0 nodetool status`; current `kubectl` rejects a command without `--` ("exec [POD] [COMMAND] is not supported anymore. Use exec [POD] -- [COMMAND] instead", kubectl v1.33), so it uses the form of the source's later check, `-- nodetool -u JMX_USER -pw JMX_PASSWORD status`.
- Horizontal: `replicaCount` must be a multiple of `3`; the default replication factor of all keyspaces is three, so scale replicas by a factor of three. Estimate proxy traffic, load test, and note that `replicaCount` can differ per region.
- If you see `Error: UPGRADE FAILED: "datastore" has no deployed releases`, replace `upgrade` with `install` and run the command again.
- Vertical: for production create at least two node pools, one stateful (Cassandra) and one stateless (runtime). The source recommends starting the Cassandra node pool with 8 CPU cores and 30 GB of memory; once the node pool is provisioned, these settings cannot be changed.
- Destructive (CAUTION in the source): "Scaling down cassandra clusters is more invasive than scaling up. Please proceed with caution when scaling down". If any node other than the nodes to be decommissioned is unhealthy, do not proceed; always scale by a factor of three nodes. The general process ends with deleting the persistent volume claim or volume, depending on your cluster configuration. Try it in a disposable project first.
- After scaling down, remaining Cassandra nodes should be no more than 75% full. Example from the source: 6 nodes about 50% full cannot go to 3 nodes; 9 nodes about 50% full can go to 6.
- The source also shows sample outputs for the pod, `nodetool status` and PVC listings; omitted here.
- Corrected from the official docs: the source lists `cassandra-data-apigee-cassandra-8`, `-7` and `-6` as the PVCs that should no longer appear, but its own `kubectl get pvc` output names them `cassandra-data-apigee-cassandra-default-N`; the names include `default` here.
- Pass the JMX password to `nodetool` as the source writes it (`-pw JMX_PASSWORD`); the source does not describe how to protect it.
- Distance line: GKE production cluster requirements and node pools are in `gcp-gke`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cassandra-scaling (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [cassandra-production.md](./cassandra-production.md)
- [cassandra-external.md](./cassandra-external.md)
