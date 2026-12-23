---
source: https://docs.cloud.google.com/architecture/framework
---

# Well-Architected Framework overview

The Well-Architected Framework provides recommendations to help architects, developers, administrators, and other cloud practitioners design and operate a cloud topology that's secure, efficient, resilient, high-performing, cost-effective, and sustainable. It is organized into pillars and cross-pillar perspectives, and starts from five core principles.

## Signature / Usage

### Scope and curation

- A cross-functional team of experts at Google validates the recommendations and curates the framework to reflect the expanding capabilities of Google Cloud, industry best practices, community knowledge, and feedback.
- It is relevant to applications built for the cloud and to workloads migrated from on-premises to Google Cloud, hybrid cloud deployments, and multi-cloud environments.
- A single-page / PDF view and a "What's new" page exist on the official site.

### Pillars and perspectives

- A pillar provides principles and recommendations for a specific non-functional focus area: security, reliability, performance, cost, operations, or sustainability.
- A perspective is a cross-pillar view of recommendations for a specific technology, domain, or sector. Perspective recommendations align with the general principles and recommendations in the pillars.
- Example from the source: the financial services (FS) perspective recommends a disaster recovery strategy that meets regulatory requirements for data residency. This aligns with the reliability pillar's principle about realistic targets, because data residency requirements influence the choice of failover region and, consequently, the recovery objectives.

### Core principles

#### Design for change

- No system is static: user needs, team goals, and the system itself constantly change.
- Build a development and production process that enables teams to regularly deliver small changes and get fast feedback.
- Consistently demonstrating the ability to deploy changes builds trust with stakeholders (system teams and users).
- DORA's software delivery metrics help monitor the speed, ease, and safety of making changes.

#### Document your architecture

- Lack of documentation can be a major obstacle when moving workloads to the cloud or building applications; it is especially important for visualizing the architecture of current deployments.
- Quality is not a specific amount of documentation but how clear it is, how useful it is, and how it's maintained as the system changes.
- Documentation establishes a common language and standards for cross-functional teams, provides information to guide future design decisions, and should be written with your use cases in mind to give context for design decisions.
- Keep the change history: it helps align initiatives, avoid duplication, and measure performance changes over time; change logs are particularly valuable when onboarding a new cloud architect.
- DORA analysis has found a clear link between documentation quality and organizational performance.

#### Simplify your design and use fully managed services

- If the architecture is too complex to understand, it is difficult to implement and manage over time.
- Where feasible, use fully managed services to minimize the risks, time, and effort of managing baseline systems.
- For workloads already in production, test with managed services to see how they might reduce operational complexity.
- For new workloads, start simple, establish a minimum viable product (MVP), and resist the urge to over-engineer; identify exceptional use cases, iterate, and improve incrementally.

#### Decouple your architecture

- DORA research shows architecture is an important predictor for achieving continuous delivery.
- Decoupling separates applications and service components into smaller components that can operate independently (for example, splitting a monolithic application stack into individual service components).
- A decoupled architecture gives flexibility to: apply independent upgrades; enforce specific security controls; establish reliability goals for each subsystem; monitor health; granularly control performance and cost parameters.
- Start decoupling early in design or as part of system upgrades as you scale.

#### Use a stateless architecture

- A stateless architecture can increase both reliability and scalability.
- Stateful applications rely on dependencies such as local caching of data and often need additional mechanisms to capture progress and restart gracefully.
- Stateless applications perform tasks without significant local dependencies by using shared storage or cached services, scale up quickly with minimum boot dependencies, withstand hard restarts, have lower downtime, and provide better performance for end users.

### Agent skills

Google publishes `google-cloud-waf-*` agent skills (one per pillar) in the Google Agent Skills repository. Command to install a pillar skill (replace `SKILL_NAME` with a name from the table below), and to update installed skills:

```bash
npx skills add google/skills --skill SKILL_NAME
```

```bash
npx skills update
```

- When prompted, specify the AI agents for which to install the skill and the installation scope (project or global).
- Each skill includes, for its pillar: an overview with core principles and links to AI-friendly documentation per principle; examples of relevant Google Cloud products and features; assessment questions agents can ask to understand a workload's requirements; a validation checklist to evaluate an architecture against the pillar.
- If `npx` is not available, install Node.js (includes `npm` and `npx`).
- Tip from the source: `npx skills add google/skills --all` installs all available Google skills across all agents and workspaces without prompts.

## Options / Props

### Pillars

| Pillar | Focus | Agent skill name (`SKILL_NAME`) |
| --- | --- | --- |
| Operational excellence | Efficiently deploy, operate, monitor, and manage your cloud workloads. | `google-cloud-waf-operational-excellence` |
| Security, privacy, and compliance | Maximize the security of your data and workloads in the cloud, design for privacy, and align with regulatory requirements and standards. | `google-cloud-waf-security` |
| Reliability | Design and operate resilient and highly available workloads in the cloud. | `google-cloud-waf-reliability` |
| Cost optimization | Maximize the business value of your investment in Google Cloud. | `google-cloud-waf-cost-optimization` |
| Performance optimization | Design and tune your cloud resources for optimal performance. | `google-cloud-waf-performance-optimization` |
| Sustainability | Build and manage cloud workloads that are environmentally sustainable. | `google-cloud-waf-sustainability` |

### Cross-pillar perspectives

| Perspective | Description |
| --- | --- |
| AI and ML | A cross-pillar view of technology-specific recommendations for AI and ML workloads. |
| Agentic AI | A cross-pillar view of technology-specific recommendations for agentic AI workloads. |
| Financial services | A cross-pillar view of recommendations for FS workloads. |

## Notes

- Google also publishes these guidelines as Agent Skills (`google-cloud-waf-*`), installed with the command above; this page is this repository's own distillation of the same official page.
- The tables in Options / Props summarize the source's definition lists and its pillar / `SKILL_NAME` table; the source has no pillar-focus table.
- The source's footnote on the agent skills standard points to Agent Skills Overview (https://agentskills.io/home).
- Source: https://docs.cloud.google.com/architecture/framework (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [operational-excellence.md](./operational-excellence.md)
- [cost-optimization.md](./cost-optimization.md)
- [performance-optimization.md](./performance-optimization.md)
- [agentic-ai.md](../waf-agentic-ai-perspective/agentic-ai.md)
