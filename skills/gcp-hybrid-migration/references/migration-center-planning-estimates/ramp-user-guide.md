---
source: https://docs.cloud.google.com/migration-center/docs/ramp-user-guide
---

# RaMP User Guide

How to qualify for RaMP incentives (assessment, agreement, workload tagging), how incentives are calculated, and the disbursement rules and restrictions. Terms used but not defined on the page have the meaning given in the RaMP Terms or RaMP Agreement.

## Signature / Usage

### Qualify for RaMP incentives

1. **Complete a RaMP assessment.** A data-driven assessment identifies eligible RaMP workloads and validates the Projected Annual Run Rate. The estimated Projected Annual Run Rate must be at least $60,000 USD per workload to qualify.
2. **Sign a RaMP Agreement.** The identified RaMP workloads (one or more) must be tagged to qualify for any incentives.
3. **Tag RaMP workloads.** Apply the provided RaMP Agreement ID and Workload ID to your Google Cloud resources. Tagging is required for Google to calculate and disburse incentives. The customer is responsible for applying tags accurately and in time; Google cannot perform retroactive adjustments, and failure to tag appropriately forfeits RaMP incentives for that period.

To list the tag bindings of a project (see the tagging guide for creating them):

Adapted (not in the official docs): `projects/PROJECT_ID` is written `projects/PROJECT_NUMBER`, the form in the gcloud help and API examples.

```bash
gcloud resource-manager tags bindings list --parent="//cloudresourcemanager.googleapis.com/projects/PROJECT_NUMBER"
```

### Workload exclusivity

- A single, defined workload can reside in exactly one RaMP Agreement.
- A workload cannot be split or shared across multiple RaMP Agreements.
- If a workload is inadvertently included in a second RaMP Agreement, the original RaMP Agreement takes precedence.

### Additional agreements and billing accounts

More than one RaMP Agreement can be active at the same time under the same primary billing account (for example a new agreement for a different Workload Type). The primary billing account is where consumption is tracked for RaMP incentive eligibility; only eligible consumption under this billing account earns RaMP-related Google Cloud credits.

### Incentive calculation

- Google Cloud Services Credits and Partner Services Funds are earned from spend on the RaMP 2026 SKU Group. Not eligible for incentives from incremental spend: Google Cloud Marketplace offerings, Google Cloud Support (including Technical Support Services or TSS), subscriptions, GPUs, Archival Storage, and Google Distributed Cloud.
- **Funds to support migrate and modernize** (Google Cloud Consulting Services Funds, Training and Implementation Services Funds, Partner Services Funds): for General Workload Types each workload is eligible for the lesser of 20% of the Projected Annual Run Rate and $2M USD. Specialized Workload Types (for example VMware) have a higher percentage. Projected Annual Run Rate includes only eligible incremental spend.
- **Funds to support deployment** (Google Cloud Service Credits): for General Workload Types each workload is eligible for 25% of the incremental eligible spend, capped at the lesser of 30% of Projected Annual Run Rate and $3M USD. Specialized Workload Types (for example Oracle) have a higher percentage.
- Additional requirements for quarterly Google Cloud Services Credits: tag projects with the applicable Workload ID (Google might withhold incentives for improper tagging); demonstrate overall account growth (Google may review spend); generate incremental spend (pre-existing spend is ineligible and cannot be transferred to a new workload).
- **High watermark:** the highest total TTM spend recorded over any four consecutive quarters during the agreement. You must surpass it to qualify for new incentives after a dip; credits are paid only if workloads show continuous, uninterrupted growth.

Example from the source (high watermark): Year 1 spend grows, incentives received; Year 2 spend dips significantly, no incentives; Year 3 spend grows compared to Year 2 but stays below the Year 1 peak, no incentives.

### Full case scenario

A customer signs a RaMP Agreement for a $1,000,000 USD General Workload Type Projected Annual Run Rate on Jan 1, 2026, spends $100,000 in Q2 2026, $150,000 in Q3 2026, $200,000 in Q4 2026 and $250,000 in Q1 2027 (steady state), and keeps spending $250,000 per quarter in 2027. Partner Services Funds equal 20% of the workload Annual Run Rate ($200,000 USD), paid upon meeting the PSF payout requirements. Google Cloud Service Credits equal 25% of the incremental eligible spend each quarter ($250,000 USD in total), so total incentives are $450,000 USD.

### Disbursement and restrictions

- RaMP incentives are applied towards fees from tagged workloads on the customer's primary billing account. Progress is tracked in "Track the status of your conditional incentives".
- **Google Cloud Services Credits payout:** within 45 days of each calendar quarter-end, beginning with the quarter-end falling on June 30, 2026; the first set for agreements executed through June 30, 2026 is deposited by August 15, 2026 into the primary invoiced billing account (or, as applicable, the primary sub-account associated with the Relevant Customer).
- **Partner Services Funds payout:** tied to both statements of work completion and consumption milestones from incremental eligible spend on the RaMP 2026 SKU group.
- **Training and Implementation Services Funds; Google Cloud Consulting Services Funds:** issued using an Order Form for eligible, registered workloads; they can partially or fully fund the project as defined in the Statement of Work (SOW).
- **Expiration:** if a workload is not fully migrated before the RaMP Agreement expires, all future incentives for that workload growth are void.
- **Rollover:** workloads where migration work has started cannot be rolled over into a new RaMP Agreement.

