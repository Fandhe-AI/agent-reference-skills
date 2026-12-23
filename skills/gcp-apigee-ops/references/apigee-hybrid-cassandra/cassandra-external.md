---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cassandra-external
---

# Use an external Cassandra datastore (Apigee hybrid v1.17)

External datastore mode connects an Apigee hybrid runtime to a Cassandra ring in a different Kubernetes cluster; the runtime cluster has no Cassandra pods. Available in hybrid version 1.17.1 and later.

## Signature / Usage

### Share the Apigee CA (before installing the operator in the runtime cluster)

Install cert-manager in the runtime cluster, then copy the CA secret from the Cassandra cluster:

```bash
kubectl --context CASSANDRA_CLUSTER -n cert-manager get secret apigee-ca -o yaml \
  | grep -v -E '^\s+(resourceVersion|uid|creationTimestamp|selfLink):' \
  | kubectl --context RUNTIME_CLUSTER -n cert-manager apply -f -
```

`CASSANDRA_CLUSTER` and `RUNTIME_CLUSTER` are the kubectl contexts of the two clusters.

### Configure the external datastore (runtime cluster overrides)

```yaml
cassandra:
  # No Cassandra pods in the runtime cluster.
  replicaCount: 0
  properties:
    # A comma-separated list of the Cassandra pod IP addresses.
    externalHost: "CASSANDRA_IP_ADDRESSES"
  storage:
    # Required, even with replicaCount: 0.
    storageSize: "10Gi"
```

Get the pod IP addresses:

```bash
kubectl --context CASSANDRA_CLUSTER -n APIGEE_NAMESPACE get pods -l app=apigee-cassandra \
  -o jsonpath='{.items[*].status.podIP}' | tr ' ' ','
```

### Dynamic endpoint sync (recommended)

```yaml
cassandra:
  replicaCount: 0
  properties:
    # The first endpoints, and the fallback if a read fails.
    externalHost: "CASSANDRA_IP_ADDRESSES"
    externalEndpointsSync:
      # A secret in the runtime cluster. Its "kubeconfig" key holds the
      # kubeconfig for the Cassandra cluster.
      secretRef: apigee-remote-cass-kubeconfig
      # The namespace of the Cassandra headless Service in the Cassandra cluster.
      namespace: apigee
      # The Cassandra headless Service in the Cassandra cluster.
      serviceName: apigee-cassandra-default
      # The interval between reads, in seconds. The default is 30.
      intervalSeconds: 30
  storage:
    storageSize: "10Gi"
```

Create the kubeconfig secret in the runtime cluster from a read-only ServiceAccount kubeconfig:

```bash
kubectl --context RUNTIME_CLUSTER -n APIGEE_NAMESPACE create secret generic \
  apigee-remote-cass-kubeconfig --from-file=kubeconfig=READER_KUBECONFIG_FILE
```

### Verify the connection

```bash
kubectl --context RUNTIME_CLUSTER -n APIGEE_NAMESPACE get pods -l app=apigee-cassandra
```

```bash
kubectl --context RUNTIME_CLUSTER -n APIGEE_NAMESPACE get endpoints apigee-cassandra-default
```

```bash
kubectl --context RUNTIME_CLUSTER -n APIGEE_NAMESPACE get jobs \
  | grep -E 'apigee-cassandra-(schema|user)-setup'
```

The first command returns `No resources found`; the setup jobs show `1/1` in `COMPLETIONS`.

### Monitor dynamic endpoint sync

```bash
kubectl --context RUNTIME_CLUSTER -n APIGEE_NAMESPACE get apigeedatastore default \
  -o jsonpath='{.status.conditions}'
```

## Options / Props

### Components per cluster

| Component | Cassandra cluster | Runtime cluster |
|---|---|---|
| cert-manager | Yes | Yes |
| Apigee CRDs and the `apigee-operator` chart | Yes | Yes |
| `apigee-datastore` chart | Yes, with the Cassandra pods | Yes, with `replicaCount: 0` and no Cassandra pods |
| All other hybrid charts (`apigee-telemetry`, `apigee-redis`, `apigee-valkey` (version 1.17.4 and later), `apigee-ingress-manager`, `apigee-org`, `apigee-env`, `apigee-virtualhost`) | No | Yes |

### Sync signals

| Signal | Meaning |
|---|---|
| `EndpointSyncDegraded` condition (`ApigeeDatastore` status) | `True` after three consecutive failed reads, reason `RemoteReadFailed` or `NoReadyRemoteEndpoints`; `False` with reason `SyncSucceeded` after a successful read. |
| `external_endpoint_sync_last_success_timestamp` metric | Time of the last successful read, Unix seconds. |
| `external_endpoint_sync_failures_total` metric | Count of failed reads. |

Alert expressions from the source: `time() - external_endpoint_sync_last_success_timestamp > 300` or `absent(external_endpoint_sync_last_success_timestamp)`. Both metrics carry the `namespace` and `name` labels of the `ApigeeDatastore` resource.

## Notes

- Applies to Apigee hybrid v1.17.1 and later (external datastore mode); most installations run Cassandra in the runtime cluster.
- Setup order: install cert-manager, CRDs, `apigee-operator` and `apigee-datastore` in the Cassandra cluster and wait for ready pods; install cert-manager in the runtime cluster; copy `apigee-ca` before installing `apigee-operator` there; install the runtime components; optionally enable dynamic endpoint sync; verify.
- Requirements: runtime cluster reaches Cassandra pods on TCP port 9042 (shared VPC or private connection); both clusters in the same region (round-trip time adds to request latency); a route to each Cassandra pod IP (a load balancer or single virtual IP does not work); network access to the Cassandra cluster's Kubernetes API server for dynamic sync.
- Warning from the source: if each cluster creates its own `apigee-ca`, the mTLS handshake fails. Existing `apigee-ca` secrets are not replaced by cert-manager; if the runtime cluster already issued certificates from another CA, you must also recreate them. The copied secret holds CA key material; protect it.
- Warning: set the same Cassandra credentials in both clusters (`cassandra.auth` users, `cassandra.auth.secret`, or `cassandra.auth.secretProviderClass`); default passwords match, so changing them in only one cluster breaks the connection. Do not copy the credentials secret.
- `externalHost` accepts only IP addresses (hostnames and DNS names are ignored with a warning), a `:port` suffix is ignored and port 9042 is always used. `storageSize` is required because the `ApigeeDatastore` validating webhook checks it. Pod IPs change when the ring scales or pods are rescheduled, hence dynamic sync.
- The kubeconfig for dynamic sync must use a read-only ServiceAccount with only `get`, `list`, `watch` on core `endpoints`, plus a long-lived token Secret; keep the kubeconfig secret as safe as other credentials. The chart's `examples/` folder has full samples.
- Destructive warning: scale the ring in the Cassandra cluster in multiples of three, ensure node capacity, and do not run `nodetool decommission` manually before decreasing the number of pods (the StatefulSet and operator become inconsistent and the decrease stops). Try scaling in a disposable project first.
- All clusters and regions of one organization must use one Cassandra ring.
- Distance line: shared VPC and Private Service Connect are in `gcp-networking`; Secret Manager and cert-manager integrations in `gcp-security`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cassandra-external (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [cassandra-scaling.md](./cassandra-scaling.md)
- [cassandra-tls.md](./cassandra-tls.md)
- [cassandra-production.md](./cassandra-production.md)
