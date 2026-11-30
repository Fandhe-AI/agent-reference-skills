---
source: https://docs.cloud.google.com/architecture/framework/cost-optimization/align-cloud-spending-business-value
---

# Align cloud spending with business value

This cost optimization principle aligns the use of Google Cloud resources with the organization's business goals: maximize the business value the resources provide and minimize total cost of ownership (TCO).

## Signature / Usage

### Principle overview

- When evaluating resource options, consider not only the cost of provisioning and using resources but also the cost of managing them.
- Example from the source: Compute Engine VMs might be a cost-effective option for hosting applications, but considering the overhead to maintain, patch, and scale the VMs, TCO can increase; serverless services like Cloud Run can offer greater business value, because lower operational overhead lets the team focus on core activities and increases agility.
- Factors to evaluate:
  - Provisioning and usage costs: expenses incurred when you purchase, provision, or consume resources.
  - Management costs: recurring expenses for operating and maintaining resources (patching, monitoring, scaling).
  - Indirect costs: costs to manage issues like downtime, data loss, or security breaches.
  - Business impact: potential benefits such as increased revenue, improved customer satisfaction, and faster time to market.
- Benefits: value-driven decisions (prioritize solutions with the greatest business value, consider short- and long-term cost); informed resource choice (teams can assess business value and TCO of deployment options); cross-team alignment (business, finance, and technical collaboration).

### Prioritize managed services and serverless products

Whenever possible, choose managed services and serverless products to reduce operational overhead and maintenance costs. Examples from the source:

- To run PostgreSQL, MySQL, or Microsoft SQL Server databases, use Cloud SQL instead of deploying those databases on VMs.
- To run and manage Kubernetes clusters, use Google Kubernetes Engine (GKE) Autopilot instead of deploying containers on VMs.
- For Apache Hadoop or Apache Spark processing, use Managed Service for Apache Spark; per-second billing can help achieve significantly lower TCO compared to on-premises data lakes.

### Balance cost efficiency with business agility

Balance controlling costs and optimizing utilization against the need for flexible infrastructure that lets you innovate rapidly, respond to changes, and deliver value faster.

- Adopt DORA metrics for software delivery performance. Metrics like change failure rate (CFR), time to detect (TTD), and time to restore (TTR) help identify and fix bottlenecks; reducing downtime and accelerating delivery achieves both operational efficiency and business agility.
- Follow Site Reliability Engineering (SRE) practices: focus on automation, observability, and incident response can reduce downtime and recovery time and raise customer satisfaction; minimizing downtime prevents revenue loss and avoids overprovisioning as a safety net to handle outages.

### Enable self-service optimization

Provide teams with self-service cost optimization tools, observability tools, and resource management platforms so they can provision, manage, and optimize resources autonomously. This fosters ownership, accelerates innovation, and lets teams respond quickly while being mindful of cost efficiency.

### Adopt and implement FinOps

Adopt FinOps to establish a collaborative environment where everyone is empowered to make informed decisions that balance cost and value; it fosters financial accountability and promotes effective cost optimization.

### Promote a value-driven and TCO-aware mindset

- Emphasize TCO and not just upfront costs. Use techniques like value stream mapping to visualize and analyze the flow of value through the software delivery process and identify improvements.
- Use unit costing for applications and services to understand cost drivers. Adopt unit economics to balance costs against revenue or business metrics (for example, revenue per customer or transaction volume) to measure unit margins and verify that increasing spend is driven by profitable growth; this helps distinguish operational inefficiency from healthy scaling and identify when further cloud investment is justified.

## Options / Props

| Recommendation | Products / mechanisms named |
| --- | --- |
| Prioritize managed services and serverless products | Cloud SQL, GKE Autopilot, Managed Service for Apache Spark, Cloud Run |
| Balance cost efficiency with business agility | DORA metrics (CFR, TTD, TTR), SRE practices |
| Enable self-service optimization | self-service cost optimization, observability, and resource management tools |
| Adopt and implement FinOps | FinOps |
| Promote a value-driven and TCO-aware mindset | value stream mapping, unit costing, unit economics |

## Notes

- Source inconsistency: the source lists "time to detect (TTD)" among DORA metrics. The DORA metrics guide (https://dora.dev/guides/dora-metrics/, retrieved 2026-11-30) states that "DORA has identified five software delivery performance metrics": change lead time, deployment frequency, failed deployment recovery time, change fail rate, and deployment rework rate. Time to detect is not one of them; track it as an operational (incident response) metric, separate from software delivery performance. The source's "time to restore (TTR)" corresponds to the earlier MTTR key, which DORA replaced with failed deployment recovery time ("the move from MTTR to Failed Deployment Recovery Time"). The "DORA metrics (CFR, TTD, TTR)" row in the table above restates the source.
- Cloud SQL belongs to the `gcp-databases-relational` skill; GKE Autopilot to `gcp-gke`; Managed Service for Apache Spark to `gcp-data-pipelines`; Cloud Run to `gcp-run`.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/cost-optimization/align-cloud-spending-business-value (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [cost-optimization.md](./cost-optimization.md)
- [foster-culture-cost-awareness.md](./foster-culture-cost-awareness.md)
