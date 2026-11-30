---
source: https://docs.cloud.google.com/architecture/identity
---

# Identity and Access Management Series Overview

Identity and access management (IAM) is "the practice of granting the right individuals access to the right resources for the right reasons." This series covers corporate, customer and service identities, and access to Google services, Google Cloud resources and custom applications.

## Signature / Usage

### Identity types

- **Corporate identities:** identities managed for employees; used to sign in to workstations, access email, or use corporate applications. May include non-employees such as contractors or partners that need access to corporate resources.
- **Customer identities:** identities managed for users who interact with your website or customer-facing applications.
- **Service identities:** identities managed so applications can interact with other applications or the underlying platform.

### Resources access may be granted to

- Google services such as Google Cloud, Google Analytics, or Google Workspace.
- Resources in Google Cloud, such as projects, Cloud Storage buckets, or virtual machines (VMs).
- Custom applications or resources managed by such applications.

### How the series is structured

- Managing corporate, customer and service identities is the foundation of IAM (boxes 4, 5, 6 in the source diagram).
- Access management builds on identity management: access to Google services, to Google Cloud resources, and to custom workloads and applications (boxes 2 and 3).
- Access management for Google Workspace, Google Marketing Platform and other services is beyond the scope of the series (box 1); see the individual product documentation.

### Identity management

Focus: provisioning, managing, migrating and deprovisioning identities, users and groups; enabling secure authentication to Google services and to custom workloads. Processes and technologies differ for corporate, application and customer identities.

#### Manage corporate identities

Typical requirements:

- Maintaining a single place to manage identities across the organization.
- Letting employees use a single identity and single sign-on across multiple applications in a hybrid computing environment.
- Enforcing policies such as multi-factor authentication or password complexity for all employees.
- Meeting compliance criteria that might apply to the business.

Google Workspace and Cloud Identity are the Google products to address these requirements and centrally manage identities and policies. In a hybrid or multi-cloud context, you might need to integrate Google's IAM capabilities with external identity management solutions or identity providers such as Active Directory (see the reference architectures page).

Some employees might use Gmail accounts or other consumer user accounts to access corporate resources; this might not comply with requirements or policies, so such users can be migrated to Google Workspace or Cloud Identity (see "Assessing your existing user accounts" and "Assessing onboarding plans").

#### Manage application identities

Typical requirements:

- Integrating with third-party APIs and authentication solutions.
- Enabling authentication across environments in a hybrid or multi-cloud scenario.
- Preventing leakage of credentials.

Google Cloud addresses these with Google Cloud service accounts and Kubernetes service accounts. For best practices see "Understanding service accounts" (https://docs.cloud.google.com/iam/docs/understanding-service-accounts).

#### Manage customer identities

Customer identity and access management (CIAM). Typical requirements:

- Letting customers sign up for a new account but guarding against abuse, which might include detecting and blocking the creation of bot accounts.
- Supporting social sign-on and integrating with third-party identity providers.
- Supporting multi-factor authentication and enforcing password complexity requirements.

Google's Identity Platform lets you manage customer identities and address these requirements.

### Access management

Focus: granting or revoking access to specific resources for identities; managing roles and permissions; delegating administrative capabilities to trusted individuals; enforcing access control; auditing accesses performed by identities.

#### Manage access to Google services

Google Workspace or Cloud Identity lets you centrally control which corporate identities can use which Google services. Restricting access to certain services establishes a base level of access control; use the access management capabilities of the individual services for finer-grained control.

#### Manage access to Google Cloud

Use IAM to grant corporate identities granular access to specific resources, implementing the security principle of "least privilege" (permissions only for the resources you specify).

#### Manage access to your workloads and applications

The right way to manage, enforce and audit access depends on the audience (corporate users, for example internal line-of-business applications, dashboards, content management systems; or customers, for example a website, self-service portal, or mobile backends) and the deployment.

- Applications for corporate users: see IAP documentation.
- You can also directly integrate Sign-In With Google or use standard protocols such as OAuth 2.0 or OpenID Connect.
- Enforcing access to APIs: Istio and Cloud Endpoints documentation; both can be used whether applications cater to corporate users or to end users.

## Options / Props

| Identity type | Typical products named in the source |
|---|---|
| Corporate | Google Workspace, Cloud Identity |
| Application (service) | Google Cloud service accounts, Kubernetes service accounts |
| Customer | Identity Platform |

| Access to | Product / mechanism named in the source |
|---|---|
| Google services | Google Workspace or Cloud Identity service controls |
| Google Cloud resources | IAM |
| Custom workloads and apps | IAP, Sign-In With Google, OAuth 2.0, OpenID Connect, Istio, Cloud Endpoints |

## Notes

- Source inconsistency: the source says Google Cloud lets you manage application identities by using Google Cloud service accounts and Kubernetes service accounts; the GKE documentation (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/workload-identity, retrieved 2026-11-30) states that with Workload Identity Federation for GKE you grant IAM roles directly to Kubernetes ServiceAccount principals, and that linking a Kubernetes ServiceAccount to an IAM service account is an alternative for target APIs with limitations. Prefer direct IAM grants to the Kubernetes ServiceAccount principal and do not assume a separate IAM service account is needed. Workload Identity Federation for GKE is covered by gcp-gke.
- Source: https://docs.cloud.google.com/architecture/identity (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The tables in Options / Props summarize the source's prose; the source has no such table.
- Distance: IAM, Cloud Identity product setup and IAP belong to the product skills `gcp-foundation` and `gcp-security`; this page is the architecture-level overview only.

## Related

- [overview-google-authentication.md](./overview-google-authentication.md)
- [reference-architectures.md](./reference-architectures.md)
- [assessing-onboarding-plans.md](./assessing-onboarding-plans.md)
- [overview-assess-and-plan.md](./overview-assess-and-plan.md)
