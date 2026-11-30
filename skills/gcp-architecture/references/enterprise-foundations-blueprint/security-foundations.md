---
source: https://docs.cloud.google.com/architecture/blueprints/security-foundations
---

# Enterprise Foundations Blueprint Overview

Best practices for deploying a foundational set of resources in Google Cloud. A cloud foundation is the baseline of resources, configurations, and capabilities that enable companies to adopt Google Cloud. A well-designed foundation enables consistent governance, security controls, scale, visibility, and access to shared services across all workloads. The blueprint is intended for architects, security practitioners, and platform engineering teams responsible for designing an enterprise-ready environment.

## Signature / Usage

### What the blueprint consists of

- A `terraform-example-foundation` GitHub repository (https://github.com/terraform-google-modules/terraform-example-foundation) that contains the deployable Terraform assets.
- A guide that describes the architecture, design, and controls that you implement with the blueprint.

### Two ways to use the guide

- To create a complete foundation based on Google's best practices: deploy all the recommendations as a starting point, then customize the environment to address your business' specific requirements.
- To review an existing environment on Google Cloud: compare specific components of your design against Google-recommended best practices.

### Supported use cases

- The blueprint provides a baseline layer of resources and configurations that help enable all types of workloads on Google Cloud: migrating existing compute workloads, building containerized web applications, or creating big data and machine learning workloads.
- After you deploy it, you can deploy workloads directly or deploy additional blueprints to support complex workloads that require additional capabilities.

### A defense-in-depth security model

Google Cloud services benefit from the underlying Google infrastructure security design; "It is your responsibility to design security into the systems that you build on top of Google Cloud." The blueprint helps implement a defense-in-depth model that combines three kinds of controls:

- **Policy controls**: programmatic constraints that enforce acceptable resource configurations and prevent risky configurations. The blueprint uses a combination of infrastructure-as-code (IaC) validation in your pipeline and organization policy constraints.
- **Architecture controls**: the configuration of Google Cloud resources like networks and resource hierarchy. The blueprint architecture is based on security best practices.
- **Detective controls**: detect anomalous or malicious behavior within the organization. The blueprint uses platform features such as Security Command Center, integrates with existing detective controls and workflows such as a security operations center (SOC), and provides capabilities to enforce custom detective controls.

### Key decisions

- **Cloud Build**: infrastructure resources are managed using a GitOps model. Declarative IaC is written in Terraform and managed in a version control system for review and approval, and deployed using Cloud Build as the CI/CD automation tool. The pipeline also enforces policy-as-code checks to validate that resources meet expected configurations before deployment.
- **Cloud Identity**: users and group membership are synchronized from your existing identity provider. User account lifecycle management and single sign-on (SSO) rely on the existing controls and processes of your identity provider.
- **Identity and Access Management (IAM)**: allow policies (formerly known as IAM policies) allow access to resources and are applied to groups based on job function. Users are added to the appropriate groups to receive view-only access to foundation resources. All changes to foundation resources are deployed through the CI/CD pipeline, which uses privileged service account identities.
- **Resource Manager**: all resources are managed under a single organization, with a resource hierarchy of folders that organizes projects by environments. Projects are labeled with metadata for governance including cost attribution.
- **Networking**: topologies use Shared VPC to provide network resources for workloads across multiple regions and zones, separated by environment, and managed centrally. All network paths between on-premises hosts, Google Cloud resources in the VPC networks, and Google Cloud services are private. No outbound traffic to or inbound traffic from the public internet is permitted by default.
- **Cloud Logging**: aggregated log sinks collect logs relevant for security and auditing into a centralized project for long-term retention, analysis, and export to external systems.
- **Organization Policy Service**: organization policy constraints are configured to prevent various high-risk configurations.
- **Secret Manager**: centralized projects are created for a team responsible for managing and auditing the use of sensitive application secrets to help meet compliance requirements.
- **Cloud Key Management Service (Cloud KMS)**: centralized projects are created for a team responsible for managing and auditing encryption keys to help meet compliance requirements.
- **Security Command Center**: threat detection and monitoring using a combination of built-in security controls from Security Command Center and custom solutions to detect and respond to security events.

For alternatives to these key decisions, see the alternatives table in [blueprint-summary.md](./blueprint-summary.md).

## Options / Props

| Control type | What it is | Blueprint mechanism |
|---|---|---|
| Policy controls | Programmatic constraints that enforce acceptable configurations | IaC validation in the pipeline; organization policy constraints |
| Architecture controls | Configuration of resources such as networks and resource hierarchy | Blueprint architecture based on security best practices |
| Detective controls | Detect anomalous or malicious behavior | Security Command Center; SOC integration; custom detective controls |

## Notes

- The *enterprise foundations blueprint* is formerly known as the *security foundations blueprint*; the URL path still uses `security-foundations`.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Terraform code, pipeline setup, and product how-to belong to the `gcp-iac`, `gcp-foundation`, `gcp-networking`, and `gcp-security` skills.
- Source: https://docs.cloud.google.com/architecture/blueprints/security-foundations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [blueprint-summary.md](./blueprint-summary.md)
- [organization-structure.md](./organization-structure.md)
- [authentication-authorization.md](./authentication-authorization.md)
