---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns/drivers
---

# Drivers, considerations, strategy, and approaches

Defines the business objectives, business drivers and technical drivers that influence design decisions when building hybrid and multicloud architectures, and when a multicloud architecture is (and is not) justified.

## Signature / Usage

### Objectives

- A hybrid or multicloud architecture can be a permanent solution for specific business objectives, or a temporary state for certain requirements, such as a migration to the cloud.
- Questions that define the business requirements (they focus on what the business needs, not how to achieve it technically):
  - Which business goals are driving the decision to adopt a hybrid or multicloud architecture?
  - What business and technical objectives is it going to help achieve?
  - What business drivers influenced these objectives?
  - What are the specific business requirements?
- Example in the source: the business goal is to expand online sales from a single region to become a global leader in the segment; the business objective is to start accepting purchase orders from users across the globe (or specific regions) within six months; the technical objective is to expand IT infrastructure from on-premises-only to a hybrid architecture using public cloud global capabilities. The technical objective should be specific and measurable, defining the expansion scope in target regions and timelines.
- A business strategy is a long-term plan to achieve business objectives; business requirements are sometimes defined to satisfy a strategy.
- "In general, a hybrid or multicloud architecture is rarely a goal in itself, but rather a means of meeting technical objectives driven by certain business requirements." Clarify requirements first.
- Business objectives focus on the goal and mission of the organization; technical objectives focus on building the technological foundation that enables them. Business drivers shape objectives to be relevant to market needs and trends.

### Business and technical drivers

Consider how your business drivers influence your technical objectives.

### Business drivers for a hybrid architecture

- Heeding laws and regulations about data sovereignty.
- Reducing capital expenditure (CAPEX) or general IT spending, supported by cloud financial management and cost optimization disciplines like FinOps (for example, building a Disaster Recovery solution in a hybrid or multicloud architecture).
- Improving the user experience.
- Increasing flexibility and agility to respond to changing market demands.
- Improving transparency about costs and resource consumption.
- Consider the drivers together, not in isolation; the final decision depends on the balance of business priorities.
- After realizing the benefits of the cloud, an organization might decide to fully migrate if no constraints (such as costs or compliance requirements that require highly secure data to be hosted on-premises) prevent it.

### Business drivers for a multicloud architecture

A single cloud provider offers reduced complexity, built-in integrations among services and cost options like committed use discounts, but a multicloud architecture can still benefit a business:

- Heeding laws and regulations about data sovereignty: most commonly when expanding into a new region or country with new data-hosting regulations. If the current CSP has no local cloud region there, the common solution is another CSP that has one.
- Reducing costs: consider more than service cost and pricing discounts. Account for the cost of building and operating across multiple clouds and architecture constraints from existing systems.
- Using the unique capabilities from each CSP: lets an organization use additional new technologies without being limited to one provider's choices. Assess challenges through a feasibility and effectiveness assessment to avoid unforeseen risk or complexity.
- Avoiding vendor lock-in: feasibility depends on technical dependencies, interoperability between applications, costs of rebuilding or refactoring applications, technical skill sets, and consistent security and manageability.
- Enhancing reliability and availability of business critical applications: a multicloud architecture can provide resilience to outages (for example if one region of a CSP goes down, traffic can be routed to another CSP in the same region); this assumes both providers support the required capabilities or services in that region.
- Where data residency regulations mandate storing sensitive data such as PII within a location, using two CSPs in one region can provide resilience while facilitating compliance.

Sometimes the potential challenges of a multicloud strategy might outweigh the benefits, and a multicloud strategy might introduce additional costs later on. Common challenges of a multicloud strategy:

- Increasing management complexity.
- Maintaining consistent security.
- Integrating software environments.
- Achieving consistent cross-cloud performance and reliability.
- Building a technical team with multicloud skills might be expensive and might require expanding the team, unless managed by a third party.
- Managing product pricing and management tools from each CSP; without unified cost visibility and dashboards, costs are hard to manage efficiently (the Looker cloud cost management solution may be used where applicable).

### Resilience considerations before adopting multicloud

- Data movement: how often might data move within the multicloud environment, and might it incur significant data transfer charges?
- Security and manageability: are there potential security or manageability complexities?
- Capability parity: do both CSPs in the selected region offer the required capabilities and services?
- Technical skill set: does the team have the skills to manage a multicloud architecture?
- Weigh short-term costs against long-term value: multicloud for DR or reliability might increase short-term costs but could prevent outages whose financial and reputational damage is long term. The long-term value varies with organization size, technology scale, criticality of the solution, and the industry.
- Organizations should consider building a Cloud Center of Excellence (COE) to adopt the cloud faster, drive standardization, and keep business strategy and cloud investments aligned.

### Business drivers for a temporary state

- The need to reduce CAPEX or general IT spending for short-term projects.
- The ability to provision infrastructure quickly for a business use case, for example a limited-time project that needs high scale distributed infrastructure for a limited duration while still using data that is on-premises.
- Multi-year digital transformation projects at large enterprises that use a hybrid architecture for some time to align infrastructure and application modernization with business priorities.
- A temporary hybrid, multicloud or mixed architecture after a corporate merger, so the new organization can define the final state of its cloud architecture (merging companies may use different cloud providers, or one on-premises and one cloud; the first step in M&A is almost always to integrate the IT systems).

### Technical drivers

Technical drivers (a technical gain or a constraint) can also influence business drivers; sometimes they must be translated into business drivers. Common (non-exhaustive):

- Building out technological capabilities, such as advanced analytics services and AI, that might be difficult to implement in existing environments.
- Improving the quality and performance of service.
- Automating and accelerating application rollouts for faster time to market and shorter cycle times.
- Using high-level APIs and services to speed up development.
- Accelerating the provisioning of compute and storage resources.
- Using serverless services to build elastic services and capabilities faster and at scale.
- Using global infrastructure capabilities to build global or multi-regional architectures.
- The most common technical driver for both temporary hybrid and temporary multicloud architectures is to facilitate a migration from on-premises to the cloud or to an extra cloud; cloud migrations almost always naturally lead to a hybrid setup. A short-term setup might also facilitate a proof of concept using advanced cloud technologies.

### Technical design decisions

- The technical objective and its drivers are key to a business-driven decision and to selecting an architecture pattern.
- Example: a business objective to build a research and development practice for three to six months, with the requirement to build the environment at the lowest possible CAPEX. The technical objective is a temporary hybrid cloud setup; drivers are the on-demand pricing model and technology requirements for high compute capacity and quick setup.

### Use Google Cloud for hybrid and multicloud architectures

- Open source solutions can ease adoption and minimize vendor lock-in, but consider these complexities when planning: interoperability, manageability, cost, security.
- A cloud platform that contributes to and supports open source might simplify the path; "Open cloud" provides maximum choice and abstracts complexity.
- Google Cloud offers flexibility to migrate, build and optimize applications across hybrid and multicloud environments while minimizing vendor lock-in, using best-in-breed solutions and meeting regulatory requirements.
- Kubernetes, run as a managed service, can help reduce complexities around hybrid and multicloud manageability and security.

## Notes

- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns/drivers (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [hybrid-multicloud-patterns.md](./hybrid-multicloud-patterns.md)
- [strategy.md](./strategy.md)
- [adopt.md](./adopt.md)
