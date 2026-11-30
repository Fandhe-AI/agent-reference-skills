---
source: https://docs.cloud.google.com/migration-center/docs/ramp-overview
---

# RaMP Overview and Migration Planning

The Rapid Migration and Modernization Program (RaMP) is a Google Cloud global program for migration and modernization initiatives. It combines Google Cloud products and best practices into a prescriptive framework. This page also holds the Migration Center migration planning guidance that RaMP's Plan phase refers to: migration concepts (waves, move groups, sprints), wave planning, and typical migration risks.

## Signature / Usage

### Tag binding used by RaMP

Snippet from the RaMP workload tagging guide: a RaMP workload is identified by binding the curated tag `google/deployment-wl-id` to a project.

Adapted (not in the official docs): `projects/PROJECT_ID` is written `projects/PROJECT_NUMBER`, the form in the gcloud help and API examples.

```bash
gcloud resource-manager tags bindings create --parent="//cloudresourcemanager.googleapis.com/projects/PROJECT_NUMBER" --tag-value="google/deployment-wl-id/WORKLOAD_IDENTIFIER"
```

### RaMP phases (ramp-overview)

The source repeats one generic paragraph under each phase heading (a data-driven discovery of your environment, high-value workloads, TCO calculations, performance benchmarks). The phase-specific Migration Center guidance is:

- **Assess:** use Migration Center to discover source infrastructure and assess your existing environment (infrastructure discovery and assessment, asset discovery).
- **Plan:** use Migration Center to organize assets into groups, generate TCO reports, and define migration waves (start and review a cost estimation, collect asset data for one-time export, collect asset data and upload it automatically, import asset inventory directly from AWS, manual import, detected software workloads).
- **Migrate:** use Migration Center tools for lift and shift, replatforming, or refactoring (migration and modernization tools).
- **Innovate:** use Migration Center to optimize workloads and use AI-powered tools such as App Modernization Assessment (`codmod`).

### Before you plan (migration-planning-overview)

Before migration planning, complete a workload discovery and assessment and create an overall migration strategy:

- Create a catalog of workloads, such as applications, services, and databases, that you want to migrate.
- Map the workloads to infrastructure components.
- Map the dependencies.
- Identify high level migration and modernization paths (rehost, replatform, refactor, re-architect, replace, retire).

Then use the Cloud Foundation Toolkit to build your foundation on Google Cloud. It includes resources for Identity and Access Management, resource management, networking, data management, infrastructure as code, logging / monitoring / billing, security foundations and GKE foundations. Foundations design and set up is a preliminary step to migration planning and landing zone creation; tailor your landing zones to your use cases.

### Migration concepts

- A **cloud migration project** is the entire process your organization follows to migrate applications to Google Cloud.
- A **wave** is a group of applications that share common characteristics or interdependencies, as identified by workload discovery and assessment. Standalone applications and databases are good candidates for a first wave; applications with many dependencies form a complex wave that needs additional planning.
- Applications within a wave are divided into **move groups** and migrated in **sprints**. A move group is a group of infrastructure resources and workloads that you migrate together (one application, or interdependent applications).
- Business capability (for example supply chain and inventory management in retail, fraud monitoring in banking, claim processing in insurance) is one of the most important aspects for determining move groups.
- Within a business capability area, research and development (R&D) environments are typically migrated first, then pre-production and production.
- Run **discovery and assessment** as an ongoing process; the first wave gives a high-level dependency map used to plan VM types, storage classes, landing zone design and high-level capacity sizing.
- Run a **migration risk assessment** in parallel to identify and measure workload-specific risks and start mitigation.

### Plan migration waves (plan-migration-waves)

1. Create an application catalog and organize applications by application architecture, business considerations and IT operations.
2. Map applications by complexity and target migration approach, then rank candidates by business value and migration effort. Apps in the first wave are typically not business critical, have fewer system and network-to-network dependencies, need less refactoring, usually have less data gravity, have no specific compliance challenges, and can afford a cutover window.
3. Group applications into waves with timelines, and time to revise plans from each wave's feedback. Then organize the waves in a project plan.

Best practices to validate a migration plan (the source notes that following them does not guarantee success):

