---
source: https://docs.cloud.google.com/architecture/migration-to-gcp-getting-started
---

# Migrate to Google Cloud: get started (environments, migration types, adoption framework)

Part of the multi-part "Migrate to Google Cloud" series. Helps you plan, design and implement migrating workloads to Google Cloud, whether from on-premises, a private hosting environment or another cloud provider, or while evaluating the opportunity to migrate. "Moving apps from one environment to another is a challenging task, even for experienced teams, so you need to plan and execute your migration carefully." The migration path and finding help are in the companion page.

## Signature / Usage

### Series

- Get started (this document); Assess and discover your workloads; Plan and build your foundation; Transfer your large datasets; Deploy your workloads; Migrate from manual deployments to automated, containerized deployments; Optimize your environment; Best practices for validating a migration plan; Minimize costs.

### Beginning the journey

- Define the environments involved: the starting point can be on-premises, a private hosting environment or another public cloud. The target here is Google Cloud.
- **On-premises**: full ownership and responsibility; full control over every aspect (cooling, physical security, hardware maintenance).
- **Private hosting** (for example a colocation facility): you outsource part of the physical infrastructure and its management to an external party; infrastructure is typically shared between customers; you don't manage physical security and safety services; some hosting lets you manage part of the hardware (servers, racks, network devices), others manage it for you; power and network cabling are typically a service. You keep full control over hypervisors, the virtualized infrastructure you provision and your workloads.
- **Public cloud**: you don't manage the whole stack or the hypervisor; you can build virtualized infrastructure and deploy workloads, or buy fully managed services and hand off the operational burden of runtime environments.
- Workload and operations types: **legacy** (developed without any consideration for cloud environments; difficult to modify, expensive to run and maintain, usually no scalability) and **cloud-optimized** (natively scalable, portable, available and secure; help developer productivity and agility). Google Cloud has a shared responsibility model for security: Google is responsible for physical security and security of the infrastructure; you are responsible for security of the workloads you deploy.
- Starting situations: on-premises or private hosting with legacy workloads and operations; on-premises or private hosting with cloud-optimized ones; public cloud or private hosting with legacy ones; public cloud or private hosting with cloud-optimized ones. The migration process depends on the starting point.
- Migrating a legacy workload from on-premises or private hosting to a cloud-optimized environment can be challenging and risky. "Successful migrations change the workload to migrate as little as possible during the migration operations." Moving legacy on-premises apps often requires multiple migration steps.

### Types of migrations

- **Rehost: lift and shift**: move with minor or no modifications; changes are only the minimum needed to operate in the target. Ideal when a workload can operate as-is or there is little or no business need for change; the least time because refactoring is minimal. Forced when you cannot refactor or decommission a workload (for example the source code can't be modified or the build process doesn't allow new artifacts). Easiest because teams keep the same tools and skills; supports ready-made software; quickest. Downside: workloads aren't optimized for the cloud (no full use of horizontal scalability, fine-grained pricing, highly managed services).
- **Replatform: lift and optimize**: lift workloads, then optimize them for the new cloud (elastic computing, redundancy, improved performance, security). Example: take advantage of a cloud-based microservice architecture or containers in GKE. Takes more work than rehost; the new platform has a different underlying codebase, requiring several rounds of testing.
- **Refactor: move and improve**: modify workloads to take advantage of cloud capabilities (not just to make them work); improve performance, features, cost and user experience, during or before migration. Needed when the current architecture or infrastructure isn't supported as-is, or a major update is needed anyway. Lets the app use scalability and high availability and can increase portability. Takes longer than rehost and requires new skills.
- **Re-architect: continue to modernize**: similar to refactor but changes how the code functions rather than how it is restructured, for example turning a monolith into several independent microservices. More complex than refactor, can introduce bugs or security issues, requires several rounds of testing.
- **Rebuild: remove and replace** ("rip and replace"): decommission the app and redesign and rewrite it as a fully cloud-optimized app. For apps that don't meet goals (you don't want to maintain it, too costly to migrate another way, or not supported on Google Cloud). Removes technical debt; can take longer than rehost or refactor; not suitable for ready-made apps; requires new skills and toolchains.
- **Repurchase**: move from a purchased on-premises workload to a cloud-hosted SaaS equivalent (for example on-premises collaboration software and local storage to Google Workspace). Might be a lot easier than refactoring, rebuilding or re-architecting, but might be a lot more expensive and lack granular control of your own cloud environments.

### Google Cloud Adoption Framework

- Before migrating, evaluate your organization's maturity in adopting cloud technologies: the framework is a map of where your IT capabilities are and a guide to where you want to be.
- Four themes: **Learn** (quality and scale of learning programs), **Lead** (extent to which IT departments are supported by a leadership mandate to migrate), **Scale** (use of cloud-optimized services and operational automation), **Secure** (capability to protect the current environment from unauthorized and inappropriate access).
- Three phases per theme: **Tactical** (no coherent plans covering all workloads; interest in quick return on investment and little disruption), **Strategic** (a plan to develop workloads with future scaling in mind; mid-term goal of streamlining operations), **Transformational** (cloud operations work smoothly and use gathered data to improve the IT business; long-term goal of making IT one of the organization's engines of innovation).
- Evaluating the four themes against the three phases yields the Cloud Maturity Scale.

## Options / Props

### Who provides and manages each resource

| Resources | On-premises environment | Private hosting environment | Public cloud environment |
|---|---|---|---|
| Physical security and safety | You | Service provider | Service provider |
| Power and network cabling | You | Service provider | Service provider |
| Hardware (incl. maintenance) | You | Depends on service provider | Service provider |
| Virtualization platform | You | You | Service provider |
| App resources | You | You | You (eventually leveraging fully managed services) |

### Migration types compared

| Type | What changes | Effort relative to rehost | Notes from the source |
|---|---|---|---|
| Rehost | Minor or no modifications | Requires the least amount of time; quickest | Workloads not optimized for the cloud afterwards |
| Replatform | Lift, then optimize for the new cloud | Takes more work than rehost | Several rounds of testing |
| Refactor | Modify to take advantage of cloud capabilities | Takes longer than rehost | Requires learning new skills |
| Re-architect | Change how the code functions (for example monolith to microservices) | More complex than refactor; more time and effort | Can introduce bugs or security issues; several rounds of testing |
| Rebuild | Redesign and rewrite as a fully cloud-optimized app | Can take longer than rehost or refactor | Not suitable for ready-made apps; removes technical debt; requires new skills |
| Repurchase | Move to a SaaS equivalent | Might be a lot easier than refactoring, rebuilding or re-architecting | Might be a lot more expensive; you might not get granular control of your own cloud environments |

## Notes

- Source: https://docs.cloud.google.com/architecture/migration-to-gcp-getting-started (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The migration types table in Options / Props summarizes the source's prose; the source has no such table (the first table is the source's).
- The source's four starting situations are copied as written; private hosting appears in all four.
- Migration products (Migration Center, Migrate to Virtual Machines) will be covered by `gcp-hybrid-migration` (planned); Database Migration Service belongs to `gcp-databases-relational`.

## Related

- [migration-to-gcp-getting-started-path-and-help.md](./migration-to-gcp-getting-started-path-and-help.md)
- [migration-to-gcp-assessing-and-discovering-your-workloads-inventory.md](./migration-to-gcp-assessing-and-discovering-your-workloads-inventory.md)
