---
source: https://docs.cloud.google.com/architecture/limiting-compliance-scope-pci-environments-google-cloud
---

# Limiting compliance scope for PCI environments: understanding the assessment scope

Best practices for architecting a cloud environment for Payment Card Industry (PCI) Security Standards Council compliance, for organizations migrating or designing systems subject to PCI requirements. It refers to PCI DSS 4.0 requirements where applicable. This part explains what scope is, how connections are interpreted, how to scope, and why incorrect scoping is risky. Reduction strategies are in the companion page.

## Signature / Usage

### Understanding the PCI DSS assessment scope

- If your organization engages in commerce over the internet, you need to support and maintain PCI compliance. The way that you design and manage your cloud environment affects how your systems are scoped for the PCI Data Security Standard (DSS) assessment. Scoping has important implications for the security of your IT assets and your ability to support and maintain PCI compliance. To ensure that your PCI environment is scoped properly, you need to understand how your business processes and design decisions impact scope.

### What is scope?

- "All systems that store, process, or transmit cardholder data (CHD) are in scope for your PCI DSS assessment." Compromise of in-scope systems can cause a data breach and exposure of CHD. Figure 1 (as the text states it): the CDE, connected-to systems and security-impacting systems are inside the assessment scope boundary; untrusted and out-of-scope systems are outside it.
- In-scope systems are *trusted*: your cardholder data environment (CDE) and any system connected to, or that could impact the security of, the CDE.
- A system is *connected-to* if it is on the same network, shares databases or file storage, or otherwise has access or connectivity to any system or process in the CDE, but doesn't have direct access to CHD.
- A system is *security-impacting* if, when compromised, it could let an attacker gain access to the CDE. "All connected-to and security-impacting systems are always in scope."
- Out-of-scope systems are *untrusted* by definition and have zero value to an attacker who wants CHD or sensitive authentication data (SAD). A system is out of scope if it can't impact the security of an in-scope system even if compromised. They aren't assessed directly, but the Qualified Security Assessor (QSA) verifies that your scoping is accurate and protects CHD; scope boundaries must be strongly protected, continuously and thoroughly monitored, and clearly documented.

### Connections in the PCI context

- PCI DSS doesn't explicitly define connections; interpret them through the scoping decision tree in the PCI SSC guidance for scoping and network segmentation.
- A connection is defined by: an active information transport connecting two computers or systems, and which of the two parties initiates the call.
- Document which party is authorized to initiate a connection; a firewall allowing traffic in only one direction can enforce a one-way connection.
- An in-scope payment processing application can query an out-of-scope database server without bringing it into scope if all are true:
  - the connection and database don't store, process or transmit CHD or SAD;
  - the database is on a separate network or otherwise segmented from the CDE;
  - the database cannot initiate any calls into the CDE directly or indirectly;
  - the database doesn't provide security services to the CDE;
  - the database doesn't impact configuration or security of the CDE;
  - the database supports PCI DSS requirements.

### Scope decision (figure 2 flowchart, as stated in text)

- In scope for PCI DSS:
  - CDE systems for which one of the following is true: the component stores, processes or transmits CHD or SAD; or it is on the same network segment (for example same subnet or VLAN) as systems that do.
  - Connected-to or security-impacting systems for which one of the following is true: directly connects to the CDE; impacts configuration or security of the CDE; segments CDE systems from out-of-scope systems and networks; indirectly connects to the CDE; provides security services to the CDE; supports PCI DSS requirements.
- Untrusted and out of scope when all are true: doesn't store, process or transmit CHD or SAD; isn't on the same network segment as systems that do; can't connect to any system in the CDE; doesn't meet any criteria for connected-to or security-impacting systems.
- Out-of-scope systems can include systems that connect to a connected-to or security-impacting component where controls prevent the out-of-scope system from reaching the CDE through the in-scope component.
- In practice, a web application's session store and ecommerce database might qualify as out of scope if segmentation is properly implemented and documented.

### Example: main application (out of scope) and checkout application (in scope)

- Connections are initiated only in the directions the source describes; any path or request direction not explicitly described is blocked by segmentation. In-scope systems commonly call out-of-scope systems, and remain secure because segmentation prevents any remote caller (other than a cardholder) from initiating a connection into the CDE directly or indirectly; the only ingress path to the checkout application is from the user.
- Read-only: the in-scope payment processing application reads a cart ID from an out-of-scope cart database and reads from DNS and NTP.
- Write-only: the in-scope payment application writes to an out-of-scope application main database and to Cloud Logging; the out-of-scope main web application writes data without CHD or SAD to a logging service.
- Read and write: the user on the public web reads and writes to the in-scope payment application (cart ID and cart authentication key that contain CHD and SAD) and to the out-of-scope main web application (a session ID without CHD or SAD); the main web application reads and writes to the out-of-scope cart database, session store and main database; the payment application reads and writes to an in-scope card tokenization service and a credit card processor on the public web (data includes CHD and SAD).
- Data flow: (1) the main application forwards the user to the checkout application and transmits via HTTP `POST` the `CartID` and a validator `CartAuthKey` (a hash of the `CartID` and a pre-shared secret known only to the main and checkout applications); (2) the checkout application validates by hashing the `CartID` with the secret and comparing to `CartAuthKey`; (3) after authentication the `CartID` reads the cart contents from the cart database, and all cardholder data is sent from the user directly to the checkout application; (4) if payment profiles are used, cardholder data is stored in the tokenization service; (5) after payment the result is inserted into the main application's database with a write-only database service account.

