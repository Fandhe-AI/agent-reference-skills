---
source: https://docs.cloud.google.com/vmware-engine/docs/vcf-license-management
---

# VCF license management and the mandatory BYOL transition

VMware Cloud Foundation (VCF) software on Google Cloud VMware Engine runs under Bring Your Own License (BYOL) subscriptions that you buy from Broadcom or an authorized reseller. **Effective June 30, 2027, VMware Engine transitions to a mandatory BYOL model** (service announcement of November 24, 2026). This page covers the deadlines, the licenses needed per node type and the consequences of missing coverage. Registering keys in the console is in [manage-capacity-allocations.md](./manage-capacity-allocations.md).

## Signature / Usage

The usage audit starts from the nodes you run. List the clusters of a private cloud (repeat for every private cloud and project linked to the Cloud Billing account):

```bash
gcloud vmware private-clouds clusters list --location=us-west2-a \
    --project=my-project --private-cloud=my-private-cloud
```

### License management cycle

1. Usage audit: review all Cloud Billing account IDs in your organization (node counts, core density per node family, vSAN usage, firewall usage, expiration dates of active committed use discounts).
2. License procurement: acquire portable VCF licenses from Broadcom that match your total resource consumption.
3. Key registration: register the keys in the Google Cloud console.

## Options / Props

### Transition deadlines

| Current billing | What to do |
|---|---|
| On-demand (pay-as-you-go) nodes with included licenses | Provide a valid customer-managed VCF license key before June 30, 2027, when included-license usage ends (the announcement says before July 1, 2027; see Notes) |
| Committed use discounts (CUDs) with included licenses | They continue through their full terms; provide valid VCF license keys when each CUD expires |
| New capacity | Already BYOL: license-included usage can't be added after October 15, 2025, and nodes must use VCF Portable licenses since November 1, 2025 (existing usage and unexpired license-included CUDs aside) |
| New CUD purchases | Portable License commitment only (nodes without VCF licenses); Fully licensed, Fully licensed convertible and Legacy License commitments are no longer available for sale (see Notes) |

Google Cloud also restricted on-demand usage to the usage at that time: it set each project's node quota in each region to the then-current usage (October 31, 2025 announcement; `ve1` and `ve2`, all node types). In a region with no usage, the quota for a hardware SKU was set to zero. To expand with CUDs for new nodes purchased on or before October 15, 2025, submit a Quota Increase Request, which Google takes three days to review and approve.

### Licensing options

| Option | Coverage |
|---|---|
| Option 1 (VCF only) | VCF core licenses cover the entire node, compute and storage |
| Option 2 (VCF and vSAN) | VCF core licenses cover the base CPU cores; standalone vSAN licenses cover the additional storage |

### Licenses required per node

| Node type | Option 1: total VCF core licenses | Option 2: VCF core and vSAN storage licenses |
|---|---|---|
| ve1-standard-72 | 36 VCF cores | 36 VCF cores (no extra vSAN needed) |
| ve2-mega-128 | 64 VCF cores | 64 VCF cores (no extra vSAN needed) |
| ve2-mega-112 | 56 VCF cores | 56 VCF cores (no extra vSAN needed) |
| ve2-mega-96 | 48 VCF cores | 48 VCF cores (no extra vSAN needed) |
| ve2-mega-80 | 47 VCF cores | 40 VCF cores and 7 TiB vSAN |
| ve2-mega-64 | 47 VCF cores | 32 VCF cores and 15 TiB vSAN |
| ve2-large-128 | 64 VCF cores | 64 VCF cores (no extra vSAN needed) |
| ve2-large-112 | 56 VCF cores | 56 VCF cores (no extra vSAN needed) |
| ve2-large-96 | 48 VCF cores | 48 VCF cores (no extra vSAN needed) |
| ve2-large-80 | 40 VCF cores | 40 VCF cores (no extra vSAN needed) |
| ve2-large-64 | 35 VCF cores | 32 VCF cores and 3 TiB vSAN |
| ve2-standard-128 | 64 VCF cores | 64 VCF cores (no extra vSAN needed) |
| ve2-standard-112 | 56 VCF cores | 56 VCF cores (no extra vSAN needed) |
| ve2-standard-96 | 48 VCF cores | 48 VCF cores (no extra vSAN needed) |
| ve2-standard-80 | 40 VCF cores | 40 VCF cores (no extra vSAN needed) |
| ve2-standard-64 | 32 VCF cores | 32 VCF cores (no extra vSAN needed) |
| ve2-small-128 | 64 VCF cores | 64 VCF cores (no extra vSAN needed) |
| ve2-small-112 | 56 VCF cores | 56 VCF cores (no extra vSAN needed) |
| ve2-small-96 | 48 VCF cores | 48 VCF cores (no extra vSAN needed) |
| ve2-small-80 | 40 VCF cores | 40 VCF cores (no extra vSAN needed) |
| ve2-small-64 | 32 VCF cores | 32 VCF cores (no extra vSAN needed) |
| Storage-only nodes (`ve1-standard-so`, `ve2-mega-so`, `ve2-large-so`, `ve2-standard-so`, `ve2-small-so`) | Matches the HCI node core licenses in the cluster | Matches Option 2 for the HCI node type in the cluster |

VMware Engine calculates the requirement for each Cloud Billing account ID from active core consumption across clusters, existing CUDs, vSAN usage, firewall usage and registered VCF entitlements. Your active entitlements must cover all active CPU cores and storage capacity at all times.

### Consequences of noncompliance

If the environment doesn't have enough VCF licenses from Broadcom for its operational footprint, Google Cloud designates it as noncompliant under the VMware Engine Service Specific Terms.

| Consequence |
|---|
| Service disruptions |
| Loss of coverage under the VMware Engine Service Level Agreement |
| Loss of functionality |
| Restricted access to management appliances |
| Potential suspension of service |

## Notes

- Source inconsistency: the announcement and the release notes say to provide a key "before July 1, 2027"; the VCF license management guide says to complete BYOL onboarding "before June 30, 2027". Plan for the earlier date.
- Source inconsistency: on 2026-12-24 the VMware components page still said you can choose a CUD type "that includes licenses"; the CUD page says those types are no longer available for sale.
- Source inconsistency: the CUD page says the Fully licensed convertible and Legacy License models are "no longer available for sale", and in a later note that they are "generally not available for new purchases". To find out if you are eligible to purchase or renew one, contact Cloud Customer Care or your account team.
- Three-year CUDs exist only for post-paid `ve2` node commitments; those purchased after May 31, 2026 terminate on October 15, 2028, and three-year CUD pricing applies regardless of the actual term. For `ve1` nodes and eligible pre-paid commitments only one-year CUDs are available. A purchased CUD can't be canceled.
- The guide is an HTML page; its `.md.txt` twin returned 404 on 2026-12-24.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/clusters/list (gcloud 593.0.0 help); the source page has no code.
- For questions about your Broadcom licensing agreement, contact Broadcom or your licensing reseller.
- Source: https://docs.cloud.google.com/vmware-engine/docs/vcf-license-management (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/service-announcements (November 24, 2026, October 31, 2025 and October 3, 2025 entries; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/release-notes (November 24, 2026 entry; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/license-management (reseller and contact statements; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/cud (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [manage-capacity-allocations.md](./manage-capacity-allocations.md)
- [node-types.md](../vmware-engine-overview-concepts/node-types.md)
- [migrate-ve1-hardware.md](../vmware-engine-private-cloud-operations/migrate-ve1-hardware.md)
