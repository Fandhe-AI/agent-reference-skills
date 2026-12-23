---
source: https://docs.cloud.google.com/architecture/migration-to-google-cloud-minimize-costs
---

# Migrate to Google Cloud: minimize costs

Guidance for minimizing the cost of single- and multi-region Google Cloud environments and of migrations across Google Cloud regions: assessing and projecting costs, setting cost reduction requirements and goals, cost governance and reduction processes, and adopting the cloud FinOps framework. It assumes familiarity with "Migrate to Google Cloud: Optimize your environment", whose optimization loop is largely applicable to minimizing costs too.

## Signature / Usage

### Assess your costs

#### Assess the cost of your current environments

- **Google Cloud billing model**: learn how the billing model and product pricing work.
- **Cloud Billing**: tools to track current and projected spending, pay your bill and optimize costs (for example budgets and budget alerts).
- **Discounts**: committed use discounts trade a commitment to a minimum level of resources for a specified term; gather information on the committed use discounts you purchased and what they apply to.
- **Carbon footprint**: measure and report it to establish a baseline to reduce as part of cost minimization.
- For access control and cost management resource setup see the Cloud Billing onboarding checklist.

#### Assess the cost of future migrations across regions

- Price of resources in the target region (Pricing Calculator); cost of multi-region resources (for example if a dual- or multi-region Cloud Storage bucket is in the same region as the target, you might not need to migrate its data because Cloud Storage handles replication); egress network traffic costs for transferring data between regions; time, training and other collateral costs.
- The Google Cloud rapid assessment and migration program provides free migration cost assessments and guides you through the migration with Google Cloud Consulting and partners.

#### Project the growth of your Google Cloud footprint

- Continuously monitor costs to establish cost governance processes and stay informed of current costs and their short-term projection; also develop a long-term growth strategy considering: business requirements (are environments still in line with the business requirements; anticipated demand increases); trends and patterns (use Google Cloud Observability monitoring, logging and profiling data to derive demand and traffic patterns); sustainable growth (how much growth current environments can sustain and when additional environments are needed; if the cost of growing an environment outweighs the benefits, consider provisioning a new one; consider the effect on carbon footprint).

### Establish your cost reduction requirements and goals

- A **requirement** expresses a need for improvement and need not be measurable (for example reduce the cost of computing services). A **goal** is a measurable property that might contribute to one or more requirements (for example reduce the costs of Compute Engine instances by 5%). The goals for a requirement should completely define its characteristics and let you measure progress.
- Evaluate the feasibility of each requirement with data from the cost assessment (for example whether small refactorings suffice or the design must be heavily modified). See "Establishing your optimization requirements and goals" in the optimizing document.

### Implement cost governance and reduction processes

Approach in this order: (1) monitor costs, (2) control resource provisioning, (3) reduce costs.

#### Monitor costs

1. **Regularly review billing reports**: Cloud Billing provides built-in reports on usage costs, invoices and statements, cost breakdowns and pricing tables; export billing data to BigQuery for further analysis.
2. **Configure labels and tags**: key-value pairs attached to resources for your own cost tracking and analysis (break down costs by label; chargebacks, audits and other cost allocation analysis by tags).
3. **Configure budget alerts**: track actual versus planned costs; set budgets and alerts early enough to act promptly.

#### Control resource provisioning

Provisioning tools: Google Cloud console, Google Cloud SDK, Cloud APIs, Terraform providers, modules and resources. Provisioning or scaling resources changes spending. Consider:

- **Adopt infrastructure as code**: manage provisioning like application code, reuse CI/CD and audit processes (for example manage IaC with Terraform; enforce policy compliance in the CI pipeline).
- **Review changes before applying them**: for example a mandatory human review step before applying any substantial change.
- **Document your environments and detect drift**: document each environment's characteristics, provisioned resources and preferred state of each resource; use Cloud Asset Inventory to analyze assets across projects and services, compare against the preferred state, decommission unmanaged resources and restore managed ones.
- **Configure Organizational policies**: use the Organization Policy Service to enforce constraints (for example restrict use of certain products or creation of certain resources).
- **Configure quotas**: set your own quota limits up to a cap (for example limit Compute Engine instances in a region).
- **Adopt least privilege access methods**: grant the least privileges to users and service accounts to avoid privilege escalation that bypasses reviews.

#### Reduce costs

