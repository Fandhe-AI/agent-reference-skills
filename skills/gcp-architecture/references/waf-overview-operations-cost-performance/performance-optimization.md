---
source: https://docs.cloud.google.com/architecture/framework/performance-optimization
---

# Performance optimization pillar overview

The performance optimization pillar provides recommendations to optimize the performance of workloads in Google Cloud. It is intended for architects, developers, and administrators who plan, design, deploy, and manage workloads.

## Signature / Usage

### Why and trade-offs

- The recommendations can help operate efficiently, improve customer satisfaction, increase revenue, and reduce cost. Example from the source: when backend processing time decreases, users experience faster response times, which can lead to higher user retention and more revenue.
- Performance optimization can involve a trade-off between performance and cost, but can sometimes reduce costs: autoscaling provides predictable performance by ensuring resources aren't overloaded and removes unused resources during low load.

### Performance optimization process

"Performance optimization is a continuous process, not a one-time activity." The ongoing cycle has four stages:

1. Define requirements: define granular performance requirements for each layer of the application stack before design and development; consider key workload characteristics and performance expectations to plan resource allocation.
2. Design and deploy: use elastic and scalable design patterns that help meet performance requirements.
3. Monitor and analyze: monitor performance continually by using logs, tracing, metrics, and alerts.
4. Optimize: consider potential redesigns as applications evolve; rightsize cloud resources and use new features to meet changing performance requirements. Continue the cycle of monitoring, re-assessing requirements, and adjusting the cloud resources.

### Core principles

- Plan resource allocation
- Take advantage of elasticity
- Promote modular design
- Continuously monitor and improve performance

AI/ML-specific guidance is in AI and ML perspective: Performance optimization (https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/performance-optimization).

### Agent skill

The pillar has an agent skill, `google-cloud-waf-performance-optimization`. Install and update commands:

```bash
npx skills add google/skills --skill google-cloud-waf-performance-optimization
```

```bash
npx skills update
```

- When prompted, specify the AI agents for which to install the skill and the installation scope (project or global).
- If `npx` is not available, install Node.js (includes `npm` and `npx`).

## Options / Props

| Stage | Action |
| --- | --- |
| Define requirements | Granular performance requirements per application stack layer, before design |
| Design and deploy | Elastic and scalable design patterns |
| Monitor and analyze | Logs, tracing, metrics, alerts |
| Optimize | Redesign if needed, rightsize, use new features |

## Notes

- Google also publishes these guidelines as Agent Skills (`google-cloud-waf-*`), installed with the command above; this page is this repository's own distillation of the same official page.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/performance-optimization (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [framework.md](./framework.md)
- [plan-resource-allocation.md](./plan-resource-allocation.md)
- [elasticity.md](./elasticity.md)
- [promote-modular-design.md](./promote-modular-design.md)
- [continuously-monitor-and-improve-performance.md](./continuously-monitor-and-improve-performance.md)
