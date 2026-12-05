---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-workforce-access.html
---

# Workforce access through an additional Region

## Signature / Usage

This section explains how your workforce can access the AWS access portal, AWS accounts, and applications when you have enabled IAM Identity Center in multiple Regions.

The AWS access portal in an additional Region displays the AWS accounts and applications your workforce has access to in the same way as in the primary Region. Your workforce can sign into the AWS access portal in an additional Region through a direct link to the regional portal endpoint (for example, `https://ssoins-111111h2222j33pp.eu-west-1.portal.amazonaws.com`). If you use an external identity provider, your workforce can also sign in through a [bookmark app](https://docs.aws.amazon.com/singlesignon/latest/userguide/replicate-to-additional-region.html#update-external-idp-setup) you set up in the external IdP.

You can use the AWS access portal endpoint in an additional Region to authorize the AWS CLI for access to APIs as an IAM Identity Center user. This functionality works in the same way as in the primary Region. However, CLI authorizations are not replicated across enabled Regions. Therefore, you have to authorize the CLI in each Region individually.

### User sessions across multiple AWS Regions

IAM Identity Center replicates user sessions from the originating Region to the other enabled Regions. Session revocation and sign-out in one Region are also replicated to the other Regions.

> [!NOTE]
> During a Regional disruption, a workforce user might need to sign in again in another enabled Region to regain access.

#### Session revocation by IAM Identity Center administrators

IAM Identity Center administrators can revoke user sessions in additional Regions. As sessions are replicated across Regions, under normal conditions it suffices to revoke a session in a single Region and let IAM Identity Center replicate the change to the other enabled Regions. If the primary Region of IAM Identity Center has a disruption, administrators can perform this operation in additional Regions.

### AWS access portal endpoints in the primary and additional AWS Regions

If you need to look up the AWS access portal URLs for the enabled Regions, follow these steps:

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon/).

1. In the navigation pane, choose **Settings**.

1. Choose the **Management** tab.

1. In the **Regions for IAM Identity Center** section, choose **View all AWS access portal URLs**.

The following table specifies the AWS access portal endpoints across the primary and additional Regions of an IAM Identity Center instance.

### Assertion Consumer Service (ACS) endpoints in the primary and additional AWS Regions

> [!NOTE]
> This section applies only to instances that use an external identity provider (IdP). If you use the Identity Center directory as your identity source, ACS URL configuration is not required.

If you need to look up the ACS URLs or download them as part of the SAML metadata, follow these steps:

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon/).

1. In the navigation pane, choose **Settings**.

1. Choose the **Identity source** tab.

1. In the **Actions** dropdown menu, choose **Manage authentication**.

1. The **Service provider metadata** section displays the AWS access portal and ACS URL for each enabled Region. IPv4-only and dual-stack URLs are displayed on separate tabs. If your IdP supports uploading a SAML metadata file, you can choose **Download metadata file** to download the SAML metadata file with all ACS URLs. If your IdP does not support uploading a metadata file, or you prefer to add ACS URLs individually, you can copy individual URLs from the table in the console, or choose **View ACS URLs** and then **Copy all URLs**. Retain the ACS URL that is already configured for the primary Region to ensure that service provider-initiated SAML single sign-on from the primary Region remains functional.

The following table specifies the SAML Assertion Consumer Service (ACS) endpoints across the primary and additional Regions of an IAM Identity Center instance:

### Using AWS managed applications without multiple ACS URLs

> [!NOTE]
> This section applies only to instances that use an external identity provider (IdP). If you use the Identity Center directory as your identity source, this limitation does not apply.

Some external identity providers (IdPs) don't support multiple assertion consumer service (ACS) URLs in their IAM Identity Center application. Multiple ACS URLs are a SAML feature that is required for direct sign-in to a specific Region in a multi-Region IAM Identity Center.

For example, if you launch an AWS managed application through an application link, the system triggers sign-in through the application's connected IAM Identity Center Region. However, if the ACS URL for that Region is not configured in the external IdP, the sign-in fails.

