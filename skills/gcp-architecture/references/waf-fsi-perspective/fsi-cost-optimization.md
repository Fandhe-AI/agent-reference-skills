---
source: https://docs.cloud.google.com/architecture/framework/perspectives/fsi/cost-optimization
---

# FS perspective: Cost optimization

Principles and recommendations to optimize the cost of financial services (FS) workloads in Google Cloud, aligned with the cost optimization pillar of the Well-Architected Framework. Robust cost optimization for FS workloads requires "the ability to identify wasteful versus value-driving resource utilization" and "an embedded culture of financial accountability". A single central team cannot drive cost optimization across an entire organization: it might yield some success in the initial stages of cloud adoption or for non-critical workloads, but it is not sustainable as resource usage or regulatory scrutiny increases, and project teams that own the products might resist changes made by an external team. Spend data must be highly visible and engineers close to the workloads must be motivated to act.

Core principles: identify waste by using Google Cloud tools; identify value by analyzing and enriching spend data; allocate spend to drive accountability; drive accountability and motivate engineers to take action; focus on value and TCO rather than cost.

## Signature / Usage

### Identify waste by using Google Cloud tools

- **Use automation and AI to systematically identify what to optimize**: Active Assist provides intelligent recommendations across services such as Cloud Run (microservices), BigQuery (data analytics), Compute Engine (core applications), and Cloud SQL (relational databases). Active Assist recommendations are provided at no cost and without any configuration by you; they help identify idle resources and underutilized commitments.
- **Centralize FinOps monitoring and control through a unified interface**: Cloud Billing reports and the FinOps hub give comprehensive cost monitoring, vital for financial auditors and internal finance teams to track cloud spend, assess financial posture, evaluate FinOps maturity across business units or cost centers, and provide a consistent financial narrative.

### Identify value by analyzing and enriching spend data

Active Assist is effective at identifying obvious waste, but pinpointing value is harder, particularly when workloads are on unsuitable products or lack clear alignment with business value. For FS workloads, business value extends beyond cost reduction to risk mitigation, regulatory adherence, and competitive advantage. Understand spend at multiple levels: where it comes from, what business function it drives, and the technical feasibility of refactoring or optimizing the workload.

The data-information-knowledge-wisdom (DIKW) pyramid refines raw cloud spending data into actionable insights:

- **Data**: raw, unprocessed usage and cost data; the central FinOps team uses Cloud Billing invoices, billing exports, and Cloud Monitoring. Example data point: a VM named `app1-test-vmA` ran for 730 hours in `us-central1` and cost USD 70.
- **Information**: the central FinOps team structures raw data with Cloud Billing reports and the FinOps hub to answer questions like "What categories of resources are people spending money on?" Example: USD 1,050 total on VMs of machine type n4-standard-2 across two US regions.
- **Knowledge**: enrich information with business context about *who* spent money and for *what purpose*, using tagging, labeling, resource hierarchy, billing accounts, and custom Looker dashboards. Example: the `app1` testing team in the US spent USD 650 during the second week of July as part of a stress testing exercise.
- **Wisdom**: product and application teams assess the business value of spending and make strategic decisions. Example questions: is the USD 5,000 spent on a data analytics pipeline generating business value; could the pipeline be re-architected to be more efficient without reducing performance?

Recommendations for analyzing spend data:

- **Analyze spend data provided by Google Cloud**: start with detailed Cloud Billing data exported to BigQuery and data in Monitoring logs; structure it and enrich it with business context.
- **Visualize data through available tooling**: augment built-in dashboards with custom reporting using Data Studio on top of BigQuery exports; finance teams can contextualize spend against financial metrics, regulatory reporting requirements, and business unit profitability, giving executives a clear financial narrative.

### Allocate spend to drive accountability

Cost allocation attaches business-relevant metadata to cloud resources. Example: tag a Banking-AppDev team's resource with `team=banking_appdev`. "Ideally, you should allocate 100% of your cloud costs to the source of the spending"; in practice you might start with a lower target because building the metadata structure is a complex effort.

Metadata strategy:

- **Validity**: tags must help identify business-related KPIs and regulatory requirements (critical for internal chargebacks, regulatory reporting, and aligning spend with business-unit goals). Example tags: `team=banking_appdev`, `region=emea`, `product=frontend`.
- **Automation**: enforce tagging through automation for high compliance; manual tagging is prone to errors and inconsistency, "unacceptable in FS environments where auditability and financial accuracy are paramount". Automated tagging categorizes resources correctly at creation.
- **Simplicity**: measure simple, uncorrelated factors; keep allocation rules as simple as possible; avoid overengineering rules for highly specific (*edge*) cases, because complex rules lead to confusion and resistance.

Granularity depends on business needs (product level, cost center, or per environment: development, staging, production):

- Use the project hierarchy as a natural starting point. Projects are points of policy enforcement; by default IAM permissions, security policies, and cost are attributed to projects and folders. Billing exports show the folder hierarchy and associated projects. If the resource hierarchy reflects the organization's accountability structure for spend, this is the simplest way to implement cost allocation.
- Use tags and labels for additional granularity (detailed breakdowns by application and environment in billing exports).
- Often combine the project hierarchy with tagging and labeling, following validity, automation, and simplicity.

### Drive accountability and motivate engineers to take action

The cloud FinOps team drives cost and value consciousness; product and engineering teams take the optimization actions and are accountable for the cost behavior and business value of their FS workloads.

