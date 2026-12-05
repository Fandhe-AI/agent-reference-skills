---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/how-to-connect-idp.html
---

# How to connect to an external identity provider

## Signature / Usage

There are different prerequisites, considerations, and provisioning procedures for the supported external IdPs. There are step-by-step tutorials available for several IdPs:
- [CyberArk](https://docs.aws.amazon.com/singlesignon/latest/userguide/cyberark-idp.html)
- [Google Workspace](https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-gwp.html)
- [JumpCloud](https://docs.aws.amazon.com/singlesignon/latest/userguide/jumpcloud-idp.html)
- [Microsoft Entra ID](https://docs.aws.amazon.com/singlesignon/latest/userguide/idp-microsoft-entra.html)
- [Okta](https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-okta.html)
- [OneLogin](https://docs.aws.amazon.com/singlesignon/latest/userguide/onelogin-idp.html)
- [Ping Identity](https://docs.aws.amazon.com/singlesignon/latest/userguide/pingidentity.html)

For more information on the considerations for external IdPs that IAM Identity Center supports, see [Using SAML and SCIM identity federation with external identity providers](https://docs.aws.amazon.com/singlesignon/latest/userguide/other-idps.html).

The following procedure provides a general overview of the procedure that is used with all external identity providers.

**To connect to an external identity provider**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Settings**.

1. On the **Settings** page, choose the **Identity source** tab, and then choose **Actions > Change identity source**.

1. Under **Choose identity source**, select **External identity provider**, and then choose **Next**.

1. Under **Configure external identity provider**, do the following:

   1. Under **Service provider metadata**, choose **Download metadata file** to download the metadata file and save it on your system. The IAM Identity Center SAML metadata file is required by your external identity provider.

      > [!NOTE]
      > The SAML metadata file you download contains both IPv4-only and dual-stack assertion consumer service (ACS) URLs. Further, if your IAM Identity Center is replicated to additional Regions, the metadata file contains ACS URLs for each additional Region. If your external IdP has a limit on the number of ACS URLs, you will need to remove the unnecessary ACS URLs. For example, if your organization has fully adopted dual-stack endpoints and no longer uses IP4v-only ones, you can remove the latter. An alternative approach is to not use the metadata file but to copy and paste the ACS URLs into the external IdP.

   1. Under **Identity provider metadata**, choose **Choose file**, and locate the metadata file that you downloaded from your external identity provider. Then upload the file. This metadata file contains the necessary public x509 certificate used to trust messages that are sent from the IdP.

   1. Choose **Next**.

      > [!IMPORTANT]
      > Changing your source to or from Active Directory removes all existing user and group assignments. You must manually reapply assignments after you have successfully changed your source.

1. After you read the disclaimer and are ready to proceed, enter **ACCEPT**.

1. Choose **Change identity source**. A status message informs you that you successfully changed the identity source.

### How to change an external identity provider's metadata in IAM Identity Center

You can change your external identity provider's metadata which you previously supplied to the IAM Identity Center. These changes affect your users' ability to sign in and access AWS resources through IAM Identity Center. The following procedure describes how to update your external IdP's metadata that is stored in IAM Identity Center. To complete this procedure, you'll need an Organization instance of IAM Identity Center. For more information, see [Organization and account instances of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-instances.html).

**To change an external identity provider's metadata**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Settings**.

1. On the **Settings** page, choose the **Identity source** tab. Choose **Actions** and then choose **Manage Authentication**.

1. In the **Identity provider metadata** section, choose **Edit IdP metadata**. You can make the changes to the IdP sign-in URL and or IdP issuer URL for your external IdP on this page. Choose **Save changes** when you've made all the necessary changes.

### Rotate SAML 2.0 certificates

IAM Identity Center uses certificates to set up a SAML trust relationship between IAM Identity Center and your external identity provider (IdP). When you add an external IdP in IAM Identity Center, you must also obtain at least one public SAML 2.0 X.509 certificate from the external IdP. That certificate is usually installed automatically during the IdP SAML metadata exchange during trust creation.

As an IAM Identity Center administrator, you'll occasionally need to replace older IdP certificates with newer ones. For example, you might need to replace an IdP certificate when the expiration date on the certificate approaches. The process of replacing an older certificate with a newer one is referred to as certificate rotation.

### Rotate a SAML 2.0 certificate

You may need to import certificates periodically in order to rotate invalid or expired certificates issued by your identity provider. This helps to prevent authentication disruption or downtime. All imported certificates are automatically active. Certificates should only be deleted after ensuring that they are no longer in use with the associated identity provider.

You should also consider that some IdPs might not support multiple certificates. In this case, the act of rotating certificates with these IdPs might mean a temporary service disruption for your users. Service is restored when the trust with that IdP has been successfully reestablished. Plan this operation carefully during off peak hours if possible.

> [!NOTE]
> As a security best practice, upon any signs of compromise or mishandling of an existing SAML certificate, you should immediately remove and rotate the certificate.

Rotating an IAM Identity Center certificate is a multistep process that involves the following:
- Obtaining a new certificate from the IdP
- Importing the new certificate into IAM Identity Center
- Activating the new certificate in the IdP
- Deleting the older certificate

Use all of the following procedures to complete the certificate rotation process while avoiding any authentication downtime.

**Step 1: Obtain a new certificate from the IdP**

Go to the IdP website and download their SAML 2.0 certificate. Make sure that the certificate file is downloaded in PEM encoded format. Most providers allow you to create multiple SAML 2.0 certificates in the IdP. It is likely that these will be marked as disabled or inactive.

**Step 2: Import the new certificate into IAM Identity Center**

Use the following procedure to import the new certificate using the IAM Identity Center console.

1. In the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon), choose **Settings**.

1. On the **Settings** page, choose the **Identity source** tab, and then choose **Actions > Manage authentication**.

1. On the **Manage SAML 2.0 certificates** page, choose **Import certificate**.

1. On the **Import SAML 2.0 certificate** dialog, choose **Choose file**, navigate to your certificate file and select it, and then choose **Import certificate**.

At this point, IAM Identity Center will trust all incoming SAML messages signed from both of the certificates that you have imported.

**Step 3: Activate the new certificate in the IdP**

Go back to the IdP website and mark the new certificate that you created earlier as primary or active. At this point all SAML messages signed by the IdP should be using the new certificate.

**Step 4: Delete the old certificate**

Use the following procedure to complete the certificate rotation process for your IdP. There must always be at least one valid certificate listed, and it cannot be removed.

> [!NOTE]
> Make sure that your identity provider is no longer signing SAML responses with this certificate before deleting it.

1. On the **Manage SAML 2.0 certificates** page, choose the certificate that you want to delete. Choose **Delete**.

1. In the **Delete SAML 2.0 certificate** dialog box, type **DELETE** to confirm, and then choose **Delete**.

1. Return to the IdP’s website and perform the necessary steps to remove the older inactive certificate.

### Certificate expiration status indicators

The **Manage SAML 2.0 certificates** page displays colored status indicator icons in the **Expires on** column next to each certificate in the list. The following describes the criteria that IAM Identity Center uses to determine which icon is displayed for each certificate.
- **Red** – Indicates that a certificate is expired.
- **Yellow** – Indicates that a certificate expires in 90 days or less.
- **Green** – Indicates that a certificate is valid and remains valid for at least 90 more days.

**To check the current status of a certificate**

1. In the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon), choose **Settings**.

1. On the **Settings** page, choose the **Identity source** tab, and then choose **Actions > Manage authentication**.

1. On the **Manage SAML 2.0 authentication** page, under **Manage SAML 2.0 certificates**, review the status of the certificates in the list as indicated in the **Expires on** column.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-okta.html

```
<saml:AttributeStatement>
<saml:Attribute Name="https://aws.amazon.com/SAML/Attributes/AccessControl:CostCenter">
<saml:AttributeValue>blue
</saml:AttributeValue>
</saml:Attribute>
</saml:AttributeStatement>
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/how-to-connect-idp.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/how-to-connect-idp.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/how-to-change-idp-metadata.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/how-to-change-idp-metadata.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "How to change an external identity provider's metadata in IAM Identity Center" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/managesamlcerts.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/managesamlcerts.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Rotate SAML 2.0 certificates" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/rotatesamlcert.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/rotatesamlcert.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Rotate a SAML 2.0 certificate" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/samlcertexpirationindicators.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/samlcertexpirationindicators.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Certificate expiration status indicators" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-okta.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page describes connecting an external identity provider, and the borrowed snippet shows a SAML attribute statement from the Okta tutorial, one of the tutorials the page lists.
- Source inconsistency: the IMPORTANT note after the "Choose **Next**" step says "Changing your source to or from Active Directory removes all existing user and group assignments." The pages manage-your-identity-source-considerations (https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-considerations.html) and manage-your-identity-source-change (https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-change.html), retrieved 2026-12-02, state that changing from Active Directory to the Identity Center directory or an external IdP retains users, groups, memberships, and assignments, and that only a change to Active Directory removes them. The text above is kept verbatim; for a change from Active Directory to an external IdP, follow those two pages (assignments retained) and treat the removal statement as applying to a change to Active Directory.

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [External identity providers](./manage-your-identity-source-idp.md)
- [Using SAML and SCIM identity federation with external identity providers](./other-idps.md)
