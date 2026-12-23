---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-identity-center.html
---

# Enable IAM Identity Center

## Signature / Usage

When you enable IAM Identity Center you choose an AWS IAM Identity Center instance type to enable. An instance of a service is a single deployment of a service within your AWS environment. There are two types of instances available for IAM Identity Center: organization instances and account instances. The instance types available for you to enable depend upon the account type you are signed into.

The following list identifies the type of IAM Identity Center instances you can enable for each type of AWS account:
- **Your AWS Organizations management account (recommended)** – Required to create an [organization instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html) of IAM Identity Center. Use an organization instance for multi-account permissions and application assignments across the organization. You can replicate this instance type to additional Regions for enhanced resiliency of account access and flexibility in the choice of AWS application deployment Regions.
- **Your AWS Organizations member account** – Use to create an [account instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/account-instances-identity-center.html) of IAM Identity Center to enable application assignments within that member account. One or more accounts with a member level instance can exist in an organization.
- **A standalone AWS account** – The standalone AWS account isn't managed by AWS Organizations. You can associate only one instance of IAM Identity Center with a standalone AWS account. From a standalone account, you can create either of the following:
  - An [account instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/account-instances-identity-center.html) for application assignments within that standalone AWS account. If the account later joins an organization, the account instance is kept.
  - An [organization instance](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html). IAM Identity Center first creates a new organization with your account as the management account. If the account later needs to join a different organization, you must first delete its organization, which deletes the organization instance. For more information, see [Organization instance considerations](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html#about-organization-instance).

> [!IMPORTANT]
> The organization management account can control whether [organization member accounts can create account instances of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/control-account-instance.html) by using a Service Control Policy.
>
> If you use a free tier account, creating an AWS organization automatically upgrades your account to a paid plan with pay-as-you-go pricing. Your free tier credits expire immediately. For more information, see [AWS Free Tier FAQs](https://aws.amazon.com/free/free-tier-faqs/).

For a comparison of the different capabilities provided by the different instance types, see [Organization and account instances of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-instances.html).

Before enabling IAM Identity Center, we recommend you review the [IAM Identity Center prerequisites and considerations](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-prerequisites.html).

### To enable an instance of IAM Identity Center

Choose the tab for the type of IAM Identity Center instance you want to enable, either an organization or account instance:

#### Organization (recommended)

1. Do one of the following to sign in to the AWS Management Console.
   - **New to AWS (root user)** – Sign in as the account owner by choosing **Root user** and entering your AWS account email address. On the next page, enter your password.
   - **Already using AWS with a standalone AWS account (IAM credentials)** – Sign in using your IAM credentials with administrative permissions.
   - **Already using AWS Organizations (IAM credentials)** – Sign in using your management account credentials.

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. This step applies only in Regions that support multi-Region (see [AWS Capabilities by Region](https://builder.aws.com/build/capabilities/explore)); otherwise, skip to Step 4.

   Under **Instance configuration**, choose one of the following options:
   - **Single-Region instance** – Your instance is created in the current Region.
   - **Multi-Region instance** – Your instance is created in the current Region and replicated to an additional Region for resilient AWS account and application access. A customer managed multi-Region KMS key is created automatically to support multi-Region. AWS KMS charges apply.
   - **Custom instance** – Configure your instance settings individually.

   For more information about each option, see [Instance configuration options](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html#instance-configuration-options).

1. (Optional) If you want to use a customer managed KMS key for encryption at rest rather than the default AWS managed key, configure the customer managed key in the **Key for encrypting IAM Identity Center data at rest** section. For more information, refer to [Implementing customer managed KMS keys in AWS IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-customer-managed-keys.html).
> [!IMPORTANT]
> Perform this step only if you've configured the necessary permissions for use of the KMS customer managed key. Without proper permissions, this step may fail or disrupt IAM Identity Center administration and AWS managed applications.

1. (Optional) By default, your instance has multi-account permissions enabled. If you plan to use IAM Identity Center only for application authentication and user management, turn off the **Enable multi-account permissions** toggle.

   If you choose not to enable multi-account permissions now, the AWS accounts section does not appear in the IAM Identity Center console. IAM Identity Center does not deploy the service-linked role to member accounts. You can enable multi-account permissions later from the **Management** tab of the **Settings** page.

1. Under **Enable IAM Identity Center**, choose **Enable**.
   - If you are signed in to the management account of an existing organization, IAM Identity Center begins enabling. Proceed to set up your environment.
   - If you have a standalone AWS account (not part of an organization), you see the **Enable IAM Identity Center with AWS Organizations** page. This option creates a new organization with your account as the management account. Review the information and choose **Enable** to complete the process.
> [!IMPORTANT]
> When you enable IAM Identity Center from a standalone AWS account, IAM Identity Center creates a new organization and your account becomes its management account. If this account later needs to join a different organization, you must first delete this organization. Deleting the organization deletes your organization instance of IAM Identity Center and all of its data. If this account might join a different organization, enable an account instance instead (see the **Account** tab). For more information, see [Organization instance considerations](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html#about-organization-instance).

> [!NOTE]
> AWS Organizations can have IAM Identity Center enabled only in a single AWS Region. After enabling IAM Identity Center, if you need to change the Region that IAM Identity Center is enabled in, you must [delete](https://docs.aws.amazon.com/singlesignon/latest/userguide/delete-config.html) the current instance and create an instance in the other Region.
>
> **Tip**
>
> If you have a standalone account and want to create an account instance instead of an organization instance, see the **Account** tab.

After enabling your organization instance we recommend that you do the following steps to finish setting up your environment:
- Confirm that you are using the identity source of your choice. If you already have an assigned identity source, you can continue to use it. For more information, see [Confirm your identity sources in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/confirm-identity-source.html).
- Register a member account as a delegated administrator. For more information, see [Delegated administration](https://docs.aws.amazon.com/singlesignon/latest/userguide/delegated-admin.html).
- IAM Identity Center provides you an access portal to AWS resources. If you filter access to specific AWS domains or URL endpoints by using a web content filtering solution such as next-generation firewalls (NGFW) or Secure Web Gateways (SWG), see [Update firewalls and gateways to allow access to the AWS access portal](https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-identity-center-portal-access.html).

#### Account

1. Do one of the following to sign in to the AWS Management Console.
   - **New to AWS (root user)** – Sign in as the account owner by choosing **Root user** and entering your AWS account email address. On the next page, enter your password.
   - **Already using AWS (IAM credentials)** – Sign in using your IAM credentials with administrative permissions.
   - **Already using AWS Organizations (IAM credentials)** – Sign in using your member account administrative credentials.

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. If you are new to AWS or have a standalone AWS account, under **Enable IAM Identity Center**, choose **Enable**.

   You see the **Enable IAM Identity Center with AWS Organizations** page. By default, this page creates an organization instance and a new organization. To create an account instance, select the link **enable an account instance of IAM Identity Center**.

   Choose an account instance if you need IAM Identity Center only for applications in this account, or if the account might later join an organization that you don't manage. An account instance is kept when the account joins an organization. The account instance is then subject to the policies of that organization.

1. If you are an administrator of an AWS Organizations member account, under **Enable an account instance of IAM Identity Center**, select **Enable an account instance**.

1. On the **Enable an account instance of IAM Identity Center** page, review the information and *optionally* add tags that you want to associate with this account instance. Then select **Enable** to complete the process.
> [!NOTE]
> If your AWS account is a member of an organization, there might be restrictions on your ability to enable an account instance of IAM Identity Center.
>
> If your organization enabled IAM Identity Center before November 15, 2023 the ability for member accounts to create account instances is disabled by default and must be enabled by the management account of the organization.
>
> If your organization enabled IAM Identity Center after November 15, 2023 the ability for member account to create account instances is enabled by default. However, service control policies can be used to prevent the creation of account instances of IAM Identity Center within an organization.
>
> For more information, see [Permit account instance creation in member accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-account-instance-console.html) and [Use Service Control Policies to control account instance creation](https://docs.aws.amazon.com/singlesignon/latest/userguide/control-account-instance.html).

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/control-account-instance.html

```json
{

    "Version":"2012-10-17",
    "Statement" : [
        {
            "Sid": "DenyMemberAccountInstances",
            "Effect": "Deny",
            "Action": "sso:CreateInstance",
            "Resource": "*",
            "Condition": {
                 "StringNotEquals": {
                    "aws:PrincipalAccount": [{{"<ALLOWED-ACCOUNT-ID>"}}]
                }
            }
        }
    ]
}
```

### Update firewalls and gateways to allow access to the AWS access portal

The AWS access portal provides users with single sign-on access to all your AWS accounts and most commonly used cloud applications such as Office 365, Concur, Salesforce, and many more. You can quickly launch multiple applications simply by choosing the AWS account or application icon in the portal. 

> [!NOTE]
> AWS managed applications integrate with IAM Identity Center and use it for authentication and directory services, but might not use the AWS access portal for application access.

If you filter access to specific AWS domains or URL endpoints by using a web content filtering solution such as next-generation firewalls (NGFW) or Secure Web Gateways (SWG), you must allowlist the domains and URL endpoints associated with the AWS access portal.

The following list provides the IPv4 and dual-stack domains and URL endpoints to add to your web-content filtering solution allowlists.

**IPv4 allow list**
- `{{[Directory ID or alias]}}.awsapps.com`
- `{{[Identity Center instance ID]}}.{{[Region]}}.portal.amazonaws.com`
- `*.aws.dev`
- `*.awsstatic.com`
- `*.console.aws.a2z.com`
- `oidc.{{[Region]}}.amazonaws.com`
- `*.sso.amazonaws.com`
- `*.sso.{{[Region]}}.amazonaws.com `
- `*.sso-portal.{{[Region]}}.amazonaws.com`
- `{{[Region]}}.prod.pr.panorama.console.api.aws/panoramaroute`
- `{{[Region]}}.signin.aws`
- `{{[Region]}}.signin.aws.amazon.com`
- `signin.aws.amazon.com`
- `*.cloudfront.net`
- `opfcaptcha-prod.s3.amazonaws.com`

**Dual-stack allow list**
- `{{[Identity Center instance ID]}}.portal.{{[Region]}}.app.aws`
- `*.aws.dev`
- `*.awsstatic.com`
- `*.console.aws.a2z.com`
- `oidc.{{[Region]}}.api.aws`
- `sso.{{[Region]}}.api.aws`
- `portal.sso.{{[Region]}}.api.aws`
- `{{[Region]}}.sso.signin.aws`
- `{{[Region]}}.signin.aws.amazon.com`
- `signin.aws.amazon.com`
- `*.cloudfront.net`
- `cdn.us-east-1.threat-mitigation.aws.amazon.com`
- `us-east-1.threat-mitigation.aws.amazon.com`
- `amcs-captcha-prod-us-east-1.s3.dualstack.us-east-1.amazonaws.com`

**Combined allow list (IPv4 \+ Dual-stack with backward compatibility)**
- `{{[Directory ID or alias]}}.awsapps.com`
- `{{[Identity Center instance ID]}}.{{[Region]}}.portal.amazonaws.com`
- `{{[Identity Centers instance ID]}}.portal.{{[Region]}}.app.aws`
- `*.aws.dev`
- `*.awsstatic.com`
- `*.console.aws.a2z.com`
- `oidc.{{[Region]}}.amazonaws.com`
- `oidc.{{[Region]}}.api.aws`
- `*.sso.amazonaws.com`
- `*.sso.{{[Region]}}.amazonaws.com`
- `sso.{{[Region]}}.api.aws`
- `*.sso-portal.{{[Region]}}.amazonaws.com`
- `portal.sso.{{[Region]}}.api.aws`
- `{{[Region]}}.prod.pr.panorama.console.api.aws/panoramaroute`
- `{{[Region]}}.signin.aws`
- `{{[Region]}}.sso.signin.aws`
- `{{[Region]}}.signin.aws.amazon.com`
- `signin.aws.amazon.com`
- `*.cloudfront.net`
- `opfcaptcha-prod.s3.amazonaws.com`
- `cdn.us-east-1.threat-mitigation.aws.amazon.com`
- `us-east-1.threat-mitigation.aws.amazon.com`
- `amcs-captcha-prod-us-east-1.s3.dualstack.us-east-1.amazonaws.com`

#### Considerations for allowlisting domains and URL endpoints

In addition to the allowlist requirements for the AWS access portal, the other services and applications you use might require allowlisting of domains. 
- To access AWS accounts, the AWS Management Console, and the IAM Identity Center console from your AWS access portal, you must allowlist additional domains. Refer to [Troubleshooting](https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/troubleshooting.html) in the *AWS Management Console Getting Started Guide* for a list of AWS Management Console domains.
- To access AWS managed applications from your AWS access portal, you must allowlist their respective domains. Refer to the respective service documentation for guidance. 
- If you use external software, such as external IdPs (for example, Okta and Microsoft Entra ID), you'll need to include their domains in your allowlists.

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-identity-center.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-identity-center.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-identity-center-portal-access.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-identity-center-portal-access.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Update firewalls and gateways to allow access to the AWS access portal" (decision 2026-12-02: no related code, merged).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/control-account-instance.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page enables an instance of IAM Identity Center, and the borrowed SCP shows the sso:CreateInstance permission that governs creating an instance.
- Caution: the SCP is a Deny guardrail on "Resource": "*" for sso:CreateInstance; scope the allowed account IDs for real use.
- Corrected from the official docs: the source says "Choose **Enable** to create your instance." at the end of the instance-configuration step, before the optional steps that set the customer managed key and turn off the **Enable multi-account permissions** toggle; https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html (retrieved 2026-12-02) shows for permission sets that "This cannot be disabled once enabled.", and the same page (enable-identity-center.html) creates the instance in the later step "Under **Enable IAM Identity Center**, choose **Enable**." The early sentence is omitted so that multi-account permissions are decided before the instance is created.

## Related

- [identity-center-getting-started](./README.md)
- [Delete your IAM Identity Center instance](./delete-config.md)
- [Confirm your identity sources in IAM Identity Center](./confirm-identity-source.md)