To resolve this issue, work with your IdP vendor to enable support for multiple ACS URLs. In the meantime, you can still use AWS managed applications in additional Regions. First, sign into the Region whose ACS URL is configured in the external IdP (the primary Region by default). After you have an active session in IAM Identity Center, you can launch the application from the AWS access portal in any enabled Region, or through an application link.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/replicate-to-additional-region.html

```bash
aws sso-admin describe-region \
    --instance-arn arn:aws:sso:::instance/ssoins-1234567890abcdef \
    --region-name eu-west-1
```

## Options / Props

### AWS access portal endpoints in the primary and additional AWS Regions

| AWS access portal endpoint | Primary Region | Additional Region | URL pattern and example |
| --- | --- | --- | --- |
| Classic IPv4 only1 | Yes | No | **Pattern:** `https://{{[Identity Store ID]}}.awsapps.com/start` <br /> **Example:** `https://d-12345678.awsapps.com/start` |
| Custom-alias IPv4 only1 | Yes (optional) | No | **Pattern:** `https://{{[custom alias]}}.awsapps.com/start` <br /> **Example:** `https://mycompany.awsapps.com/start` |
| Alternative IPv4 only2 | Yes | Yes | **Pattern:** `https://{{[Identity Center instance ID]}}.{{ [Region]}}.portal.amazonaws.com` <br /> **Example:** `https://ssoins-111111h2222j33pp.eu-west-1.portal.amazonaws.com` |
| Dual-stack2 | Yes | Yes | **Pattern:** `https://{{[Identity Center instance ID]}}.portal.{{ [Region]}}.app.aws` <br /> **Example:** `https://ssoins-111111h2222j33pp.portal.eu-west-1.app.aws` |

<sup>1</sup> In additional Regions, the custom alias is not supported, and the `awsapps.com` parent domain is not available.

<sup>2</sup> The alternative IPv4 only and dual-stack portal endpoints don't have the trailing `/start` in the URL.

### Assertion Consumer Service (ACS) endpoints in the primary and additional AWS Regions

| ACS endpoint | Primary Region | Additional Region | URL pattern and example |
| --- | --- | --- | --- |
| IPv4 only | Yes | Yes | **Pattern:** `https://{{[Region]}}.signin.aws/platform/saml/acs/{{[Tenant ID]}}` <br /> **Example:** ` https://us-west-2.signin.aws/platform/saml/acs/1111111111111111-aaee-ffff-dddd-11111111111` |
| Alternative IPv4 only\* | Yes | No | **Pattern:** `https://{{[Region]}}.signin.aws.amazon.com/platform/saml/acs/{{[Tenant ID]}}` <br /> **Example:** ` https://us-west-2.signin.aws.amazon.com/platform/saml/acs/1111111111111111-aaee-ffff-dddd-11111111111` |
| Dual-stack | Yes | Yes | **Pattern:** `https://{{[Region]}}.sso.signin.aws/platform/saml/acs/{{[Tenant ID]}}` <br /> **Example:** ` https://us-west-2.sso.signin.aws/platform/saml/acs/1111111111111111-aaee-ffff-dddd-11111111111` |

\* For instances that were enabled before February 2026, retain this endpoint because service provider-initiated SAML single sign-on to the primary Region requires it. IAM Identity Center does not use this endpoint for instances that were enabled in February 2026 or later.

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-workforce-access.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-workforce-access.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/replicate-to-additional-region.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; it is the AWS CLI command that checks the status of an additional Region.
- The two endpoint tables are placed under Options / Props; the sentences that introduce them stay under the same headings in Signature / Usage.

- Corrected from the official docs: the "Alternative IPv4 only" URL pattern contains a stray space between `{{[Region]}}` and `.signin.aws.amazon.com`; it is removed to match the example on the same row (`https://us-west-2.signin.aws.amazon.com/...`).

## Related

- [identity-center-aws-access-portal](./README.md)
- [Replicate IAM Identity Center to an additional Region](./replicate-to-additional-region.md)
- [Failover to an additional Region for AWS account access](./multi-region-failover.md)
- [Using IAM Identity Center across multiple AWS Regions](./multi-region-iam-identity-center.md)