- **Establish a centralized FinOps team for governance**: "Cloud FinOps practices don't grow organically." The team builds required processes, tools, and guidance; creates, communicates, and enforces policies (mandatory tagging, budget reviews, optimization processes); encourages engineering teams to be accountable for cost; intervenes when teams don't take ownership.
- **Get executive sponsorship and mandates**: senior leadership (CTO, CFO, CIO) must champion an organization-wide shift to a FinOps culture: prioritizing cost accountability, allocating resources, ensuring cross-functional participation, driving compliance.
- **Incentivize teams to optimize cost**: reinvest a portion of savings in the teams that achieved them; publicly recognize and celebrate efforts and successes; use gamification to reward teams; integrate efficiency metrics into performance goals.
- **Implement showback and chargeback techniques**: give teams clear visibility into the resources and costs they own; assign financial responsibility to appropriate individuals; use formal mechanisms to enforce rigorous tagging and transparent rules for allocating shared costs.

### Focus on value and TCO rather than cost

Consider long-term total cost of ownership (TCO). Example: self-hosting a database may seem cheaper than a managed database service like Cloud SQL, but hidden costs include dedicated engineering effort for patching, scaling, security hardening, and disaster recovery, which are critical requirements for FS workloads. Managed services provide significantly higher long-term value, robust compliance capabilities, built-in reliability features, and reduced operational overhead.

- **Use product-specific techniques and tools for resource optimization** (see table).
- **Take advantage of discounts**: individual product and engineering teams typically manage resource optimization; the central FinOps team optimizes billing rates because it has visibility across the organization, can aggregate requirements, and maximize commitment-based discounts.
  - Enterprise discounts: negotiated discounts based on a commitment to a minimum total spend on Google Cloud at a reduced billing rate.
  - Resource-based CUDs: commitment to use a minimum quantity of Compute Engine resources over one or three years; applicable to resources in a specific region. For most Cloud Billing accounts, Google Cloud enables resource-based CUD sharing and shares CUDs across all projects associated with the account.
  - Spend-based CUDs: commitment to spend a minimum amount on a particular product over one or three years; applicable at the billing account level; applied regionally or globally depending on the product.
  - "You can achieve significant savings by using CUDs on top of enterprise discounts."
  - Other approaches: Spot VMs for fault-tolerant and flexible workloads ("more than 80% cheaper than regular VMs"); BigQuery pricing models (on-demand pricing and edition-based pricing based on commitments and autoscaling requirements; with significant BigQuery usage choose an appropriate edition to reduce cost per slot); evaluate regions against cost objectives, latency, and compliance requirements, using the Google Cloud Region Picker for trade-offs between cost, sustainability, and latency.

## Options / Props

| Product | Cost-optimization tools and features the source names |
|---------|-------------------------------------------------------|
| Compute Engine | Autoscaling, custom machine types, Spot VMs |
| Google Kubernetes Engine | Cluster autoscaler, node auto-provisioning |
| Cloud Storage | Object Lifecycle Management, Autoclass |
| BigQuery | Capacity-based pricing, cost-optimization techniques (best practices) |
| Google Cloud VMware Engine | Committed use discounts (CUDs), optimized storage, other cost optimization strategies |

| Discount type | Commitment | Scope |
|---------------|-----------|-------|
| Enterprise discounts | Minimum total spend on Google Cloud | Negotiated, at a reduced billing rate |
| Resource-based CUDs | Minimum quantity of Compute Engine resources, one or three years | Specific region; shared across projects of the Cloud Billing account for most accounts |
| Spend-based CUDs | Minimum spend on a particular product, one or three years | Billing account level; regional or global depending on the product |

| DIKW layer | Owner in the source | Tools named |
|------------|---------------------|-------------|
| Data | Central FinOps team | Cloud Billing invoices, billing exports, Cloud Monitoring |
| Information | Central FinOps team | Cloud Billing reports, FinOps hub |
| Knowledge | Central FinOps team | Tagging, labeling, resource hierarchy, billing accounts, custom Looker dashboards |
| Wisdom | Product and application teams | Contextualized knowledge for strategic decisions |

## Notes

- Source: https://docs.cloud.google.com/architecture/framework/perspectives/fsi/cost-optimization (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says "Spot VMs are more than 80% cheaper than regular VMs"; the Compute Engine Spot VMs documentation (https://docs.cloud.google.com/compute/docs/instances/spot, retrieved 2026-11-30) states that Spot VMs are offered at discounts of up to 91% for many machine types, GPUs, TPUs and Local SSDs, and that Spot prices can change up to once every day. An implementer must not use a fixed 80% saving in cost models and must check current Spot prices for the machine type and region. Spot VMs are covered by gcp-compute.
- The USD amounts in the DIKW examples are the source's illustrative data points, not prices. Pricing pages linked by the source: https://cloud.google.com/bigquery/pricing#capacity-compute-pricing and https://cloud.google.com/bigquery/pricing#on-demand-compute-pricing.
- The tables in Options / Props summarize the source's prose and lists; the source has no such tables.
- The source's DIKW pyramid diagram is described only through the text of the four layers.
- Product-level how-to belongs to `gcp-foundation` (billing, resource hierarchy, tags, labels), `gcp-compute`, `gcp-gke`, `gcp-storage`, `gcp-bigquery`.

## Related

- [fsi.md](./fsi.md)
- [fsi-performance-optimization.md](./fsi-performance-optimization.md)
- [fsi-operational-excellence.md](./fsi-operational-excellence.md)
