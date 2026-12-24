---
source: https://docs.cloud.google.com/sap/docs/overview-of-sap-on-google-cloud
---

# Overview of SAP on Google Cloud

Entry page for running SAP on Google Cloud: SAP-certified infrastructure, BYOL licensing, deployment options, support, RISE with SAP connectivity and extensions, Assured Workloads compliance, and the supported versions of Google's SAP tools and SDKs.

## Signature / Usage

### SAP on Google Cloud

- Google Cloud partners with SAP to provide SAP-certified infrastructure for all SAP systems, and can also power SAP cloud offerings such as SAP S/4HANA Cloud, SAP Ariba, SAP SuccessFactors, RISE with SAP and SAP Business Technology Platform (SAP BTP).
- Advantages listed: Google's private fiber network, automation tools (Terraform, Workload Manager), resizable virtualized architecture, some of the largest SAP-certified VMs, Compute Engine live migration and automatic restart, and Google Cloud databases, analytics and AI.
- Licensing: SAP runs under a bring-your-own-license (BYOL) model. You obtain SAP licenses from SAP or an SAP reseller; Google Cloud does not sell or provide SAP software licenses. SAP Cloud Appliance Library deploys non-production SAP solutions, many with a free trial or developer license.
- Migration: the Google Cloud Rapid Assessment & Migration Program (RAMP) includes a free assessment that counts SAP systems (CPU type and core count, memory, operating system, storage).
- Management: Google Cloud is self-service; you or a managed-service provider configure, deploy and control the infrastructure.

### Support

