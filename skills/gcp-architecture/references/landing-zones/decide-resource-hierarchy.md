---
source: https://docs.cloud.google.com/architecture/landing-zones/decide-resource-hierarchy
---

# Decide the resource hierarchy for your Google Cloud landing zone

How to choose a resource hierarchy as part of landing zone design, with three sample hierarchies (application environments, regions or subsidiaries, accountability framework) and best practices that apply regardless of the choice. For cloud system administrators, architects and technical practitioners.

## Signature / Usage

### Design factors for resource hierarchy

- Define the hierarchy based on how your organization works today and the ideal end state of your cloud transformation. "There is no single, best approach for resource hierarchy."
- "We recommend that you avoid mapping your corporate organization structure to the resource hierarchy. Instead, focus on your business needs and operations in Google Cloud."
- **Google Cloud resource hierarchy**: starts at the root node, the *organization*. "We recommend that businesses have only one root node" except in specific situations. Lower levels use *folders* and *projects*; folders can nest, and projects hosting workloads can be created at any level.
- **Resource hierarchy factors** to consider:
  - Who is responsible for cloud resources: departments, subsidiaries, technical teams or legal entities?
  - What are your compliance needs?
  - Are there upcoming business events such as mergers, acquisitions and spin-offs?

### Understand resource interactions throughout the hierarchy

- **Organization policies** are inherited by descendants but can be superseded by policies defined at a lower level. Use constraints to set guidelines for the whole organization or significant parts of it while still allowing exceptions.
- **Allow policies** are inherited by descendants, and allow policies at lower levels are additive. They can be superseded by **deny policies**, which restrict permissions at the project, folder and organization level; "Deny policies are applied before allow policies."
- **Cloud Logging** aggregated sinks can aggregate logs at the folder or organization level.
- **Billing** is not directly linked to the resource hierarchy but assigned at the project level; to get aggregated information at the folder level, analyze costs by project hierarchy using billing reports.
- **Hierarchical firewall policies** implement consistent firewall policies across the organization or specific folders. Inheritance is implicit: allow or deny traffic at any level, or delegate the decision to a lower level.

### Decision points for resource hierarchy design

1. Do different subsidiaries, regional groups or business units have very different policy requirements?
   - Yes: design based on region or subsidiaries (option 2).
   - No: go to the next decision point.
2. Do workload or product teams require strong autonomy over their policies (for example, no central security team determines policies for all teams)?
   - Yes: design based on an accountability framework (option 3).
   - No: design based on application environment (option 1).
- Your use case might lead to another design. "Most organizations choose a hybrid approach and select different designs at different levels of the resource hierarchy, starting with the design that most affects policies and access."

### Option 1: Hierarchy based on application environments

- Different policies and access controls per environment (development, production, testing); standardized policies per environment ease management. Example: security policies more stringent in production than in testing.
- Use if: separate environments with different policy and administration requirements; centralized security or audit requirements that a central security team must enforce consistently on all production workloads and data; different IAM roles are needed per environment.
- Avoid if: you don't run multiple application environments; you don't have varying application dependencies and business processes across environments; you have strong policy differences for different regions, teams or applications.
- Example (fictitious fintech example.com) with three environments:
  - Development and QA: managed by developers (employees and consultants); never available to consumers; less strict integration and authentication requirements than production.
  - Testing: regression and application testing, supports B2B offerings; two project types: internal testing projects, and client UAT projects with multi-tenant support.
  - Production: hosts validated, launched offerings; subject to PCI DSS regulations, uses hardware security modules (HSMs), integrates with third-party processors; audit and compliance teams are critical stakeholders; access tightly controlled and limited mostly to automated deployment processes.
- More: "Organization structure" in the enterprise foundations blueprint.

### Option 2: Hierarchy based on regions or subsidiaries

