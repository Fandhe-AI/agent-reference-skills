---
source: https://docs.cloud.google.com/architecture/migration-to-google-cloud-optimizing-your-environment
---

# Migrate to Google Cloud: Optimize your environment (assess, requirements and goals)

The optimization phase is the last phase of the migration framework (assess, plan, deploy, optimize): you refine the environment to be more efficient than the initial deployment. This first page covers the optimization loop, assessing the environment, teams and loop, and establishing requirements and measurable goals. The optimize and tune steps are on the companion page.

## Signature / Usage

### The optimization loop

- The optimization phase is an "optimization loop"; one execution is an "optimization iteration". After the last step you can start again and find new targets.
- Optimization is ongoing. To avoid uncontrolled and duplicative effort, set measurable goals and stop when you meet them; new, more ambitious goals can follow, but optimization has a cost in resources, time, effort and skills.
- Repeatable steps: 1. Assess your environment, teams and the optimization loop. 2. Establish optimization requirements and goals. 3. Optimize your environment and train your teams. 4. Tune the optimization loop.
- The document draws on site reliability engineering (SRE) principles. Adopting the complete SRE discipline might be impractical if many business and collaboration processes would change; applying a subset that suits the organization may be simpler.

### Assess your environment, teams, and optimization loop

- Assess your environment: you need a deep understanding of how it works and of potential improvement areas; this sets a baseline for later iterations. "Migrate to Google Cloud: Assess and discover your workloads" has extensive guidance; if you recently migrated, you already have the information.
- Assess your teams: list all skills, the level of expertise per skill, and the most knowledgeable members. Use it later to find missing skills (for example, adding a caching layer with Memorystore needs expertise in that service). Optimization may impact business and collaboration processes (for example, a fully managed service instead of a self-managed one gives operators more time to eliminate toil).
- Assess your optimization loop: it is a resource you can optimize too. Gather data on how teams performed in the last iteration (duration, complexity, goals, blockers) so you have mitigations if blockers reoccur. For a first iteration without a baseline, draft hypotheses about expected team performance, then evaluate and compare after the first iteration.

### Establish your optimization requirements and goals

Before any optimization task, draft clearly measurable goals for the iteration: 1. Define your optimization requirements. 2. Set measurable optimization goals according to them.

#### Define your optimization requirements

- A requirement expresses a need for improvement and doesn't have to be measurable.
- Draft a questionnaire from quality characteristics of workloads, environment and loop (sources: the ISO/IEC 25010 standard; the Google Cloud setup checklist at https://docs.cloud.google.com/docs/enterprise/onboarding-checklist).
- Example questions: Can your infrastructure and components scale vertically or horizontally? Does it support rolling back changes without manual intervention? Is there a monitoring system covering infrastructure and workloads? Is there an incident management system? How much time and effort does it take to implement the planned optimizations? Were you able to meet all goals in past iterations?
- Example requirements: increase the performance of an application; increase availability of a component; increase reliability of a component; reduce operational costs; shorten the iteration duration to reduce inherent risks; increase development velocity and reduce time-to-market.
- Evaluate the list: analyze requirements, look for conflicts (for example, increasing performance might conflict with operational cost reduction) and prioritize.

#### Set measurable goals

- Define measurable goals for each requirement; one goal may contribute to more than one requirement. If uncertain or unable to define all goals, go back to the assessment to gather information, then refine requirements.
- Use SRE's definition of SLIs and SLOs: SLIs are quantitative measures of the level of service (for example average request latency, error rate, system throughput); SLOs are target values or ranges for a service level measured by an SLI (for example average request latency lower than 100 milliseconds).
- If you realize you aren't gathering all metrics needed for your SLIs, that metrics collection is the first optimization goal: extend monitoring to gather them.

## Options / Props

| Step of the optimization loop | Activities |
|---|---|
| 1. Assess | Environment; teams (skills, expertise level, most knowledgeable members); the optimization loop (last iteration data, blockers) |
| 2. Establish requirements and goals | Define requirements (questionnaire, conflicts, priorities); set measurable goals (SLIs and SLOs) |
| 3. Optimize | Measure; analyze data; perform optimization activities; measure and analyze again |
| 4. Tune the loop | Codify; automate; monitor the optimization loop |

## Notes

- The table in Options / Props summarizes the source's prose; the source has no such table.
- Observability setup belongs to the `gcp-observability` skill; cost management to Migrate to Google Cloud: Minimize costs (https://docs.cloud.google.com/architecture/migration-to-google-cloud-minimize-costs).
- Source: https://docs.cloud.google.com/architecture/migration-to-google-cloud-optimizing-your-environment (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [optimizing-your-environment-optimize-and-tune.md](./optimizing-your-environment-optimize-and-tune.md)
- [deploying-your-workloads.md](./deploying-your-workloads.md)
