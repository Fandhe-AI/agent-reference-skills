---
source: https://docs.cloud.google.com/architecture/migration-to-gcp-assessing-and-discovering-your-workloads
---

# Migrate to Google Cloud: assess and discover your workloads (inventory)

How to plan, design and implement the assessment phase: the nine assessment tasks, how to build a workload inventory, and how to assess deployment and operational processes and infrastructure. "The assessment phase is crucial for the success of your migration." Cataloging, training, proofs of concept, TCO, strategy and planning are in the companion pages.

## Signature / Usage

### The assessment phase tasks

1. Build a comprehensive inventory of your workloads.
2. Catalog your workloads according to their properties and dependencies.
3. Train and educate your teams on Google Cloud.
4. Build experiments and proofs of concept on Google Cloud.
5. Calculate the total cost of ownership (TCO) of the target environment.
6. Choose the migration strategy for your workloads.
7. Choose your migration tools.
8. Define the migration plan and timeline.
9. Validate your migration plan.

### Build an inventory of your workloads

- You must understand how many items (workloads, hardware appliances) exist and their dependencies. Building the inventory is non-trivial, especially without an automatic cataloging system; use the expertise of the teams responsible for design, deployment and operation of each workload and the environment.
- The inventory should at least contain: dependencies of each workload (databases, message brokers, configuration storage systems and other components); services supporting workload infrastructure (source repositories, CI/CD tools, artifact repositories); servers (virtual or physical) and runtime environments; physical appliances (network devices, firewalls, dedicated hardware).
- For each item gather: source code location and whether you can modify it; deployment method (automated pipeline or manual); network restrictions or security requirements; IP address requirements; how the workload is exposed to clients; licensing requirements for software or hardware; how the workload authenticates against your identity and access management system.
- Hardware example fields: name, vendor and model, technologies, dependencies (for example NAS Appliance, Vendor Y Model Z, NFS and iSCSI, dependent on network connectivity with Jumbo frames to VM compute hardware).
- Include non-technical information: licensing terms (some licenses let you deploy in a cloud environment, others explicitly forbid it; some are assigned by CPUs or sockets, which might not apply in the cloud), data restricted to a geographical region, and sensitive workloads that can require sole tenancy.
- Provide visual aids such as a dependency graph and charts.

#### How to build your inventory

- Manual is quickest to start but difficult for a large production environment; manual inventories can quickly become outdated and the migration might fail because you didn't confirm the contents.
- "Building the inventory is not a one-time exercise." If the environment is highly dynamic, automate inventory creation and maintenance for a consistent view at any time. See Migration Center: start an asset discovery.

#### Example of a workload inventory (ecommerce app)

- Note: the system resource requirements refer to the current environment and must be re-evaluated for the target; for example target CPU cores might be more performant, so workloads might need fewer cores.
- The example tables (workloads, dependencies, supporting services, hardware) are in Options / Props.

### Assess your deployment and operational processes

Understand how processes that prepare and maintain production work. Gather information about each artifact type (OS package, application deployment package, OS image, container image, other) and how you do each task:

- **Develop your workloads**: how development teams design, code and test.
- **Generate the artifacts** (container images, OS images, customized third-party images): ensure artifacts suit deployment in Google Cloud.
- **Store the artifacts**: make artifacts in your source artifact registry available in Google Cloud by (a) establishing a communication channel between the environments, or (b) refactoring the artifact build process so artifacts are stored in both source and target (builds an artifact repository before you implement build processes in Google Cloud; can build on the first approach). Having artifacts in both lets you focus on migration.
- **Scan and sign code**: code scanning (common vulnerabilities, unintended network exposure) and code signing (only trusted code runs).
- **Deploy artifacts in your source environment**: assess each deployment process for Google Cloud compatibility and the effort to refactor (processes that work only with the source environment may need refactoring to target Google Cloud).
- **Inject runtime configuration**: environment variables and values such as secrets, credentials and keys; assess how workloads are configured.
- **Logging, monitoring and profiling**: health, metrics of interest and how data is consumed.
- **Authentication** against the source environment.
- **Provision and configure your resources**: for Terraform users, build foundations and landing zones on Google Cloud from: resources in the Google Cloud Terraform provider (start from scratch with base building blocks); Terraform blueprints and modules for Google Cloud (opinionated modules on top of the provider); the Enterprise Foundations Blueprint (opinionated foundation and landing zones on top of the blueprints and modules); Cloud Foundation Fabric (standalone opinionated foundation and landing zones with its own Terraform modules, on top of the provider).

