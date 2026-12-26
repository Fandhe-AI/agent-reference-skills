---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-set-up-sign-in-surface.html
---

# Apply branding to managed login pages

## Signature / Usage

You might want to provide a consistent user experience between your authentication service and your application. You can accomplish this goal either with custom forms and back-end API operations in an AWS SDK, or with managed login. Managed login and the classic hosted UI are web front ends for the component of your application that serves authentication with user pools. You can make these pages fit your brand with custom logos, backgrounds, and styles. You have two customization options: the *branding editor* for managed login, and *hosted UI (classic) branding* for the hosted UI. You can choose your preferred experience in the Amazon Cognito console and with user pool API operations.

> [!NOTE]
> The branding editor and the classic branding experience modify the visual properties of your hosted authentication service. Currently, you can't modify the text that's displayed on your managed login pages, except to apply localization into one of several languages. For more information about localization, see [Managed login localization](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-localization).

### Choose a branding experience and assign styles

In the Amazon Cognito console, new user pools default to the **Managed login** branding experience. User pools that you set up before managed login was available have **Hosted UI (classic)** branding. You can switch between managed login and hosted UI branding. When you change your **Branding version**, Amazon Cognito immediately applies the change to the user-interactive pages of your user pool domain. With the hosted UI, each app client displays its own CSS and logo settings, or the default settings of your user pool.

With managed login, each app client in your user pool displays a style, and several app clients can share one style. For more information about how to assign styles to app clients, see [Assign, update, and delete styles](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-branding-update).

Each app client can display a distinct branding *style*, but a user pool domain serves either managed login or the hosted UI. With a style, you can assign a set of customization settings to app clients. You can assign one style to several app clients, so that a change to the style applies to all of them. You can set up one [custom domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-add-custom-domain.html) and one [prefix domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain-prefix.html) per user pool. You can assign different branding versions to your custom and prefix domains. However, a prefix domain isn't fully functional when you also have a custom domain—the `.well-known` OIDC discovery endpoints *only* present custom-domain paths. You can only use the prefix domain for operations that don't require endpoint discovery (`openid-configuration`) in a user pool with this configuration. Because of these properties of user pools, you can effectively choose one branding version per user pool.

#### Assign, update, and delete styles

A style is the set of visual settings that managed login displays for an app client, and you design it in the [branding editor](https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-brandingeditor.html). This section explains how to assign styles to app clients, change which style an app client displays, and delete styles.