## Options / Props

### Workload types

| Workload type | Workload type details |
| --- | --- |
| Analytics | Migration of new Data Lake and Data Warehouse environments from on-premises (for example Teradata, Cloudera) and cloud platforms (for example Snowflake, Redshift, Databricks) to BigQuery or Managed Service for Apache Spark on Google Cloud. |
| Database | Migration of any database from any source environment (on-premise or another cloud) to managed first-party Google Cloud database products: Cloud SQL (Postgres, MySQL, SQL Server), AlloyDB for PostgreSQL, AlloyDB Omni, Spanner, Spanner Omni, Bigtable, Memorystore, Firestore. |
| Modern infrastructure (Google Kubernetes Engine (GKE), Cloud Run, Arm or Axion) | Deployment of workloads on Google Cloud utilizing GKE, Cloud Run, or Arm or Axion. |
| Oracle | Deployment of Oracle Databases alongside custom or first-party Oracle applications (E-Business Suite, PeopleSoft, JD Edwards, Siebel, Hyperion, ATG Web Commerce, or Fusion Middleware) on Compute Engine within Google Cloud. |
| VMware | Deployment of VMware VMs on Google Cloud sourced from on-premises, colocation, or other VMware clouds. The VMs must reside on Google Cloud VMware Engine or, if replatformed, Compute Engine or GKE, provided at least 75% of the source scope are VMware VMs. |
| Windows | Any application or server environment running on a Windows Server OS that is deployed and hosted on Google Cloud (on Compute Engine or VMware Engine). |
| General | Any other RaMP-eligible application, dataset, service, or IT process that can be effectively migrated or refactored to run on Google Cloud (some service exclusions may apply). |

Workload Types are identified in the RaMP assessment and receive a unique Workload ID number in the RaMP Agreement. A RaMP workload is a collection of resources within a Google Cloud project that function together to achieve a business outcome and drive spend on Google Cloud.

### Credits scenario (USD)

| Year | Metric | Q1 | Q2 | Q3 | Q4 | Total per year |
| --- | --- | --- | --- | --- | --- | --- |
| 2026 | Google Cloud Eligible spend | $0 | $100,000 | $150,000 | $200,000 | $450,000 |
| 2026 | Incremental Eligible spend | $0 | $100,000 | $150,000 | $200,000 | $450,000 |
| 2026 | Google Cloud Service Credits | $0 | $25,000 | $37,500 | $50,000 | $112,500 |
| 2027 | Google Cloud Eligible spend | $250,000 | $250,000 | $250,000 | $250,000 | $1,000,000 |
| 2027 | Incremental Eligible spend | $250,000 | $150,000 | $100,000 | $50,000 | $550,000 |
| 2027 | Google Cloud Service Credits | $62,500 | $37,500 | $25,000 | $12,500 | $137,500 |
| 2028 | Google Cloud Eligible spend | $250,000 | $250,000 | $250,000 | $250,000 | $1,000,000 |
| 2028 | Incremental Eligible spend | $0 | $0 | $0 | $0 | $0 |
| 2028 | Google Cloud Service Credits | $0 | $0 | $0 | $0 | $0 |

## Notes

- Snippet taken from https://docs.cloud.google.com/migration-center/docs/ramp-workload-tagging (the user guide has no code of its own and refers to that page for tagging). Flags checked against the gcloud 593.0.0 help for `gcloud resource-manager tags bindings list` (`--parent` is required).
- The source calls the assessment offer a free migration assessment and sends you to your Google Cloud account team to start; it also shows the Workload ID in the RaMP Agreement and the Cloud Billing Workloads page.
- RaMP terms govern eligibility; the figures above are the source's examples and the RaMP Terms (https://cloud.google.com/terms/ramp) are authoritative.
- Billing and credit tracking belong to Cloud Billing, not to this skill; see "Track the status of your conditional incentives" in the Cloud Billing documentation.
- Adapted from the official docs: the workload tagging page (https://docs.cloud.google.com/migration-center/docs/ramp-workload-tagging) writes the gcloud `--parent` as `//cloudresourcemanager.googleapis.com/projects/PROJECT_ID`, while the same page's Terraform example writes `projects/PROJECT_NUMBER`. The gcloud help for `gcloud resource-manager tags bindings create` ("Full resource name of the resource to attach to the tagValue", example `--parent=//cloudresourcemanager.googleapis.com/projects/1234`, `gcp-foundation`) and the Cloud Resource Manager v3 Discovery document (`TagBinding.parent`, "E.g. `//cloudresourcemanager.googleapis.com/projects/123`") use the project number, so the gcloud examples use `PROJECT_NUMBER`. Whether the project ID is also accepted is not confirmed.
- Source: https://docs.cloud.google.com/migration-center/docs/ramp-user-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [ramp-workload-tagging.md](./ramp-workload-tagging.md)
- [ramp-overview.md](./ramp-overview.md)
