---
source: https://docs.cloud.google.com/vmware-engine/docs/concepts-node-types
---

# VMware Engine node types and storage-only nodes

A private cloud is a collection of vSphere clusters created from dedicated isolated bare metal nodes in a region. Nodes provide the compute, memory and storage to run VMware ESXi and are the basic unit of consumption. Private clouds can mix node families (`ve1` and `ve2`) in some regions, but every cluster must contain nodes of one type. Storage-only nodes add storage capacity to a cluster without adding cores.

## Signature / Usage

### List node types

Adapted (not in the official docs): `--location=us-central1` is written `--location=us-central1-a` (a zone, as in the Discovery document's location example for node types).

```bash
gcloud vmware node-types list --location=us-central1-a \
    --project=my-project
```

### Storage-only nodes

- A storage-only node (storage node) has no customer-usable cores, only customer-usable storage, and can't run VMs. It can be added to a cluster of hyperconverged (HCI) nodes to increase storage without adding cores or memory.
- Available through the Google Cloud console, Google Cloud CLI and VMware Engine API; the CLI and API can query the number of storage-only nodes in a cluster.
- In the vCenter UI, ESXi hosts that are storage-only nodes carry the tag `storage_only_node`.
- A cluster can contain at most **50%** storage-only nodes. A dedicated cluster made up entirely of storage-only nodes is not supported.
- Storage-only nodes can only be added to a management cluster with a minimum of three HCI nodes and a workload cluster that has at least two HCI nodes.

### Node identification, billing and maintenance

- Each private cloud has a `nodeTypeId`, available as soon as the private cloud is created. Retrieve it with the [`projects.locations.nodeTypes.get`](https://docs.cloud.google.com/vmware-engine/docs/public/reference/rest/v1/projects.locations.nodeTypes/get) REST request.
- Billing options: on-demand and commitment. A one- or three-year committed use discount (CUD) is a fixed monthly payment and can't be canceled once purchased. New CUDs cover nodes only, without VCF licenses; on-demand usage with included licenses ends on June 30, 2027 (see [vcf-license-management.md](../vmware-engine-private-clouds/vcf-license-management.md)). Pricing: https://cloud.google.com/vmware-engine/pricing. Google gives no accounting guidance on CAPEX or OPEX.
- If a node fails, VMware Engine immediately and automatically adds a new node to the affected cluster and emails the primary address with the replaced node and the private cloud name.

## Options / Props

### Hyperconverged node types

| Node type | vCPUs/Node (logical thread, 2 per physical core) | Memory/Node (GiB) | Storage/Node (TB, raw, excluding cache) |
| --- | --- | --- | --- |
| ve1-standard-72 | 72 | 768 | 19.2 |
| ve2-mega-128 | 128 | 2048 | 51.2 |
| ve2-mega-112 | 112 | 2048 | 51.2 |
| ve2-mega-96 | 96 | 2048 | 51.2 |
| ve2-mega-80 | 80 | 2048 | 51.2 |
| ve2-mega-64 | 64 | 2048 | 51.2 |
| ve2-large-128 | 128 | 2048 | 38.4 |
| ve2-large-112 | 112 | 2048 | 38.4 |
| ve2-large-96 | 96 | 2048 | 38.4 |
| ve2-large-80 | 80 | 2048 | 38.4 |
| ve2-large-64 | 64 | 2048 | 38.4 |
| ve2-standard-128 | 128 | 2048 | 25.5 |
| ve2-standard-112 | 112 | 2048 | 25.5 |
| ve2-standard-96 | 96 | 2048 | 25.5 |
| ve2-standard-80 | 80 | 2048 | 25.5 |
| ve2-standard-64 | 64 | 2048 | 25.5 |
| ve2-small-128 | 128 | 2048 | 12.8 |
| ve2-small-112 | 112 | 2048 | 12.8 |
| ve2-small-96 | 96 | 2048 | 12.8 |
| ve2-small-80 | 80 | 2048 | 12.8 |
| ve2-small-64 | 64 | 2048 | 12.8 |

All `ve2-*` node types are available in select regions.

### Storage-only node types

| Node type | Storage/Node (TB, raw, excluding cache) |
| --- | --- |
| ve1-standard-so | 19.2 |
| ve2-mega-so (select regions) | 51.2 |
| ve2-large-so (select regions) | 38.4 |
| ve2-standard-so (select regions) | 25.5 |
| ve2-small-so (select regions) | 12.8 |

### Region availability

A cluster can have a mix of HCI and storage-only node types from the same node family (for example `ve2-standard-128` and `ve2-standard-so`), but not two different HCI node types. `ve2^‡^` in the source marks regions that support private clouds with mixed `ve1` and `ve2` node types; they are listed below as "ve2 (mixed ve1/ve2 supported)".

| Region | Zones | Private cloud types | Node types |
| --- | --- | --- | --- |
| `asia-northeast1` (Tokyo) | `asia-northeast1-a` | Standard, Single-Node | ve1, ve2 |
| `asia-northeast2` (Osaka) | `asia-northeast2-a` | Standard, Single-Node | ve2 |
| `asia-south1` (Mumbai) | `asia-south1-a`, `asia-south1-b` | Standard, Stretched, Single-Node | ve1 |
| `asia-south2` (Delhi) | `asia-south2-a` | Standard, Single-Node | ve1 |
| `asia-southeast1` (Singapore) | `asia-southeast1-a`, `asia-southeast1-b` | Standard, Single-Node | ve1 |
| `australia-southeast1` (Sydney) | `australia-southeast1-a`, `australia-southeast1-b` | Standard, Stretched, Single-Node | ve1, ve2 (mixed ve1/ve2 supported) |
| `australia-southeast2` (Melbourne) | `australia-southeast2-a`, `australia-southeast2-b` | Standard, Stretched, Single-Node | ve2 |
| `europe-west2` (London) | `europe-west2-a`, `europe-west2-b` | Standard, Stretched, Single-Node | ve1, ve2 (mixed ve1/ve2 supported) |
| `europe-west3` (Frankfurt) | `europe-west3-a`, `europe-west3-b` | Standard, Stretched, Single-Node | ve1, ve2 (mixed ve1/ve2 supported) |
| `europe-west4` (Netherlands) | `europe-west4-a` | Standard, Single-Node | ve1, ve2 |
| `europe-west6` (Zurich) | `europe-west6-a` | Standard, Single-Node | ve1 |
| `europe-west8` (Milan) | `europe-west8-a`, `europe-west8-b` | Standard, Stretched, Single-Node | ve1, ve2 |
| `europe-west9` (Paris) | `europe-west9-b` | Standard, Single-Node | ve1, ve2 |
| `europe-west12` (Turin) | `europe-west12-a` | Standard, Single-Node | ve1 |
| `europe-southwest1` (Madrid) | `europe-southwest1-a` | Standard, Single-Node | ve2 |
| `me-central1` (Doha) | `me-central1-a` | Standard, Single-Node | ve2 |
| `me-central2` (Dammam) | `me-central2-c` | Standard, Single-Node | ve2 |
| `me-west1` (Tel Aviv) | `me-west1-a`, `me-west1-b` | Standard, Single-Node | ve1 |
| `northamerica-northeast1` (Montréal) | `northamerica-northeast1-a` | Standard, Single-Node | ve1, ve2 (mixed ve1/ve2 supported) |
| `northamerica-northeast2` (Toronto) | `northamerica-northeast2-a` | Standard, Single-Node | ve1, ve2 |
| `northamerica-south1` (Mexico City) | `northamerica-south1-a` | Standard, Single-Node | ve2 |
| `southamerica-east1` (São Paulo) | `southamerica-east1-a`, `southamerica-east1-c` | Standard, Stretched, Single-Node | ve1, ve2 (mixed ve1/ve2 supported) |
| `southamerica-west1` (Santiago) | `southamerica-west1-a`, `southamerica-west1-b` | Standard, Stretched, Single-Node | ve1, ve2 (mixed ve1/ve2 supported) |
| `us-central1` (Iowa) | `us-central1-a` | Standard, Single-Node | ve1, ve2 (mixed ve1/ve2 supported) |
| `us-east4` (North Virginia) | `us-east4-a`, `us-east4-b` | Standard, Single-Node | ve1, ve2 (mixed ve1/ve2 supported) |
| `us-south1` (Dallas) | `us-south1-b` | Standard, Single-Node | ve1, ve2 (mixed ve1/ve2 supported) |
| `us-west2` (Los Angeles) | `us-west2-a`, `us-west2-b` | Standard, Single-Node | ve1, ve2 |

### Storage-only node limitations

| Limitation |
| --- |
| With a cluster of two HCI nodes and one storage node, an HCI node failure may leave only one HCI node to run VMs until the cluster adds a replacement node. |
| vMotion of a VM to a storage node isn't possible; vCenter may report insufficient resources on the storage node. Query the "storage-only" tag to find those hosts. |
| Converting a storage node to an HCI node, or the other way around, is not supported. |
| The vCenter cluster summary reports physical CPU and memory of all nodes, including unusable compute capacity of storage-only nodes. Use vSphere DRS stats for accurate CPU and memory utilization, or exclude capacity proportional to the percentage of storage-only nodes. |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/concepts-node-types (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/concepts-storage-only-nodes (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/vcf-license-management (June 30, 2027 date; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/cud (CUD types without VCF licenses) (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/node-types/list (gcloud 593.0.0 help)
- The node type names in the tables above are display names. Commands and requests take the node type ID: the Discovery document (`vmwareengine` v1) gives `standard-72` as the example of `NodeType.nodeTypeId` and `ve1-standard-72` as the example of `NodeType.displayName`, and the gcloud help examples pass `type=standard-72`. The source does not list the IDs of the `ve2` node types; get them from the `nodeTypeId` field of `gcloud vmware node-types list` output for your zone.
- Adapted from the official docs: the help example passes `--location=us-central1` (a region). The Discovery document (`vmwareengine` v1, `nodeTypes.list`) gives a zone as the location ("For example: `projects/my-project/locations/us-central1-a`"), and the gcloud 593.0.0 help reads the location from the property `compute/zone` when `--location` is omitted, so the example uses the zone `us-central1-a`.
- Source inconsistency: the storage-only nodes page says "You can query for the tag `storage_only_node` in vCenter" and later says to query the "storage-only" tag "to find all ESXi hosts"; both tag names are kept as written.
- To create a new cluster of a different node family in an existing private cloud, contact Cloud Customer Care.
- The source also shows no Console steps for these topics; links go to the how-to pages (`howto-use-storage-only-nodes`, `cud`).

## Related

- [overview.md](./overview.md)
- [maintenance-updates.md](./maintenance-updates.md)
- [vmware-components.md](./vmware-components.md)
