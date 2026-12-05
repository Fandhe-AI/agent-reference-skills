---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-legacy-experience.html
---

# Legacy experience of trusted identity propagation

## Signature / Usage

Your IAM Identity Center instance uses the *legacy experience* until you turn on the simplified experience. In the legacy experience, you must configure each AWS managed application and account in the trusted identity propagation call chain:
- An IAM Identity Center application registration for each AWS managed application, in each account in the trusted identity propagation call chain.
- The `sts:SetContext` permission in the trust policy of each role that forwards identity.
- (Optional) OAuth scopes on the IAM Identity Center applications in the trusted identity propagation call chain, to restrict which AWS services each application can access on the user's behalf. For customer managed applications, you configure scopes in the IAM Identity Center console under **Trusted applications for identity propagation**, or with the `PutApplicationAccessScope` API. For more information, see [Specify trusted applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-using-customermanagedapps-specify-trusted-apps.html).
- (Optional) User and group assignments across different AWS managed applications, to restrict access.

In the legacy experience, the primary user identifier in the identity context is the user ID that IAM Identity Center generates. The identity context doesn't include the username.

For instructions on moving to the simplified experience, see [Moving from the legacy experience to the simplified experience](https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-migration.html). When you move, you can leave existing IAM Identity Center application registrations and `sts:SetContext` permissions in place.

### Enabling trusted identity propagation in the legacy experience

In the legacy experience, enabling trusted identity propagation involves the following two steps:

1. **Enable IAM Identity Center and connect your existing source of identities to IAM Identity Center** - You'll continue to manage your workforce identities in your existing source of identities; connecting it to IAM Identity Center creates a reference to your workforce that all AWS services in your use case can share. It's also available for data owners to use in future use cases.

1. **Connect the AWS services in your use case to IAM Identity Center** - In the legacy experience, the administrator of each AWS service in the trusted identity propagation use case creates an IAM Identity Center integration for that service. The integration appears as an IAM Identity Center application in the service's console. To create it, follow the guidance in the respective service documentation.

> [!NOTE]
> If your use case involves a *third-party* or *customer developed application*, you enable trusted identity propagation by configuring a trust relationship between the identity provider that authenticates the application users and IAM Identity Center. This allows your application to take advantage of the trusted identity propagation flow.
> For more information, see [Using applications with a trusted token issuer](https://docs.aws.amazon.com/singlesignon/latest/userguide/using-apps-with-trusted-token-issuer.html).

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

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-legacy-experience.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/tip-legacy-experience.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Omitted: the Topics link list (page navigation).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/setting-up-tip-redshift.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed policy is a legacy-experience trusted identity propagation example.
- Caution: the example is intentionally broad (`"Resource": "*"` in the `Allow` statements); narrow the resources and the `{{...}}` placeholders to your own environment before real use.

## Related

- [identity-center-application-access](./README.md)
- [Use the identity context for IAM policies](./simplified-tip-iam-policies.md)
- [Prerequisites and considerations](./trustedidentitypropagation-overall-prerequisites.md)
- [Prerequisites and considerations for the simplified experience](./simplified-tip-prerequisites.md)
