---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-failover.html
---

# Failover to an additional Region for AWS account access

## Signature / Usage

The topic of AWS account access through IAM Identity Center is covered extensively in [Configure access to AWS accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-accounts.html). This section provides additional details relevant to maintaining AWS account access across multiple AWS Regions in the event of a service disruption in the primary Region.

If your IAM Identity Center instance experiences a disruption in the primary Region (for example, the AWS access portal in the primary Region is unavailable), your workforce can switch to an additional Region to continue accessing AWS accounts and unaffected applications. For more information, see [Workforce access through an additional Region](https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-workforce-access.html).

We recommend that you communicate the AWS access portal endpoints in additional Regions to your workforce as soon as you complete the setup in [Replicate IAM Identity Center to an additional Region](https://docs.aws.amazon.com/singlesignon/latest/userguide/replicate-to-additional-region.html). If you use an external identity provider, also communicate the IdP setup (such as bookmark apps for the additional Regions). This will enable them to be ready for failover to an additional Region if needed.

Similarly, we recommend that AWS CLI users create [AWS CLI profiles](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html) for additional Regions for each of the profiles they have for the primary Region. Then, they can switch to that profile if there is a service disruption in the primary Region.

> [!NOTE]
> Continuity of access to AWS accounts depends on permissions such as permission set assignments and group memberships being provisioned and replicated before a service disruption. If you use an external identity provider, continuity also depends on the health of your external IdP. We recommend your organization also set up [AWS break-glass access](https://docs.aws.amazon.com/wellarchitected/latest/devops-guidance/ag.sad.5-implement-break-glass-procedures.html) to maintain AWS access to a small group of privileged users when the identity source has a service disruption. [Emergency access](https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access.html) is a similar option that requires an external IdP.

### AWS account access resiliency without multiple ACS URLs

> [!NOTE]
> This section applies only to instances that use an external identity provider (IdP). If you use the Identity Center directory as your identity source, this limitation does not apply.

Some external identity providers (IdPs) don't support multiple assertion consumer service (ACS) URLs in their IAM Identity Center application. Multiple ACS URLs are a SAML feature that is required for direct sign-in to a specific Region in a multi-Region IAM Identity Center.

To enable your users to access their AWS accounts through multiple IAM Identity Center Regions, you must configure the respective regional ACS URLs in the external IdP. However, if the external IdP supports only a single ACS URL in their IAM Identity Center application, users can directly sign into a single IAM Identity Center Region.

To resolve this issue, work with your IdP vendor to enable support for multiple ACS URLs. In the meantime, you can use additional Regions as backup for access to AWS accounts.

If an IAM Identity Center service disruption occurs in the primary Region, you must update the ACS URL in the external IdP with an additional Region's ACS URL. After this update, your users can access the AWS access portal in the additional Region using the existing IAM Identity Center application in the external IdP portal, or through a direct link that you share with them.

We recommend that you test this setup periodically to ensure that it works when needed and communicate this failover process to your organization.

> [!NOTE]
> When you use an additional Region for access to AWS accounts in this setup, your users might not be able to access AWS managed applications that are connected to the primary Region. Therefore, we recommend this only as a temporary measure to maintain access to AWS accounts.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/replicate-to-additional-region.html

```bash
aws sso-admin describe-region \
    --instance-arn arn:aws:sso:::instance/ssoins-1234567890abcdef \
    --region-name eu-west-1
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-failover.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-failover.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/replicate-to-additional-region.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; it is the AWS CLI command that checks the status of an additional Region that is used for failover.

## Related

- [identity-center-aws-access-portal](./README.md)
- [Workforce access through an additional Region](./multi-region-workforce-access.md)
- [Replicate IAM Identity Center to an additional Region](./replicate-to-additional-region.md)
- [Set up emergency access to the AWS Management Console](./emergency-access.md)
