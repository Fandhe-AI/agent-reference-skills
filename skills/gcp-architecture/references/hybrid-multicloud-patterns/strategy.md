---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns/strategy
---

# Hybrid and multicloud strategy

How to apply predefined business considerations when planning a hybrid and multicloud strategy: agree on a vision, identify constraints, design the strategy along the Assess / Plan / Deploy / Optimize migration phases, and assess candidate workloads.

## Signature / Usage

### Clarify and agree on the vision and objectives

- The main purpose is to achieve the business requirements and technical objectives for each use case aligned with specific business objectives. Build a plan covering:
  - Which workloads should run in each computing environment.
  - Which application architecture patterns to apply across multiple workloads.
  - Which technology and networking architecture pattern to use.
- A plan for all workloads and requirements is "difficult at best" in a complex IT environment, takes time, and might lead to competing stakeholder visions. Initially formulate a vision statement answering at minimum:
  - What's the targeted business use case to meet specific business objectives?
  - Why is the current approach and computing environment insufficient?
  - What are the primary technological aspects to optimize for by using the public cloud?
  - Why and how is the new approach going to optimize and meet the business objectives?
  - How long do you plan to use your hybrid or multicloud setup?
- Agree on key business and technical objectives and drivers, then get stakeholder sign-off, aligned with the organization's overarching architectural vision.

### Identify and clarify other considerations

Operational requirements that might constrain the architecture (non-exhaustive):

- Managing and configuring multiple clouds separately versus building a holistic model to manage and secure the different environments.
- Ensuring consistent authentication, authorization, auditing, and policies across environments.
- Using consistent tooling and processes across environments for a holistic view into security, costs, and optimization opportunities.
- Using consistent compliance and security standards to apply unified governance.

Architecture-planning constraints (biggest ones often stem from existing systems):

- Dependencies between applications.
- Performance and latency requirements for communication between systems.
- Reliance on hardware or operating systems that might not be available in the public cloud.
- Licensing restrictions.
- Dependence on the availability of required capabilities in the selected regions of a multicloud architecture.

### Design a hybrid and multicloud architecture strategy

- Logical steps: start from business requirements and objectives, get buy-in, build a high-level plan, then use it to inform the strategy.
- A migration is a journey with four phases, as in Migrate to Google Cloud: Assess, Plan, Deploy, Optimize. Align any migration with the migration path section of that guide. The phases may apply to each workload individually; at any time several workloads might be in different phases.

### Assess phase

- Conduct an initial workload assessment against the goals in the vision and strategy documents. Decide on a migration plan by first identifying a candidate list of workloads that could benefit from public cloud deployment or migration.
- To start, choose a workload that isn't business-critical or too difficult to migrate (minimal or no dependencies on workloads in other environments), yet typical enough to serve as a blueprint for upcoming deployments or migrations.
- Ideally the workload is part of a targeted business use case or function with a measurable effect on the business after completion.
- Conduct a migration risks assessment. Assess the candidate workload's suitability for a multicloud environment, evaluating:
  - Application compatibility requirements with the selected cloud providers.
  - Pricing models.
  - Security features offered by the selected cloud providers.
  - Application interoperability requirements.
- The assessment also helps identify data privacy, compliance and consistency requirements and solutions across multiple cloud environments; identified risks can affect which workloads you choose to migrate or operate.
- Tools: Google Cloud Migration Center helps assess existing workloads (see "Migration to Google Cloud: Choose an assessment tool"). The fit assessment tool assesses a VM workload to determine whether it is fit for modernization to a container or for migration to Compute Engine.

### Plan phase

Starting from the identified applications and required cloud workloads:

1. Develop a prioritized migration strategy that defines application migration waves and paths.
2. Identify the applicable high-level hybrid or multicloud application architecture pattern.
3. Select a networking architecture pattern that supports the selected application architecture pattern.

- Ideally incorporate the cloud networking pattern with the landing zone design, a key foundational element of hybrid and multicloud architectures. "Don't design the landing zone in isolation. Consider these networking patterns as a subset of the landing zone design." A landing zone might consist of different applications, each with a different networking architecture pattern.
- Also decide the design of the Google Cloud organization, projects and resource hierarchy to prepare the landing zone for hybrid or multicloud integration and deployment.
- Also consider:
  - Define the migration and modernization approach (migration types in Migrate to Google Cloud; see [adopt.md](./adopt.md)).
  - Use assessment and discovery findings, align them with the candidate workload, and develop a migration waves plan including estimated resource sizing.
  - Define the communication model required between distributed applications and among application components.
  - Decide a suitable deployment archetype (zonal, regional, multi-regional, or global) for the chosen pattern.
  - Decide measurable success criteria with clear milestones for each phase or wave; essential even if the hybrid architecture is a short-term setup.
  - Define application SLAs and KPIs when applications operate in a hybrid setup, especially with components distributed across environments.

### Deploy phase

- Execute the migration strategy iteratively. Prioritize workloads based on the migration and application waves.
- With hybrid and multicloud architectures, start by establishing the necessary connectivity between Google Cloud and the other computing environments, based on the selected design, network connectivity type and networking pattern. The source recommends this approach for the overall landing zone design decision.
- Test and validate the application or service against the defined success criteria; ideally both functional and load testing (non-functional) requirements before production.

### Optimize phase

- After testing, when the application meets functional and performance capacity expectations, move it to production. Monitoring and visibility tools such as Cloud Monitoring give insight into performance, availability and health to optimize where needed.

### Assess candidate workloads

- Workload placement decisions should align with specific business objectives and be guided by targeted use cases with measurable business effects. Starting with the most business-critical workload "isn't always necessary nor recommended".
- Factors to evaluate the business effect of a migration use case:
  - Potential for market differentiation or innovation enabled by cloud services (for example AI that uses existing on-premises data to train machine learning models).
  - Potential savings in total cost of ownership.
  - Potential improvements in availability, resiliency, security or performance (for example adding a DR site in the cloud).
  - Potential speedup of development and release processes (for example development and testing environments in the cloud).
- Factors to evaluate migration risks:
  - The potential effect of outages caused by a migration.
  - The team's experience with public cloud deployments, or with a new or second cloud provider.
  - The need to comply with existing legal or regulatory restrictions.
- Factors to evaluate technical difficulty:
  - The size, complexity and age of the application.
  - The number of dependencies with other applications and services across computing environments.
  - Restrictions imposed by third-party licenses.
  - Dependencies on specific versions of operating systems, databases or other environment configurations.
- After assessing initial workloads, prioritize them, define migration waves and approaches, then identify applicable architecture patterns and supporting networking patterns. This step might require multiple iterations; re-evaluate workloads after the first cloud deployments.

## Notes

- Migration Center and the fit assessment tool are covered by `gcp-hybrid-migration` (planned); the Migrate to Google Cloud guides are in this skill's `migrate-to-google-cloud-*` categories; Cloud Monitoring by `gcp-observability`; landing zone design by other pages of this skill's landing zone category.
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns/strategy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [drivers.md](./drivers.md)
- [adopt.md](./adopt.md)
- [hybrid-multicloud-patterns-and-practices.md](./hybrid-multicloud-patterns-and-practices.md)