- For organizations across many regions, with subsidiaries in different geographies or from mergers and acquisitions: subsidiaries or regions are the highest folder level; deployment procedures are typically focused around the regions.
- Use if: regions or subsidiaries operate independently; have different operational backbones, digital platform offerings and processes; have different regulatory and compliance standards.
- Example (global organization, two subsidiaries and a holding group):
  - First-level folders: `Subsidiary 1` and `Subsidiary 2` (different access permissions and policies; each uses IAM to restrict access to its projects and resources); `Holding group` (high-level common policies across regions); `Bootstrap` (common resources required to deploy your Google Cloud infrastructure, per the enterprise foundations blueprint).
  - Second level within the holding group folder: `APAC`, `EMEA`, `Americas` (different governance, access permissions and policies); `Shared infrastructure` (resources used globally across all regions).
  - Projects within each folder hold the resources those subsidiaries or regions are responsible for. You can add folders to separate legal entities, departments and teams.

### Option 3: Hierarchy based on an accountability framework

- Works best when products run independently or organizational units have clearly defined teams that own the product lifecycle (processes, support, policies, security, access rights); products are independent and organization-wide guidelines and controls are uncommon.
- Use when: clear ownership and accountability for each product; workloads are independent and don't share many common policies; processes and external developer platforms are offered as service or product offerings.
- Example (ecommerce platform provider): first-level folders `Ecommerce Modules` and `Logistics and Warehousing Modules` (modules requiring the same access permissions and policies during the product lifecycle), `Reconciliation and Billing` (product teams responsible for end-to-end modules for specific business components), and `Bootstrap`; projects within each folder contain the independent modules.

### Best practices for resource hierarchy

- **Use a single organization node** to avoid management overhead whenever possible. Consider multiple organization nodes to: test major changes to IAM levels or the hierarchy; experiment in a sandbox without the same organization policies; accommodate sub-companies likely to be sold off or run as completely separate entities.
- **Use standardized naming conventions** throughout your organization; the enterprise foundations blueprint has a sample naming convention to adapt.
- **Keep bootstrapping resources and common services separate**: keep separate folders for bootstrapping the environment using infrastructure-as-code and for common services shared between environments or applications. Place the bootstrap folder right below the organization node.
  - Place the common services folder right below the organization node when the hierarchy uses application environments at the highest level and teams or applications at the second layer, and you have shared services such as monitoring common between environments.
  - Place it at a lower level, below the application folders, when services are shared between applications and you deploy a separate instance per deployment environment, or applications share microservices that require development and testing per environment.
  - Example: `Development environment` and `Production environment` folders, a `Shared infrastructure` folder (for example monitoring) and a `Bootstrap` folder on the first level; on the second level an `App 1` / `App 2` folder per environment and a `Shared` folder for services shared between applications but independent per environment (for example a folder-level secrets project so production and non-production secrets get different allow policies).
- For Cloud Identity and Google Workspace account and organization best practices, see Best practices for planning accounts and organizations.

## Options / Props

| Option | Use when | Avoid when |
|---|---|---|
| 1. Application environments | Separate environments with different policy and administration needs; central security/audit enforcement on production; different IAM roles per environment | No multiple environments; no varying dependencies or business processes across environments; strong policy differences by region, team or application |
| 2. Regions or subsidiaries | Independent regions or subsidiaries; different operational backbones and processes; different regulatory and compliance standards | Not stated in the source |
| 3. Accountability framework | Clear product ownership; independent workloads with few common policies; services or product offerings | Not stated in the source |

## Notes

- Source: https://docs.cloud.google.com/architecture/landing-zones/decide-resource-hierarchy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Per the official blueprint page: "The *enterprise foundations blueprint* (formerly known as the *security foundations blueprint*) is intended for architects, security practitioners, and" (https://docs.cloud.google.com/architecture/blueprints/security-foundations). This page's links to the blueprint use the `security-foundations` path.
- Resource hierarchy, organization policies, allow / deny policies and billing reports are product topics of gcp-foundation; hierarchical firewall policies of gcp-networking; aggregated log sinks of gcp-observability.

## Related

- [landing-zones.md](./landing-zones.md)
- [decide-how-to-onboard-identities.md](./decide-how-to-onboard-identities.md)
- [decide-network-design.md](./decide-network-design.md)
- [decide-security.md](./decide-security.md)
