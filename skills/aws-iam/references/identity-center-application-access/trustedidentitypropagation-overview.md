---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-overview.html
---

# Trusted identity propagation overview

## Signature / Usage

Trusted identity propagation is a feature of IAM Identity Center that enables administrators of AWS services to grant permissions based on user attributes such as group associations. With trusted identity propagation, identity context travels with a user's request as it passes from one AWS service to another. Each service in the chain knows which user the request is made on behalf of. *Identity context* is information about the user that AWS services use to make authorization decisions and to record activity.

The receiving AWS service uses this context, together with the permissions that the service's administrators grant to the user and their groups (for example, Lake Formation grants or IAM policies), to authorize access to its resources. In IAM policies, you reference identity context as context keys. For the full list of context keys that are propagated with IAM Identity Center, see [Available context keys](https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-iam-policies.html#simplified-tip-condition-keys).

### Benefits of trusted identity propagation

With trusted identity propagation, you can grant and audit access to AWS resources based on who your workforce users are, instead of only the IAM role they use:
- **Grant access by user and group.** Data owners grant permissions to IAM Identity Center users and groups directly in services such as AWS Lake Formation and Amazon S3 Access Grants.
- **Audit by person.** AWS CloudTrail and service logs record the user behind each request, including the username from your identity source, so auditors can trace each request to the user who made it.
- **One sign-in, consistent access.** Users sign in once, and every application and AWS service that supports trusted identity propagation recognizes the same identity on each IAM Identity Center access path:
  - Web applications that users sign in to with IAM Identity Center, such as Amazon SageMaker Unified Studio
  - IAM roles created from permission sets, which users assume in the AWS access portal
  - IAM roles assigned with IAM account access manager

  Each service applies the permissions that its administrators grant to that user and their groups.

### Getting started

As of November 23, 2026, you can turn on the simplified experience for trusted identity propagation. The simplified experience reduces the configuration setup for identity propagation. You no longer need to configure OAuth scopes or add the `sts:SetContext` permission to role trust policies. The same identity context, including the username sourced from your identity provider, is carried on every IAM Identity Center federation access path. You can use the username in IAM policy conditions and in AWS CloudTrail searches. This identity context is now available across more than 250 AWS services. For details, see [Simplified experience for trusted identity propagation](https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-overview.html).

### How trusted identity propagation works

The following diagram shows the high-level workflow for trusted identity propagation:

![Simplified trusted identity propagation workflow.](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/simplied-tip-1.png)

1. Users authenticate with a client-facing application, for example Amazon SageMaker Unified Studio.

1. The client-facing application requests access to use an AWS service to query data and includes information on the user.

1. The AWS service verifies the user identity with IAM Identity Center and compares the user attributes, like their group associations, with those required for access. The AWS service authorizes the access so long as the user or their group has the necessary permissions.

1. AWS services log the user's username, a system-generated IAM Identity Center user ID, and other relevant identity context in AWS CloudTrail and in their service logs. For the fields that CloudTrail records in the simplified experience, see [Identity context fields in AWS CloudTrail (simplified experience)](https://docs.aws.amazon.com/singlesignon/latest/userguide/sso-info-in-cloudtrail.html#sso-cloudtrail-simplified-tip-fields).

> [!NOTE]
> If the client-facing application is a *third-party* or *customer developed application*, configure a trust relationship between the identity provider that authenticates the application users and IAM Identity Center. For more information, see [Using applications with a trusted token issuer](https://docs.aws.amazon.com/singlesignon/latest/userguide/using-apps-with-trusted-token-issuer.html).
> Some trusted identity propagation use cases involve tools that interact with AWS services using service drivers, such as the Amazon Athena JDBC and ODBC drivers or the Amazon Redshift JDBC and ODBC drivers. For more information, see [Use trusted identity propagation with Amazon Athena drivers](https://docs.aws.amazon.com/athena/latest/ug/using-trusted-identity-propagation.html) in the *Amazon Athena User Guide* and [Integrating your application or tool with OAuth using a trusted token issuer](https://docs.aws.amazon.com/redshift/latest/mgmt/redshift-iam-access-control-idp-connect-oauth.html) in the *Amazon Redshift Management Guide*.

The following image provides an overview of these steps in the trusted identity propagation workflow:

![Simplified trusted identity propagation workflow.](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/simplied-tip-2.png)

### Cross-Region trusted identity propagation

With a multi-Region IAM Identity Center instance, trusted identity propagation works across the Regions where you replicated your instance. When a user authenticates in one Region and accesses an AWS service, you can propagate the user's identity context to AWS services in other AWS Regions. The receiving AWS service authorizes access based on user attributes such as group associations, so you get fine-grained, identity-based access control for cross-Region workloads.

Cross-Region trusted identity propagation is supported only for organization instances of IAM Identity Center, and requires a multi-Region IAM Identity Center instance with a multi-Region customer managed Key Management Service (KMS) key. If you have already enabled multi-Region replication and set up trusted identity propagation for your AWS services, cross-Region trusted identity propagation works across the additional Regions automatically. Both the legacy experience and the simplified experience support cross-Region trusted identity propagation. For details, see [Considerations for cross-Region trusted identity propagation](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-overall-prerequisites.html#cross-region-tip-considerations).

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-iam-policies.html

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "OnlyOurInstanceCanReadRestricted",
            "Effect": "Deny",
            "Principal": "*",
            "Action": ["s3:GetObject", "secretsmanager:GetSecretValue"],
            "Resource": [
                "arn:aws:s3:::amzn-s3-demo-bucket/*",
                "arn:aws:secretsmanager:*:111122223333:secret:restricted/*"
            ],
            "Condition": {
                "Null": { "aws:OriginIdentity/Issuer": "false" },
                "StringNotEquals": {
                    "aws:OriginIdentity/Issuer": "arn:aws:sso:::instance/ssoins-1234567890abcdef"
                }
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-overview.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-overview.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Omitted: the Topics link list (page navigation).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-iam-policies.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed policy uses the identity context of trusted identity propagation in an IAM policy.
- Caution: the example is a `Deny` statement with `"Principal": "*"` (and a wildcard `Resource`/`Action` in some examples) whose scope is set only by its `Condition`; it restricts access instead of granting it, so check the identities it applies to (including requests without the username context key) before real use.
- Distance: this page covers how IAM Identity Center works with SAML 2.0 / OAuth 2.0 applications; GitHub Actions OIDC federation is covered by the `github-docs` skill, and other vendors' organization administration by the `anthropic-admin-platform` / `openai-platform-ops` skills.

## Related

- [identity-center-application-access](./README.md)
- [Simplified experience for trusted identity propagation](./simplified-tip-overview.md)
- [Use the identity context for IAM policies](./simplified-tip-iam-policies.md)