- "Reducing costs" means designing and implementing processes and mechanisms to meet your cost reduction goals; they can be reactive (act as a consequence of another action or status change) or proactive (anticipate them), and many are both. Recommendations:
  - **Evaluate usage discounts**: committed use discounts; sustained use discounts for Compute Engine resources used for more than a certain period of the billing cycle.
  - **Decommission unneeded resources**: assess each resource's effect on cost and the effect of decommissioning; use idle resources and idle VM recommendations.
  - **Rightsize over provisioned resources**: use Google Cloud Observability data; apply machine type recommendations for Compute Engine instances.
  - **Configure automatic scaling**: for example Compute Engine autoscaling of managed instance groups based on load.
  - **Migrate to managed services**: reduce operational costs and eliminate toil (for example from a self-managed Kubernetes cluster on Compute Engine to GKE).
  - **Derive patterns**: use Observability data to build demand models and proactively scale up before heavy demand periods and down when not needed.
  - **Schedule low-priority workloads efficiently**: shut them down when not needed or run them in more affordable environments such as Spot VMs instead of Compute Engine or GKE.
  - **Manage the data lifecycle**: delete unneeded data, keep aggregated data in long-term storage, move infrequently needed data to cheaper systems; Cloud Storage Object Lifecycle Management and the Autoclass feature.
  - **Reduce costs of specific Google Cloud services**: see the Well-Architected Framework cost optimization pillar.

#### Reduce costs of single-region environments

- Resources are typically distributed across multiple zones in the region to reduce the effects of zonal outages. Replicating across zones usually costs more than provisioning in a single zone but potentially provides better reliability. (Source example: "If you have multiple replicas of that workload running on Compute Engine instances in different regions, that workload is less likely to suffer due to a zonal outage.")
- Assess the reliability requirements of workloads, processes and data to decide what to replicate across zones and what tolerates a zonal outage; for example a zonal deployment for non-business-critical batch workloads and multi-zone replication for more critical workloads, processes and data. See "Migrate across Google Cloud regions: Design resilient single-region environments on Google Cloud".

#### Reduce the costs of multi-region environments

Also consider the single-region recommendations.

- **Multi-region resources**: replication across regions usually costs more than a single region (for example dual- and multi-region Cloud Storage buckets have different prices and inter-region replication charges). Use multi-region replication only when needed for reliability requirements; for data or non-critical workloads that don't need it, use a single-region bucket or deploy to a single region or even a single zone.
- **Region-specific prices**: prices vary by region (for example Compute Engine). You might deploy some workloads to the cheapest region if they tolerate the added latency of dependencies in other regions and aren't subject to regulatory requirements fixing the region. Assess whether inter-region network traffic cost negates the savings.
- **Network egress costs**: inter-region traffic is charged as egress. Minimize it by concentrating closely related resources in the same region (for example provision the Compute Engine instance in a region where the bucket replicates its data).

#### Minimize the costs of migrations across Google Cloud regions

- Migrating across regions helps expand to multiple regions and meet resource locality regulations. See "Migrate across Google Cloud regions: Get started". Also consider the multi-region recommendations.
- **Data replication**: compare a self-managed migration with replication features of Google Cloud products (for example migrating regional bucket data to another single-region bucket in the target region versus a multi-region bucket where Cloud Storage handles replication).
- **Data migration strategy**: choose strategies that minimize costs (for example with a Y (writing and reading) strategy workloads write to both source and target regions, so only historical data needs to be transferred). See "Migration to Google Cloud: Transfer your large datasets", which also applies across regions.

### Adopt the cloud FinOps framework

- The guidance is designed to be followed incrementally to bring cloud expenditure under control. When ready, adopt the cloud FinOps framework: "a transformational change that brings technology, finance, and business together to drive financial accountability and accelerate business value realization." See "Getting Started with FinOps on Google Cloud".

## Options / Props

### Cost governance order

| Step | Practices |
|---|---|
| 1. Monitor costs | Review billing reports (export to BigQuery); labels and tags; budget alerts |
| 2. Control resource provisioning | IaC; review changes; document environments and detect drift (Cloud Asset Inventory); organization policies; quotas; least privilege |
| 3. Reduce costs | Usage discounts; decommission; rightsize; autoscale; managed services; derive patterns; schedule low-priority workloads (Spot VMs); data lifecycle (Object Lifecycle Management, Autoclass) |

### Region strategy cost levers

| Environment | Lever | Source guidance |
|---|---|---|
| Single-region | Multi-zone vs single zone | Multi-zone usually costs more but improves reliability; match to workload criticality |
| Multi-region | Multi-region resources | Use only when reliability requirements need it |
| Multi-region | Region-specific prices | Deploy to a cheaper region only if latency and regulation allow and egress doesn't negate savings |
| Multi-region | Network egress | Co-locate closely related resources |
| Cross-region migration | Data replication | Compare self-managed migration with product replication |
| Cross-region migration | Data migration strategy | Y (writing and reading) transfers only historical data |

## Notes

- Source: https://docs.cloud.google.com/architecture/migration-to-google-cloud-minimize-costs (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- No prices are copied; see the Google Cloud pricing pages the source links (pricing, Cloud Storage pricing, VPC network pricing).
- Billing, quotas and organization policies belong to gcp-foundation; Cloud Storage lifecycle to gcp-storage; Cloud Observability to gcp-observability; Terraform to gcp-iac.

## Related

- [migration-to-gcp-getting-started-path-and-help.md](./migration-to-gcp-getting-started-path-and-help.md)
- [migration-to-google-cloud-best-practices-planning-operations.md](./migration-to-google-cloud-best-practices-planning-operations.md)
