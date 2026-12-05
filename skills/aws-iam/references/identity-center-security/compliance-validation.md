---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/compliance-validation.html
---

# Compliance validation for IAM Identity Center

## Signature / Usage

Third-party auditors assess the security and compliance of AWS services such as AWS IAM Identity Center as part of multiple AWS compliance programs.

Our new AWS sign-up experience is not designed for regulated workloads. If you're using our new AWS sign-up experience, but you want to use AWS for regulated workloads, you can [sign up for AWS (advanced)](https://docs.aws.amazon.com/accounts/latest/reference/getting-started.html) or [activate advanced features](https://docs.aws.amazon.com/accounts/latest/reference/activate-advanced-features.html) for your AWS environment.

To learn whether an AWS service is within the scope of specific compliance programs, see [AWS services in Scope by Compliance Program](https://aws.amazon.com/compliance/services-in-scope/) and choose the compliance program that you are interested in. For general information, see [AWS Compliance Programs](https://aws.amazon.com/compliance/programs/).

You can download third-party audit reports using AWS Artifact. For more information, see [Downloading Reports in AWS Artifact](https://docs.aws.amazon.com/artifact/latest/ug/downloading-documents.html).

Your compliance responsibility when using AWS services is determined by the sensitivity of your data, your company's compliance objectives, and applicable laws and regulations. For more information about your compliance responsibility when using AWS services, see [AWS Security Documentation](https://docs.aws.amazon.com/security/).

### Supported compliance standards

IAM Identity Center has undergone auditing for the following standards and is eligible for use as part of solutions for which you need to obtain compliance certification.

|  |  |
| --- |--- |
| ![Health Insurance Portability and Accountability Act (HIPAA) image](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/HIPAA.jpg) | AWS has expanded its Health Insurance Portability and Accountability Act (HIPAA) compliance program to include IAM Identity Center as a [HIPAA eligible service](https://aws.amazon.com/compliance/hipaa-eligible-services-reference/).<br />AWS offers a [HIPAA-focused whitepaper](https://docs.aws.amazon.com/whitepapers/latest/architecting-hipaa-security-and-compliance-on-aws/architecting-hipaa-security-and-compliance-on-aws.pdf) for customers who want to learn more about how they can use AWS services to process and store health information. For more information, see [HIPAA compliance](https://aws.amazon.com/compliance/hipaa-compliance/). |
| ![Information Security Registered Assessors Program (IRAP) image](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/IRAP.jpg) | The Information Security Registered Assessors Program (IRAP) enables Australian Government customers to ensure that appropriate compliance controls are in place and determine the appropriate responsibility model for addressing the requirements of the Australian Government Information Security Manual (ISM) produced by the Australian Cyber Security Centre (ACSC). For more information, see [IRAP Resources](https://aws.amazon.com/compliance/irap/). |
| ![Attestation of Compliance for Payment Card Industry (PCI) image](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/PCI.png) | IAM Identity Center has an Attestation of Compliance for Payment Card Industry (PCI) Data Security Standard (DSS) version 3.2 at Service Provider Level 1.<br />Customers who use AWS products and services to store, process, or transmit cardholder data can use the following identity sources in IAM Identity Center to manage their own PCI DSS compliance certification:+  Active Directory <br />+  External identity provider <br />The IAM Identity Center identity source is currently not compliant with PCI DSS.<br />For more information about PCI DSS, including how to request a copy of the AWS PCI Compliance Package, see [PCI DSS level 1](http://aws.amazon.com/compliance/pci-dss-level-1-faqs/).  |
| ![System and Organization Control (SOC) image](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/soc.png) | System & Organization Control (SOC) Reports are independent, third-party examination reports that demonstrate how IAM Identity Center achieves key compliance controls and objectives. These reports help you and your auditors to understand how controls support operations and compliance. There are three types of SOC reports:+  AWS SOC 1 Report - [Download with AWS Artifact](https://console.aws.amazon.com/artifact/home) <br />+  AWS SOC 2: Security, Availability, & Confidentiality Report - [Download with AWS Artifact](https://console.aws.amazon.com/artifact/home) <br />+  [AWS SOC 3: Security, Availability, & Confidentiality Report](https://d1.awsstatic.com/whitepapers/compliance/AWS_SOC3.pdf) <br />IAM Identity Center is in scope for AWS SOC 1, SOC 2, and SOC 3 reports. For more information, see [SOC Compliance](https://aws.amazon.com/compliance/soc-faqs/). |

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/vpc-interface-endpoints.html

```JSON
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "AllowAdminForInstance",
            "Effect": "Allow",
            "Principal": "*",
            "Action": "sso:*",
            "Resource": "arn:aws:sso:::instance/ssoins-{{1234567890abcdef}}"
        }
    ]
}
```

### Resilience in IAM Identity Center

The AWS global infrastructure is built around AWS Regions and Availability Zones. AWS Regions provide multiple physically separated and isolated Availability Zones, which are connected with low-latency, high-throughput, and highly redundant networking. With Availability Zones, you can design and operate applications and databases that automatically fail over between Availability Zones without interruption. Availability Zones are more highly available, fault tolerant, and scalable than traditional single or multiple data center infrastructures.

For more information about AWS Regions and Availability Zones, see [AWS global infrastructure](https://aws.amazon.com/about-aws/global-infrastructure/).

To learn more about AWS IAM Identity Center resiliency, see [Resiliency design and Regional behavior](https://docs.aws.amazon.com/singlesignon/latest/userguide/resiliency-regional-behavior.html).

### Infrastructure security in IAM Identity Center

As a managed service, AWS IAM Identity Center is protected by AWS global network security. For information about AWS security services and how AWS protects infrastructure, see [AWS Cloud Security](https://aws.amazon.com/security/). To design your AWS environment using the best practices for infrastructure security, see [Infrastructure Protection](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/infrastructure-protection.html) in *Security Pillar AWS Well‐Architected Framework*.

You use AWS published API calls to access IAM Identity Center through the network. Clients must support the following:
- Transport Layer Security (TLS). We require TLS 1.2 and recommend TLS 1.3.
- Cipher suites with perfect forward secrecy (PFS) such as DHE (Ephemeral Diffie-Hellman) or ECDHE (Elliptic Curve Ephemeral Diffie-Hellman). Most modern systems such as Java 7 and later support these modes.

For information about restricting network access to IAM Identity Center using VPC endpoints and network controls, see [AWS PrivateLink for IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/vpc-interface-endpoints.html).

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/compliance-validation.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/compliance-validation.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/vpc-interface-endpoints.html (retrieved 2026-12-02): the merged "Infrastructure security" section points to VPC endpoints and network controls for IAM Identity Center, and the borrowed block is a VPC endpoint policy example for the SSO Admin endpoint.
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/disaster-recovery-resiliency.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/disaster-recovery-resiliency.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Resilience in IAM Identity Center" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/infrastructure-security.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/infrastructure-security.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Infrastructure security in IAM Identity Center" (decision 2026-12-02).
- Caution: the borrowed VPC endpoint policy example uses `"Principal": "*"` and `"Action": "sso:*"` (limited to one instance ARN, `ssoins-{{1234567890abcdef}}` is a placeholder); it is an intentionally broad official example, so narrow the principals and actions and use your own instance ARN before real use.
- The "Supported compliance standards" table of the source has a logo image in the first column of each row; the images are not reproduced here.

## Related

- [identity-center-security](./README.md)
- [Logging configurable AD sync errors](./logging-ad-sync-errors.md)
