---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/rotatecert.html
---

# Rotate an IAM Identity Center certificate

## Signature / Usage

Rotating an IAM Identity Center certificate is a multistep process that involves the following:
- Generating a new certificate
- Adding the new certificate to the service provider’s website
- Setting the new certificate to active
- Deleting the inactive certificate

Use all of the following procedures in the following order to complete the certificate rotation process for a given application.

### Step 1: Generate a new certificate

New IAM Identity Center certificates that you generate can be configured to use the following properties:
- **Validity period** – Specifies the time allotted (in months) before a new IAM Identity Center certificate expires.
- **Key size** – Determines the number of bits that a key must use with its cryptographic algorithm. You can set this value to either 1024-bit RSA or 2048-bit RSA. For general information about how key sizes work in cryptography, see [Key size](https://en.wikipedia.org/wiki/Key_size).
- **Algorithm** – Specifies the algorithm that IAM Identity Center uses when signing the SAML assertion/response. You can set this value to either SHA-1 or SHA-256. AWS recommends using SHA-256 when possible, unless your service provider requires SHA-1. For general information about how cryptography algorithms work, see [Public-key cryptography](https://en.wikipedia.org/wiki/Public-key_cryptography).

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Applications**.

1. In the list of applications, choose the application that you want to generate a new certificate for.

1. On the application details page, choose the **Configuration** tab. Under **IAM Identity Center metadata**, choose **Manage certificate**. If you do not have a **Configuration** tab or the configuration setting is not available, you do not need to rotate the certificate for this application.

1. On the **IAM Identity Center certificate** page, choose **Generate new certificate**.

1. In the **Generate new IAM Identity Center certificate** dialog box, specify the appropriate values for **Validity period**, **Algorithm**, and **Key size**. Then choose **Generate**.

### Step 2: Update the service provider's website

Use the following procedure to reestablish the trust with the application's service provider.

> [!IMPORTANT]
> When you upload the new certificate to the service provider, your users might not be able to get authenticated. To correct this situation, set the new certificate as active as described in the next step.

1. In the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon), choose the application that you just generated a new certificate for.

1. On the application details page, choose **Edit configuration**.

1. Choose **View instructions**, and then follow the instructions for your specific application service provider’s website to add the newly generated certificate.

### Step 3: Set the new certificate to active

An application can have up to two certificates assigned to it. IAM Identity Center will use the certification that is set as active to sign all SAML assertions.

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Applications**.

1. In the list of applications, choose your application.

1. On the application details page, choose the **Configuration** tab. Under **IAM Identity Center metadata**, choose **Manage certificate**.

1. On the **IAM Identity Center certificate** page, select the certificate you want to set to active, choose **Actions**, and then choose **Set as active**.

1. In the **Set the selected certificate as active** dialog, confirm that you understand that setting a certificate to active may require you to re-establish the trust, and then choose **Make active**.

### Step 4: Delete the old certificate

Use the following procedure to complete the certificate rotation process for your application. You can only delete a certificate that is in an **Inactive** state.

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Applications**.

1. In the list of applications, choose your application.

1. On the application details page, select the **Configuration** tab. Under **IAM Identity Center metadata**, choose **Manage certificate**.

1. On the **IAM Identity Center certificate** page, select the certificate you want to delete. Choose **Actions** and then choose **Delete**.

1. In the **Delete certificate** dialog box, choose **Delete**.

### Rotate IAM Identity Center certificates

IAM Identity Center uses certificates to set up a SAML trust relationship between IAM Identity Center and your application's service provider. When you add an application in IAM Identity Center, an IAM Identity Center certificate is automatically created for use with that application during the setup process. By default, this autogenerated IAM Identity Center certificate is valid for a period of five years.

As an IAM Identity Center administrator, you'll occasionally need to replace older certificates with newer ones for a given application. For example, you might need to replace a certificate when the expiration date on the certificate approaches. The process of replacing an older certificate with a newer one is referred to as *certificate rotation*.

#### Considerations before rotating a certificate

Before you start the process of rotating a certificate in IAM Identity Center, consider the following:
- The certification rotation process requires that you reestablish the trust between IAM Identity Center and the service provider. To reestablish the trust, use the procedures provided in [Rotate an IAM Identity Center certificate](https://docs.aws.amazon.com/singlesignon/latest/userguide/rotatecert.html).
- Updating the certificate with the service provider may cause a temporary service disruption for your users until the trust has been successfully reestablished. Plan this operation carefully during off peak hours if possible.

### Certificate expiration status indicators

In the IAM Identity Center console, the **Applications** page displays status indicator icons in the properties of each application. These icons display in the **Expires on** column next to each certificate in the list. The following describes the criteria that IAM Identity Center uses to determine which icon displays for each certificate.
- **Red** – Indicates that a certificate is currently expired.
- **Yellow** – Indicates that a certificate will expire in 90 days or less.
- **Green** – Indicates that a certificate is currently valid and will remain valid for at least 90 more days.

**To check the status of a certificate**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Applications**.

1. In the list of applications, review the status of the certificates in the list as indicated in the **Expires on** column.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-account-access-customer-managed-apps.html

```bash
aws sso-admin put-application-access-scope \
  --application-arn arn:aws:sso::{{123456789012}}:application/{{ssoins-1234567890abcdef}}/{{apl-1234567890abcdef}} \
  --scope "sso:account:access"
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/rotatecert.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/rotatecert.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/managecerts.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/managecerts.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Rotate IAM Identity Center certificates" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/certexpirationindicators.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/certexpirationindicators.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Certificate expiration status indicators" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-account-access-customer-managed-apps.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed command enables an application access scope with the AWS CLI, which is an application management operation like the one this page describes.
- Caution: the borrowed command enables the `sso:account:access` scope, which lets the application reach all accounts and roles available to an authenticated user; replace the `{{...}}` placeholders and run it only as the source page of that snippet describes.

## Related

- [identity-center-application-access](./README.md)
- [Single sign-on access to SAML 2.0 and OAuth 2.0 applications](./customermanagedapps-saml2-oauth2.md)
- [Configure access to applications](./manage-your-applications.md)
