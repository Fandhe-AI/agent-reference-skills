---
source: https://docs.cloud.google.com/vmware-engine/docs/best-practices-costs
---

# Costing best practices

Best practices to optimize costs for VMware Engine. For the latest prices, see the VMware Engine pricing page; pricing can be viewed in the pricing table and SKU information is available through the Cloud Billing Catalog API.

## Signature / Usage

The twin has no code. Consumption cost depends on the node types in use; the command below, from the gcloud help, lists the node types in a location.

Adapted (not in the official docs): `--location=us-central1` is written `--location=us-central1-a` (a zone, as in the Discovery document's location example for node types).

```bash
gcloud vmware node-types list --location=us-central1-a \
    --project=my-project
```

### Optimize costs

- VMware Engine consumption costs vary per region.
- Nodes that use a reduced core count are priced the same as full compute nodes.
- Oversubscribing compute capacity is standard practice and does not incur additional charges. A higher oversubscription ratio can reduce the number of effective billable nodes but can affect application performance. When sizing enterprise workloads, begin with a 4:1 ratio and modify it based on other factors applicable to your use case.
- Further guidance: the "Maximize business value with cloud FinOps" whitepaper, the "principles of cloud cost optimization" blog post, and "Optimize the cost of your Google Cloud VMware Engine deployments".

## Options / Props

| Item | Value |
|------|-------|
| Suggested starting oversubscription ratio for enterprise workloads | 4:1 |
| Price of reduced core count nodes | Same as full compute nodes |

## Notes

- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/node-types/list (gcloud 593.0.0 help)
- Adapted from the official docs: the help example passes `--location=us-central1` (a region). The Discovery document (`vmwareengine` v1, `nodeTypes.list`) gives a zone as the location ("For example: `projects/my-project/locations/us-central1-a`"), and the gcloud 593.0.0 help reads the location from the property `compute/zone` when `--location` is omitted, so the example uses the zone `us-central1-a`.
- Prices are not copied; see https://cloud.google.com/vmware-engine/pricing.
- Billing and budgets in general are covered by `gcp-foundation`.
- Source: https://docs.cloud.google.com/vmware-engine/docs/best-practices-costs (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [best-practices-compute.md](./best-practices-compute.md)
- [best-practices-networking.md](./best-practices-networking.md)
- [best-practices-migration.md](./best-practices-migration.md)
