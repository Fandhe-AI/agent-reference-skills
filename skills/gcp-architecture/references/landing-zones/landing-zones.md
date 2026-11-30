---
source: https://docs.cloud.google.com/architecture/landing-zones
---

# Landing zone design in Google Cloud

A landing zone, also called a *cloud foundation*, is a modular and scalable configuration that enables organizations to adopt Google Cloud for their business needs; it is often a prerequisite to deploying enterprise workloads. "A *landing zone* is not a zone or zonal resources." This overview is the first document of a series (identities, resource hierarchy, network, security); the series does not specifically address compliance requirements from regulated industries such as financial services or healthcare.

## Signature / Usage

### What is a Google Cloud landing zone?

- Landing zones help an enterprise deploy, use and scale Google Cloud services more securely, and grow as more workloads are adopted.
- To deploy one you must first create an organization resource and create a billing account (online or invoiced).
- A landing zone spans identities, resource management, security and networking, plus other elements.
- Example architecture (IaaS use case with hybrid cloud and on-premises connectivity):
  - Resource Manager defines a resource hierarchy with organizational policies.
  - A Cloud Identity account synchronizes with an on-premises identity provider; IAM provides granular access.
  - Network: a Shared VPC network per environment (production, development, testing); VPC firewall rules; a Cloud NAT gateway for outbound connections from resources without external IPs; Cloud Interconnect (Dedicated or Partner Interconnect) for on-premises; Cross-Cloud Interconnect (or Cloud VPN) to other cloud providers; a Cloud DNS private zone.
  - Multiple service projects use the Shared VPC networks and host application resources.
  - Google Cloud Observability: Cloud Monitoring and Cloud Logging; Cloud Audit Logs, Firewall Rules Logging and VPC Flow Logs help ensure all necessary data is logged.
  - A VPC Service Controls perimeter isolates services and resources to mitigate data egress risk to services outside the perimeter; hybrid traffic uses authorized private access to services inside it.
- "There is no single or standard implementation of a landing zone." Design choices depend on: your industry; organizational structure and processes; security and compliance requirements; the workloads to move; existing IT infrastructure and other clouds; location of your business and customers.

### When to build a landing zone

- "We recommend that you build a landing zone before you deploy your first enterprise workload on Google Cloud": it provides a foundation designed to be secure, the network for enterprise workloads, and tools to govern internal cost distribution.
- Because it's modular, the first iteration is often not final; design for scalability and growth (for example, build on-premises connectivity later if the first workload doesn't need it).
- Some workloads with unique scalability or compliance requirements might need more than one landing zone. Identities, billing and the organization resource can be shared; network setup, deployment mechanisms and folder-level policies might vary.

### Elements of a landing zone

- Core elements: identity provisioning; resource hierarchy; network; security controls.
- Additional elements are listed in the first table below.

### Best practices for designing and deploying a landing zone

- **Build a team**: people from multiple technical functions (security, identity, networks, operations), led by a cloud practitioner who understands Google Cloud, plus members who manage the project and collaborate with application or business owners. Involve all stakeholders early so they reach a common understanding of scope and make high-level decisions at kickoff.
- **Apply project management to your landing zone deployment**: designing and deploying can take multiple weeks. Define clear goals, regular checkpoints and milestones with realistic timelines. Plan the initial deployment around the first use cases; "we recommend that you first deploy workloads that can most easily run on Google Cloud, such as horizontally scaling multi-tier web applications." These workloads might be new or existing; to assess existing workloads for migration readiness the source points to Migration to Google Cloud: Getting started (https://docs.cloud.google.com/architecture/migration-to-gcp-getting-started). Center the initial design on the elements required to migrate the first workloads and add others later.
- **Follow technical best practices**: consider Infrastructure as Code (for example Terraform) to make deployment repeatable and modular; a CI/CD pipeline that deploys infrastructure changes using GitOps helps ensure internal guidelines and the right controls.

### Identify resources to help implement your landing zone

- Design and deploy a customized landing zone with Google Cloud partners or professional services.
- Onboard a workload with the Google Cloud Customer Onboarding program.
- Deploy a generic landing zone with the setup guide in the Google Cloud console.
- Deploy a highly opinionated landing zone by using the Terraform example foundation.
- The source recommends working with your Google Cloud account team to choose.

## Options / Props

### Additional landing zone elements

| Landing zone element | Description |
|---|---|
| Monitoring and logging | Design a monitoring and logging strategy that helps ensure all relevant data is logged and that you have dashboards that visualize the data and alerts that notify you of any actionable exceptions. For more information, see the Monitoring, logging, and alerting section of the Google Cloud minimum viable secure platform. |
| Backup and disaster recovery | Design a strategy for backups and disaster recovery. For more information, see the following: - Disaster recovery planning guide - Backup and DR Service |
| Compliance | Follow the compliance frameworks that are relevant to your organization. For more information, see the Compliance resource center. |
| Cost efficiency and control | Design capabilities to monitor and optimize cost for workloads in your landing zone. For more information, see the following: - Overview of cloud billing concepts - Google Cloud Well-Architected Framework: Cost optimization - Cost management |
| API management | Design a scalable solution for APIs that you develop. For more information, see Apigee API Management. |
| Cluster management | Design Google Kubernetes Engine (GKE) clusters that follow best practices to build scalable, resilient, and observable services. For more information, see the following: - GKE best practices - GKE Autopilot mode - Multi-cluster Services - About Cloud Service Mesh |

### Related documentation

| Related documentation | Description |
|---|---|
| Google Cloud Setup | A high-level guided flow to help you set up Google Cloud for scalable, production-ready, enterprise workloads. |
| Enterprise foundation blueprint | An opinionated view of Google Cloud security best practices, aimed at CISO, security practitioners, risk managers, or compliance officers. |
| Google Cloud Well-Architected Framework | Recommendations and best practices to help architects, developers, administrators, and other cloud practitioners design and operate a cloud topology that's secure, efficient, resilient, high-performing, and cost-effective. |
| Terraform blueprints | A list of blueprints and modules that are packaged as Terraform modules and that you can use to create resources for Google Cloud. |

## Notes

- Source: https://docs.cloud.google.com/architecture/landing-zones (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source links the "Enterprise foundation blueprint" at https://docs.cloud.google.com/architecture/security-foundations. Per the official page: "The *enterprise foundations blueprint* (formerly known as the *security foundations blueprint*) is intended for architects, security practitioners, and" (https://docs.cloud.google.com/architecture/blueprints/security-foundations).
- Apigee API Management belongs to `gcp-apigee` (planned) and API Gateway to `gcp-api-management` (planned); migration products belong to `gcp-hybrid-migration` (planned).
- Resource hierarchy, IAM and organization policies belong to gcp-foundation; Terraform and the example foundation to gcp-iac; network products to gcp-networking.

## Related

- [decide-how-to-onboard-identities.md](./decide-how-to-onboard-identities.md)
- [decide-resource-hierarchy.md](./decide-resource-hierarchy.md)
- [decide-network-design.md](./decide-network-design.md)
- [decide-security.md](./decide-security.md)
