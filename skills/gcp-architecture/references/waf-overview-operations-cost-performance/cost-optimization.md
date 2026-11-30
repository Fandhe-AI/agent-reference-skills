---
source: https://docs.cloud.google.com/architecture/framework/cost-optimization
---

# Cost optimization pillar overview

The cost optimization pillar describes principles and recommendations to optimize the cost of workloads in Google Cloud. Its four core principles align with the core tenets of cloud FinOps.

## Signature / Usage

### Audience

- CTOs, CIOs, CFOs, and other executives responsible for strategic cost management.
- Architects, developers, administrators, and operators who make decisions that affect cost at all stages of an organization's cloud journey.

### On-premises versus cloud cost models

- On-premises IT costs include capital expenditure (CapEx) and operational expenditure (OpEx); hardware and software assets are acquired and their acquisition costs are depreciated over the operating life of the assets.
- In the cloud, costs for most resources are treated as OpEx, incurred when resources are consumed. "This fundamental difference underscores the importance of the following core principles of cost optimization."
- Some Google Cloud services (like Compute Engine sole-tenant nodes) might be classifiable as capital expenditure; see the Sole-tenancy accounting FAQ (https://docs.cloud.google.com/compute/docs/nodes/sole-tenancy-accounting-faq).

### Core principles

1. Align cloud spending with business value: ensure resources deliver measurable business value by aligning IT spending with business objectives.
2. Foster a culture of cost awareness: people across the organization consider the cost impact of their decisions and have the cost information required to make informed decisions.
3. Optimize resource usage: provision only the resources you need and pay only for the resources you consume.
4. Optimize continuously: continuously monitor resource usage and costs and proactively adjust; identify and address potential cost inefficiencies before they become significant problems.

- FinOps is relevant to any organization regardless of size or maturity in the cloud.
- AI/ML-specific guidance is in AI and ML perspective: Cost optimization (https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/cost-optimization).

### Agent skill

The pillar has an agent skill, `google-cloud-waf-cost-optimization`. Install and update commands:

```bash
npx skills add google/skills --skill google-cloud-waf-cost-optimization
```

```bash
npx skills update
```

- When prompted, specify the AI agents for which to install the skill and the installation scope (project or global).
- If `npx` is not available, install Node.js (includes `npm` and `npx`).

## Options / Props

| Core principle | Summary |
| --- | --- |
| Align cloud spending with business value | Ensure that your cloud resources deliver measurable business value by aligning IT spending with business objectives. |
| Foster a culture of cost awareness | Ensure that people across your organization consider the cost impact of their decisions and activities, and have access to the cost information required to make informed decisions. |
| Optimize resource usage | Provision only the resources that you need, and pay only for the resources that you consume. |
| Optimize continuously | Continuously monitor your cloud resource usage and costs, and proactively make adjustments as needed to optimize your spending. |

## Notes

- Google also publishes these guidelines as Agent Skills (`google-cloud-waf-*`), installed with the command above; this page is this repository's own distillation of the same official page.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/cost-optimization (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [framework.md](./framework.md)
- [align-cloud-spending-business-value.md](./align-cloud-spending-business-value.md)
- [foster-culture-cost-awareness.md](./foster-culture-cost-awareness.md)
- [optimize-resource-usage.md](./optimize-resource-usage.md)
- [optimize-continuously.md](./optimize-continuously.md)
