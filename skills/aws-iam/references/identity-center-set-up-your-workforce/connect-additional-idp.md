---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/connect-additional-idp.html
---

# Connect an additional external identity provider

## Signature / Usage

Use the following procedure to connect an additional external IdP to IAM Identity Center when your identity source is already an external IdP. Your current IdP stays connected. To connect your first external IdP, see [Connect an external identity provider](https://docs.aws.amazon.com/singlesignon/latest/userguide/how-to-connect-idp.html).

Before you begin, create a SAML application for IAM Identity Center in the new IdP. For IdP-specific steps, see the IAM Identity Center identity source [IAM Identity Center identity source tutorials](https://docs.aws.amazon.com/singlesignon/latest/userguide/tutorials.html).

Connecting an additional IdP has three steps:

1. Prepare your current IdP. You do this only once, before you add an additional IdP.

1. Add an additional external identity provider.

1. Set up automatic provisioning for the IdP.

### Step 1: Prepare your current IdP

Before you add another external identity provider (IdP), you must give your current IdP a name and confirm that your existing automatic provisioning (SCIM) setup comes from that IdP. IAM Identity Center uses this to link your existing users and groups to your current IdP before provisioning isolation turns on. With provisioning isolation, each IdP can provision and update only its own users and groups. These changes don't affect how your users sign in. Your current IdP's SCIM endpoint and access tokens don't change.

**To name your current IdP**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon/).

1. In the navigation pane, choose **Settings**, and then choose the **Identity source** tab.

1. In the **Identity providers** table, find your current IdP. The table shows its authentication method and provisioning method.

1. Choose the name of your current IdP to open its details page.

1. Choose **Edit**. For **Identity provider name**, enter a name that identifies the IdP, such as `Example-Organization-IdP`. The name must be unique within your IAM Identity Center instance.

1. Choose **Save changes**. The **Identity provider** column on the **Users** and **Groups** pages now shows this name for your existing users and groups.

Next, confirm which provisioning configuration belongs to your current IdP.

**To confirm the provisioning configuration for your current IdP**

1. Under **Automatic provisioning**, review the provisioning configuration that IAM Identity Center found for your instance. To confirm that this configuration belongs to your current IdP, compare the SCIM endpoint in IAM Identity Center with the SCIM endpoint in your IdP. In your IdP, you can find the SCIM endpoint in the provisioning settings for the IAM Identity Center application. Your IdP might use a different name for this field, such as **Tenant URL**. If **Multiple provisioning configurations found** appears, choose the configuration that your current IdP uses.

1. Choose **Confirm**. IAM Identity Center associates your existing users and groups with your current IdP.

### Step 2: Add an additional external identity provider

When you add an IdP, the IAM Identity Center console shows how sign-in and provisioning change before you confirm:
- New IdP: If set to Restrict, this IdP can sign in only users that it provisions. Users that other IdPs provision, or that you create in the IAM Identity Center console or with the Identity Store API, can't sign in through it.
- Existing IdPs: Their authentication scope doesn't change.
- All IdPs: Through SCIM, each IdP can read, update, and delete only the users and groups that it provisions. Existing users, groups, assignments, and your AWS access portal URL don't change.

> [!IMPORTANT]
> Any existing IdP set to Do not restrict can also sign in users that this IdP provisions if their usernames match. To prevent this, set the existing IdP's authentication scope to Restrict on its details page.

**To add the IdP and exchange SAML metadata**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon/).

1. In the navigation pane, choose **Settings**.

1. On the **Settings** page, choose the **Identity source** tab, go to the **Identity providers** section, and then choose **Add identity provider**.

1. For **Identity provider name**, enter a name that helps you identify the new IdP, for example `Example-Organization-IdP-2`.

1. Under **Service provider metadata**, copy the IAM Identity Center Assertion Consumer Service (ACS) URL and the IAM Identity Center issuer URL. Your external IdP needs these values to send sign-in requests to IAM Identity Center. All connected IdPs use the same values. If your IdP supports uploading a metadata file instead, choose **Download metadata file**.

   > [!NOTE]
   > If you replicated IAM Identity Center to additional Regions, copy the ACS URL for each Region. The metadata file contains IPv4-only and dual-stack ACS URLs for every Region. If your IdP limits the number of ACS URLs, copy only the ACS URLs that you need instead of using the metadata file.

1. In your external IdP, open the IAM Identity Center application that you set up, and then paste the values from the previous step or upload the IAM Identity Center metadata file. IdPs use different names for these fields. For example, Microsoft Entra ID calls the ACS URL the **Reply URL** and the issuer URL the **Identifier (Entity ID)**. Okta calls them the **Single sign-on URL** and the **Audience URI (SP Entity ID)**. Then download the SAML metadata file from your external IdP.