### Scoping considerations

- PCI SSC recommends assuming everything is in scope until verified otherwise. This doesn't mean making scope as broad as possible: the QSA assesses all systems as trusted unless you can show a system has no connectivity to, or security impact on, your CDE. Scope your environment by the principle of least privilege, trusting as few systems as possible.
- Before the assessment, evaluate and document the boundary between in-scope and out-of-scope systems. The QSA first confirms your documented scope reasonably encapsulates the CDE and connected systems, then verifies that out-of-scope systems can't negatively affect in-scope ones.
- Special circumstances: telephone or VOIP collection of cardholder data has additional scoping issues (PCI SSC guidance on protecting telephone-based payment card data); a service provider that needs access to your CDE to operate a point-of-sale system might be regarded as a connected-to system, requiring additional scoping and due diligence.
- Practicing least privilege helps minimize exposure points for cardholder data and the CDE attack surface, and thus reduce scope and system complexity.

### Risks of incorrect scoping

- An overly broad scope can lead to costly assessments and increased compliance risks. Trust as few systems as possible, grant access to only a select few designated users, and use diligent self-assessment to find systems that shouldn't be in scope; this process of elimination is the safest way to find untrusted systems.
- A large infrastructure footprint can pull extraneous systems into scope, risking compliance and broadening the attack surface of the trusted environment.
- Core principle: assume some or all of the network has already been compromised (zero trust, which rejects perimeter-only security). PCI DSS recommends the CDE and its connected systems be deployed in a small, trusted space segmented from the broader IT environment.
- "Don't place your CDE in a large, trusted space with a wide perimeter": it creates a false sense of security and undermines defense in depth; tighten the trusted space to only what it needs.
- A large in-scope environment needs a large management apparatus for continuous monitoring, maintenance, auditing and inventory; the difficulty can lead to difficulty meeting PCI DSS requirements 10 and 11.

### Google Cloud services in scope for PCI DSS

- Before reducing scope, understand which Google Cloud services are in scope for PCI DSS; they provide infrastructure on which you build your own service or application that stores, processes or transmits cardholder data.

## Options / Props

### System classification

| Classification | Definition | Trust |
|---|---|---|
| CDE | Stores, processes or transmits CHD or SAD, or on the same network segment as such systems | In scope (trusted) |
| Connected-to | Same network, shares databases or file storage, or has access or connectivity to CDE systems or processes, without direct access to CHD | In scope (trusted) |
| Security-impacting | If compromised, could let an attacker gain access to the CDE | In scope (trusted) |
| Out of scope | Cannot impact the security of an in-scope system even if compromised | Untrusted |

## Notes

- Source inconsistency: in the list of conditions under which an out-of-scope database stays out of scope, the source says "The database supports PCI DSS requirements."; the scoping criteria on the same page list "A system component supports PCI DSS requirements." among the conditions that make a component a connected-to or security-impacting system, which is in scope. Do not use support for PCI DSS requirements as a reason to keep a database out of scope; a database that supports PCI DSS requirements is a connected-to or security-impacting system and stays in scope. Confirm the final scope with your Qualified Security Assessor.
- Source inconsistency: the source says that the user's request metadata to the payment processing application "is the cart ID and cart authentication key that contain CHD and SAD", while the data flow on the same page says that the main application transmits "the CartID and a validator called the CartAuthKey", that "The CartAuthKey is a hash of the CartID and a pre-shared secret known only to the main and checkout applications", and that "All cardholder data is sent from the user directly to the checkout application." The CartID and CartAuthKey identify and authenticate the cart and must not contain CHD or SAD, because the out-of-scope main application transmits them; only the cardholder data that the user sends directly to the checkout application is CHD or SAD.
- Source: https://docs.cloud.google.com/architecture/limiting-compliance-scope-pci-environments-google-cloud (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The table in Options / Props restates the source's definitions in table form; the source has no such table.
- The source describes figures 1-3 only as diagrams; this page restates only what the surrounding text says.

## Related

- [limiting-compliance-scope-pci-environments-google-cloud-strategies.md](./limiting-compliance-scope-pci-environments-google-cloud-strategies.md)
- [pci-dss-compliance-in-gcp-overview.md](./pci-dss-compliance-in-gcp-overview.md)
