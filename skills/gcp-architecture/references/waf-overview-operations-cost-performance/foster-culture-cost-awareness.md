---
source: https://docs.cloud.google.com/architecture/framework/cost-optimization/foster-culture-cost-awareness
---

# Foster a culture of cost awareness

This cost optimization principle promotes cost awareness across the organization and ensures team members have the cost information they need to make informed decisions. Team members across all cloud user roles (analyst, architect, developer, administrator) can help reduce the cost of Google Cloud resources, not only a few centralized stakeholders focused on initial architecture decisions.

## Signature / Usage

### Principle overview

Stakeholders (product owners, developers, deployment engineers, administrators, financial analysts) need visibility into relevant cost data and its relationship to business value. When provisioning and managing resources they need:

- Projected resource costs: cost estimates at design and deployment time.
- Real-time resource usage costs: up-to-date data for ongoing monitoring and budget validation.
- Costs mapped to business metrics: insight into how spending affects KPIs, to identify cost-effective strategies.

Not everyone needs raw cost data, but cost awareness across all roles is crucial because individual decisions affect costs. Whether through a centralized FinOps team or a distributed model, establishing accountability is crucial.

### Provide organization-wide cost visibility

- Standardize cost calculation and budgeting: a consistent method to determine full costs after factoring in discounts and shared costs; clear, standardized budgeting processes.
- Use standardized cost management and visibility tools: real-time insights and regular (for example, weekly) cost progression snapshots; cloud provider tools (Google Cloud Billing dashboard), third-party solutions, or open-source solutions like the Cost Attribution solution.
- Implement a cost allocation system: allocate a portion of the overall cloud budget to each team or project to give a sense of ownership.
- Promote transparency: encourage teams to discuss cost implications during design and decision-making; create a safe and supportive environment for sharing ideas and concerns related to cost optimization; some organizations use leaderboards or recognition programs. If raw cost data cannot be shared due to business concerns, share aggregated metrics (total cost for an environment or feature) or relative metrics (average cost per transaction or user).

### Understand how cloud resources are billed

- Pricing might vary across regions; some resources are billed monthly at a fixed price and others based on usage.
- Use the Google Cloud pricing calculator and product-specific pricing information (for example, GKE pricing).

### Understand resource-based cost optimization options

Explore strategies per resource type: rightsizing, autoscaling, and adopting serverless technologies where appropriate. Examples:

- Cloud Run instance-based billing (CPUs always allocated across the instance lifecycle) handles predictable, steady traffic more cost-effectively than the default request-based billing.
- BigQuery capacity commitments save money on data analysis.
- GKE provides detailed metrics to understand cost optimization options.
- Understand network pricing and how it affects data transfer costs; for example, reduce data transfer costs for external Application Load Balancer by using Cloud CDN or Google Cloud Armor.

### Understand discount-based cost optimization options

- Committed use discounts (CUDs): for resources with predictable and steady usage; significant price reductions in exchange for committing to specific usage over a period (typically one to three years); CUD auto-renewal avoids manually repurchasing commitments.
- Sustained use discounts: for certain products like Compute Engine and GKE, automatic discount credits after continuous usage beyond duration thresholds.
- Spot VMs: for fault-tolerant and flexible workloads; significantly lower cost than regular VMs, but "Compute Engine might preemptively stop or delete Spot VMs to reclaim capacity"; suitable for batch jobs that tolerate preemption and don't have high availability requirements.
- Discounts for specific product options: for example BigQuery discounts when you purchase dedicated or autoscaling query processing capacity.
- Evaluate and choose the options that align with workload characteristics and usage patterns.

### Incorporate cost estimates into architecture blueprints

Encourage teams to develop architecture blueprints that include cost estimates for different deployment options and configurations, to compare costs proactively.

### Use a consistent and standard set of labels for all your resources

- Labels track costs and identify and classify resources; use them to allocate costs to projects, departments, or cost centers and to filter cost and usage data by audience.
- Define a formal labeling policy aligned with the needs of main stakeholders.
- Use automation tools like Terraform to enforce labeling on every created resource; the open-source cost attribution solution further enhances visibility and attribution.

### Share cost reports with team members

- Periodic cost reports: tailor them to target audiences so they are relevant and actionable without unnecessary detail; conventionally spreadsheet exports, with automated emails and specialized dashboards as more effective methods; setting up tailored reports is a foundational step toward more real-time and interactive cost visibility and management.
- Automated notifications: proactively notify stakeholders (for example through email or chat) about cost anomalies, budget thresholds, or optimization opportunities.
- Google Cloud dashboards: built-in billing dashboards; FinOps hub monitors savings and gives recommendations (an AI engine recommends optimization opportunities for deployed resources; access can be controlled with role-based access control, RBAC).
- Custom dashboards: export cost data to an analytics database such as BigQuery and connect a visualization tool like Data Studio for interactive reports with fine-grained, role-based access.
- Multicloud cost reports: a unified view of costs across all cloud providers; use BigQuery to centralize cost data and Data Studio for team-specific reports.

## Options / Props

| Report / option type | Purpose | Products named |
| --- | --- | --- |
| Periodic cost reports | Regular, audience-tailored spend reports | automated emails, dashboards |
| Automated notifications | Alert on anomalies, budget thresholds, opportunities | email, chat |
| Google Cloud dashboards | Cost breakdowns and recommendations | built-in billing dashboards, FinOps hub |
| Custom dashboards | Interactive reports with role-based access | BigQuery, Data Studio |
| Multicloud cost reports | Unified view across providers | BigQuery, Data Studio |

## Notes

- Source inconsistency: the source recommends tools "that provide real-time insights into cloud spending", such as the Cloud Billing dashboard. Cloud Billing cost data is not real time: The Cloud Billing documentation (https://docs.cloud.google.com/billing/docs/how-to/budgets, retrieved 2026-11-30) states that "After you create a budget, it may take several hours before receiving the first email or Pub/Sub notification. Additionally, there is a delay between your use of Google Cloud resources, and the usage costs reporting to Cloud Billing." The programmatic notifications documentation (https://docs.cloud.google.com/billing/docs/how-to/budgets-programmatic-notifications, retrieved 2026-11-30) states that "Budget notifications are sent to the Pub/Sub topic multiple times per day with the current status of your budget." Treat Cloud Billing reports and budget alerts as delayed views of spending. The same applies to the "Real-time resource usage costs" bullet above. Cloud Billing is covered by gcp-foundation.
- Billing, budgets, and labels as resource-hierarchy features belong to the `gcp-foundation` skill.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/cost-optimization/foster-culture-cost-awareness (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [cost-optimization.md](./cost-optimization.md)
- [align-cloud-spending-business-value.md](./align-cloud-spending-business-value.md)
- [optimize-resource-usage.md](./optimize-resource-usage.md)