- Open a ticket with SAP Support or Cloud Customer Care; each routes tickets to the other when the root cause is on the other side.
- Google Cloud support for SAP deployments needs one of: Enhanced Support, Premium Support, or a previously accepted plan that is no longer marketed.
- SAP support needs the deployment to meet SAP certification requirements and a required Customer Care plan. See [SAP Note 2456406 - SAP on Google Cloud Platform: Support Prerequisites](https://launchpad.support.sap.com/#/notes/2456406) (requires an SAP account).

### Deployment ways

- Manual: Google Cloud console, Google Cloud CLI or Google Cloud APIs, then install SAP by the SAP Help Portal documentation.
- Automated: Terraform configuration files provided for SAP (they deploy Compute Engine VMs and storage; for SAP HANA they can also install it) or Workload Manager Guided Deployment Automation. Terraform files are meant for quickly deploying example SAP systems; fork and adapt them.
- SAP Cloud Appliance Library: the infrastructure it deploys can incur charges, so clean up unused deployments.
- Google Cloud Marketplace: SAP-specific partner offerings.

Snippet taken from https://docs.cloud.google.com/sap/docs/tf-for-sap (Terraform module `source` argument, `latest` active and a pinned timestamp version commented out):

```text
#...
module "sap_hana" {
  source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/sap_hana_module.zip"
  #...
  # source = "https://storage.googleapis.com/cloudsapdeploy/terraform/1.5.784645858/terraform/sap_hana/sap_hana_module.zip"
  #...
  # arguments...
  #...}
```

### Evaluation, observability and partners

- Workload Manager scans SAP workloads against best practices from SAP, Google Cloud and OS vendors; its observability service correlates SAP workload and infrastructure metrics.
- Partners (for example Accenture, Atos, Deloitte, HCL) offer managed services; Google Professional Services offers assessment, proof-of-concept, migration, packaged-solution and ISV-solution services.
- Training: the on-demand course "Running SAP Workloads on Google Cloud: Fundamentals" on Google Cloud Skills Boost, and SAP's Tutorial Navigator.

### RISE with SAP

- RISE with SAP is SAP's managed offering for ERP such as S/4HANA Cloud, Private Edition (can include Business Process Intelligence, Data and Analytics, Business Networks). SAP maintains the holistic SLA, cloud operations and technical support for the SAP application layer.
- Per SAP product policies, the SAP Enterprise Cloud Service (ECS) team manages the SAP S/4HANA Private Cloud environment, including the Google Cloud VPC, Compute Engine instances and storage. You or your implementation partner manage on-premises systems, applications in your own Google Cloud projects and third-party SaaS, and establish connectivity to the SAP-managed projects.
- Architecture components: customer-managed infrastructure, secured connectivity to Google Cloud, a customer organization (an intermediary Google Cloud project you manage) and the SAP organization (projects SAP manages).

#### Connect to SAP RISE from your Google Cloud project

1. Identify the VPC network in your project that needs connectivity (assumed to be the connection point to your on-premises systems and users).
2. Coordinate with your SAP representative or the SAP ECS team to get the SAP-managed VPC network name, project ID, resource identifiers and the CIDR range to use.
3. Initiate VPC Network Peering from your project to the SAP RISE-managed VPC network.
4. SAP must approve the request and configure its side of the peering.
5. Configure routing and use Google Cloud firewall rules or policies on both sides to permit only the ports and protocols SAP needs (for example SAP NetWeaver, SAP HANA, HTTPS, RFC, JDBC/ODBC).

- Recommended: a transit VPC architecture with centralized network management. Customer project 1 (Network A), customer project 2 (Network B, used by on-premises users) and the RISE with SAP project (Network C). VPC Network Peering is not transitive, so Network A cannot reach Network C unless those projects are also peered.
- Transit VPC benefits: reuse Dedicated or Partner Interconnect, share provisioned bandwidth, apply your firewall policies, deploy third-party firewall products, control Internet traffic in the transit VPC.
- Alternatives: Cloud VPN for more complex or additional security requirements; hub-and-spoke when several projects must reach the SAP-managed project.

#### Connect to SAP RISE from on-premises

- Site-to-site VPN: use HA VPN rather than Classic VPN (certain dynamic routing functionality in Classic VPN is deprecated). HA VPN can offer 99.99% or 99.9% availability depending on topology. Create an HA VPN gateway (two external IP addresses, one per interface), an external VPN gateway resource for your peer device, and a Cloud Router for BGP dynamic routing; configure the on-premises VPN device and BGP.
- Cloud Interconnect: Dedicated Interconnect (10-Gbps or 100-Gbps circuits) or Partner Interconnect (capacities starting at 50 Mbps); Cloud Router provides BGP routing. Optionally add HA VPN over Cloud Interconnect for IPsec encryption. Google offers an end-to-end SLA for Google-defined topologies.

#### Connect SAP RISE to SAP BTP

- BTP on Google Cloud: traffic stays on Google Cloud's private network; use SAP Cloud Connector for the outbound connection from the RISE-managed solution.
- BTP on other clouds: review SAP's "Regions and API endpoints available for the Cloud Foundry Environment"; use a global SAP BTP account, a sub-account per region of each target application, and SAP Cloud Connector in the RISE-managed project. Cloud Connector gives mTLS 1.2 tunnels and outbound-only communication (no inbound firewall ports). For high-bandwidth dedicated connectivity Google recommends Cross-Cloud Interconnect.
- SAP's tests (per the source) found no significant latency or degradation for cross-cloud connections; the deciding factor is the physical distance between the end user and the SAP BTP endpoint.

#### Extensions for RISE with SAP

- The ABAP SDK for Google Cloud offers client libraries for over 250 Cloud APIs and can extend RISE-managed SAP solutions: Agent Platform SDK for ABAP for agentic RAG-capable GenAI applications, Cloud Storage as a content repository for SAP (archiving data and attachments to shrink the database), and BigQuery Toolkit for SAP to replicate data to BigQuery.
- Sample reference architectures (eight pages in the ABAP SDK reference architectures): business insights with BigQuery ML, data protection with the DLP API, Gemini-powered business rule engine, Agent Platform Vector Search, RAG data ingestion subsystem, RAG serving subsystem, Google Chat notifications, interactive Google Chat apps for SAP workflows.

### Compliance and sovereign controls

- Assured Workloads folders carry preconfigured controls for data residency, access control and support personnel of a compliance program. Create the folder first, then deploy SAP systems in a child project with the normal deployment options; resources inherit the folder's controls.
- Example mix: no compliance program (use a non-Assured Workloads folder), EU / US / Canadian / Australian / Israeli data residency, FedRAMP Moderate, IL4. Requirements named in the planning list: ITAR, FedRAMP Moderate and High, IL4, IL5, Canada Protected B, EU sovereign controls.
- Plan: define requirements per workload, design the architecture, contact Google Cloud Sales to review it and create a deployment plan; then create the folder and deploy.
- Assured Workloads monitors applied constraints and highlights violations; resolve them or create exceptions. Support from Cloud Customer Care requires Assured Support and the SAP diagnostic information.

## Options / Props

### Deployment options by SAP solution

| SAP & Database Solution | Deployment options |
| --- | --- |
| SAP S/4HANA | Terraform (note 1); Manual deployment; Workload Manager Guided Deployment Automation (note 3); SAP Cloud Appliance Library |
| SAP BW/4HANA | Terraform (note 1); Manual deployment; SAP Cloud Appliance Library |
| SAP Business Suite | Terraform (note 1); Manual deployment; SAP Cloud Appliance Library |
| SAP HANA | Terraform (note 2); Manual deployment; SAP Cloud Appliance Library |
| SAP BusinessObjects BI | Manual deployment; SAP Cloud Appliance Library |
| SAP Business One, version for SAP HANA | Manual deployment; SAP Cloud Appliance Library |
| SAP Business One, version for MSSQL | Manual deployment |
| SAP ASE | Terraform (note 1); Manual deployment |
| SAP MaxDB | Manual deployment |
| IBM Db2 for SAP | Terraform (note 1); Manual deployment |
| Oracle Database 19c or later | Manual deployment |

### RISE on-premises connectivity options

| Connectivity option | Description |
| --- | --- |
| Cloud VPN | Lower-cost option for lower bandwidth needs, a secondary access path or experimentation; Cloud Router for dynamic routing |
| Cloud Interconnect | Enterprise-grade, higher throughput: Dedicated Interconnect or Partner Interconnect; Google recommends it over Direct Peering, Carrier Peering or Verified Peering Provider for VPC networks; traffic does not cross the public internet except with Partner Interconnect without added IPsec for third-party data-security needs |

### Versions: SAP BTP edition of ABAP SDK for Google Cloud

| Version | Versioning type | Status | Release date | End of support |
| --- | --- | --- | --- | --- |
| 1.1 | Minor | Supported | December 30, 2024 | N/A* |
| 1.0 | Major | Supported | April 05, 2024 | N/A* |

### Versions: on-premises or any cloud edition of ABAP SDK for Google Cloud

| Version | Versioning type | Status | Release date | End of support |
| --- | --- | --- | --- | --- |
| 1.16 | Minor | Supported | December 22, 2026 | N/A* |
| 1.15 | Minor | Supported | October 29, 2026 | N/A* |
| 1.14 | Minor | Supported | June 23, 2026 | N/A* |
| 1.13 | Minor | Supported | March 31, 2026 | N/A* |
| 1.12 | Minor | Supported | October 08, 2025 | N/A* |
| 1.11 | Minor | Supported | July 03, 2025 | N/A* |
| 1.10 | Minor | Supported | April 14, 2025 | N/A* |
| 1.9 | Minor | Supported | January 27, 2025 | N/A* |
| 1.8 | Minor | Supported | September 09, 2024 | N/A* |
| 1.7 | Minor | Supported | May 27, 2024 | N/A* |
| 1.6 | Minor | Supported | April 02, 2024 | N/A* |
| 1.5 | Minor | Supported | October 04, 2023 | N/A* |
| 1.0 | Major | Supported | May 12, 2023 | N/A* |

### Versions: BigQuery Connector for SAP

| Version | Versioning type | Status | Release date | End of support |
| --- | --- | --- | --- | --- |
| 2.15 | Minor | Supported | June 23, 2026 | N/A* |
| 2.14 | Minor | Supported | May 12, 2026 | N/A* |
| 2.13 | Minor | Supported | April 30, 2026 | N/A* |
| 2.12 | Minor | Supported | January 22, 2026 | N/A* |
| 2.11 | Minor | Supported | December 02, 2025 | N/A* |
| 2.10 | Minor | Supported | October 08, 2025 | N/A* |
| 2.9 | Minor | Supported | July 08, 2025 | N/A* |
| 2.8 | Minor | Supported | October 29, 2024 | N/A* |
| 2.7 | Minor | Supported | April 17, 2024 | N/A* |
| 2.6 | Minor | Supported | April 03, 2024 | N/A* |
| 2.5 | Major | Supported | September 26, 2022 | N/A* |
| 2.1 | Minor | Supported | June 06, 2022 | September 25, 2023 |
| 2.0 | Major | Supported | January 31, 2022 | September 25, 2023 |
| Earlier than 2.0 | Major | Deprecated | May 31, 2019 | January 30, 2023 |

### Versions: Google Cloud's Agent for SAP

| Version | Versioning type | Status | Release date | End of support |
| --- | --- | --- | --- | --- |
| 3.17 | Minor | Supported | December 15, 2026 | N/A* |
| 3.16 | Minor | Supported | November 9, 2026 | N/A* |
| 3.15 | Minor | Supported | June 04, 2026 | N/A* |
| 3.14 | Minor | Supported | May 21, 2026 | N/A* |
| 3.13 | Minor | Supported | April 29, 2026 | N/A* |
| 3.12 | Minor | Supported | March 16, 2026 | N/A* |
| 3.11 | Minor | Supported | February 04, 2026 | N/A* |
| 3.10 | Minor | Supported | November 04, 2025 | N/A* |
| 3.9 | Minor | Supported | July 30, 2025 | N/A* |
| 3.8 | Minor | Supported | June 09, 2025 | N/A* |
| 3.7 | Minor | Supported | March 05, 2025 | N/A* |
| 3.6 | Minor | Supported | October 09, 2024 | N/A* |
| 3.5 | Minor | Supported | August 15, 2024 | N/A* |
| 3.4 | Minor | Supported | June 27, 2024 | N/A* |
| 3.3 | Minor | Supported | May 23, 2024 | N/A* |
| 3.2 | Minor | Supported | April 1, 2024 | N/A* |
| 3.1 | Minor | Supported | February 14, 2024 | N/A* |
| 3.0 | Major | Supported | January 11, 2024 | N/A* |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/overview-of-sap-on-google-cloud (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/rise-overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/rise-extensions (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/rise-connectivity (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/compliance-and-sovereign-controls (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/sap-on-gc-versions (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/tf-for-sap (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0). It is tagged `text` because the closing brace of the module block is inside a comment (`#...}`).
- Deployment options table notes: (1) configures and deploys only the Compute Engine instances and storage, giving SAP certification-compliant infrastructure on which you install and configure SAP; (2) optionally installs SAP HANA when you provide the SAP HANA installation media; (3) configures and deploys certification-compliant infrastructure and the SAP S/4HANA system (Guided Deployment Automation).
- Versions table footnote (`*`): support for the current version ends one year after the release of the next major version. Versioning scheme: a major version introduces new functionality and might introduce backward incompatible changes; a minor version generally includes bug fixes and might introduce new functionality. The source's version table also has "What's new" and install / update link columns (not copied).
- Source inconsistency: the versions table lists BigQuery Connector for SAP 2.0 and 2.1 with status "Supported" but end-of-support date September 25, 2023, and "Earlier than 2.0" as "Deprecated" with end of support January 30, 2023. Rows are kept as the source writes them.
- The BigQuery Connector for SAP and the ABAP SDK for Google Cloud themselves are covered by the gcp-sap-apps skill; Google Cloud's Agent for SAP is covered by the agent-for-sap categories of this skill.
- Workload Manager evaluations and Guided Deployment Automation are covered by the gcp-devops skill. Assured Workloads is covered by the gcp-security-compliance skill; VPC Network Peering, Cloud VPN and Cloud Interconnect are covered by the gcp-networking skill.
- Peering, routing and firewall changes for RISE connectivity affect production traffic of an SAP-managed environment; test them in a non-production setup first.
- The source also shows diagrams (architecture, management responsibilities, transit VPC, FedRAMP Moderate example) and Console links; they are omitted.

## Related

- [sap-certifications.md](./sap-certifications.md)
- [filers-for-sap.md](./filers-for-sap.md)
- [resilience-for-sap.md](./resilience-for-sap.md)
- [iam-for-sap.md](./iam-for-sap.md)
- [tf-for-sap.md](./tf-for-sap.md)
- [checklist-sap-other.md](./checklist-sap-other.md)
