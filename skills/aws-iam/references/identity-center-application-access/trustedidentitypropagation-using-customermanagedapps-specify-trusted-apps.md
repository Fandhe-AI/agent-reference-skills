---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-using-customermanagedapps-specify-trusted-apps.html
---

# Specify trusted applications

## Signature / Usage

After you [set up your customer managed application](https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps-trusted-identity-propagation-set-up-your-own-app-OAuth2.html), you must specify one or more trusted AWS services, or trusted applications, for identity propagation. Specify an AWS service that has data that users of your customer managed applications need to access. When your users sign in to your customer managed application, that application will pass your users' identity to the trusted application.

Use the following procedure to select a service, and then specify individual applications to trust for that service.

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Applications**.

1. Choose the **Customer managed** tab.

1. In the **Customer managed applications** list, select the OAuth 2.0 application that you want to initiate requests for access. This is the application that your users sign in to.

1. On the **Details page**, under **Trusted applications for identity propagation**, choose **Specify trusted applications**.

1. Under **Setup type**, select **Individual applications and specify access**, and then choose **Next**.

1. On the **Select service** page, choose the AWS service that has applications that your customer managed application can trust for identity propagation, and then choose **Next**.

   The service that you select defines the applications that can be trusted. You'll select applications in the next step.

1. On the **Select applications** page, choose **Individual applications**, select the check box for each application that can receive requests for access, and then choose **Next**.

1. On the **Configure access** page, under **Configuration method**, do either of the following:
   - **Select access per application** – Select this option to configure different access levels for each application. Choose the application for which you want to configure the access level, and then choose **Edit access**. In **Level of access to apply**, change the access levels as needed, and then choose **Save changes**.
   - **Apply same level of access to all applications** – Select this option if you do not need to configure access levels on a per-application basis.

1. Choose **Next**.

1. On the **Review configuration** page, review the choices that you made. To make changes, choose the configuration section that you want, choose **Edit access**, and then make the required changes.

1. After you are finished, choose **Trust applications**.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-account-access-customer-managed-apps.html

```bash
aws sso-admin put-application-access-scope \
  --application-arn arn:aws:sso::{{123456789012}}:application/{{ssoins-1234567890abcdef}}/{{apl-1234567890abcdef}} \
  --scope "sso:account:access"
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-using-customermanagedapps-specify-trusted-apps.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-using-customermanagedapps-specify-trusted-apps.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-account-access-customer-managed-apps.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed command enables the account access scope on a customer managed OAuth 2.0 application that uses a trusted token issuer, which is the kind of application this page configures (the donor page's own description is "customer managed applications with trusted token issuers").
- Caution: the borrowed command enables the `sso:account:access` scope, which lets the application reach all accounts and roles available to an authenticated user; replace the `{{...}}` placeholders and run it only as the source page of that snippet describes.
- Distance: this page covers how IAM Identity Center works with SAML 2.0 / OAuth 2.0 applications; GitHub Actions OIDC federation is covered by the `github-docs` skill, and other vendors' organization administration by the `anthropic-admin-platform` / `openai-platform-ops` skills.

## Related

- [identity-center-application-access](./README.md)
- [Set up customer managed OAuth 2.0 applications for trusted identity propagation](./customermanagedapps-trusted-identity-propagation-set-up-your-own-app-oauth2.md)
- [Using applications with a trusted token issuer](./using-apps-with-trusted-token-issuer.md)
