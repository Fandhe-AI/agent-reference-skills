---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-branding.html
---

# Apply branding to managed login pages

## Signature / Usage

You might want to provide a consistent user experience between your authentication service and your application. You can accomplish this goal either with custom forms and back-end API operations in an AWS SDK, or with managed login. Managed login and the classic hosted UI are web front ends for the component of your application that serves authentication with user pools. To synchronize your managed authentication services with your application UX, you have two customization options: the branding editor and hosted UI branding. You can choose your preferred experience in the Amazon Cognito console and with user pool API operations.

> [!NOTE]
> The branding editor and the classic branding experience modify the visual properties of your hosted authentication service. Currently, you can't modify the text that's displayed on your managed login pages, except to apply localization into one of several languages. For more information about localization, see [Managed login localization](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-localization).

### Choose a branding experience and assign styles

In the Amazon Cognito console, new user pools default to the **Managed login** branding experience. User pools that you set up before managed login was available have **Hosted UI (classic)** branding. You can switch between managed login and hosted UI branding. When you change your **Branding version**, Amazon Cognito immediately applies the change to the user-interactive pages of your user pool domain. With managed login and the hosted UI, each app client in your user pool displays one style.

Each app client can display a distinct branding *style*, but a user pool domain serves either managed login or the hosted UI. With a style, you can assign a set of customization settings to app clients. You can assign one style to several app clients, so that a change to the style applies to all of them. You can set up one [custom domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-add-custom-domain.html) and one [prefix domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain-prefix.html) per user pool. You can assign different branding versions to your custom and prefix domains. However, a prefix domain isn't fully functional when you also have a custom domain—the `.well-known` OIDC discovery endpoints *only* present custom-domain paths. You can only use the prefix domain for operations that don't require endpoint discovery (`openid-configuration`) in a user pool with this configuration. Because of these properties of user pools, you can effectively choose one branding version per user pool.

You can assign styles to the app clients in a user pool where a domain is set to the managed login branding version. Styles are a set of visual settings made up of image files, display options, CSS values. When you assign a style to an app client, Amazon Cognito immediately pushes your updates to your user-interactive login pages. Amazon Cognito renders your user-interactive pages with your chosen branding version and the customization that you have applied to it.

#### Assign, update, and delete styles

