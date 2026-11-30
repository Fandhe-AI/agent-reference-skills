---
source: https://docs.cloud.google.com/architecture/secure-data-environments
---

# Secure data environments

High-level architecture for securing massive datasets that contain sensitive data, including personally identifiable information (PII), in Google Cloud, against accidental exposure and malicious exfiltration. For Data Compliance Officers and Cloud Security Engineers familiar with foundational cloud networking and identity concepts. It highlights network perimeters that explicitly override permissive IAM settings to prevent unauthorized public access, even when resources are misconfigured.

## Signature / Usage

### Architecture: data flow from upload to access

1. A user with appropriate IAM permissions uploads data to BigQuery or Cloud Storage, configured to use customer-managed encryption keys (CMEK) and Cloud KMS Autokey.
2. The service encrypts the data with a CMEK fetched from Cloud KMS Autokey.
3. Sensitive Data Protection continually inspects, classifies and de-identifies sensitive data in the repository; it masks the data using templates and options that you configure.
4. The storage services are inside a VPC Service Controls perimeter, which blocks data access from outside the perimeter. To grant access to designated users and systems (IAM principals) you use an Access Context Manager access level template; designated principals can then access data inside the perimeter.
5. VPC Service Controls denies access to anyone not specified in the access level template.

### Use cases

- **Regulated industries (finance, healthcare, public sector)**: need security frameworks that help achieve compliance and data security: data secured at rest, sensitive data discovered, access controls in place. "We recommend that regulated industries implement this design to help achieve data compliance."
- **Unregulated industries**: can reach the same level of security as a heavily regulated industry; recommended "as a best practice".
- The combination (CMEK encryption, automatic detection and masking, confined and contextually managed access) helps significantly mitigate data exfiltration risks.

### Design considerations

- To analyze log violations and prevent accidental lockouts of production workloads, "always implement VPC Service Controls in dry-run mode first".
- So that trusted corporate networks and administrative devices can interact with protected resources, define precise Access Context Manager policies and levels.
- To quickly and cost-effectively identify where sensitive data might reside, run Sensitive Data Protection with sampling enabled on large datasets (inspect BigQuery or Cloud Storage with sampling). For comprehensive protection on those datasets, run a comprehensive scan after inspecting with sampling (sensitive data discovery / data profiles).
- For automated encryption enforcement, enable Cloud KMS Autokey at the folder or project level before you create resources.

### Deployment

- A Terraform code sample ("data-security code sample", GitHub `GCP-Architecture-Guides/data-security`) self-deploys the perimeter and simulates a public access block.

## Options / Props

| Product | Role in this architecture |
|---|---|
| VPC Service Controls | Managed networking functionality that minimizes data exfiltration risks for Google Cloud resources |
| Sensitive Data Protection | Fully managed service to discover, classify and protect data assets, including PII |
| Cloud Key Management Service (Cloud KMS) | Create, import and manage cryptographic keys and perform cryptographic operations (Autokey used here) |
| Access Context Manager | Fine-grained, attribute-based access control policies for projects and resources |
| BigQuery | Enterprise data warehouse; storage for sensitive datasets |
| Cloud Storage | Object store; storage for sensitive data |

## Notes

- Source: https://docs.cloud.google.com/architecture/secure-data-environments (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Product setup (VPC Service Controls, Cloud KMS Autokey, Access Context Manager) belongs to the gcp-security skill.
- The "Products used" section of the source is a list; the table in Options / Props restates it.
- The source's Terraform lives in an external GitHub repository and is not reproduced.

## Related

- [secure-apps-resources-using-context-aware-access.md](./secure-apps-resources-using-context-aware-access.md)
