---
source: https://docs.cloud.google.com/architecture/framework/operational-excellence
---

# Operational excellence pillar overview

The operational excellence pillar of the Well-Architected Framework provides recommendations to operate workloads efficiently on Google Cloud. It covers designing, implementing, and managing cloud solutions that provide value, performance, security, and reliability, and helps continuously improve and adapt workloads.

## Signature / Usage

### Approach

- Embrace automation, orchestration, and data-driven insights.
  - Automation helps to eliminate toil and builds guardrails around repetitive tasks.
  - Orchestration helps to coordinate complex processes.
  - Data-driven insights enable evidence-based decision-making.
- These practices optimize cloud operations, reduce costs, improve service availability, and enhance security.
- Operational excellence goes beyond technical proficiency: it includes a cultural shift that encourages continuous learning and experimentation. Teams must be empowered to innovate, iterate, and adopt a growth mindset; the culture fosters collaboration where individuals share ideas, challenge assumptions, and drive improvement.

### Core principles

1. Ensure operational readiness and performance using CloudOps: define service level objectives (SLOs) and perform comprehensive monitoring, performance testing, and capacity planning.
2. Manage incidents and problems: minimize the impact of cloud incidents and prevent recurrence through comprehensive observability, clear incident response procedures, thorough retrospectives, and preventive measures.
3. Manage and optimize cloud resources: right-sizing, autoscaling, and effective cost monitoring tools.
4. Automate and manage change: automate processes, streamline change management, and alleviate the burden of manual labor.
5. Continuously improve and innovate: ongoing enhancements and new solutions to stay competitive.

### Agent skill

The pillar has an agent skill, `google-cloud-waf-operational-excellence`, in the Google Agent Skills repository. Install and update commands:

```bash
npx skills add google/skills --skill google-cloud-waf-operational-excellence
```

```bash
npx skills update
```

- When prompted, specify the AI agents for which to install the skill and the installation scope (project or global).
- If `npx` is not available, install Node.js (includes `npm` and `npx`).
- AI/ML-specific guidance is in the AI and ML perspective: Operational excellence page of the framework (https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/operational-excellence).

## Options / Props

### Audiences

| Audience | What the pillar offers |
| --- | --- |
| Managers and leaders | A framework to establish and maintain operational excellence in the cloud and to ensure that cloud investments deliver value and support business objectives. |
| Cloud operations teams | Guidance to manage incidents and problems, plan capacity, optimize performance, and manage change. |
| Site reliability engineers (SREs) | Best practices to achieve high levels of service reliability, including monitoring, incident response, and automation. |
| Cloud architects and engineers | Operational requirements and best practices for the design and implementation phases, to help ensure solutions are designed for operational efficiency and scalability. |
| DevOps teams | Guidance about automation, CI/CD pipelines, and change management, to help enable faster and more reliable software delivery. |

## Notes

- Google also publishes these guidelines as Agent Skills (`google-cloud-waf-*`), installed with the command above; this page is this repository's own distillation of the same official page.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/operational-excellence (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [framework.md](./framework.md)
- [operational-readiness-and-performance-using-cloudops.md](./operational-readiness-and-performance-using-cloudops.md)
- [manage-incidents-and-problems.md](./manage-incidents-and-problems.md)
- [manage-and-optimize-cloud-resources.md](./manage-and-optimize-cloud-resources.md)
- [automate-and-manage-change.md](./automate-and-manage-change.md)
- [continuously-improve-and-innovate.md](./continuously-improve-and-innovate.md)
