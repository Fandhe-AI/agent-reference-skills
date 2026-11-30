---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/configure-dedicated-nodes
---

# Configure dedicated node pools for Apigee hybrid

This page applies to Apigee hybrid v1.17. A node pool is a group of nodes within a cluster that all have the same configuration. The best practice is two dedicated node pools: one for the Cassandra pods (stateful) and one for all other runtime pods (stateless). With the default `nodeSelector` configuration, you only create node pools with the default names and Apigee hybrid handles pod scheduling.

## Signature / Usage

### Default nodeSelector

```yaml
nodeSelector:
  requiredForScheduling: true
  apigeeRuntime:
    key: "cloud.google.com/gke-nodepool"
    value: "apigee-runtime"
  apigeeData:
    key: "cloud.google.com/gke-nodepool"
    value: "apigee-data"
```

### Do not require the node pools for scheduling

```yaml
nodeSelector:
  requiredForScheduling: false
  apigeeRuntime:
    key: "cloud.google.com/gke-nodepool"
    value: "apigee-runtime"
  apigeeData:
    key: "cloud.google.com/gke-nodepool"
    value: "apigee-data"
```

### Custom node pool names

```yaml
nodeSelector:
  requiredForScheduling: false
  apigeeRuntime:
    key: "cloud.google.com/gke-nodepool"
    value: "my-runtime-pool"
  apigeeData:
    key: "cloud.google.com/gke-nodepool"
    value: "my-cassandra-pool"
```

### Override the node pool for one component (GKE)

```yaml
runtime:
  nodeSelector:
    key: cloud.google.com/gke-nodepool
    value: apigee-custom
```

### Override the node pool for one component (Anthos GKE)

```yaml
runtime:
  nodeSelector:
    key: apigee.com/apigee-nodepool
    value: apigee-custom
```

### GKE node labels and manual node labels

GKE labels each node automatically:

```text
cloud.google.com/gke-nodepool=THE_NODE_POOL_NAME
```

To label worker nodes manually, list the nodes and label each one:

```bash
kubectl -n APIGEE_NAMESPACE get nodes
```

```bash
kubectl label node NODE_NAME KEY=VALUE
```

## Options / Props

### Default node pool names

| Default node pool name | Description |
|------------------------|-------------|
| `apigee-data` | A stateful node pool (Cassandra pods). |
| `apigee-runtime` | A stateless node pool (all other pods). |

### `nodeSelector` properties

| Property | Description |
|----------|-------------|
| `nodeSelector.requiredForScheduling` | Default `true`: the installation fails unless node pools match the configured `nodeSelector` keys and values. `false`: pods are scheduled whether or not node pools with the required names exist, and Kubernetes decides where to run them. |
| `nodeSelector.apigeeRuntime.key` / `.value` | Label key and value of the node pool for all pods other than Cassandra. |
| `nodeSelector.apigeeData.key` / `.value` | Label key and value of the node pool for the Cassandra pods. |

### Components with a per-component `nodeSelector`

| Component |
|-----------|
| `istio` |
| `mart` |
| `synchronizer` |
| `runtime` |
| `cassandra` |
| `udca` |
| `logger` |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/configure-dedicated-nodes (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- To ensure pods are scheduled on the correct nodes, create two node pools named `apigee-data` and `apigee-runtime`. In GKE, node pools must have a unique name that you provide when you create them; with pools named `apigee-data` and `apigee-runtime` no further configuration is required.
- Best practice from the source: set `requiredForScheduling: true` for a production environment. With `false`, a forgotten or misnamed node pool still lets the installation succeed.
- When labeling nodes manually, choose nodes so that they are equally distributed among availability zones (AZs). The source example labels nodes with `apigee.com/apigee-nodepool=apigee-runtime` and `apigee.com/apigee-nodepool=apigee-data` (`$ kubectl label node ...`), and shows the sample `kubectl get nodes` output.
- The Anthos GKE override uses the key `apigee.com/apigee-nodepool` instead of `cloud.google.com/gke-nodepool`.
- The source blocks are tagged `javascript` for YAML content; they are YAML configuration for `overrides.yaml`.
- Distance: GKE node pool creation and labeling belong to `gcp-gke`.

## Related

- [scale-and-autoscale.md](./scale-and-autoscale.md)
- [upgrade.md](./upgrade.md)
