---
source: https://docs.cloud.google.com/architecture/migration-to-gcp-getting-started
---

# Migrate to Google Cloud: the migration path and finding help

The four phases of a migration (Assess, Plan, Deploy, Optimize) and the help available: self-service resources and tools, technology partners, system integrators and Google Cloud Professional Services offerings.

## Signature / Usage

### The migration path

"A migration is a journey": you are at point A with existing infrastructure and want to reach point B using any of the migration types. Four phases:

- **Assess**: a thorough assessment and discovery of the existing environment to understand app and environment inventory, identify app dependencies and requirements, perform total cost of ownership calculations and establish app performance benchmarks. See the assess-and-discover and best-practices documents, and Migration Center: start an asset discovery.
- **Plan**: create the basic cloud infrastructure for the workloads and plan how to move apps: identity management, organization and project structure, networking, sorting apps and a prioritized migration strategy. See "Plan and build your foundation".
- **Deploy**: design, implement and execute a deployment process to move workloads; you might also have to refine the cloud infrastructure for new needs. See "Deploy your workloads", "Migrate from manual deployments to automated, containerized deployments" and "Transfer your large datasets".
- **Optimize**: take full advantage of cloud-optimized technologies to improve things such as performance, scalability, disaster recovery, costs and training, and open the door to machine learning and AI integrations. See "Optimize your environment" and "Minimize costs".

### Finding help

#### Self-service resources

- Product documentation (for each product and API); the Architecture Center migration section; whitepapers (reference architectures, case studies, best practices, advanced tutorials); media content on the Google Cloud YouTube channel; online courses and labs (Coursera courses, Google Cloud Skills Boost, live online classes).
- Tools:
  - Google Cloud Migration Center: unified platform to accelerate the end-to-end cloud journey from on-premises or other cloud environments.
  - Migrate to Virtual Machines: migrate physical servers and VMs from on-premises and cloud environments; a VM migrates in a few minutes while data is copied in the background and the VM stays fully operational.
  - Storage Transfer Service: bring data to Cloud Storage from other cloud providers, online resources or local data.
  - Database Migration Service: migrate databases to Google Cloud.
  - Transfer Appliance: hardware appliance to migrate large volumes of data (from hundreds of terabytes up to 1 petabyte) without disrupting business operations.
  - BigQuery Migration Service: migrate your data warehouse to BigQuery.

#### Technology partners and system integrators

- Google Cloud has partnered with multiple companies to let you use their products (some offerings might be free; ask the company and your Google Cloud account manager). System integrators that specialize in cloud migrations can provide hands-on-keyboard assistance (see the partners list).

#### Google Cloud Professional Services

- **Cloud Plan and Foundations**: helps plan the migration and deploy workloads to production, from setting up Google Cloud foundations to deploying the workload. Objectives: set up the Google Cloud foundation; create design documentation; plan deployment and migration activities; deploy workloads into production; track issues and risks. Activities and deliverables: (1) technical kickoff workshops; (2) a technical design document; (3) a migration plan; (4) a program charter; (5) project management; (6) technical expertise.
- **Cloud Sprint**: an intensive workshop that accelerates app migration; Professional Services leads one of your teams through interactive discussions, whiteboarding sessions and review of target apps, working alongside your team to give first-hand experience of cloud solutions and required deployment activities.
- **Training**: Professional Services can provide training in fields based on the team's needs.

## Options / Props

### Migration phases

| Phase | Purpose | Series document |
|---|---|---|
| Assess | Inventory, dependencies, requirements, TCO, performance benchmarks | Assess and discover your workloads; Best practices for validating a migration plan |
| Plan | Foundation (identity, organization and projects, networking), app sorting, prioritized strategy | Plan and build your foundation |
| Deploy | Deployment process to move workloads; data transfer | Deploy your workloads; Migrate from manual deployments to automated, containerized deployments; Transfer your large datasets |
| Optimize | Performance, scalability, DR, costs, training, ML and AI integrations | Optimize your environment; Minimize costs |

### Migration tools named in the source

| Tool | Use |
|---|---|
| Migration Center | Unified platform for the end-to-end cloud journey |
| Migrate to Virtual Machines | Physical servers and VMs |
| Storage Transfer Service | Data to Cloud Storage |
| Database Migration Service | Databases |
| Transfer Appliance | Hundreds of terabytes up to 1 petabyte |
| BigQuery Migration Service | Data warehouse to BigQuery |

## Notes

- Source: https://docs.cloud.google.com/architecture/migration-to-gcp-getting-started (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The phases and tools tables in Options / Props summarize the source's prose; the source has no such tables.
- Migration tool product details (Migration Center, Migrate to Virtual Machines) belong to `gcp-hybrid-migration` (planned), and Database Migration Service to `gcp-databases-relational`; Storage Transfer Service and Transfer Appliance to gcp-storage; BigQuery Migration Service to gcp-bigquery.

## Related

- [migration-to-gcp-getting-started-journey.md](./migration-to-gcp-getting-started-journey.md)
- [migration-to-google-cloud-minimize-costs.md](./migration-to-google-cloud-minimize-costs.md)