Treat a style and the app clients that display it as separate resources. You can create a style with no app clients, assign it to app clients later, and move app clients between styles without re-entering your settings. Because several app clients can display one style, an update to a shared style changes the managed login pages of all of them. You can assign a style to a maximum of 100 app clients. For more information about the limit, see [Amazon Cognito user pools resource quotas](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html#resource-quotas-cup).

##### Amazon Cognito console

Work from the **Managed login** menu of your user pool when you want to change a style itself. The **Styles** table lists each style by name with the app clients that display it. Choose a style to rename it, to assign it to more app clients, or to remove app clients from it. To delete a style, choose it and choose **Delete style**.

**To assign a style to more app clients**

1. In your user pool, choose the **Managed login** menu. Under **Styles**, select the style that you want to share.

1. Under **App clients**, choose **Assign app clients**.

1. Select the app clients that you want to display the style.

1. Choose **Assign**.

The app clients that you assigned now display the style in managed login, and later updates to the style apply to all of them.

To stop an app client from displaying the style, select it under **App clients** and choose **Remove**. The app client then has no style, and its managed login pages are unavailable until you assign one.

Work from the app client when you want to change what one app client displays and not the style itself.

**To change the style of an app client**

1. In your user pool, choose the **App clients** menu and choose your app client.

1. On the **Login pages** tab, locate **Managed login style** and choose **Edit**.

1. Select the style that you want the app client to display. The styles available here are the styles in your user pool, so you can choose one that other app clients already display. You don't have to remove the current style first.

1. Choose **Save changes**. The managed login pages of the app client now render with the style that you chose. The style that the app client left remains in your user pool.

##### Amazon Cognito user pools API

Omit `ClientId` from your [CreateManagedLoginBranding](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateManagedLoginBranding.html) request to create a style that no app client displays yet. The following is an example JSON request body that creates a named style with the default settings that Amazon Cognito provides:

```json
{
   "ManagedLoginBrandingName": "retail-apps",
   "UseCognitoProvidedValues": true,
   "UserPoolId": "us-east-1_EXAMPLE"
}
```

Replace the example values with your own:
- `ManagedLoginBrandingName`: a name that identifies the style when you list the styles in your user pool.
- `UseCognitoProvidedValues`: specifies whether the style applies the default settings that Amazon Cognito manages. When you set this to `true`, omit `Settings` and `Assets`.
- `UserPoolId`: the ID of your user pool.

Record the `ManagedLoginBrandingId` from the response, then assign the style to each app client with an [AssociateManagedLoginBranding](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_AssociateManagedLoginBranding.html) request. The following is an example JSON request body:

```json
{
   "ClientId": "1example23456789",
   "ManagedLoginBrandingId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
   "UserPoolId": "us-east-1_EXAMPLE"
}
```

Replace the example values with your own:
- `ClientId`: the ID of the app client that you want to display the style.
- `ManagedLoginBrandingId`: the ID of the style, from the `CreateManagedLoginBranding` response.
- `UserPoolId`: the ID of your user pool.

To change the style that an app client displays, send an `AssociateManagedLoginBranding` request with the other style's ID. Amazon Cognito reassigns the app client to the other style in one request. The app client keeps a style while you change it. You don't have to remove the current assignment first, and you don't have to delete and re-create a style.

To remove a style from an app client without replacing it, send a [DisassociateManagedLoginBranding](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_DisassociateManagedLoginBranding.html) request. The app client has no style until you assign one, and its managed login pages are unavailable.

`UpdateManagedLoginBranding` changes the settings of a style, not the app clients that display it.

> [!NOTE]
> You can delete a style that has no app clients or one app client. To delete a style that several app clients display, first remove the other assignments. This restriction prevents the deletion of a style from changing the managed login pages of app clients that you didn't intend to change.
>
> Deleting an app client doesn't delete the style that it displayed. The style remains in your user pool, and you can assign it to other app clients or delete it.

## Options / Props

| Term | Description |
| --- | --- |
| The branding editor | The [branding editor](https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-brandingeditor.html) is the newest customization option for the newest user pools UI experience, [managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html). The branding editor provides an updated user experience with the most up-to-date authentication options. The branding editor is a no-code visual editor in the Amazon Cognito console for managed login assets and style. It's also a set of API operations for programmatic configuration of a large number of options. User pools that you configure with a [user pool domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain.html) and managed login automatically render the branding editor version of your login pages. |
| Hosted UI (classic) branding | The [hosted UI (classic) branding experience](https://docs.aws.amazon.com/cognito/latest/developerguide/hosted-ui-classic-branding.html) provides a familiar user experience for previous adopters of Amazon Cognito user pools. Branding for the hosted UI is file-based. You upload a custom logo image and a cascading style sheet (CSS) file that sets values for a fixed set of style options. You can set these options in the Amazon Cognito console or with the [SetUICustomization](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_SetUICustomization.html) API operation. When the service launched, Amazon Cognito had only this option. User pools that you configure with a [user pool domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain.html) and the hosted UI branding version automatically render the classic version of your login pages. Your [feature plan](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html) might also support only the hosted UI. |

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-branding.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-branding.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-14)
- The source page above now redirects to https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-set-up-sign-in-surface.html (checked 2026-12-26). The intro, the branding comparison and the branding version text are from that page, and "Assign, update, and delete styles" is from https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html. The domain branding procedure that only the redirected page had was removed.
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-set-up-sign-in-surface.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-set-up-sign-in-surface.md; retrieved 2026-12-26)
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.md; retrieved 2026-12-26)
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists at the start of pages and sections are omitted; definition lists are written as a table under Options / Props (the term in the first column, its definition in the second); tabbed sections are written as sub-sections named after the tabs; callouts are written as GitHub alerts; list markers `+` are written as `-`; the wording is unchanged.
- Distinction: this page describes Amazon Cognito user pools as an AWS service. For a TypeScript authentication library see the `better-auth` skill, for Supabase Auth the `supabase` skill, and for Google Cloud Identity Platform the `gcp-security` skill.

## Related

- [README](./README.md)
- [User pool managed login](./cognito-user-pools-managed-login.md)
- [Configuring a user pool domain](./cognito-user-pools-assign-domain.md)
- [Using the Amazon Cognito prefix domain for managed login](./cognito-user-pools-assign-domain-prefix.md)
- [Using your own domain for managed login](./cognito-user-pools-add-custom-domain.md)
- [The branding editor and customizing managed login](./managed-login-brandingeditor.md)
