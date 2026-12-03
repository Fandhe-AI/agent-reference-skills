---
source: https://docs.aws.amazon.com/cli/latest/userguide/data-protection.html
---

# Data protection in the AWS CLI

## Signature / Usage

The AWS [shared responsibility model](https://aws.amazon.com/compliance/shared-responsibility-model/) applies to data protection in AWS Command Line Interface. As described in this model, AWS is responsible for protecting the global infrastructure that runs all of the AWS Cloud. You are responsible for maintaining control over your content that is hosted on this infrastructure. You are also responsible for the security configuration and management tasks for the AWS services that you use. For more information about data privacy, see [Data Privacy FAQ](https://aws.amazon.com/compliance/data-privacy-faq/).  For information about data protection in Europe, see the [General Data Protection Regulation (GDPR) Center](https://aws.amazon.com/compliance/gdpr-center/). 

For data protection purposes, we recommend that you protect AWS account credentials and set up individual users with AWS IAM Identity Center or AWS Identity and Access Management (IAM). That way, each user is given only the permissions necessary to fulfill their job duties. We also recommend that you secure your data in the following ways:
- Use multi-factor authentication (MFA) with each account.
- Use SSL/TLS to communicate with AWS resources. We require TLS 1.2 and recommend TLS 1.3.
- Set up API and user activity logging with AWS CloudTrail. For information about using CloudTrail trails to capture AWS activities, see [Working with CloudTrail trails](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-trails.html) in the *AWS CloudTrail User Guide*.
- Use AWS encryption solutions, along with all default security controls within AWS services.
- Use advanced managed security services such as Amazon Macie, which assists in discovering and securing sensitive data that is stored in Amazon S3.
- If you require FIPS 140-3 validated cryptographic modules when accessing AWS through a command line interface or an API, use a FIPS endpoint. For more information about the available FIPS endpoints, see [Federal Information Processing Standard (FIPS) 140-3](https://aws.amazon.com/compliance/fips/).

We strongly recommend that you never put confidential or sensitive information, such as your customers' email addresses, into tags or free-form text fields such as a **Name** field. This includes when you work with AWS CLI or other AWS services using the console, API, AWS CLI, or AWS SDKs. Any data that you enter into tags or free-form text fields used for names may be used for billing or diagnostic logs. If you provide a URL to an external server, we strongly recommend that you do not include credentials information in the URL to validate your request to that server.

### Data encryption

A key feature of any secure service is that information is encrypted when it is not being actively used.

#### Encryption at rest

By default, the AWS CLI does not itself store any customer data other than the credentials it needs to interact with the AWS services on the user's behalf.

When the user enables the optional [`cli_history`](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html#cli-config-cli_history) feature, the AWS CLI stores complete command execution history, including command parameters and API request/response data in `~/.aws/cli/history/history.db`. You can disable this feature at any time by setting `cli_history = disabled` in the AWS CLI configuration. To store history in a different location, set the `AWS_CLI_HISTORY_FILE` environment variable.

If you use the AWS CLI to invoke an AWS service that transmits customer data to your local computer for storage, then refer to the Security & Compliance chapter in that service's User Guide for information on how that data is stored, protected, and encrypted.

#### Encryption in transit

By default, all data transmitted from the client computer running the AWS CLI and AWS service endpoints is encrypted by sending everything through a HTTPS/TLS connection.

You don't need to do anything to enable the use of HTTPS/TLS. It is always enabled unless you explicitly disable it for an individual command by using the `--no-verify-ssl` command line option.

Adapted (not in the official docs): `--no-verify-ssl` does not turn TLS off; the connection stays HTTPS and encrypted, but the server certificate is not verified, which removes protection against impersonation (man-in-the-middle). Do not use it by default.

Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html

```
cli_history = enabled
```

### Compliance Validation for this AWS Product or Service

Our new AWS sign-up experience is not designed for regulated workloads. If you're using our new AWS sign-up experience, but you want to use AWS for regulated workloads, you can [sign up for AWS (advanced)](https://docs.aws.amazon.com/accounts/latest/reference/getting-started.html) or [activate advanced features](https://docs.aws.amazon.com/accounts/latest/reference/activate-advanced-features.html) for your AWS environment.

To learn whether an AWS service is within the scope of specific compliance programs, see [AWS services in Scope by Compliance Program](https://aws.amazon.com/compliance/services-in-scope/) and choose the compliance program that you are interested in. For general information, see [AWS Compliance Programs](https://aws.amazon.com/compliance/programs/).

You can download third-party audit reports using AWS Artifact. For more information, see [Downloading Reports in AWS Artifact](https://docs.aws.amazon.com/artifact/latest/ug/downloading-documents.html).

Your compliance responsibility when using AWS services is determined by the sensitivity of your data, your company's compliance objectives, and applicable laws and regulations. For more information about your compliance responsibility when using AWS services, see [AWS Security Documentation](https://docs.aws.amazon.com/security/).

This AWS product or service follows the [shared responsibility model](https://aws.amazon.com/compliance/shared-responsibility-model/) through the specific Amazon Web Services (AWS) services it supports. For AWS service security information, see the [AWS service security documentation page](https://docs.aws.amazon.com/security/?id=docs_gateway#aws-security) and [AWS services that are in scope of AWS compliance efforts by compliance program](https://aws.amazon.com/compliance/services-in-scope/).

### Resilience for this AWS Product or Service

The AWS global infrastructure is built around AWS Regions and Availability Zones. 

AWS Regions provide multiple physically separated and isolated Availability Zones, which are connected with low-latency, high-throughput, and highly redundant networking. 

With Availability Zones, you can design and operate applications and databases that automatically fail over between zones without interruption. Availability Zones are more highly available, fault tolerant, and scalable than traditional single or multiple data center infrastructures. 

For more information about AWS Regions and Availability Zones, see [AWS Global Infrastructure](https://aws.amazon.com/about-aws/global-infrastructure/).

This AWS product or service follows the [shared responsibility model](https://aws.amazon.com/compliance/shared-responsibility-model/) through the specific Amazon Web Services (AWS) services it supports. For AWS service security information, see the [AWS service security documentation page](https://docs.aws.amazon.com/security/?id=docs_gateway#aws-security) and [AWS services that are in scope of AWS compliance efforts by compliance program](https://aws.amazon.com/compliance/services-in-scope/).

### Infrastructure Security for this AWS Product or Service

This AWS product or service uses managed services, and therefore is protected by the AWS global network security. For information about AWS security services and how AWS protects infrastructure, see [AWS Cloud Security](https://aws.amazon.com/security/). To design your AWS environment using the best practices for infrastructure security, see [Infrastructure Protection](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/infrastructure-protection.html) in *Security Pillar AWS Well‐Architected Framework*.

You use AWS published API calls to access this AWS Product or Service through the network. Clients must support the following:
- Transport Layer Security (TLS). We require TLS 1.2 and recommend TLS 1.3.
- Cipher suites with perfect forward secrecy (PFS) such as DHE (Ephemeral Diffie-Hellman) or ECDHE (Elliptic Curve Ephemeral Diffie-Hellman). Most modern systems such as Java 7 and later support these modes.

Additionally, requests must be signed by using an access key ID and a secret access key that is associated with an IAM principal. Or you can use the [AWS Security Token Service](https://docs.aws.amazon.com/STS/latest/APIReference/Welcome.html) (AWS STS) to generate temporary security credentials to sign requests.

This AWS product or service follows the [shared responsibility model](https://aws.amazon.com/compliance/shared-responsibility-model/) through the specific Amazon Web Services (AWS) services it supports. For AWS service security information, see the [AWS service security documentation page](https://docs.aws.amazon.com/security/?id=docs_gateway#aws-security) and [AWS services that are in scope of AWS compliance efforts by compliance program](https://aws.amazon.com/compliance/services-in-scope/).

### Enforcing a minimum version of TLS for the AWS CLI

When using the AWS Command Line Interface (AWS CLI), the Transport Layer Security (TLS) protocol plays a crucial role in securing communication between the AWS CLI and AWS services. To add increased security when communicating with AWS services, you should use TLS 1.2 or later. TLS 1.3 is a prerequisite to enable post-quantum cryptography, which may require additional actions or configurations. To learn more, see [Enabling hybrid post-quantum TLS](https://docs.aws.amazon.com/sdkref/latest/guide/pqtls-details.html).

AWS CLI version 2 uses an internal Python script that's compiled to use a minimum of TLS 1.2 when the service it's talking to supports it. As long as you use version 2 of the AWS CLI, no further steps are needed to enforce this minimum. Additionally, to enforce a minimum of TLS 1.3 on Linux, you can install AWS CLI version `2.34.54` or higher using the [AWS CLI installer](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html#getting-started-install.title) for Linux. To ensure you're getting increased security, be sure to update to a recent version of the AWS CLI.

The AWS CLI and AWS service can exchange data securely, with the TLS protocol providing encryption, authentication, and data integrity. By leveraging the TLS protocol, the AWS CLI ensures that your interactions with AWS services are protected from unauthorized access and data breaches, enhancing the overall security of your AWS ecosystem.

The AWS [shared responsibility model](https://aws.amazon.com/compliance/shared-responsibility-model/) applies to data protection in AWS Command Line Interface. As described in this model, AWS is responsible for protecting the global infrastructure that runs all of the AWS services. You are responsible for maintaining control over your content that is hosted on this infrastructure. You are also responsible for the security configuration and management tasks for the AWS services that you use. For more information about data protection, see [Data protection in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/data-protection.html).

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/userguide/data-protection.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/data-protection.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Mechanical change: the page-internal links are written as absolute URLs of this page, list-marker and link-text spacing is normalized to satisfy markdownlint, and the Topics list is omitted; the text is unchanged.
- Source: https://docs.aws.amazon.com/cli/latest/userguide/compliance-validation.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/compliance-validation.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20): merged as "Compliance Validation for this AWS Product or Service" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/cli/latest/userguide/disaster-recovery-resiliency.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/disaster-recovery-resiliency.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20): merged as "Resilience for this AWS Product or Service" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/cli/latest/userguide/infrastructure-security.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/infrastructure-security.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20): merged as "Infrastructure Security for this AWS Product or Service" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-security-enforcing-tls.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-security-enforcing-tls.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20): merged as "Enforcing a minimum version of TLS for the AWS CLI" (decision 2026-12-02).
- Corrected from the official docs: the source says HTTPS/TLS is disabled with `--no-verify-ssl`; the option only disables certificate verification, the traffic is still encrypted but the server is not authenticated.
- The `--no-verify-ssl` option mentioned in "Encryption in transit" disables TLS certificate verification for a command; do not use it by default, and prefer fixing the certificate trust instead (see the troubleshooting page for SSL certificate errors).
- The "Encryption at rest" text names `cli_history`; the snippet shows how the setting is written in the configuration file.
- Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html (retrieved 2026-12-02): the source page has no code; the `cli_history = enabled` setting is the optional feature named in "Encryption at rest" above.

## Related

- [security](./README.md)
- [Identity and Access Management](./security-iam.md)
