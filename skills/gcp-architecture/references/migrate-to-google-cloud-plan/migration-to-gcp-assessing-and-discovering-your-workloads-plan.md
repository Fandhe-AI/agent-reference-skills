---
source: https://docs.cloud.google.com/architecture/migration-to-gcp-assessing-and-discovering-your-workloads
---

# Migrate to Google Cloud: assess and discover your workloads (TCO, strategy, tools, plan, first movers)

How to calculate total cost of ownership, choose a migration strategy and tools, define the migration plan and timeline (batches, ordering, documents), and select the first-mover workloads.

## Signature / Usage

### Calculate total cost of ownership

- With a clear view of the target resources, build a TCO model comparing Google Cloud costs with your current environment.
- Consider not only hardware and software but all operational costs of running your own data center (power, cooling, maintenance and other support services). It is also typically easier to reduce costs on Google Cloud thanks to elastic scalability.
- A commonly overlooked cost is the cloud network: in a data center network infrastructure is a one-time cost that lets you use the entire capacity, while in the cloud there are many ways you might be billed for network utilization. For data-intensive or high-traffic workloads consider new architectures and network flows to lower networking costs.
- Intelligent scaling options affect costs and should be explored for TCO: for Compute Engine, rightsize during the migration with Migrate for Compute Engine, after VMs are running by applying sizing recommendations, or build autoscaling groups of instances. Use the price calculator for total cost of Google Cloud resources.

### Choose the migration strategy for your workloads

- Workloads that don't tolerate downtime or data loss (for example mission-critical) can use zero or near-zero downtime strategies; workloads that tolerate downtime (secondary or backend) can use strategies that require downtime.
- Zero and near-zero downtime strategies are usually more costly and complex to design and implement than strategies that require downtime.

### Choose your migration tools

- Tools are optimized for use cases defined by: migration strategy; source and target environments; data and workload size; frequency of changes to data and workloads; availability of managed services for migration.
- For a seamless migration and cut-over you can use application deployment patterns, infrastructure orchestration and custom migration applications; specialized managed migration services can move data, workloads or entire infrastructures, encapsulate complex migration logic and offer migration monitoring.

### Define the migration plan and timeline

1. Group the workloads and data to migrate in batches (also called sprints).
2. Choose the order of the batches.
3. Choose the order of the workloads inside each batch.

- Also produce: a technical design document, a RACI matrix and a timeline (such as a T-Minus plan).
- With experience, momentum and understanding you can refine the grouping, increase batch sizes, update the order and update batch composition.
- Assess workloads against criteria: business value; whether it is deployed or run in a unique way; teams responsible for development, deployment and operations; number, type and scope of dependencies; refactoring effort for the new environment; compliance and licensing requirements; availability and reliability requirements.
- First movers are the workloads that let teams build knowledge and experience on Google Cloud; greater exposure lowers risk and makes subsequent migrations easier and quicker.

### Choosing first-movers

- **Business value**: choose a workload that isn't business critical, to protect the main line of business from undiscovered risks and mistakes (for example not the component with the main financial transactions logic of an ecommerce workload; a better choice is the SQL database supporting the workloads, or better yet the staging database). Avoid rarely used workloads: low risk but they don't build momentum and problems are hard to detect.
- **Edge cases**: avoid them so you discover patterns applicable to other workloads and build a knowledge base (for example if most workloads follow test-driven development and use Python, a Java workload with little test coverage won't reveal patterns for the Python workloads).
- **Teams**: the responsible team should be highly motivated and eager to try Google Cloud, with clear goals and active sponsorship from business leadership (for example a high performing team in the main office with proven DevOps and site reliability engineering practices and top-down sponsors).
- **Dependencies**: focus on workloads with the fewest dependencies from other workloads or services (migrating a workload with no dependencies is easier when you have limited experience with Google Cloud). If dependencies exist, pick loosely coupled ones (for example communicating through a message broker, working offline, or designed to tolerate unavailability of the rest of the infrastructure). Stateless workloads rarely require data migration, avoiding a transitory phase with data split between environments (for example stateless microservices are good first movers).
- **Refactoring effort**: minimal, so teams focus on the migration and Google Cloud; refactor only what is needed to run in the target, not to modernize (tackled in later phases). A workload needing only configuration changes is a good first mover.
- **Licensing and compliance**: choose workloads with the fewest licensing and compliance restrictions (some licenses forbid running in a cloud environment; sole tenancy requirements; customers might have a legal right to choose the region where their data is stored or data may be restricted to a region).
- **Availability and reliability**: good first movers can afford downtime for a cutover window. Strict availability requires a zero-downtime data migration strategy such as Y (writing and reading) or a data-access microservice, which is possible but distracts teams from gaining experience. For example a batch processing engine tolerates longer downtime than the customer-facing transaction path of an ecommerce site.

### Validate your migration plan

- Before starting, validate feasibility; see "Best practices for validating a migration plan".

## Options / Props

### First-mover selection criteria (summary of the source's prose)

| Criterion | Source guidance |
|---|---|
| Business value | Choose a workload that isn't business critical (for example the staging database); avoid rarely used workloads |
| Edge cases | Avoid edge cases so you can discover patterns that apply to other workloads |
| Teams | Highly motivated team, eager to try Google Cloud, with clear goals and active leadership sponsorship |
| Dependencies | Fewest dependencies; if any, loosely coupled; stateless workloads rarely need data migration |
| Refactoring effort | Minimal; changes only needed to run in the target (configuration-only changes are a good fit) |
| Licensing and compliance | Least amount of licensing and compliance restrictions |
| Availability and reliability | Can afford a downtime caused by a cutover window |

## Notes

- Source: https://docs.cloud.google.com/architecture/migration-to-gcp-assessing-and-discovering-your-workloads (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The table in Options / Props summarizes the source's prose; the source has no such table.
- The Y (writing and reading) and data-access microservice strategies are described in the series document "Transfer your large datasets", which belongs to the migrate-to-google-cloud-execute category.
- Migrate for Compute Engine and migration tooling belong to `gcp-hybrid-migration` (planned); the price calculator is a Google Cloud pricing page, not copied here.

## Related

- [migration-to-gcp-assessing-and-discovering-your-workloads-catalog.md](./migration-to-gcp-assessing-and-discovering-your-workloads-catalog.md)
- [migration-to-google-cloud-best-practices-assessment.md](./migration-to-google-cloud-best-practices-assessment.md)
