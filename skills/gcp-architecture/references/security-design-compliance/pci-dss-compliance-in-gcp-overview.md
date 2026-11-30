---
source: https://docs.cloud.google.com/architecture/pci-dss-compliance-in-gcp
---

# PCI DSS compliance on Google Cloud: overview, definitions and product guidance

Guide to implementing the Payment Card Industry Data Security Standard (PCI DSS 4.0 requirements referenced where applicable) on Google Cloud. It goes beyond the PCI SSC Cloud Computing Guidelines to explain the standard, your role in cloud-based compliance, and how to design, deploy and configure a payment-processing app, including monitoring, logging and validation. It covers the SAQ A, SAQ A-EP and SAQ D merchant types. Architectures, setup, and logging are in the companion pages.

## Signature / Usage

### Objectives

- Review the payment-processing app architecture; set up the environment; deploy and configure app servers; set up logging and monitoring; validate the environment.

### Definitions

- **CDE**: cardholder data environment; any part of your app that holds or transfers cardholder data, including the payment account number or any personally identifiable information related to the card.
- **Compensating controls**: alternative solutions that can be considered if an entity cannot meet a requirement explicitly as stated, due to legitimate technical or documented business constraints; entities must sufficiently mitigate the risk (see Appendixes B and C in the PCI DSS requirements).
- **PAN**: primary account number; the unique payment card number identifying the issuer and cardholder account.
- **QSA**: Qualified Security Assessor, qualified by the PCI SSC to perform PCI DSS on-site assessments.
- **SAQ**: Self-Assessment Questionnaire, the reporting tool for self-assessment results; applies only to entities eligible for self-assessment.
- **Scope**: the systems, procedures and people included in a PCI DSS assessment.
- **Tokenization**: replaces the PAN with a surrogate value called a token; the PAN is stored in a secure lookup; de-tokenization is the reverse. A token can be a hash or an assigned value.

### Background

- PCI DSS is an information security standard created by the PCI Security Standards Council for businesses that handle payment card (credit and debit) information. Businesses that take Visa, MasterCard, Discover, American Express, JCB or UnionPay are expected to comply and "can be fined or penalized if they don't."
- Requirements are divided into twelve major numbered parts and many subparts; the guide references part numbers for context but "the section references are not an exhaustive list of applicable requirements."
- Compliance requirements vary by how the company handles card transactions (type) and how many it performs each year (level). As transactions increase, the merchant level increases and guidelines get stricter; at Level 1, PCI DSS requires an audit. Level 1 is defined by American Express as 2.5 million annual transactions and by Visa, Mastercard and Discover as 6 million annual transactions; each card brand has additional level requirements beyond this document. Ensure your environment is audited to support your merchant level.
- "Google Cloud is a Level 1 PCI DSS 4.0-compliant service provider," so it can support your PCI DSS needs no matter your merchant level.

### Committed to compliance

- Google independently validated PCI DSS requirements that apply to Google Cloud technologies and infrastructure that Google manages; reports can be downloaded from Compliance Reports Manager.
- Google "doesn't control security for the operating system, packages, or apps that merchants deploy on Google Cloud. It is your responsibility to comply with PCI DSS requirements for operating system packages and apps that you deploy, in addition to other customizations required by your architecture."
- Google Cloud follows the PCI DSS requirements for a Level 1 Service Provider and applicable service provider requirements. The Google Cloud Shared Responsibility Matrix outlines compliance obligations of PCI DSS.

### Product guidance

- **App Engine**: use ingress firewall rules and egress traffic controls.
- **Cloud Run**: use ingress settings, VPC Service Controls and egress controls on VPC connectors; if needed, configure a static outbound IP address.
- **Cloud Run functions**: use ingress and egress network settings.
- **Cloud Logging**: log interactions.
- **Cloud Monitoring**: monitor interactions.
- **Google Kubernetes Engine**: see the source's PCI DSS compliance on GKE guide.
- **Cloud Storage**: "Requirement 3.5 stipulates that a primary account number (PAN) is secured wherever it is stored. While Google automatically offers encryption at rest, it doesn't automatically perform the one-way hashes, truncation, or tokenization that the rules also require."

### Validating your environment

- After implementation and before any production traffic flows, have the environment validated:
  - Level 1 merchant: validation by a Qualified Security Assessor (QSA) (a firm or individual approved by the PCI SSC to validate PCI environments and give the seal of approval).
  - Level 2 merchant or lower: can validate by filling out the Self-Assessment Questionnaire.

## Options / Props

### SAQ types

Most merchants in the cloud are one of the following SAQ types (the SAQ outlines criteria that you must address to comply with PCI DSS if you are eligible for self-assessment; the SAQ type is determined by your app architecture and the precise way you handle payment card data):

| SAQ type | Description |
| --- | --- |
| A | Merchants that have fully outsourced payment card processing to a third-party site. Customers leave your domain (including through an `<iframe>` web form), complete payment, and then return to your app. In other words, your company can't touch customer card data in any way. |
| A-EP | Merchants that outsource payment processing to a third-party provider, but who can access customer card data at any point in the process. Merchants that can access card data include merchant-controlled page elements such as JavaScript or CSS that are embedded in the third-party payment page. In other words, your payment processing app forwards card data to a processor on the client side, or the processor renders any content hosted by you. |
| D | Merchants that accept payments online and don't qualify for SAQ A or SAQ A-EP. This type includes all merchants that call a payment processor API from their own servers, regardless of tokenization. In other words, if you are not SAQ A or SAQ A-EP, you are SAQ D. SAQ D differentiates between merchants and service providers. Service providers are not discussed in this document, and all SAQ D references address merchants as defined in PCI DSS. |

- SAQ A-EP is a superset of SAQ A, and SAQ D is a superset of SAQ A-EP.

### Compliance responsibility

| Area | Owner |
|---|---|
| Google Cloud technologies and infrastructure managed by Google | Google (independently validated; Level 1 Service Provider) |
| Operating system, packages and apps you deploy; customizations required by your architecture | You |

## Notes

- Source: https://docs.cloud.google.com/architecture/pci-dss-compliance-in-gcp (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The "Compliance responsibility" table in Options / Props summarizes the source's prose; the source has no such table.
- Product-level setup belongs to gcp-run (App Engine, Cloud Run, Cloud Run functions), gcp-observability (Logging, Monitoring), gcp-gke, gcp-storage (plain-text references only).

## Related

- [pci-dss-compliance-in-gcp-architectures.md](./pci-dss-compliance-in-gcp-architectures.md)
- [pci-dss-compliance-in-gcp-environment-setup.md](./pci-dss-compliance-in-gcp-environment-setup.md)
- [pci-dss-compliance-in-gcp-deployment-logging.md](./pci-dss-compliance-in-gcp-deployment-logging.md)
- [limiting-compliance-scope-pci-environments-google-cloud-scope.md](./limiting-compliance-scope-pci-environments-google-cloud-scope.md)
