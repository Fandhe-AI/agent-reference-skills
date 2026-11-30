---
source: https://docs.cloud.google.com/architecture/migration-to-google-cloud-building-your-foundation
---

# Migrate to Google Cloud: plan and build your foundation (enterprise considerations, resource hierarchy, IAM, billing)

Helps create the basic cloud infrastructure for workloads and plan how it supports applications: identity management, organization and project structure, and networking. Each section poses questions to answer for your organization before building the foundation; they "are not exhaustive; they are meant to facilitate a conversation between your architecture teams and business leadership." "A poorly planned foundation can cause your business to face delays, confusion, and downtime, and can put the success of your cloud migration at risk." Networking, security, logging and governance are in the companion page.

## Signature / Usage

### Premade options and further guidance

- Premade implementable options: Google Cloud setup checklist; Enterprise foundations blueprint.
- Best practice guidance: Landing Zone design (designing a foundation broadly); Google Cloud Well-Architected Framework (system design).

### Enterprise considerations

Questions: Which IT responsibilities might change between you and your infrastructure provider? How can you support or meet regulatory compliance needs (for example HIPAA or GDPR) during and after migration? How can you control where your data is stored and processed for data residency requirements?

#### Shared responsibility model

- Responsibilities might differ from what you are used to and processes to provision, configure and consume resources might change. Review the Terms of Service and the Google security model.
#### Compliance, security, and privacy

- Many enterprise workloads can require attestations of compliance by you and your cloud provider. If regulated under HIPAA or HITECH, understand your responsibilities and which Google Cloud services are regulated; see the Compliance resource center and the GDPR page for region- or sector-specific regulations. Google Cloud implements a shared security model for many services; see the Google Cloud trust principles, the infrastructure security design overview, and the Google Cloud minimum viable secure platform for a secure baseline.
#### Data residency considerations

- Understand data residency requirements and implement policies for deploying workloads into new regions. Use resource location constraints to help ensure that your workloads can only be deployed in pre-approved regions; account for the regionality of different Google Cloud services when choosing a deployment target; implement a governance strategy to ensure compliance.

### Resource hierarchy

Questions: How do existing business and organizational structures map to Google Cloud? How often will the hierarchy change? How do project quotas affect creating resources? How can existing cloud deployments be incorporated with migrated workloads? What are best practices for multiple teams working simultaneously on multiple projects?

- Business processes, lines of communication and reporting structure are reflected in the resource hierarchy design. The hierarchy provides structure, determines how you are billed for resource consumption and establishes the security model for roles and permissions. Understand how these facets are implemented in your business today and plan how to migrate these processes to Google Cloud.

#### Understand Google Cloud resources

- Resources are the fundamental components that make up all Google Cloud services. The Organization resource is the apex; all resources belonging to an organization are grouped under it, giving central visibility and control. An Organization can contain folders (used to group related projects), and each folder can contain projects. Projects contain service resources (Compute Engine VMs, Pub/Sub topics, Cloud Storage buckets, Cloud VPN endpoints, and others). Resources can be created through the console, Cloud Shell or Cloud APIs; "If you expect frequent changes to your environment, consider adopting an infrastructure as a code (IaC) approach."
#### Manage your Google Cloud projects

- Planning and managing the hierarchy: see "Decide a resource hierarchy for your Google Cloud landing zone". If you already created independent test or proof-of-concept projects, you can migrate existing projects into your organization.

### Identity and Access Management

Questions: Who will control, administer and audit access? How will existing security and access policies change? How will you securely enable users and apps to interact with Google Cloud services?

- IAM grants granular access; Cloud Identity is a separate but related service to migrate and manage identities.
#### Understand identities

- To access any resource a member of your organization must have an identity Google Cloud understands. Cloud Identity is an identity as a service (IDaaS) platform to centrally manage users and groups; setting up users there enables single sign-on (SSO) with thousands of third-party SaaS apps. How you set it up depends on how you manage identities; see "Decide how to onboard identities to Google Cloud".
#### Understand access management

- The model for managing access consists of four core concepts: principal (a Google Account, a service account, a Google Group, or a Google Workspace or Cloud Identity account that can access a resource; principals cannot perform any action they aren't permitted to do); role (a collection of permissions); permission (what operations are allowed on a resource; granting a role grants all its permissions); IAM allow policy (binds a set of principals to a role, attached to a resource). Proper setup of principals, roles and permissions "forms the backbone of your security posture", protecting against internal misuse and external unauthorized access.
#### Understand application access

- A service account is an identity programs and services use to authenticate and gain access. User-managed service accounts include those you create and manage with IAM and the Compute Engine default service account built into all projects; service agents are created automatically and run internal Google processes on your behalf. Understand application default credentials and follow the service account best practices; the most common risks are privilege escalation or accidental deletion of a service account a critical application relies on.
#### Follow best practices

- For managing identity and access effectively, see "Verify every access attempt explicitly" (Well-Architected Framework security pillar, implement zero trust).

### Billing

- You manage billing in the console with Cloud Billing alongside the rest of the environment. Resource hierarchy and billing are closely related, so you and business stakeholders must understand both. For tracking and controlling costs see the Cost optimization pillar of the Well-Architected Framework.

## Options / Props

### Access management concepts

| Concept | Definition |
|---|---|
| Principal | Google Account (end users), service account (Google Cloud products), Google Group, or Google Workspace / Cloud Identity account that can access a resource |
| Role | A collection of permissions |
| Permission | Determines what operations are allowed on a resource |
| IAM allow policy | Binds a set of principals to a role; attached to a resource |

### Resource hierarchy levels

| Level | Contains | Notes |
|---|---|---|
| Organization | Folders and projects | Apex; central visibility and control |
| Folder | Projects and other folders | Group related projects |
| Project | Service resources | Holds Compute Engine VMs, Pub/Sub topics, Cloud Storage buckets, Cloud VPN endpoints, others |

## Notes

- Source: https://docs.cloud.google.com/architecture/migration-to-google-cloud-building-your-foundation (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says to use resource location constraints "to help ensure that your workloads can only be deployed in pre-approved regions"; the Resource Manager documentation (https://docs.cloud.google.com/resource-manager/docs/organization-policy/defining-locations, retrieved 2026-11-30) states that the constraint applies only to newly created resources, that global resources and resources without selectable locations are not affected, that it is not enforced on sub-resource creation for services such as Cloud Storage and Dataproc, and that it is not a data residency commitment because some services may store or process data elsewhere. Do not treat the constraint as proof of data residency; audit existing resources and the services you use. Organization policies are covered by gcp-foundation.
- Enterprise foundations blueprint: "The enterprise foundations blueprint (formerly known as the security foundations blueprint)" (https://docs.cloud.google.com/architecture/blueprints/security-foundations, retrieved 2026-11-30). The URL path still uses security-foundations.
- Resource hierarchy, IAM and billing setup belong to gcp-foundation (plain-text reference only).

## Related

- [migration-to-google-cloud-building-your-foundation-networking-governance.md](./migration-to-google-cloud-building-your-foundation-networking-governance.md)
- [migration-to-gcp-assessing-and-discovering-your-workloads-inventory.md](./migration-to-gcp-assessing-and-discovering-your-workloads-inventory.md)
