---
source: https://docs.cloud.google.com/architecture/limiting-compliance-scope-pci-environments-google-cloud
---

# Limiting compliance scope for PCI environments: strategies for reducing scope

Three strategies to reduce PCI DSS assessment scope on Google Cloud: resource hierarchy controls, network segmentation (VPC Service Controls), and tokenization, plus continuous compliance. "Rather than picking one approach, consider employing all of these strategies in order to maximize your potential scope reduction." There isn't a universal solution; apply them as principles to your own environment (existing on-premises segmentation or a card processing solution might change the design).

## Signature / Usage

### Establish resource hierarchy controls

- Organization is the root node; IAM policies on it apply throughout the hierarchy. Folders contain projects and other folders and are commonly used to group similar projects. Projects are a trust boundary for all resources and an IAM enforcement point.
- Follow Google's best practices for defining your resource hierarchy. Example: all PCI-scope projects are grouped within a single folder, which contains the CDE project and a project for shared services. The PCI-scoped folder is the logical root of the PCI scope; ensuring only designated users have access to it excludes other folders, projects and resources from scope.
- Grant users access only to the folders and projects they need (supports PCI DSS requirements 7.2 and 7.3). Understand the implications of policy inheritance for permissions on the Organization and folders.
- To support PCI DSS requirement 8.4.1, implement 2-Step verification for designated users.
- Enforce compliance in the hierarchy with organization policy constraints; they support continuous compliance and help protect trusted environments from privilege escalation.
- Adequate logging and monitoring of the environment and scoped components is required to establish a clear scope boundary; the hierarchy is linked to identity and access management, and effective logging, auditing and monitoring of user actions is necessary to enforce and maintain separation.

### Implement network segmentation

- When implemented properly, segmentation narrows scope by removing network routes that untrusted systems might use to reach the CDE or connected components. Define only the routes needed for communication between trusted components; untrusted systems without a route are out of scope.
- Place the CDE in a dedicated VPC with VPC Service Controls enabled. Create the VPC in custom mode so no extraneous subnets or routes enable default access to trusted networks. Use organization policy constraints so the VPC cannot be shared with other projects and can only be peered with other trusted networks.
- Example (single in-scope folder with CDE and shared services projects): the shared services project isn't part of the CDE but is a connected-to system, so it is in scope. Access into the CDE is restricted at the network level by the load balancer and firewall rules or firewall policies (PCI DSS requirements 1.2 and 1.3). Tokenization and payment systems sit in separate subnets with firewall rules allowing only necessary communication. Logging, monitoring and alerting functions satisfying requirements 10.2, 10.4 and 10.5 are in a separate project. Shared services and the CDE are inside a VPC Service Controls perimeter to safeguard against accidental misconfiguration or compromise of IAM access controls.
- On GKE, further segment the CDE with: namespaces (additional access-control isolation; access to only certain Pods, services and deployments), network policies (isolate Pods and services to restrict data flows), and PodSecurity (admission controller applying Pod Security Standards). These layers form part of defense in depth and narrow scope by further isolating trusted components. For Kubernetes-based CDEs the source points to its guide on running a PCI-compliant environment on GKE.

### Implement tokenization

- Tokenization irreversibly obscures a primary account number (PAN). A token cannot be redeemed for a PAN through mathematical means. PCI SSC covers the scoping impact in Chapter 3 of its tokenization guidelines supplement.
- Scope is influenced heavily by the components that store and transmit cardholder data; properly implemented tokenization reduces scope by minimizing the occurrence and transmission of PANs.
- It is also segmentation by data flow: it separates systems that store and transmit cardholder data from those that operate only on tokens (for example fraud analysis might not need PANs). When the web application only interacts with systems that use tokens, it can potentially be removed from the connected-to systems, reducing scope.
- Typical tokenization system: the PAN and other cardholder data from the user is sent immediately to the tokenization service, which encrypts the PAN, generates a token and stores both in a secure token vault. Only designated services (such as the settlement service) can reach the vault on the network and are authorized to redeem a PAN with a token; the settlement service only uses the PAN to send it to the payments processor. Neither the PAN nor other cardholder data occurs outside this controlled flow. As defense in depth, Sensitive Data Protection is another layer against unintended leakage of PANs or other cardholder data.
- The source's example uses Hashicorp Vault to manage PAN-to-token mappings; components authorized to access the vault can be given time-restricted access so they can redeem a PAN only during the window they need. Other datastores can be appropriate depending on business requirements.

