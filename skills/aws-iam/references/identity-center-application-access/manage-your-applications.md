---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-applications.html
---

# Configure access to applications

## Signature / Usage

With AWS IAM Identity Center, you can control who can have single sign-on access to your applications. Users get seamless access to these applications after they use their directory credentials to sign in.

IAM Identity Center securely communicates with these applications through a trusted relationship between IAM Identity Center and the application's service provider. This trust can be created in different ways, depending on the application type.

IAM Identity Center supports two application types: [AWS managed applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps.html) and [customer managed applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps.html). AWS managed applications are configured directly from within the relevant application consoles or through the application APIs. Customer managed applications must be added to the IAM Identity Center console and configured with the appropriate metadata for both IAM Identity Center and the service provider.

After you configure applications to work with IAM Identity Center, you can manage which users or groups access the applications. By default, no users are assigned to applications.

You can also grant your employees access to the AWS Management Console for a specific AWS account in your organization. For more information, see [Configure access to AWS accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-accounts.html).

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-account-access-customer-managed-apps.html

```bash
aws sso-admin put-application-access-scope \
  --application-arn arn:aws:sso::{{123456789012}}:application/{{ssoins-1234567890abcdef}}/{{apl-1234567890abcdef}} \
  --scope "sso:account:access"
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-applications.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-applications.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Omitted: the Topics link list (page navigation).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-account-access-customer-managed-apps.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed command enables an application access scope with the AWS CLI, which is an application management operation.
- Caution: the command enables the `sso:account:access` scope, which lets the application reach all accounts and roles available to an authenticated user; replace the `{{...}}` placeholders and run it only as the source page describes.

## Related

- [identity-center-application-access](./README.md)
- [AWS managed applications](./awsapps.md)
- [AWS managed applications that you can use with IAM Identity Center](./awsapps-that-work-with-identity-center.md)
