---
source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/data-protection.html
---

# Data protection and privacy in IAM Roles Anywhere

## Signature / Usage

The AWS [shared responsibility model](https://aws.amazon.com/compliance/shared-responsibility-model/) applies to data protection in AWS Identity and Access Management Roles Anywhere. As described in this model, AWS is responsible for protecting the global infrastructure that runs all of the AWS Cloud. You are responsible for maintaining control over your content that is hosted on this infrastructure. You are also responsible for the security configuration and management tasks for the AWS services that you use. For more information about data privacy, see [Data Privacy FAQ](https://aws.amazon.com/compliance/data-privacy-faq/).  For information about data protection in Europe, see the [General Data Protection Regulation (GDPR) Center](https://aws.amazon.com/compliance/gdpr-center/). 

For data protection purposes, we recommend that you protect AWS account credentials and set up individual users with AWS IAM Identity Center or AWS Identity and Access Management (IAM). That way, each user is given only the permissions necessary to fulfill their job duties. We also recommend that you secure your data in the following ways:
- Use multi-factor authentication (MFA) with each account.
- Use SSL/TLS to communicate with AWS resources. We require TLS 1.2 and recommend TLS 1.3.
- Set up API and user activity logging with AWS CloudTrail. For information about using CloudTrail trails to capture AWS activities, see [Working with CloudTrail trails](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-trails.html) in the *AWS CloudTrail User Guide*.
- Use AWS encryption solutions, along with all default security controls within AWS services.
- Use advanced managed security services such as Amazon Macie, which assists in discovering and securing sensitive data that is stored in Amazon S3.
- If you require FIPS 140-3 validated cryptographic modules when accessing AWS through a command line interface or an API, use a FIPS endpoint. For more information about the available FIPS endpoints, see [Federal Information Processing Standard (FIPS) 140-3](https://aws.amazon.com/compliance/fips/).

We strongly recommend that you never put confidential or sensitive information, such as your customers' email addresses, into tags or free-form text fields such as a **Name** field. This includes when you work with IAM Roles Anywhere or other AWS services using the console, API, AWS CLI, or AWS SDKs. Any data that you enter into tags or free-form text fields used for names may be used for billing or diagnostic logs. If you provide a URL to an external server, we strongly recommend that you do not include credentials information in the URL to validate your request to that server.

### Encryption in transit

IAM Roles Anywhere provides secure and private endpoints for encrypting data in transit. The secure and private endpoints allow AWS to protect the integrity of API requests to IAM Roles Anywhere. Corrected from the official docs: AWS requires management API calls to be signed by the caller using a secret access key, as stated in the [Signature Version 4 Signing Process](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv.html) (SigV4). The CreateSession API is the exception: it is signed with the private key bound to the X.509 certificate (see [authentication](./authentication.md)). 

### Key management

Authenticating to IAM Roles Anywhere requires the use of asymmetric (public/private) key pairs. IAM Roles Anywhere does not hold customer private keys. Those remain on customer instances in data centers. Care should be taken to minimize the risk of accidental disclosure.
- Use OS file system permissions to restrict read access to the owning user.
- Never check keys into source control. Store them separately from source code to reduce the risk of accidentally including them in a change set. If possible, consider the use of a secure storage mechanism.

### Inter-network traffic privacy

When accessing AWS APIs and resources from your data center, be aware of how the traffic is routed. Connectivity may occur via Network Address Translation (NAT) at the data center outbound firewall, or it may occur through Virtual Private Network (VPN).

### Disaster recovery and resilience in IAM Roles Anywhere

The AWS global infrastructure is built around AWS Regions and Availability Zones. AWS Regions provide multiple physically separated and isolated Availability Zones, which are connected with low-latency, high-throughput, and highly redundant networking. With Availability Zones, you can design and operate applications and databases that automatically fail over between zones without interruption. Availability Zones are more highly available, fault tolerant, and scalable than traditional single or multiple data center infrastructures. 

For more information about AWS Regions and Availability Zones, see [AWS Global Infrastructure](https://aws.amazon.com/about-aws/global-infrastructure/).

Snippet taken from https://docs.aws.amazon.com/rolesanywhere/latest/userguide/credential-helper.html

```bash
--certificate client-cert.pem --private-key 'pkcs11:model=SoftHSM%20v2;object=My%20RA%20key'
```

## Notes

- Source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/data-protection.html (Markdown twin https://docs.aws.amazon.com/rolesanywhere/latest/userguide/data-protection.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-04)
- Source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/disaster-recovery-resiliency.html (Markdown twin https://docs.aws.amazon.com/rolesanywhere/latest/userguide/disaster-recovery-resiliency.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-04): merged as "Disaster recovery and resilience in IAM Roles Anywhere" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/rolesanywhere/latest/userguide/credential-helper.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page says that private keys must be managed by the customer, and the borrowed snippet shows the credential helper reading a private key from a PKCS#11 token.

- Corrected from the official docs: the original "Encryption in transit" text requires a secret access key signature for all API calls; CreateSession is signed with the X.509 certificate private key instead (see authentication.md).

## Related

- [roles-anywhere](./README.md)
- [Identity and access management for IAM Roles Anywhere](./security-iam.md)
- [IAM Roles Anywhere and interface VPC endpoints (AWS PrivateLink)](./vpc-interface-endpoints.md)
- [Get temporary security credentials from IAM Roles Anywhere](./credential-helper.md)