Treat a style and the app clients that display it as separate resources. You can create a style with no app clients, assign it to app clients later, and move app clients between styles without re-entering your settings. Because several app clients can display one style, an update to a shared style changes the managed login pages of all of them. You can assign a style to a maximum of 100 app clients. For more information about managing styles with API and SDK operations, see [API and SDK operations for managed login branding](https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-brandingeditor.html#branding-designer-api). For more information about the limit, see [Amazon Cognito user pools resource quotas](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html#resource-quotas-cup).

##### Amazon Cognito console

Work from the **Managed login** menu of your user pool when you want to change a style itself. The **Styles** table lists each style by name with the app clients that display it. Choose a style to rename it, to assign it to more app clients, or to remove app clients from it. To delete a style, choose it and choose **Delete style**.

Work from the app client when you want to change what one app client displays and not the style itself.

**To change the style of an app client**

1. In your user pool, choose the **App clients** menu and choose your app client.

1. On the **Login pages** tab, locate **Managed login style** and choose **Edit**.

1. Choose the style that you want the app client to display. The styles available here are the styles in your user pool, so you can choose one that other app clients already display.

1. Choose **Save changes**. The managed login pages of the app client now render with the style that you chose. The style that the app client left remains in your user pool.

##### Amazon Cognito user pools API

Assign a style to an app client with [AssociateManagedLoginBranding](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_AssociateManagedLoginBranding.html), and remove the assignment with [DisassociateManagedLoginBranding](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_DisassociateManagedLoginBranding.html).

To change the style that an app client displays, assign the other style with `AssociateManagedLoginBranding`. Amazon Cognito moves the app client in one request, so the app client keeps a style while you change it. You don't have to remove the current assignment first, and you don't have to delete and re-create a style. When you remove an assignment without replacing it, the app client has no style, and its managed login pages are unavailable until you assign a style.

`UpdateManagedLoginBranding` changes the settings of a style, not the app clients that display it.

> [!NOTE]
> You can delete a style that has no app clients or one app client. To delete a style that several app clients display, first remove the other assignments. This restriction prevents the deletion of a style from changing the managed login pages of app clients that you didn't intend to change.
>
> Deleting an app client doesn't delete the style that it displayed. The style remains in your user pool, and you can assign it to other app clients or delete it.

> [!NOTE]
> Programmatic requests that create or update branding style must have a request size of no more than 2 MB. If your request is larger than this limit, break your request up into multiple `UpdateManagedLoginBranding` requests for groups of parameters that don't exceed the maximum request size. These requests don't result in unspecified parameters being set to default, so you can send partial requests without any effect on existing settings.

At a high level, the process of assigning branding to a domain consists of the following steps.

1. [Create a domain and set the branding version](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain.html).

1. Create a branding style and assign it to an app client.

**To create a style and assign it to app clients**

1. In the **Domain** menu of your user pool, create a domain and set the **Branding version** to **Managed login**.

1. Navigate to the **Managed login** menu. Under **Styles**, choose **Create a style**.

1. Enter a **Style name**. This identifies your style in the console and in the response to list requests.

1. Choose the app clients that you want to display your style. You can choose more than one, or create a new [app client](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html). You can also create the style without app clients and assign it later.

1. To start configuring your branding settings, choose **Launch branding editor**.

> [!NOTE]
> You can assign a style to a maximum of 100 app clients. For more information about the limit, see [Amazon Cognito user pools resource quotas](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html#resource-quotas-cup).

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-brandingeditor.html

```
{
   "ClientId": "1example23456789",
   "ReturnMergedResources": true,
   "UserPoolId": "us-east-1_EXAMPLE"
}
```

## Options / Props

| Term | Description |
| --- | --- |
| The branding editor | The [branding editor](https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-brandingeditor.html) is the newest customization option for the newest user pools UI experience, [managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html). The branding editor is a no-code visual editor for managed login assets and style, and a set of API operations for programmatic configuration of a large number of configuration options. User pools that you configure with a [domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain.html) and managed login automatically render the branding-designer version of your login pages. |
| Hosted UI (classic) branding | The [hosted UI (classic) branding experience](https://docs.aws.amazon.com/cognito/latest/developerguide/hosted-ui-classic-branding.html) has two options: to modify a cascading stylesheets (CSS) file with a fixed set of style options, and to add a custom logo image. You can set these options in the Amazon Cognito console or with the [SetUICustomization](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_SetUICustomization.html) API operation. At the time that the service launched, Amazon Cognito had only this option. User pools that you configure with a [domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain.html) and the hosted UI branding version automatically render the classic version of your login pages. Your [feature plan](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html) might also support only the hosted UI. |

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-branding.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-branding.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-14)
- Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-brandingeditor.html (retrieved 2026-12-24): the source page has no code, so a managed login branding request body (the `DescribeManagedLoginBrandingByClient` request from "The branding editor and customizing managed login") is borrowed.
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists at the start of pages and sections are omitted; definition lists are written as a table under Options / Props (the term in the first column, its definition in the second); tabbed sections are written as sub-sections named after the tabs; callouts are written as GitHub alerts; list markers `+` are written as `-`; the wording is unchanged.
- Distinction: this page describes Amazon Cognito user pools as an AWS service. For a TypeScript authentication library see the `better-auth` skill, for Supabase Auth the `supabase` skill, and for Google Cloud Identity Platform the `gcp-security` skill.

## Related

- [README](./README.md)
- [User pool managed login](./cognito-user-pools-managed-login.md)
- [Configuring a user pool domain](./cognito-user-pools-assign-domain.md)
- [Using the Amazon Cognito prefix domain for managed login](./cognito-user-pools-assign-domain-prefix.md)
- [Using your own domain for managed login](./cognito-user-pools-add-custom-domain.md)
- [The branding editor and customizing managed login](./managed-login-brandingeditor.md)
