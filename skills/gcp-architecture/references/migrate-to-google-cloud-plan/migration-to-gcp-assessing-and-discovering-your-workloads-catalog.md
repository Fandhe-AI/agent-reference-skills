---
source: https://docs.cloud.google.com/architecture/migration-to-gcp-assessing-and-discovering-your-workloads
---

# Migrate to Google Cloud: assess and discover your workloads (catalog, training, proofs of concept)

How to categorize workloads in a catalog matrix with a migration complexity indicator, educate your organization on Google Cloud, and design proofs of concept.

## Signature / Usage

### Categorize your workloads

- After the inventory, organize workloads into categories to prioritize them by complexity and risk of moving to the cloud.
- A catalog matrix has one dimension per assessment criterion. Choose criteria that cover all requirements, including system resources (for example dependencies, stateless or stateful). Each added criterion adds a dimension; use multiple smaller matrixes instead of a single complex one if it is hard to visualize.
- Next to each workload add a migration complexity indicator estimating the difficulty (basic example: easy to migrate, hard to migrate, cannot be migrated). Experts for each inventory item are needed to estimate it; drivers of complexity are unique to each business.
- Build visuals and graphs (for example how many components have dependencies, migration difficulty of each component).
- Example criteria (one per matrix axis): how critical a workload is to the business; whether it has dependencies or is a dependency for others; maximum allowable downtime; how difficult it is to migrate. In the source's chart of migration difficulty, most workloads are easy to move, three are hard to move and one is not possible to move.

### Educate your organization about Google Cloud

- Staff can start with free trial accounts that include credits to experiment; "creating a free environment for testing and learning is critical to the learning experience."
- Training options: (1) public and open resources (free hands-on labs, video series, Cloud OnAir webinars, hands-on training events); (2) in-depth courses (on-demand Google Cloud Skills Boost courses, Coursera specializations, classroom training by authorized partners; typically one to several days); (3) role-based learning paths (for example workload developers, infrastructure operators).
- Certifications: foundational (Cloud Digital Leader, Generative AI Leader), associate (Associate Cloud Engineer, Google Workspace Administrator), professional (Professional Cloud Architect, Professional Data Engineer).
- One of the best ways to gain experience is to build business proofs-of-concept.

### Experiment and design proofs of concept

- Design one or more PoCs for each category of workload in the catalog to validate assumptions and show the value of cloud to business leaders.
- A PoC should include at a minimum: a comprehensive list of use cases the workloads support, including uncommon ones and corner cases; all requirements for each use case (performance, scalability, consistency, failover mechanisms, network); a potential list of technologies and products to investigate.
- Design PoCs to validate all use cases; each experiment needs a precise validity context, scope, expected outputs and measurable business impact.
- Examples: for a CPU-bound workload that must scale quickly, verify how many virtual CPU cores a zone can create and how long it takes (for example reducing scale-up time by 95% compared with the current environment would demonstrate instant business value); compare on-premises database performance with Cloud SQL, Spanner, Firestore or Bigtable using the same business logic on different databases (a low-risk way to pick a managed database across benchmarks and operating costs); evaluate VM provisioning with a third-party tool such as PerfKit Benchmarker and compare providers (end-to-end provisioning time plus latency, throughput and time-to-complete; PerfKit Benchmarker is an open source community effort involving over 500 participants).

## Options / Props

### Example of a workload catalog

| Importance to the business | Doesn't have dependencies or dependents | Has dependencies or dependents | Maximum allowable downtime | Difficulty |
|---|---|---|---|---|
| Mission critical | Stateless microservices |   | 2 minutes | Easy |
|   |   | ERP | 24 hours | Hard |
|   |   | Ecommerce workload | No downtime | Hard |
|   |   | Hardware firewall | No downtime | Can't move |
|   |   | SQL database | 10 minutes | Easy |
|   |   | Source code repositories | 12 hours | Easy |
| Non-mission critical | Marketing website |   | 2 hours | Easy |
|   | Backup and archive |   | 24 hours | Easy |
|   | Batch processing service |   | 48 hours | Easy |
|   | Caching service |   | 30 minutes | Easy |
|   |   | Back office | 48 hours | Hard |
|   |   | CI tool | 24 hours | Easy |
|   |   | Artifact repository | 30 minutes | Easy |

### Training and certification levels

| Level | Examples |
|---|---|
| Foundational | Cloud Digital Leader; Generative AI Leader |
| Associate | Associate Cloud Engineer; Google Workspace Administrator |
| Professional | Professional Cloud Architect; Professional Data Engineer |

## Notes

- Source: https://docs.cloud.google.com/architecture/migration-to-gcp-assessing-and-discovering-your-workloads (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The training and certification levels table in Options / Props summarizes the source's prose; the source has no such table. The catalog table is the source's (blank cells kept).
- Cloud SQL, Spanner, Firestore and Bigtable setup belongs to gcp-databases-relational and gcp-databases-nosql.

## Related

- [migration-to-gcp-assessing-and-discovering-your-workloads-inventory.md](./migration-to-gcp-assessing-and-discovering-your-workloads-inventory.md)
- [migration-to-gcp-assessing-and-discovering-your-workloads-plan.md](./migration-to-gcp-assessing-and-discovering-your-workloads-plan.md)
