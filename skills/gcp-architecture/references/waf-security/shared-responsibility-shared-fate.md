---
source: https://docs.cloud.google.com/architecture/framework/security/shared-responsibility-shared-fate
---

# Shared responsibilities and shared fate on Google Cloud

This page describes the differences between the shared responsibility model and shared fate in Google Cloud, the challenges and nuances of shared responsibility, and how Google partners with customers on cloud security challenges.

## Signature / Usage

### Why shared fate

- The shared responsibility model describes the tasks you have for security in the cloud and how they differ for cloud providers. It requires an in-depth understanding of each service, its configuration options, and what Google Cloud does to secure it.
- "Google believes that the shared responsibility model stops short of helping cloud customers achieve better security outcomes. Instead of shared responsibility, we believe in shared fate."
- Shared fate: Google builds and operates a trusted cloud platform, provides best practice guidance and secured, attested infrastructure code, releases solutions combining multiple services to solve complex security problems, and offers insurance options to measure and mitigate accepted risks.

### Shared responsibility

You are the expert on your business's security and regulatory requirements. When running workloads, identify the security controls you must configure in Google Cloud considering: your regulatory compliance obligations; your organization's security standards and risk management plan; security requirements of your customers and vendors.

#### Defined by workloads

Responsibilities depend on the workload type and cloud service category (see the table below). As the diagram text states: "the cloud provider always remains responsible for the underlying network and infrastructure, and customers always remain responsible for their access policies and data."

#### Defined by industry and regulatory framework

- Understand which security controls are your responsibility, which are available as part of the cloud offering, and which default controls are inherited.
- Inherited controls (such as default encryption and infrastructure controls) can be provided as evidence of your security posture to auditors and regulators.
- Examples: PCI DSS regulations are shared between you and your CSP (see the Google Cloud PCI DSS Shared Responsibility Matrix); HIPAA responsibilities are also shared. Other industries (for example finance or manufacturing) have regulations on how data is gathered, processed, and stored; see the Compliance resource center.

#### Defined by location

- Responsibilities may depend on the location of offices, customers, and data. Example: with customers in the European Union you might need to abide by GDPR and might be obligated to keep customer data in the EU; then you are responsible for ensuring the data you collect remains in the Google Cloud regions in the EU.
- For particularly complicated scenarios, the source recommends speaking with Google's sales team or partners.

#### Challenges for shared responsibility

- Many cloud breaches are the direct result of misconfiguration; products change constantly, so customers need opinionated best practices, best practices by default, and a baseline secure configuration.
- Workloads often need multiple service types; consider how security controls interact and overlap (example: migrating an on-premises application to Compute Engine, Google Workspace for email, BigQuery for analytics).
- Regulations, markets, and acquisitions change; constantly re-assess the risk profile and implement new controls quickly.
- Where and how to manage encryption keys ties to your responsibilities; the choice depends on regulatory requirements, hybrid or on-premises environments, and data sensitivity.
- Incident management is important and often overlooked: responsibilities are not easily defined, many incidents need close collaboration with the provider, and others result from poorly configured resources or stolen credentials.
- Advanced persistent threats (APTs) and new vulnerabilities are hard to track, particularly without a large security team.

### Shared fate

Shared fate focuses on how all parties interact to continuously improve security and builds on shared responsibility by viewing the provider-customer relationship as an ongoing partnership. It includes helping you start with a secured landing zone, being clear, opinionated, and transparent about recommended security controls, settings, and best practices, and helping you quantify and manage risk with cyber-insurance via the Risk Protection Program.

#### Help getting started

Starting with a secure configuration reduces misconfigurations, "the root cause of most security breaches". Resources:

- Enterprise foundations blueprint: top security concerns and top recommendations.
- Secure blueprints: deploy and maintain secure solutions using infrastructure as code (IaC) with security recommendations enabled by default; many are created by Google security teams and managed as products (updated regularly, rigorously tested, with third-party attestations). Includes the enterprise foundations blueprint and the secured data warehouse blueprint.
- Well-Architected Framework recommendations for building security into designs.
- Landing zone navigation guides: top decisions for a secure foundation, including resource hierarchy, identity onboarding, security and key management, and network structure.

