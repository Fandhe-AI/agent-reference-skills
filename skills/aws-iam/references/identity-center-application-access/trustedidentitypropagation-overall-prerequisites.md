---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-overall-prerequisites.html
---

# Prerequisites and considerations

## Signature / Usage

Before you set up trusted identity propagation, review the following prerequisites and considerations.

### Prerequisites

To use trusted identity propagation, ensure your environment meets the following prerequisites:
- Enable and provision IAM Identity Center
  - You can use trusted identity propagation with your AWS services deployed in the same Region or in different Regions. Choose the deployment that fits your architecture:
    - **Same-Region** – Enable IAM Identity Center in the same AWS Region as the AWS services your users access.
    - **Cross-Region** – Cross-Region trusted identity propagation is supported only for organization instances of IAM Identity Center. Create a multi-Region IAM Identity Center instance configured with a multi-Region customer managed KMS key. Trusted identity propagation then works across the additional AWS Regions where you replicated your instance, with no additional configuration. For more information, see [Implementing customer managed KMS keys in AWS IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-customer-managed-keys.html) and [Using IAM Identity Center across multiple AWS Regions](https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-iam-identity-center.html).
    - **Organization instance** – We recommend you use an [organization instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html) of IAM Identity Center that you enable in the management account of AWS Organizations. You can [delegate administration](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html) of an organization instance of IAM Identity Center to a member account. If you choose an [account instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/account-instances-identity-center.html) of IAM Identity Center, all AWS services that you want users to access with trusted identity propagation must reside in the same AWS account where you enable IAM Identity Center. Account instances don't support cross-Region trusted identity propagation. For more information, see [Account instances of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/account-instances-identity-center.html).
  - Connect your existing identity provider to IAM Identity Center and provision your users and groups into IAM Identity Center. For more information, see [IAM Identity Center identity source tutorials](https://docs.aws.amazon.com/singlesignon/latest/userguide/tutorials.html).
- In the legacy experience, connect the AWS managed applications and services in your trusted identity propagation use case to IAM Identity Center. To use trusted identity propagation, AWS managed applications must be connected to IAM Identity Center.

  In contrast, the simplified experience only requires an IAM Identity Center integration for the customer managed or AWS managed entry point applications that users sign in to.

  For more details, see [Prerequisites and considerations for the simplified experience](https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-prerequisites.html).

### Considerations

Keep in mind the following considerations when configuring and using trusted identity propagation:
- **Organization vs account instance of IAM Identity Center**
  - An [organization instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html) of IAM Identity Center will give you the most control and flexibility to grow your use cases to multiple AWS accounts, users, and AWS services. If you are unable to use an organization instance, your use case may be supported with account instances of IAM Identity Center. To learn more about which AWS services in your use case support account instances of IAM Identity Center, see [AWS managed applications that you can use with IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps-that-work-with-identity-center.html).
- **Multi-account permissions (permission sets) not required**
  - Trusted identity propagation doesn't require you to set up [multi-account permissions](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-accounts.html) (permission sets). You can enable IAM Identity Center and use it for trusted identity propagation only.

### Considerations for cross-Region trusted identity propagation

Keep in mind the following considerations when using cross-Region trusted identity propagation.
- **Eventual consistency**
  - IAM Identity Center replicates identity metadata to additional Regions asynchronously, with eventual consistency.
- **Tokens and re-authentication**
  - After you enable multi-Region replication for additional Regions, those Regions do not accept tokens issued before you enabled replication. Your users must re-authenticate once so that newly issued tokens work across all enabled Regions.
- **Blocking cross-Region calls**
  - If you do not want AWS services to make cross-Region calls, you can block them by using a service control policy (SCP). You can build this policy using the `aws:RequestedRegion` condition key to allow only the Regions you use and deny requests to all others. For more information about an example policy that uses this condition key, see [AWS: Denies access to AWS based on the requested Region](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_deny-requested-region.html).

### Considerations for customer managed applications

Your workforce can benefit from trusted identity propagation even if your users interact with client-facing applications that are not managed by AWS, for example Tableau or your custom-developed applications. The users of these applications may not be provisioned in IAM Identity Center. To enable the smooth recognition and authorization of user access to AWS resources, IAM Identity Center enables you to configure a trusted relationship between the identity provider authenticating your users and IAM Identity Center. For more information, see [Using applications with a trusted token issuer](https://docs.aws.amazon.com/singlesignon/latest/userguide/using-apps-with-trusted-token-issuer.html).

In addition, configuring trusted identity propagation for your application will require:
- Your application must use OAuth 2.0 framework for authentication. Trusted identity propagation does not support SAML 2.0 integrations.
- Your application must be recognized by IAM Identity Center. Follow the guidance specific to your [use case](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-integrations.html).

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/setting-up-tip-redshift.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowRedshiftApplication",
            "Effect": "Allow",
            "Action": [
                "redshift:DescribeQev2IdcApplications",
                "redshift-serverless:ListNamespaces",
                "redshift-serverless:ListWorkgroups",
                "redshift-serverless:GetWorkgroup"
            ],
            "Resource": "*"
        },
        {
            "Sid": "AllowIDCPermissions",
            "Effect": "Allow",
            "Action": [
                "sso:DescribeApplication",
                "sso:DescribeInstance"
            ],
            "Resource": [
                "arn:aws:sso:::instance/{{Your-IAM-Identity-Center-Instance ID}}",
                "arn:aws:sso::{{111122223333}}:application/{{Your-IAM-Identity-Center-Instance-ID}}/*"
            ]
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-overall-prerequisites.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-overall-prerequisites.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13)
- Omitted: the Topics link list (page navigation).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/setting-up-tip-redshift.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed policy is a legacy-experience trusted identity propagation example.
- Caution: the example is intentionally broad (`"Resource": "*"` in the `Allow` statements); narrow the resources and the `{{...}}` placeholders to your own environment before real use.

## Related

- [identity-center-application-access](./README.md)
- [Legacy experience of trusted identity propagation](./tip-legacy-experience.md)
- [Prerequisites and considerations for the simplified experience](./simplified-tip-prerequisites.md)
- [Enable the simplified experience](./simplified-tip-enabling.md)
