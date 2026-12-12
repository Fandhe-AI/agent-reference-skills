---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/google.html
---

# Setting up Google as an identity pool IdP

## Signature / Usage

Amazon Cognito identity pools work with Google to provide federated authentication for your mobile application users. This section explains how to register and set up your application with Google as an IdP.

### JavaScript

> [!NOTE]
> If your app uses Google and is available on multiple mobile platforms, you should configure Google as an [OpenID Connect Provider](https://docs.aws.amazon.com/cognito/latest/developerguide/open-id.html). Add all created client IDs as additional audience values for better integration. To learn more about Google's cross-client identity model, see [Cross-client Identity](https://developers.google.com/accounts/docs/CrossClientAuth).

**Setting up Google**

To enable Google Sign-in for a JavaScript web app, create a Google Developers console project for your application.

1. Go to the [Google Developers console](https://console.developers.google.com/) and create a new project.

1. Choose **APIs & Services**, then **OAuth consent screen**. Customize the information that Google shows to your users when Google asks their consent to share their profile data with your app.

1. Choose **Credentials**, then **Create credentials**. Choose **OAuth client ID**. Select **Web application** as the **Application type**. Create a separate client ID for each platform where you develop your app.

1. From **Credentials**, choose **Manage service accounts**. Choose **Create service account**. Enter your service account details, and choose **Create and continue**.

1. Grant the service account access to your project. Grant users access to the service account as your app requires.

1. Choose your new service account, choose the **Keys** tab, and **Add key**. Create and download a new JSON key.

For more information about how to use the Google Developers console, see [Creating and managing projects](https://cloud.google.com/resource-manager/docs/creating-managing-projects) in the Google Cloud documentation.

For more information about how to integrate Google into your web app, see [Sign in With Google](https://developers.google.com/identity/gsi/web/guides/overview) in the Google Identity documentation.

**Configure the External Provider in the Amazon Cognito Console**

**To add a Google identity provider (IdP)**

1. Choose **Identity pools** from the [Amazon Cognito console](https://console.aws.amazon.com/cognito/home). Select an identity pool.

1. Choose the **User access** tab.

1. Select **Add identity provider**.

1. Choose **Google**.

1. Enter the **Client ID** of the OAuth project you created at [Google Cloud Platform](https://console.cloud.google.com/). For more information, see [Setting up OAuth 2.0](https://support.google.com/cloud/answer/6158849) in *Google Cloud Platform Console Help*.

1. To set the role that Amazon Cognito requests when it issues credentials to users who have authenticated with this provider, configure **Role settings**.

   1. You can assign users from that IdP the **Default role** that you set up when you configured your **Authenticated role**, or you can **Choose role with rules**.

      1. If you chose **Choose role with rules**, enter the source **Claim** from your user's authentication, the **Operator** that you want to compare the claim by, the **Value** that causes a match to this role choice, and the **Role** that you want to assign when the **Role assignment** matches. Select **Add another** to create an additional rule based on a different condition.

      1. Choose a **Role resolution**. When your user's claims don't match your rules, you can deny credentials or issue credentials for your **Authenticated role**.

1. To change the principal tags that Amazon Cognito assigns when it issues credentials to users who have authenticated with this provider, configure **Attributes for access control**.

   1. To apply no principal tags, choose **Inactive**.

   1. To apply principal tags based on `sub` and `aud` claims, choose **Use default mappings**.

   1. To create your own custom schema of attributes to principal tags, choose **Use custom mappings**. Then enter a **Tag key** that you want to source from each **Claim** that you want to represent in a tag.

1. Select **Save changes**.

**Use Google**

To enable login with Google in your application, follow the [Google documentation for Web](https://developers.google.com/identity/gsi/web/guides/overview).

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/getting-credentials.html

```javascript
import { S3Client } from "@aws-sdk/client-s3";
import { fromCognitoIdentityPool } from "@aws-sdk/credential-providers";

// Set the region where your identity pool exists (for example, us-east-1 or eu-west-1)
const region = "REGION";

// Attach the credentials provider to your service client
const client = new S3Client({
  region,
  credentials: fromCognitoIdentityPool({
    identityPoolId: "IDENTITY_POOL_ID",
    logins: { // optional tokens, used for authenticated login
      "graph.facebook.com": "FBTOKEN",
      "www.amazon.com": "AMAZONTOKEN",
      "accounts.google.com": "GOOGLETOKEN",
      "appleid.apple.com": "APPLETOKEN"
    },
    clientConfig: { region },
  }),
});

// Credentials are resolved lazily when the client first makes a request.
// To inspect them directly, call the provider and await the result
// (from inside an async function):
const credentials = await client.config.credentials();
const { accessKeyId, secretAccessKey, sessionToken } = credentials;
```

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/google.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/google.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Mechanical change: heading levels are shifted under the template sections; callouts are written as GitHub alerts; the wording is unchanged.
- Dropped languages: Android, iOS - Objective-C, iOS - Swift (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/getting-credentials.html (retrieved 2026-12-11): the `fromCognitoIdentityPool` example of that page passes a Google token under the `accounts.google.com` key of the `logins` map, the identity pool setting that this page configures.
- Omitted: the sentence "Successful authentication results in a response object that contains an `id_token` that Amazon Cognito uses to authenticate the user and generate a unique identifier:" and its JavaScript example, which reads `authResult['status']['signed_in']` and `authResult['id_token']` (the Google Identity Services library that the page links to passes a different object: https://developers.google.com/identity/gsi/web/reference/js-reference (retrieved 2026-12-12) states "When your callback function is invoked, a CredentialResponse object is passed as the parameter." and lists its field `credential` as "The encoded JWT ID token that Google issues.").
- Distinction: this page describes Amazon Cognito identity pools, which exchange user identities for temporary AWS credentials. For IAM roles and policies and AWS STS see the `aws-iam` skill.

## Related

- [README](./README.md)
- [Getting credentials](./getting-credentials.md)
- [Identity pools authentication flow](./authentication-flow.md)
