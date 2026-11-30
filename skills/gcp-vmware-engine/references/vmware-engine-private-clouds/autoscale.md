---
source: https://docs.cloud.google.com/vmware-engine/docs/howto-autoscale
---

# Manage autoscale

Autoscale automatically expands or shrinks a cluster in a private cloud based on CPU, memory, and storage utilization thresholds. VMware Engine monitors the cluster and adds or removes nodes. Autoscale is not available on clusters containing a single node or on clusters which contain storage-only nodes. When the metrics are sustained for 30 minutes, VMware Engine triggers an action based on the specified policy. Autoscale that monitors multiple metrics uses `OR` logic for scale out and `AND` logic for scale in.

## Signature / Usage

### Enable autoscale on a cluster

```bash
gcloud vmware private-clouds clusters update my-cluster \
    --location=us-west2-a --project=my-project \
    --private-cloud=my-private-cloud \
    --autoscaling-min-cluster-node-count=3 \
    --autoscaling-max-cluster-node-count=5 \
    --update-autoscaling-policy=name=custom-policy,\
node-type-id=standard-72,scale-out-size=1,\
storage-thresholds-scale-in=10,storage-thresholds-scale-out=80
```

## Options / Props

### Console settings

| Setting | Description |
|---------|-------------|
| Scale out | Add nodes to the cluster to meet resource demands |
| Scale in | Remove nodes from the cluster to meet resource demands |
| Minimum nodes | Minimum number of nodes (3) in a cluster with autoscale enabled; with prepaid nodes, set it to the number of prepaid nodes |
| Maximum nodes | Maximum number of nodes (32) in a cluster with autoscale enabled |
| Nodes per scale out | Number of nodes added per scale out |
| Duration | Sustained resource use for a time period beyond which autoscale takes action |
| Cool off period | Minimum time between actions taken due to autoscale |

## Notes

- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/clusters/update (gcloud 593.0.0 help, the autoscale example). The twin itself shows only Console steps; the help also offers `--autoscaling-settings-from-file` and `--autoscaling-cool-down-period` (in minutes).
- Adjustments to clusters based on autoscale count toward the VMware Engine node quota of your project; raise the quota (https://docs.cloud.google.com/vmware-engine/quotas) to allow autoscale to add more nodes.
- Autoscale doesn't consider prepaid nodes: if you purchase prepaid nodes, edit the minimum node count to the count of prepaid nodes.
- The storage utilization metric can't be disabled, and the maximum utilization can't exceed 80%.
- Console path: **Private clouds** > the private cloud > **Clusters** tab > the cluster > **Edit**; select the metrics with **Scale out** / **Scale in** thresholds, set the additional settings, **Save**. Viewing settings: they appear in the cluster details; nothing is shown if autoscale isn't enabled. Disabling: **Edit**, toggle **Select to turn on autoscaling**, **Save**. The source shows only these Console steps.
- Autoscale can add nodes (costly) up to the configured maximum; try it in a disposable project first.
- Source: https://docs.cloud.google.com/vmware-engine/docs/howto-autoscale (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [manage-private-cloud.md](./manage-private-cloud.md)
- [manage-capacity-allocations.md](./manage-capacity-allocations.md)
