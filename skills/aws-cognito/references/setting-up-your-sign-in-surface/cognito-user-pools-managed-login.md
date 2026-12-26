---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html
---

# User pool managed login

## Signature / Usage

You can choose a web domain to host services for your user pool. When you add a domain, you get the following functions in your Amazon Cognito user pool, which together make up *managed login*.
- An [authorization server](https://datatracker.ietf.org/doc/html/rfc6749#section-1.1) that acts as an identity provider (IdP) to applications that work with OAuth 2.0 and OpenID Connect (OIDC). The authorization server [routes requests](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html), [issues and manages JSON web tokens (JWTs)](https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html), and [delivers user attribute information](https://docs.aws.amazon.com/cognito/latest/developerguide/userinfo-endpoint.html).
- A ready-to-use user interface (UI) for authentication operations like sign-in, sign-out and password management. The *managed login pages* act as a web front end for authentication services.
- A service provider (SP), or relying party (RP), to SAML 2.0 IdPs, OIDC IdPs, Facebook, Login with Amazon, Sign in with Apple, and Google.

The managed login pages are a collection of web interfaces for basic sign-up, sign-in, multi-factor authentication and password-reset activities in your user pool. They also connect users to one or more third-party identity providers (IdPs) when you want to give users a choice of sign-in option. Your app can invoke your managed login pages in users' browsers when you want to authenticate and authorize users.

The branding editor isn't available in all feature plans for user pools. For more information, see [User pool feature plans](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html).

For more information about constructing requests to managed login and hosted UI services, see [User pool endpoints and managed login reference](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-userpools-server-contract-reference.html).

Managed login supports step-up authentication with the `acr_values` and `max_age` parameters on the authorize and login endpoints. For more information, see the [authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html#authorization-endpoint-step-up) and [login endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/login-endpoint.html#login-endpoint-step-up).

> [!NOTE]
> Amazon Cognito managed login doesn't support custom authentication with [custom authentication challenge Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-challenge.html).

### Managed login localization

With managed login in Amazon Cognito user pools, you can localize user-interactive pages from the default English language into any of the languages that the Managed login languages table on this page lists. The available languages are those available in the AWS Management Console. In the link that you distribute to users, add a `lang` query parameter, as shown in the following example.

```
https://{{<your domain>}}/oauth2/authorize?lang={{es}}&response_type={{code}}&client_id={{<your app client id>}}&redirect_uri={{<your relying-party url>}}
```

Amazon Cognito sets a cookie in users' browser with their language preference after the initial request with a `lang` parameter. After the cookie is set, the language selection persists without displaying or requiring you to include the parameter in requests. For example, after a user makes a sign-in request with a `lang=de` parameter, their managed login pages render in German until they clear their cookies or make a new request with a new localization parameter like `lang={{en}}`.

Localization is only available for managed login. You must be on the Essentials or Plus [feature plan](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html) and have assigned your domain to use [managed login branding](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-set-up-sign-in-surface.html#managed-login-branding-choose).

The selection that your user makes in managed login isn't available to [custom email or SMS sender triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-custom-sender-triggers.html). When you implement these triggers, you must use other mechanisms to determine a user's preferred language. In sign-in flows, the `locale` attribute might indicate the user's preferred language based on location. In sign-up flows, the region or app client ID of your user pool might indicate a language preference.

The following languages are available.

**Managed login languages**  

| Language | Code | 
| --- | --- | 
| German | de | 
| English | en | 
| Spanish | es | 
| French | fr | 
| Bahasa Indonesia | id | 
| Dutch | nl | 
| Italian | it | 
| Japanese | ja | 
| Korean | ko | 
| Portuguese (Brazil) | pt-BR | 
| Chinese (Simplified) | zh-CN | 
| Chinese (Traditional) | zh-TW | 

### Terms documents

You can configure the managed login pages of your Amazon Cognito user pool to display links to your **Terms of use** and **Privacy policy** documents when users sign up. When you set up both terms documents in your app client, users see the following text during sign-up: **By signing up, you agree to our Terms of use and Privacy policy.** The phrases **Terms of use** and **Privacy policy** appear in your managed login page, hyperlinked to your documents.

Terms documents support language-specific URLs that align with managed login localization. When users select a language with the `lang` query parameter, Amazon Cognito displays links to your terms documents in that language. If you haven't configured a URL for a specific language, Amazon Cognito uses the default URL that you configured for the app client.

To configure terms documents for your app client, navigate to the **Managed login** menu in your user pool. Under **Terms documents**, choose **Create terms document**.

#### Amazon Cognito console

**To create a terms document**

1. Navigate to your user pool and choose the **Managed login** menu. Locate **Terms documents**.

1. Choose **Create terms document**.

1. Select the app clients that you want to display the terms document. You can select more than one, or create the document without app clients and assign it later.

1. Enter a **Terms name**. This identifies your document in the console.

1. Under **Links**, choose a **Language** and enter the **URL** where you host your terms document in that language.

1. To add URLs for additional languages, choose **Add another**.

1. Choose **Create**.

> [!NOTE]
> You can assign a set of terms documents to a maximum of 100 app clients. For more information about the limit, see [Amazon Cognito user pools resource quotas](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html#resource-quotas-cup).

#### Amazon Cognito user pools API

The following is an example [CreateTerms](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateTerms.html) request body. It causes the sign-up page for app client `1example23456789` to render links for a French-language and a Portuguese-language (Brazil) version of the privacy policy when managed login is localized to that language. A separate request is required to set URLs for `terms-of-use` before managed login renders links at the sign-up page.

```json
{
   "ClientId": "1example23456789",
   "Enforcement": "NONE",
   "Links": { 
      "cognito:default" : "https://example.com/privacy/",
      "cognito:french" : "https://example.com/fr/privacy/",
      "cognito:portuguese-brazil" : "https://example.com/pt/privacy/"
   },
   "TermsName": "privacy-policy",
   "TermsSource": "LINK",
   "UserPoolId": "us-east-1_EXAMPLE"
}
```

> [!NOTE]
> You must create both a terms of use and a privacy policy document for your app client before Amazon Cognito displays terms documents in your managed login pages.

#### Share one set of terms documents between app clients

When several app clients in a user pool point users to the same terms of use and privacy policy, assign them one set of terms documents instead of maintaining a copy of your URLs for each one. A change to the URLs then applies to every app client that displays them. You can assign a set of terms documents to a maximum of 100 app clients. For more information about the limit, see [Amazon Cognito user pools resource quotas](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html#resource-quotas-cup).

##### Amazon Cognito console

**To assign terms documents to more app clients**

1. In your user pool, choose the **Managed login** menu. Under **Terms documents**, choose the set of documents that you want to share.

1. Under **App clients**, choose **Assign app clients**.

1. Select the app clients that you want to display the documents, then choose **Assign**. The app clients that you assigned now link to the terms documents in their sign-up pages, and later updates to the URLs apply to all of them.

To stop an app client from displaying the documents, select it under **App clients** and choose **Remove**.

Work from the app client when you want to change what one app client displays and not the documents themselves.

**To change the terms documents of an app client**

1. In your user pool, choose the **App clients** menu and choose your app client.

1. On the **Login pages** tab, locate **Terms documents** and choose **Edit**.

1. Choose the set of terms documents that you want the app client to display. The sets available here are the sets in your user pool, so you can choose one that other app clients already display.

1. Choose **Save changes**. The sign-up page of the app client now links to the terms documents that you chose. The set that the app client left remains in your user pool.

##### Amazon Cognito user pools API

Omit `ClientId` from your [CreateTerms](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateTerms.html) request to create terms documents that no app client displays yet. Record the `TermsId` from the response, then assign the documents to each app client with an [AssociateTerms](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_AssociateTerms.html) request. The following is an example JSON request body:

```json
{
   "ClientId": "1example23456789",
   "TermsId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
   "UserPoolId": "us-east-1_EXAMPLE"
}
```

Replace the example values with your own:
- `ClientId`: the ID of the app client that you want to display the terms documents.
- `TermsId`: the ID of the terms documents, from the `CreateTerms` response.
- `UserPoolId`: the ID of your user pool.

An app client displays one set of terms documents for each `TermsName`—one `terms-of-use` document and one `privacy-policy` document. To move an app client to a different set of documents with the same `TermsName`, send an `AssociateTerms` request with the other `TermsId`. To stop an app client from displaying a set of documents, send a [DisassociateTerms](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_DisassociateTerms.html) request. To find the app clients that display a set of documents, pass its ID to [ListTermsAssociations](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_ListTermsAssociations.html).

> [!NOTE]
> You can delete terms documents that have no app clients or one app client. To delete documents that several app clients display, first remove the other assignments. This restriction prevents the deletion of terms documents from changing the managed login pages of app clients that you didn't intend to change.
>
> You can't rename terms documents that more than one app client displays. To give an app client terms documents with a different name, assign it another set of documents. To change where the current documents point, update their links.
>
> Deleting an app client doesn't delete the terms documents that it displayed. The documents remain in your user pool, and you can assign them to other app clients or delete them.

### Setting up managed login with the Amazon Cognito console

The first requirement for managed login is a user pool domain. In the user pools console, navigate to the **Domain** tab of your user pool and add a **Cognito domain** or a **custom domain**. You can also choose a domain during the process of creating a new user pool. For more information, see [Configuring a user pool domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain.html). When a domain is active in your user pool, all app clients serve public authentication pages on that domain.

When you create or modify a user pool domain, you set the **Branding version** for your domain to **Managed login**. The branding version applies to all app clients that use the sign-in pages at your domain. To compare managed login with the classic hosted UI, see [Choose a branding experience](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-set-up-sign-in-surface.html#managed-login-branding-choose).

The next step is to create an [app client](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html) from the **App clients** tab of your user pool. In the process of creating an app client, Amazon Cognito asks you for information about your application, then prompts you to select a **Return URL**. The return URL is also called the relying party (RP) URL, the redirect URI, and the callback URL. This is the URL that your application runs from, for example `https://www.example.com` or `myapp://example`.

Each app client displays a managed login *style*: a set of visual settings, such as image files and display options, that you design in the [branding editor](https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-brandingeditor.html). A style is a separate resource in your user pool, and several app clients can display one style. An app client must have a style before its managed login pages are available. For more information about the branding editor and the feature plans that support it, see [User pool feature plans](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html).

You can also customize managed login beyond its visual style. To display your managed login pages in your users' languages, see [Managed login localization](https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-localization.html). To display links to your terms of use and privacy policy when users sign up, see [Terms documents](https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-terms-documents.html).

After you configure a domain with the managed login branding version, an app client, and a style, your managed login pages become available on the internet.

**To set up managed login in the Amazon Cognito console**

1. Add a user pool domain. In the [Amazon Cognito console](https://console.aws.amazon.com/cognito/home), choose your user pool, open the **Domain** tab, and add a **Cognito domain** (prefix domain) or a **custom domain**. For more information, see [Configuring a user pool domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain.html).

1. Set the branding version for the domain to **Managed login**. When you create or modify the domain, choose **Managed login**. This choice applies to all app clients that use the domain.

1. Create an app client. On the **App clients** tab, create an [app client](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html) and set its return URL (also called the callback URL or redirect URI) to the URL that your application runs from.

1. Assign a style to your app client. In the **Managed login** menu, create a style and assign it to your app client, or assign an existing style. Then design the style in the branding editor. For more information, see [Assign, update, and delete styles](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-branding-update). The branding editor is available in a subset of feature plans; for more information, see [User pool feature plans](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html).

1. View your sign-in page. On the **Login pages** tab for your app client, choose **View login pages** to open your managed login pages.

### Setting up managed login with AWS Amplify

If you use AWS Amplify to add authentication to your web or mobile app, you can set up your managed login pages in the Amplify command line interface (CLI) and libraries in the Amplify framework. To add authentication to your app, add the `Auth` category to your project. Then, in your application, authenticate user pool users with Amplify client libraries.

You can invoke managed login pages for authentication or you can federate users through an authorization endpoint that redirects to an IdP. After a user successfully authenticates with the provider, Amplify creates a new user in your user pool and passes the user's tokens to your app.

The following examples show how to use AWS Amplify to set up managed login with social providers in your app.
- [React](https://docs.amplify.aws/react/build-a-backend/auth/concepts/external-identity-providers/)
- [Swift](https://docs.amplify.aws/swift/build-a-backend/auth/concepts/external-identity-providers/)
- [Flutter](https://docs.amplify.aws/flutter/build-a-backend/auth/concepts/external-identity-providers/)
- [Android](https://docs.amplify.aws/android/build-a-backend/auth/concepts/external-identity-providers/)

### Viewing your sign-in page

In the Amazon Cognito console, choose the **View login pages** button in the **Login pages** tab for your app client under the **App clients** menu. This button takes you to a sign-in page in your user pool domain with the following basic parameters.
- The app client id
- An authorization code grant request
- A request for all scopes that you have activated for the current app client
- The first callback URL in the list for the current app client

The **View login page** button is useful when you want to test the basic functions of your managed login pages. Your login pages match the **Branding version** that you assigned to your [user pool domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain.html). You can customize your sign-in URL with additional and modified parameters. In most cases, the automatically generated parameters of the **View login page** link don’t fully match the needs of your app. In these cases, you must customize the URL that your app invokes when it signs in your users. For more information about sign-in parameter keys and values, see [User pool endpoints and managed login reference](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-userpools-server-contract-reference.html).

The sign-in webpage uses the following URL format. This example requests an authorization code grant with the `response_type=code` parameter.

```
https://{{<your domain>}}/oauth2/authorize?response_type={{code}}&client_id={{<your app client id>}}&redirect_uri={{<your relying-party url>}}
```

You can look up your user pool domain string from the **Domain** menu in your user pool. In the **App clients** menu, you can identify app client IDs, their callback URLs, their allowed scopes, and other configuration.

When you navigate to the `/oauth2/authorize` endpoint with your custom parameters, Amazon Cognito either redirects you to the `/login` endpoint or, if you have an `identity_provider` or `idp_identifier` parameter, silently redirects you to your IdP sign-in page.

**Example request for an implicit grant**  
You can view your sign-in webpage with the following URL for the implicit grant where `response_type=token`. After a successful sign-in, Amazon Cognito returns user pool tokens to your web browser's address bar.

Adapted (not in the official docs): the path `/authorize` is changed to `/oauth2/authorize`.

```http
            https://{{mydomain.auth.us-east-1.amazoncognito.com}}/oauth2/authorize?response_type=token&client_id={{1example23456789}}&redirect_uri={{https://mydomain.example.com}}
```

The identity and access tokens appear as parameters appended to your redirect URL.

The following is an example response from an implicit grant request.

```
            https://{{auth.example.com}}/#id_token={{eyJraaBcDeF1234567890}}&access_token={{eyJraGhIjKlM1112131415}}&expires_in=3600&token_type=Bearer  
```

### Things to know about managed login and the hosted UI

Authentication with the session cookie doesn't reset the cookie duration. The duration starts at the user's most recent successful interactive authentication. Users must sign in again if they attempt to access your sign-in pages after this duration ends.

To change how long users can reuse their managed login session, turn on session tracking for your user pool. Session tracking requires a managed login domain and the Essentials or Plus feature plan. You can then set the session duration for each app client. The classic hosted UI always uses a one-hour session cookie. For more information, see [Domain and app client requirements](https://docs.aws.amazon.com/cognito/latest/developerguide/managing-user-sessions.html#managing-user-sessions-requirements) and [Configure per-client SSO session validity](https://docs.aws.amazon.com/cognito/latest/developerguide/managing-user-sessions.html#managing-user-sessions-client-settings).

**CORS policies**  
Neither managed login nor the hosted UI support custom cross-origin resource sharing (CORS) origin policies. A CORS policy would prevent users from passing authentication parameters in their requests. Instead, implement a CORS policy in your application front end. Amazon Cognito returns an `Access-Control-Allow-Origin: *` response header to requests to the following endpoints.

1. [Token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html)

1. [Revoke endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/revocation-endpoint.html)

1. [userInfo endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/userinfo-endpoint.html)

**Cookies**  
Managed login and the hosted UI set cookies in users' browsers. The cookies conform to the requirements of some browsers that sites not set third-party cookies. They are scoped only to your user pool endpoints and include the following:
- An `XSRF-TOKEN` cookie for each request.
- A `csrf-state` cookie for session consistency when a user is redirected.
- A `csrf-state-legacy` cookie for session consistency, read by Amazon Cognito as a fallback when your browser doesn't have support for the `SameSite` attribute.
- A `cognito` session cookie that preserves successful sign-in attempts for an hour.
- A `lang` cookie that preserves a user's choice of [language localization](#managed-login-localization) in managed login.
- A `page-data` cookie that persists required data as a user navigates between managed login pages.

In iOS, you can [block all cookies](https://support.apple.com/en-us/105082). This setting isn't compatible with managed login or the hosted UI. To work with users who might enable this setting, build user pool authentication into a native iOS app with an AWS SDK. In this scenario, you can build your own session storage that isn't cookie-based.

**Effects of managed login version change**  
Consider the following effects of adding domains and setting the managed login version.
- When you add a prefix domain, either with managed login or hosted UI (classic) branding, it can take up to 60 seconds before your login pages are available.
- When you add a custom domain, either with managed login or hosted UI (classic) branding, it can take up to five minutes before your login pages are available.
- When you change the branding version for your domain, it can take up to four minutes before your login pages are available in the new branding version.
- When you switch between managed login and hosted UI (classic) branding, Amazon Cognito doesn't maintain user sessions. They must sign in again with the new interface. While session tracking is on, you can't change a domain to the classic hosted UI or create a classic hosted UI domain. For more information, see [Domain and app client requirements](https://docs.aws.amazon.com/cognito/latest/developerguide/managing-user-sessions.html#managing-user-sessions-requirements).

### Setting up your sign-in surface

Before your users can authenticate, you set up the sign-in surface of your Amazon Cognito user pool. The sign-in surface is the domain, pages, and branding that your users sign in through. For managed login, that means a user pool domain to serve the pages and an app client that points to them, plus the branding you apply. This chapter covers:
- **User pool domain**—the user pool domain that serves the hosted sign-in pages.
- **Managed login**—the hosted sign-in pages, the branding editor, and what changes when you move an existing user pool from the classic hosted UI to managed login.

To decide between managed login, the user pools API, and federation in the first place, see [Choose your authentication approach](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-authentication-approach.html). For the authentication flows themselves, see [Authentication with Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication.html).

### Migrating from the classic hosted UI to managed login

If your user pool currently uses the classic hosted UI, you can migrate it to managed login. Managed login and the classic hosted UI are the two branding versions. You set the branding version on the user pool domain, and your choice applies to all app clients that use that domain, so migrating switches every app client on the domain at the same time. Managed login adds a visual branding editor, passkey sign-in, and additional authentication features. The classic hosted UI uses file-based branding and is available in all feature plans. For a feature-by-feature comparison, see [User pool managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html).

> [!IMPORTANT]
> Managed login and its branding editor require the Essentials or Plus feature plan. The classic hosted UI is available in all plans, including Lite. Confirm your feature plan before you migrate. See [User pool managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html).

At a high level, moving an existing user pool from the classic hosted UI to managed login involves the following steps. Review each step against your current configuration before you switch:

1. Confirm your user pool is on a feature plan that supports managed login. See [User pool managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html).

1. Set the branding version on your user pool domain to managed login. The branding version is a domain setting, so it applies to all app clients that use that domain.

1. Set up your branding in the visual branding editor. Managed login uses a different branding model from the classic hosted UI's file-based CSS and logo customization, so review your existing branding against the branding editor as part of the switch. See [Branding editor](https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-brandingeditor.html).

1. Test the sign-in, sign-up, multi-factor authentication (MFA), and password-reset flows on the managed login pages before you direct production traffic to them.

> [!NOTE]
> This page summarizes, at a conceptual level, how to migrate an Amazon Cognito user pool from the classic hosted UI to managed login. The detailed setup and branding procedures it refers to are the authoritative source for each step.

## Options / Props

| Term | Description |
| --- | --- |
| Branding editor | The [branding editor](https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-brandingeditor.html) is the newest customization option for the newest user pools UI experience, [managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html). The branding editor provides an updated user experience with the most up-to-date authentication options. The branding editor is a no-code visual editor in the Amazon Cognito console for managed login assets and style. It's also a set of API operations for programmatic configuration of a large number of options. User pools that you configure with a [user pool domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain.html) and managed login automatically render the branding editor version of your login pages. |
| Hosted UI (classic) branding | The [hosted UI (classic) branding experience](https://docs.aws.amazon.com/cognito/latest/developerguide/hosted-ui-classic-branding.html) provides a familiar user experience for previous adopters of Amazon Cognito user pools. Branding for the hosted UI is file-based. You upload a custom logo image and a cascading style sheet (CSS) file that sets values for a fixed set of style options. You can set these options in the Amazon Cognito console or with the [SetUICustomization](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_SetUICustomization.html) API operation. When the service launched, Amazon Cognito had only this option. User pools that you configure with a [user pool domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain.html) and the hosted UI branding version automatically render the classic version of your login pages. Your [feature plan](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html) might also support only the hosted UI. |

### Things to know about managed login and the hosted UI

| Term | Description |
| --- | --- |
| Managed login and hosted UI session cookie | When a user signs in with your login pages or a third-party provider, Amazon Cognito sets a cookie in their browser. With this cookie, users can sign in again with the same authentication method for one hour. When they sign in with their browser cookie, they get fresh tokens that last the duration specified in your app client configuration. Changes to user attributes or authentication factors have no effect on their ability to sign in again with their browser cookie.<br>Authentication with the session cookie doesn't reset the cookie duration. The duration starts at the user's most recent successful interactive authentication. Users must sign in again if they attempt to access your sign-in pages after this duration ends.<br>To change how long users can reuse their managed login session, turn on session tracking for your user pool. Session tracking requires a managed login domain and the Essentials or Plus feature plan. You can then set the session duration for each app client. The classic hosted UI always uses a one-hour session cookie. For more information, see [Domain and app client requirements](https://docs.aws.amazon.com/cognito/latest/developerguide/managing-user-sessions.html#managing-user-sessions-requirements) and [Configure per-client SSO session validity](https://docs.aws.amazon.com/cognito/latest/developerguide/managing-user-sessions.html#managing-user-sessions-client-settings). |
| Confirming user accounts and verifying user attributes | For user pool [local users](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-terms.html#terms-localuser), managed login and the hosted UI work best when you configure your user pool to **Allow Cognito to automatically send messages to verify and confirm**. When you enable this setting, Amazon Cognito sends a message with a confirmation code to users who sign up. When you instead confirm users as a user pool administrator, your login pages display an error message after sign-up. In this state, Amazon Cognito has created the new user, but hasn't been able to send a verification message. You can still confirm users as an administrator, but they might contact your support desk after they encounter an error. For more information about administrative confirmation, see [Allowing users to sign up in your app but confirming them as a user pool administrator](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html#signing-up-users-in-your-app-and-confirming-them-as-admin). |
| Managed login scope of operations | Managed login and the classic hosted UI support sign-up, sign-in, and password management. This includes completing sign-in with multi-factor authentication (MFA) and registration of webAuthn authenticators. Managed login doesn't support user self-service profile management like attribute changes and setting of MFA preference. You must implement profile management in your own application code. Managed login also doesn't provide the capacity to confirm attribute changes when you update email addresses and phone numbers as an administrator with the [AdminUpdateUserAttributes](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_AdminUpdateUserAttributes.html) API operation. |
| Viewing your changes to configuration | If you make style changes to your pages and they do not immediately appear, wait a few minutes and then refresh the page. |
| Decoding user pool tokens | Amazon Cognito user pool tokens are signed using an RS256 algorithm. You can decode and verify user pool tokens using AWS Lambda. See [Decode and verify Amazon Cognito JWT tokens](https://github.com/awslabs/aws-support-tools/tree/master/Cognito/decode-verify-jwt) on GitHub. |
| TLS version | Managed login and hosted UI pages require encryption in transit. User pool domains that are provided by Amazon Cognito require that users' browsers negotiate a minimum TLS version of 1.2. Custom domains support browser connections with TLS version 1.2. The hosted UI (classic) **doesn't require** TLS 1.2 for custom domains, but the newer managed login **requires** TLS version 1.2 both for custom and prefix domains. |
| Default style | When you create an app client in the AWS Management Console, Amazon Cognito automatically assigns a branding style to your app client. When you programmatically create an app client with the [CreateUserPoolClient](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateUserPoolClient.html) operation, the app client has no style. Its managed login pages aren't available until you assign a style to it. To assign a style, create one for the app client with a [CreateManagedLoginBranding](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateManagedLoginBranding.html) request. You can also assign an existing style with an [AssociateManagedLoginBranding](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_AssociateManagedLoginBranding.html) request. |
| Managed login authentication prompt times out | Amazon Cognito cancels authentication requests that do not complete within five minutes, and redirects the user to managed login. The page displays a `Something went wrong` error message. |

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-14) Text that changed on the source page was updated from it, retrieved 2026-12-26.
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-localization.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-localization.md; retrieved 2026-12-26): this page was split off from the managed login page upstream; its text is merged into the "Managed login localization" section.
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-terms-documents.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-terms-documents.md; retrieved 2026-12-26): this page was split off from the managed login page upstream; its text is merged into the "Terms documents" section.
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-set-up-sign-in-surface.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-set-up-sign-in-surface.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-14): merged as "Setting up your sign-in surface" (decision 2026-12-02). Text that changed on the source page was updated from it, retrieved 2026-12-26.
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/migrate-classic-hosted-ui-to-managed-login.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/migrate-classic-hosted-ui-to-managed-login.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-14): merged as "Migrating from the classic hosted UI to managed login" (decision 2026-12-02). Text that changed on the source page was updated from it, retrieved 2026-12-26.
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists at the start of pages and sections are omitted; definition lists are written as a table under Options / Props (the term in the first column, its definition in the second); tabbed sections are written as sub-sections or italic labels named after the tabs; callouts are written as GitHub alerts; list markers `+` are written as `-`; the wording is unchanged.
- Distinction: this page describes Amazon Cognito user pools as an AWS service. For a TypeScript authentication library see the `better-auth` skill, for Supabase Auth the `supabase` skill, and for Google Cloud Identity Platform the `gcp-security` skill.
- Distinction: AWS Lambda itself is covered by the `aws-lambda` skill; this page covers only how Amazon Cognito uses it.
- Adapted (not in the official docs): in the implicit grant example, the path `/authorize` is changed to `/oauth2/authorize`; basis: the same page (https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html, retrieved 2026-12-24) states "When you navigate to the `/oauth2/authorize` endpoint with your custom parameters", and https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html (retrieved 2026-12-11) states "The `/oauth2/authorize` endpoint is a redirection endpoint that supports two redirect destinations."
- Corrected from the official docs: the source says "redirects you to the `/oauth2/login` endpoint"; https://docs.aws.amazon.com/cognito/latest/developerguide/login-endpoint.html (retrieved 2026-12-11) shows the login endpoint as "The managed login sign-in endpoint: `/login`".
- Omitted: the last sentence of the "TLS version" paragraph ("Because Amazon Cognito manages the configuration of your domain services, you can't modify the TLS requirements of your user pool domain."), because `SecurityPolicy` of https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CustomDomainConfigType.html (retrieved 2026-12-11) "Defines the minimum TLS version and cipher suites that Amazon CloudFront supports when communicating with clients" for a custom domain.

## Related

- [README](./README.md)
- [Configuring a user pool domain](./cognito-user-pools-assign-domain.md)
- [Using the Amazon Cognito prefix domain for managed login](./cognito-user-pools-assign-domain-prefix.md)
- [Using your own domain for managed login](./cognito-user-pools-add-custom-domain.md)
- [Apply branding to managed login pages](./managed-login-branding.md)
- [The branding editor and customizing managed login](./managed-login-brandingeditor.md)