#### Risk Protection Program

Helps use Google Cloud as a platform to manage risk. A collaboration between Google Cloud and two cyber insurance companies, Munich Re and Allianz Global & Corporate Speciality. Includes Cyber Insurance Hub, which provides data-driven insights into cloud security posture that you can share directly with the insurance partners to obtain a quote.

#### Help with deployment and governance

Products named: Assured Workloads (meet compliance obligations); Security Command Center Premium (threat intelligence, threat detection, web scanning; quick, automatic resolution of many threats); organization policies and resource settings; Policy Intelligence tools (insights on access to accounts and resources); Confidential Computing (encrypt data in use); Sovereign Controls by Partners (available in certain countries; helps enforce data residency requirements).

### Putting shared responsibility and shared fate into practice

1. List the types of workloads to host and whether they require IaaS, PaaS, and SaaS; use the shared responsibility diagram as a checklist of controls to consider.
2. List the regulatory requirements to comply with and review related Compliance resource center material.
3. Review blueprints and architectures in the Architecture Center for the controls your workloads need (they list recommended controls and the IaC to deploy them).
4. Use the landing zone documentation and the enterprise foundations guide to design a resource hierarchy and network architecture; opinionated workload blueprints such as the secured data warehouse can accelerate development.
5. After deployment, verify you meet your responsibilities with services such as Cyber Insurance Hub, Assured Workloads, Policy Intelligence tools, and Security Command Center Premium.

## Options / Props

### Cloud service categories and responsibilities

| Cloud service | Description |
| --- | --- |
| Infrastructure as a service (IaaS) | IaaS services include Compute Engine, Cloud Storage, and networking services such as Cloud VPN, Cloud Load Balancing, and Cloud DNS. IaaS provides compute, storage, and network services on demand with pay-as-you-go pricing. You can use IaaS if you plan on migrating an existing on-premises workload to the cloud using lift-and-shift, or if you want to run your application on particular VMs, using specific databases or network configurations. In IaaS, the bulk of the security responsibilities are yours, and our responsibilities are focused on the underlying infrastructure and physical security. |
| Platform as a service (PaaS) | PaaS services include App Engine, Google Kubernetes Engine (GKE), and BigQuery. PaaS provides the runtime environment that you can develop and run your applications in. You can use PaaS if you're building an application (such as a website), and want to focus on development not on the underlying infrastructure. In PaaS, we're responsible for more controls than in IaaS. Typically, this will vary by the services and features that you use. You share responsibility with us for application-level controls and Identity and Access Management (IAM) management. You remain responsible for your data security and client protection. |
| Software as a service (SaaS) | SaaS applications include Google Workspace, Google Security Operations, and third-party SaaS applications that are available in Google Cloud Marketplace. SaaS provides online applications that you can subscribe to or pay for in some way. You can use SaaS applications when your enterprise doesn't have the internal expertise or business requirement to build the application themselves, but does require the ability to process workloads. In SaaS, we own the bulk of the security responsibilities. You remain responsible for your access controls and the data that you choose to store in the application. |
| Function as a service (FaaS) or serverless | FaaS provides the platform for developers to run small, single-purpose code (called functions) that run in response to particular events. You would use FaaS when you want particular things to occur based on a particular event. For example, you might create a function that runs whenever data is uploaded to Cloud Storage so that it can be classified. FaaS has a similar shared responsibility list as SaaS. Cloud Run functions is a FaaS application. |

## Notes

- Assured Workloads and Security Command Center belong to `gcp-security-compliance`; landing zones and the enterprise foundations blueprint are in other categories of this skill (the source's "What's next" still says "security foundations blueprint" and the URL path uses `security-foundations`).
- Enterprise foundations blueprint, formerly the security foundations blueprint: "The *enterprise foundations blueprint* (formerly known as the *security foundations blueprint*)" (https://docs.cloud.google.com/architecture/blueprints/security-foundations, retrieved 2026-11-30).
- Source: https://docs.cloud.google.com/architecture/framework/security/shared-responsibility-shared-fate (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [security.md](./security.md)
- [meet-regulatory-compliance-and-privacy-needs.md](./meet-regulatory-compliance-and-privacy-needs.md)