1. Return to the IAM Identity Center console. Under **Identity provider metadata**, choose **Choose file**, and then upload the metadata file that you downloaded from your external IdP. This file contains the IdP's sign-in URL, issuer URL, and the public x509 certificate that IAM Identity Center uses to trust sign-in responses from the IdP. The IdP issuer URL must be different from the issuer URL of every other connected IdP.

Next, set the authentication scope for the new IdP, and then confirm.

**To set the authentication scope and finish adding the IdP**

1. Under **Authentication scope**, keep **Restrict** selected. This is the default. This IdP can then sign in only the users that it provisions. Users created in the IAM Identity Center console or through the Identity Store API can't sign in through this IdP. Choose **Do not restrict** only if this IdP must sign in users that another IdP provisioned or users that aren't linked to an IdP. If you choose this option, the console warns that the IdP can sign in users that it didn't provision if their usernames match. Confirm that you trust the IdP to authenticate these users. For more information, see [Configure authentication scope for an external identity provider](https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-idp-authentication-scope.html).

1. Choose **Next**.

1. On the **Review and create** page, to confirm, enter **ACCEPT**, and then choose **Add identity provider**.

### Step 3: Set up automatic provisioning for the IdP

Each IdP that you add has its own SCIM endpoint and access token. To provision users and groups from the IdP into IAM Identity Center, copy these values and configure them in the IdP. Use the following procedure instead of [Enable automatic provisioning](https://docs.aws.amazon.com/singlesignon/latest/userguide/how-to-with-scim.html).

> [!NOTE]
> Before you begin, review [Considerations for using automatic provisioning](https://docs.aws.amazon.com/singlesignon/latest/userguide/provision-automatically.html#auto-provisioning-considerations) and the IAM Identity Center identity source [IAM Identity Center identity source tutorials](https://docs.aws.amazon.com/singlesignon/latest/userguide/tutorials.html) for your IdP. Make sure that the users and groups that you assign in the new IdP don't already exist in IAM Identity Center. This includes users that another IdP provisioned and users that you created in the console or with the Identity Store API. If a user or group already exists, provisioning of that user or group fails.

**To get the SCIM endpoint and access token for an additional external IdP**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon/).

1. In the left navigation pane, choose **Settings**.

1. On the **Settings** page, choose the **Identity source** tab, and then choose the IdP that you added.

1. Under **Automatic provisioning**, copy the **SCIM endpoint**. You need it when you configure provisioning in your IdP. For example, `https://scim.{{region}}.amazonaws.com/{{tenant-id}}/scim/v2`.

1. A new IdP has no access token. When **No access tokens have been created for this provider** appears, choose **Generate token**, and then copy the access token from the dialog box. You need it when you configure provisioning in your IdP.

   > [!IMPORTANT]
   > This is the only time that you can view the access token. Make sure that you copy it before you continue. Use this access token only for this IdP, because IAM Identity Center uses the token to identify which IdP is provisioning.

After you complete this procedure, configure automatic provisioning in your IdP with this SCIM endpoint and access token, and then assign the users and groups that you want the IdP to provision. For more information, see the IAM Identity Center identity source [IAM Identity Center identity source tutorials](https://docs.aws.amazon.com/singlesignon/latest/userguide/tutorials.html) for your IdP. To manage this IdP's access tokens later, see [Generate an access token](https://docs.aws.amazon.com/singlesignon/latest/userguide/generate-token.html), [Rotate an access token](https://docs.aws.amazon.com/singlesignon/latest/userguide/rotate-token.html), and [Delete an access token](https://docs.aws.amazon.com/singlesignon/latest/userguide/delete-token.html).

After the IdP provisions its users and groups, choose **Users** in the IAM Identity Center console. Users from all IdPs appear in the same list, and the **Identity provider** column shows which IdP provisioned each user.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-users-groups-multiple-idps.html

```bash
aws identitystore describe-user \
    --identity-store-id d-1234567890 \
    --user-id 94482488-3041-7026-18f3-be45837cd0e4
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/connect-additional-idp.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/connect-additional-idp.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-users-groups-multiple-idps.html (retrieved 2026-12-24): the source page has no code, so a snippet from a related page of this skill is borrowed; it is the AWS CLI way to check which IdP a user belongs to after provisioning.

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [Connect multiple external identity providers](./connect-multiple-idps.md)
- [Using SAML and SCIM with multiple external identity providers](./saml-scim-multiple-idps.md)
- [Configure authentication scope for an external identity provider](./configure-idp-authentication-scope.md)
- [How to connect to an external identity provider](./how-to-connect-idp.md)
- [Enable automatic provisioning](./how-to-with-scim.md)
- [Provision users and groups from an external identity provider using SCIM](./provision-automatically.md)
