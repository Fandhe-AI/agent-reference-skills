---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-iam-identity-center.html
---

# Using IAM Identity Center across multiple AWS Regions

## Signature / Usage

This topic explains how to use AWS IAM Identity Center across multiple AWS Regions. Learn how to replicate your instance to additional Regions, manage workforce access and sessions, deploy applications, and maintain account access during service disruptions.

When you enable an organization instance of IAM Identity Center, you choose a single AWS Region (primary Region). You can replicate this instance to additional AWS Regions during instance creation or after, if it meets certain prerequisites. IAM Identity Center automatically replicates workforce identities, permission sets, user and group assignments, sessions, and other metadata from the primary Region to the chosen additional Regions.

### Benefits of multi-Region support

Replicating IAM Identity Center to additional AWS Regions provides three key benefits:

- **Improved resiliency of AWS account access** – Your workforce can access their AWS accounts even if the IAM Identity Center instance experiences a service disruption in its primary Region. This applies to access with permissions provisioned before the disruption.
- **Enhanced flexibility in choosing deployment Regions for AWS managed applications** – You can deploy AWS managed applications in your preferred Regions to meet application data residency requirements and improve performance through proximity to users. Applications deployed in additional Regions access replicated workforce identities locally for optimal performance and reliability.
- **Cross-Region trusted identity propagation** – You can propagate your workforce identity context across enabled Regions. AWS services in one Region can verify user identity with IAM Identity Center in another Region and authorize access based on user attributes. With cross-Region trusted identity propagation, you can build distributed architectures where compute and data reside in different Regions while maintaining fine-grained, identity-based access control.

### Prerequisites and considerations

Before you replicate your IAM Identity Center instance, ensure the following requirements are met:

- **Instance type** - Your IAM Identity Center instance must be an [organization instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html). Multi-Region support is not available in [account instances](https://docs.aws.amazon.com/singlesignon/latest/userguide/account-instances-identity-center.html).
- **Identity source** - Your IAM Identity Center instance must be connected to an external identity provider (IdP), such as [Okta](https://www.okta.com/), or use the [Identity Center directory](https://docs.aws.amazon.com/singlesignon/latest/userguide/quick-start-default-idc.html) as the identity source. Multi-Region support is not available for instances that use [Active Directory](https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-ad.html) as the identity source.
- **AWS Regions** - Multi-Region support is available in select AWS Regions. Confirm your primary and additional Regions are supported in [AWS Capabilities by Region](https://builder.aws.com/build/capabilities/explore).
- **KMS key type for encryption at rest** - Your IAM Identity Center instance must be configured with a multi-Region [customer managed KMS key](https://docs.aws.amazon.com/kms/latest/cryptographic-details/basic-concepts.html). The KMS key must be located in the same AWS account as IAM Identity Center. For more information, see [Implementing customer managed KMS keys in AWS IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-customer-managed-keys.html).
- **AWS managed application compatibility** - Visit the application table in [AWS managed applications that you can use with IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps-that-work-with-identity-center.html) to confirm the following two application requirements:
  - All AWS managed applications that are in use by your organization must support IAM Identity Center that is configured with a customer managed KMS key.
  - The AWS managed applications that you want to deploy in additional Regions must support this type of deployment.
- **External IdP compatibility (external identity providers only)** - If you use an external identity provider, the IdP must support multiple assertion consumer service (ACS) URLs to fully take advantage of multi-Region support. This is a SAML feature that is supported by IdPs such as Okta, Microsoft Entra ID, PingFederate, PingOne, and JumpCloud.

  If you use an IdP that doesn't support multiple ACS URLs, such as Google Workspace, we recommend that you work with your IdP vendor to enable this feature. This prerequisite does not apply when using the Identity Center directory as the identity source. For options that are available without multiple ACS URLs, see [Using AWS managed applications without multiple ACS URLs](https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-workforce-access.html#aws-app-use-without-multiple-acs-urls) and [AWS account access resiliency without multiple ACS URLs](https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-failover.html#account-access-resiliency-without-multiple-acs-url).
- Multiple external IdPs – If your IAM Identity Center instance is connected to more than one external identity provider (IdP), you can't replicate it to an opt-in Region. If your instance is already replicated to an opt-in Region, you must remove that Region before you can connect an additional external IdP. For more information, see [Connect multiple external identity providers](https://docs.aws.amazon.com/singlesignon/latest/userguide/connect-multiple-idps.html).

### Choosing an additional Region

When choosing an additional Region that supports multi-Region, consider these factors:

- **Compliance requirements** – If you need to run AWS managed applications that access datasets limited to a specific Region for compliance reasons, choose the Region where the datasets reside.
- **Performance optimization** – If data residency isn't a factor, select a Region closest to your application users to optimize their experience.
- **Application support** – Verify that your required AWS applications are available in your chosen Region.
- **AWS account access resiliency** – For continuity of access to AWS accounts, choose a Region geographically distant from the primary Region of your IAM Identity Center instance.
- Opt-in Regions – If your IAM Identity Center instance is connected to more than one external IdP, you can't choose an opt-in Region as an additional Region. To replicate to an opt-in Region, remove external IdPs until only one remains.

> [!NOTE]
> IAM Identity Center has a quota on the number of AWS Regions. For more information, see [Additional quotas](https://docs.aws.amazon.com/singlesignon/latest/userguide/limits.html#additionallimits).

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/replicate-to-additional-region.html

```bash
aws sso-admin add-region \
    --instance-arn arn:aws:sso:::instance/ssoins-1234567890abcdef \
    --region-name eu-west-1
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-iam-identity-center.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-iam-identity-center.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/replicate-to-additional-region.html (retrieved 2026-12-24): the source page has no code, so a snippet from a related page of this skill is borrowed; it is the AWS CLI command that replicates an IAM Identity Center instance to an additional Region.

## Related

- [identity-center-aws-access-portal](./README.md)
- [Connect multiple external identity providers](../identity-center-set-up-your-workforce/connect-multiple-idps.md)
- [Replicate IAM Identity Center to an additional Region](./replicate-to-additional-region.md)
- [Remove a Region from IAM Identity Center](./remove-region.md)
- [Workforce access through an additional Region](./multi-region-workforce-access.md)
- [Failover to an additional Region for AWS account access](./multi-region-failover.md)
- [Deploying and managing applications across multiple AWS Regions](./multi-region-application-use.md)
- [Resiliency design and Regional behavior](./resiliency-regional-behavior.md)
