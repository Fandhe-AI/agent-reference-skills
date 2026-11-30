---
source: https://docs.cloud.google.com/migration-center/docs/server-preferences
---

# Migration Preferences for Servers

The server migration preferences used to generate the TCO report: target product (Compute Engine or Google Cloud VMware Engine), tenancy, machine series, storage, licensing, sizing and network transfer. The target product you select is used for the TCO report; preferences for the non-selected products are used to generate the license report.

## Signature / Usage

The offline `mcdc` report has its own target selection through the `--target-platform` flag (journeys to evaluate), shown here for orientation:

```bash
./mcdc report --format FORMAT --target-platform gcp --file REPORT_NAME
```

## Options / Props

### Google Cloud options

| Option | Notes |
|---|---|
| No preference | Migration Center uses internal default preference logic, which might be updated periodically |
| Google Compute Engine | Tenancy mode: Multi-tenant (default) or Sole-tenant |
| Google Cloud VMware Engine | Cluster requirements below |

### Multi-tenant vs sole-tenant

| Multi-tenant | Sole-tenant |
|---|---|
| VMs share a physical server with VMs from other projects. | VMs have exclusive access to a dedicated physical server. |
| Only supports PAYG licenses for Windows Server. | Supports both BYOL and PAYG licenses for Windows Server. |
| Set preference by machine series, priority, pricing. | Set preference by node type and CPU overcommit ratio. |
| Default SMT settings. | Options to disable or configure SMT. |

### Compute Engine multi-tenant

| Preference | Values |
|---|---|
| Machine priority | **Balance latest technology and low cost** (default); **Lowest cost** |
| SKUs considered | **Consider pre-released, latest Gen**; **Consider only launched SKUs** |
| Machine series | Select the Compute Engine machine series to include as targets |
| Microsoft SQL Server licensing | License type for SQL Server deployments hosted on Compute Engine |
| Product pricing track | **No preference** (3-year resource-based CUD), **On demand**, **1-year / 3-year resource-based CUD**, **1-year / 3-year flexible CUD** (monthly in USD) |

### Compute Engine sole-tenant

| Preference | Values |
|---|---|
| Node type | A sole-tenant node type from the list |
| Overcommit ratio | Between 1.0 and 2.0 (slider); maximum 2.0 |
| Host maintenance policy | Affects the required size of the sole-tenant node cluster in the TCO report |
| Product pricing track | Same options as multi-tenant |

### Storage configuration

| Preference | Values |
|---|---|
| Storage pool preference (Preview) | **Automatic, cost balanced** (default; Hyperdisk Storage Pools only if cost is not more than 25% higher than individual Hyperdisk volumes; with sole-tenant it recommends pools even if more expensive, so select **Never**), **Always**, **Never** |
| Storage pool compression factor | Slider; higher value lowers TCO with Hyperdisk Storage Pools |
| Disk type | Preferred disk type; combinations depend on machine series and region |

### OS license type and pricing track

| Item | Values |
|---|---|
| Windows Server | Sole-tenant: BYOL or PAYG; multi-tenant: PAYG only (on-demand). BYOL is not charged in Migration Center |
| SMT: Auto | Cheapest among the options (default) |
| SMT: Enable | Keep SMT; two licenses per physical core |
| SMT: Disable | Disable SMT to save license costs; might impact performance |
| SMT: Disable with compensation | Disable SMT and compensate for missing vCPUs (more CPUs or higher-performance family) |
| SMT: No preference | Migration Center default preference algorithm |
| RHEL, SLES, SLES for SAP | BYOL (no charge) or PAYG with pricing track **On demand**, **1-year CUD**, **3-year CUD** (monthly in USD) |

### Google VMware Engine

| Preference | Values |
|---|---|
| Minimum cluster size | Three nodes recommended by Migration Center |
| Machine series families | Warning appears if a family isn't available in the selected region |
| Spare nodes | Default `0` |
| Storage only nodes | **Use when available** (adds vSAN storage to storage only nodes; ignored if unavailable for the series) or **Don't use** |
| Product pricing track | **No preference** (3-year CUD, payable upfront in USD), **On demand**, **1-year CUD** and **3-year CUD** (monthly or upfront), **Convertible 3-year VMware Engine (GCVE) commitment** (monthly) |
| VMware Engine service type | **Fully licensed**; **Portable License** (VMware Cloud Foundation subscriptions from Broadcom or partners) |
| VMware Engine Protected | Backup and disaster recovery on nodes; increases costs and might not be available in all regions |
| vSAN FTT RAID policy | **No preference**; **No Fault Tolerance**; **FTT=1, RAID=1** (min 3 nodes); **FTT=1, RAID=5** (min 4); **FTT=2, RAID=1** (min 5); **FTT=2, RAID=6** (min 6); **FTT=3, RAID=1** (min 7) |

### VMware Engine advanced settings

| Setting | Values |
|---|---|
| CPU core overcommit ratio | `1.0` to `8.0` in `0.1` steps; default `4` |
| Memory overcommit ratio | `1.0`, `1.25`, `1.5`, `1.75`, `2.0`; default `1` |
| Hyperthreading weight | Default `25%` |
| HCX mesh | Enabled by default |
| NSX-T Edge size | Large recommended for most production deployments; Extra large for the most demanding requirements |
| Storage optimization | **Compression** recommended; **Deduplication and compression** with Storage savings ratio default `1.7` |

### Sizing and network

| Item | Values |
|---|---|
| Sizing method | **No rightsizing**; **Moderate** (default); **Aggressive**; **Custom** (metrics baseline, storage multiplier, CPU usage, memory usage) |
| Moderate | 95th percentile baseline, CPU 70%, memory 85%, storage 1.25x, uptime 730 hours per month |
| Aggressive | 95th percentile baseline, CPU 90%, memory 100%, storage 1.10x, uptime 730 hours per month |
| Source utilization defaults | CPU 70%, memory 75%, disk 75% (1 to 100 percent), or base sizing on 100% provisioned shape; not available with **No rightsizing** |
| Data transfer out estimate | 1 to 100 percent; default 5% |

## Notes

- SMT is applied on top of rightsizing; **Disabled**, **Disabled with compensation** or **Auto** might increase the target utilization above the rightsizing target. If no target VM series is compatible with the SMT preference, it is ignored. By default Compute Engine runs two vCPUs per physical core, so a Windows workload needs two Windows licenses per physical core.
- Storage optimization: the source says "**Deduplication and compression** might yield cost savings, but you must consider performance implications before you select this option."
- If you select only Hyperdisk, only machine series that support Hyperdisk are recommended; a series not available in your region is not recommended.
- The source writes the SMT options as "Disable" in the list and "Disabled" in the notes, and repeats the VMware pricing-track labels "1-year committed use discount (CUD)" and "3-year committed use discount (CUD)" for the monthly and upfront variants; kept as written.
- On-demand pricing is a baseline charge for vCPUs and memory; committed use discounts reduce them. Prices are not copied; see the Compute Engine and VMware Engine pricing pages.
- Compute Engine is covered by `gcp-compute`; VMware Engine by `gcp-vmware-engine`.
- Snippet taken from https://docs.cloud.google.com/migration-center/docs/run-offline-assessment; its `--target-platform` flag selects the target journeys (Compute Engine, Google Cloud VMware Engine, GKE, Cloud Run, Google Distributed Cloud) that the offline report evaluates, the offline counterpart of the target product preference.
- Source: https://docs.cloud.google.com/migration-center/docs/server-preferences (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [generate-tco-report.md](./generate-tco-report.md)
- [quick-tco-estimator.md](./quick-tco-estimator.md)