1. Ensure that you have a rollback strategy for each step of the migration plan.
2. Plan for gradual rollout and deployments.
3. Alert all the development and operations teams that are responsible for the workloads to migrate.
4. Remove proof-of-concept resources and experiments from the target production environment.
5. Define criteria to safely retire the source environment.
6. Conduct a migration risk assessment for each migration wave and execute mitigations for the risks identified.

## Options / Props

### Application catalog factors

| Category | Factors |
| --- | --- |
| Application architecture | Technical constraints; number of dependencies; number of tiers; stateful vs stateless; performance requirements; geographic dependencies |
| Business considerations | Compliance requirements; business criticality; business change capability; number of users; type of users (internal, external); TCO |
| IT operations | Operating environment; service level agreement; availability; backup |

### Wave prioritization

| Wave | Business value | Effort to implement | Source guidance |
| --- | --- | --- | --- |
| Wave 1 | High | Low | These applications are ideal candidates for early migrations or proof-of-concepts. |
| Wave 2 | High | High | These applications may be prioritized next. |
| Wave 3 | Low | Low | These applications may be prioritized next. |
| Wave 4 | Low | High | These applications should be prioritized last. |

### Typical migration risks

| Risk | Description | Possible mitigation strategies |
| --- | --- | --- |
| Technical blockers | Factors that prevent the migration of specific workloads. For example, stored procedures can block database migration to PaaS. | Incorporate a blocker mitigation workstream to eliminate blockers before the migration. Alternatively, move the migration plan for these workloads to later waves. |
| Regulatory requirements and constraints | Requirements for data protection and privacy, including data localization. | Refine the foundational architecture to incorporate improvements, such as restricted landing zones and regional replication strategies. Use separate migration waves for workloads with regulatory constraints and non regulated workloads. |
| Performance and availability requirements | Typically, applications with a high degree of mission criticality and a geographically widespread user base have stringent requirements for response time and maximum acceptable latency. | Before you start the migration wave, validate right-sizing for performance and availability. |
| Interconnect between migrated and non-migrated workloads | Upstream and downstream connectivity between migrated and non-migrated workloads can impact SLAs and BLAs. | Optimize the sizing of interconnect, and readjust the migration waves. |
| Security requirements | Security requirements for specific workloads, such as data, application, and network. | Continuously refine the foundational architecture to address security needs. This might also require you to adjust the migration waves. |

## Notes

- This page merges four twins (RaMP overview, migration planning overview, plan migration waves, migration risks) because none of them has a code block of its own; the RaMP overview names wave definition in its Plan phase.
- Snippet taken from https://docs.cloud.google.com/migration-center/docs/ramp-workload-tagging (RaMP tag binding; the planning content itself has no code).
- Migration risk assessment: continuous discovery produces additional workload-specific data points and lets you refine the scope and priorities of the migration waves.
- The source also shows diagrams and Console steps.
- Design guides for migrating to Google Cloud (application catalog example, choosing the apps to migrate first, best practices to validate a migration plan, foundations design) are in the `gcp-architecture` skill; Terraform blueprints are in `gcp-iac`.
- Adapted from the official docs: the workload tagging page (https://docs.cloud.google.com/migration-center/docs/ramp-workload-tagging) writes the gcloud `--parent` as `//cloudresourcemanager.googleapis.com/projects/PROJECT_ID`, while the same page's Terraform example writes `projects/PROJECT_NUMBER`. The gcloud help for `gcloud resource-manager tags bindings create` ("Full resource name of the resource to attach to the tagValue", example `--parent=//cloudresourcemanager.googleapis.com/projects/1234`, `gcp-foundation`) and the Cloud Resource Manager v3 Discovery document (`TagBinding.parent`, "E.g. `//cloudresourcemanager.googleapis.com/projects/123`") use the project number, so the gcloud examples use `PROJECT_NUMBER`. Whether the project ID is also accepted is not confirmed.
- Source: https://docs.cloud.google.com/migration-center/docs/ramp-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/migration-planning-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/plan-migration-waves (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/migration-risks (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [ramp-user-guide.md](./ramp-user-guide.md)
- [ramp-workload-tagging.md](./ramp-workload-tagging.md)
- [cost-estimation-and-exports.md](./cost-estimation-and-exports.md)
