---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/saasapps.html
---

# Set up an application from the IAM Identity Center application catalog

## Signature / Usage

You can use the application catalog in the IAM Identity Center console to add many commonly used SAML 2.0 applications that work with IAM Identity Center. Examples include Salesforce, Box, and Microsoft 365.

Most applications provide detailed information about how to set up the trust between IAM Identity Center and the application's service provider. This information is available in the configuration page for the application, after you select the application in the catalog. After you configure the application, you can assign access to users or groups in IAM Identity Center as needed.

Use this procedure to set up a SAML 2.0 trust relationship between IAM Identity Center and your application's service provider.

Before you begin this procedure, it is helpful to have the service provider's metadata exchange file so that you can more efficiently set up the trust. If you do not have this file, you can still use this procedure to configure the trust it manually.

**To add and configure an application from the application catalog**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Applications**.

1. Choose the **Customer managed** tab.

1. Choose **Add application**.

1. On the **Select application type** page, under **Setup preference**, choose **I want to select an application from the catalog**.

1. Under **Application catalog**, start typing the name of the application that you want to add in the search box.

1. Choose the name of the application from the list when it appears in the search results, and then choose **Next**.

1. On the **Configure application** page, the **Display name** and **Description** fields are prepopulated with relevant details for the application. You can edit this information.

1. Under **IAM Identity Center metadata**, do the following:

   1. Under **IAM Identity Center SAML metadata file**, choose **Download** to download the identity provider metadata.

   1. Under **IAM Identity Center certificate**, choose **Download certificate** to download the identity provider certificate.
> [!NOTE]
> You will need these files later when you set up the application from the service provider's website. Follow the instructions from that provider.

1. (Optional) Under **Application properties**, you can specify the **Application start URL**, **Relay state**, and **Session duration**. For more information, see [Understand application properties in the IAM Identity Center console](https://docs.aws.amazon.com/singlesignon/latest/userguide/appproperties.html).

1. Under **Application metadata**, do one of the following:

   1. If you have a metadata file, choose **Upload application SAML metadata file**. Then, select **Choose file** to find and select the metadata file.

   1. If you do not have a metadata file, choose **Manually type your metadata values**, and then provide the **Application ACS URL** and **Application SAML audience** values.

1. Choose **Submit**. You're taken to the details page of the application that you just added.

### Setting up customer managed SAML 2.0 applications

If you use customer managed applications that support [SAML 2.0](https://wiki.oasis-open.org/security), you can federate your IdP to IAM Identity Center through SAML 2.0 and use IAM Identity Center to manage user access to those applications. You can select a SAML 2.0 application from a catalog of commonly used applications in the IAM Identity Center console, or you can set up your own SAML 2.0 application.

> [!NOTE]
> If you have customer managed applications that support OAuth 2.0 and your users need access from these applications to AWS services, you can use trusted identity propagation. With trusted identity propagation, a user can sign in to an application, and that application can pass the users’ identity in requests to access data in AWS services.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-account-access-customer-managed-apps.html

```bash
aws sso-admin put-application-access-scope \
  --application-arn arn:aws:sso::{{123456789012}}:application/{{ssoins-1234567890abcdef}}/{{apl-1234567890abcdef}} \
  --scope "sso:account:access"
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/saasapps.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/saasapps.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps-saml2-setup.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps-saml2-setup.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Setting up customer managed SAML 2.0 applications" (decision 2026-12-02).
- Omitted: the Topics link list (page navigation).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-account-access-customer-managed-apps.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed command enables an access scope for a customer managed application.
- Caution: the command enables the `sso:account:access` scope, which lets the application reach all accounts and roles available to an authenticated user; replace the `{{...}}` placeholders and run it only as the source page describes.

## Related

- [identity-center-application-access](./README.md)
- [Single sign-on access to SAML 2.0 and OAuth 2.0 applications](./customermanagedapps-saml2-oauth2.md)
- [Set up your own SAML 2.0 application](./customermanagedapps-set-up-your-own-app-saml2.md)
- [Enable AWS account access for customer managed applications](./enable-account-access-customer-managed-apps.md)