### Assess your infrastructure

- How you organized resources in the source (organizations, projects, namespaces and other constructs that isolate groups of resources).
- How you connected the environment to other environments (on-premises, other cloud providers).

## Options / Props

### Terraform starting points for a foundation (summary of the source's list)

| Starting point | Approach |
|---|---|
| Resources in the Google Cloud Terraform provider | Start from scratch using base building blocks |
| Terraform blueprints and modules for Google Cloud | Opinionated Terraform modules on top of provider resources |
| Enterprise Foundations Blueprint | Opinionated foundation and landing zones on top of the blueprints and modules |
| Cloud Foundation Fabric | Opinionated foundation and landing zones; standalone, with its own modules, on top of provider resources |

### Example workload inventory: workloads

| Name | Source code location | Technologies | Deployment procedure | Other requirements | Dependencies | System resources requirements |
|---|---|---|---|---|---|---|
| Marketing website | Corporate repository | Angular frontend | Automated | Legal department must validate content | Caching service | 5 CPU cores 8 GB of RAM |
| Back office | Corporate repository | Java backend, Angular frontend | Automated | N/A | SQL database | 4 CPU cores 4 GB of RAM |
| Ecommerce workload | Proprietary workload | Vendor X Model Y Version 1.2.0 | Manual | Customer data must reside inside the European Union | SQL database | 10 CPU cores 32 GB of RAM |
| Enterprise resource planning (ERP) | Proprietary workload | Vendor Z, Model C, Version 7.0 | Manual | N/A | SQL database | 10 CPU cores 32 GB of RAM |
| Stateless microservices | Corporate repository | Java | Automated | N/A | Caching service | 4 CPU cores 8 GB of RAM |

### Example workload inventory: dependencies

| Name | Technologies | Other requirements | Dependencies | System resources requirements |
|---|---|---|---|---|
| SQL database | PostgreSQL | Customer data must reside inside the European Union | Backup and archive system | 30 CPU cores 512 GB of RAM |

### Example workload inventory: supporting services

| Name | Technologies | Other requirements | Dependencies | System resources requirements |
|---|---|---|---|---|
| Source code repositories | Git | N/A | Backup and archive system | 2 CPU cores 4 GB of RAM |
| Backup and archive system | Vendor G, Model H, version 2.3.0 | By law, long-term storage is required for some items | N/A | 10 CPU cores 8 GB of RAM |
| CI tool | Jenkins | N/A | Source code repositories artifact repository backup and archive system | 32 CPU cores 128 GB of RAM |
| Artifact repository | Vendor A Model N Version 5.0.0 | N/A | Backup and archive system | 4 CPU cores 8 GB of RAM |
| Batch processing service | Cron jobs running inside the CI tool | N/A | CI tool | 4 CPU cores 8 GB of RAM |
| Caching service | Memcached Redis | N/A | N/A | 12 CPU cores 50 GB of RAM |

### Example workload inventory: hardware

| Name | Technologies | Other requirements | Dependencies | System resources requirements |
|---|---|---|---|---|
| Firewall | Vendor H Model V | N/A | N/A | N/A |
| Instances of Server j | Vendor K Model B | Must be decommissioned because no longer supported | N/A | N/A |
| NAS Appliance | Vendor Y Model Z NFS iSCSI | N/A | N/A | N/A |

## Notes

- Source: https://docs.cloud.google.com/architecture/migration-to-gcp-assessing-and-discovering-your-workloads (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Enterprise Foundations Blueprint: "The enterprise foundations blueprint (formerly known as the security foundations blueprint)" (https://docs.cloud.google.com/architecture/blueprints/security-foundations, retrieved 2026-11-30). The URL path still uses security-foundations.
- The Terraform starting points table in Options / Props summarizes the source's prose; the source has no such table. The example inventory tables are the source's.
- Product setup of Migration Center asset discovery belongs to `gcp-hybrid-migration` (planned); the blueprint's Terraform code to gcp-iac.

## Related

- [migration-to-gcp-assessing-and-discovering-your-workloads-catalog.md](./migration-to-gcp-assessing-and-discovering-your-workloads-catalog.md)
- [migration-to-gcp-assessing-and-discovering-your-workloads-plan.md](./migration-to-gcp-assessing-and-discovering-your-workloads-plan.md)