#### Example architecture: processing tokenized transactions

- Pub/Sub receives tokenized data, Dataflow processes it, and Spanner stores tokenized transaction records.
- The transaction processing project is a connected-to system and in scope for PCI; it isn't security-impacting because compromise of any component in it cannot provide an attacker access to CHD. The webapp project is out of scope because it doesn't connect to the CDE and only interacts with sanitized data.
- Before tokenized data is published to other subscribers, Sensitive Data Protection verifies it doesn't contain CHD. Transactions can be associated with specific users by tokens without accessing PANs. The Spanner database can also be used for reporting and analysis with BI tools such as Looker.

### Support continuous compliance

- "A correct architecture can show that your environment is designed securely in theory. You also need effective auditing, logging, monitoring, and remediation processes" so it remains secure in practice. To support each of the 12 PCI DSS requirement categories, monitor implementation on an ongoing basis; proper oversight paired with swift remediation is called continuous compliance, a requirement of PCI DSS.
- Logging sources: Firewall Rules Logging, VPC Flow Logs, VPC Service Controls logs, Cloud Load Balancing logs; monitor activity with Cloud Audit Logs. Regular monitoring helps with PCI DSS Requirement 10.4 and quick response.
- Security Command Center provides asset inventory, discovery, search and management; it can analyze Sensitive Data Protection scan results to help identify leaked cardholder data and verify the tokenization system isn't being misused to redeem PANs; Event Threat Detection can help detect threats and unusual activity on the network and VMs; custom security sources can be created.
- Google Cloud Armor can provide additional protection for public-facing web applications and help comply with PCI DSS Requirement 6.4: Cloud Armor evaluates incoming requests for a variety of common web attacks and can help you avoid labor-intensive manual code reviews specified in requirement 6.4. Having a WAF in place helps you maintain continuous compliance while reducing your ongoing compliance costs and risks.

## Options / Props

| Strategy | Mechanism | Google Cloud products named |
|---|---|---|
| Resource hierarchy controls | Single PCI folder holding CDE and shared services projects; least-privilege access; 2-Step verification; organization policy constraints | Organization, folders and projects, IAM, organization policy constraints, Cloud Audit Logs |
| Network segmentation | CDE in a dedicated custom-mode VPC; only needed routes; firewall rules or policies; separate subnets for tokenization and payment systems; VPC Service Controls perimeter | VPC, VPC Service Controls, load balancer, firewall rules or firewall policies; on GKE: namespaces, network policies, PodSecurity |
| Tokenization | PAN replaced by token; token vault redeemable only by designated services; sanitized data sent onward | Sensitive Data Protection, Pub/Sub, Dataflow, Spanner, Looker (Hashicorp Vault in the example) |
| Continuous compliance | Logging, monitoring, threat detection, WAF | Firewall Rules Logging, VPC Flow Logs, VPC Service Controls logs, Cloud Load Balancing logs, Cloud Audit Logs, Security Command Center (Event Threat Detection), Cloud Armor |

## Notes

- Source: https://docs.cloud.google.com/architecture/limiting-compliance-scope-pci-environments-google-cloud (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Product setup belongs to the product skills: gcp-foundation (resource hierarchy, organization policies), gcp-networking (VPC, firewall), gcp-security (VPC Service Controls, Cloud Armor), gcp-security-compliance (Security Command Center), gcp-gke (namespaces, network policies, PodSecurity).

## Related

- [limiting-compliance-scope-pci-environments-google-cloud-scope.md](./limiting-compliance-scope-pci-environments-google-cloud-scope.md)
- [pci-dss-compliance-in-gcp-overview.md](./pci-dss-compliance-in-gcp-overview.md)
