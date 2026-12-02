---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/loading-browser-credentials-cognito.html
---

# Use Amazon Cognito Identity to authenticate users

## Signature / Usage

The recommended way to obtain AWS credentials for your browser scripts is to use the Amazon Cognito Identity credentials client `CognitoIdentityClient`. Amazon Cognito enables authentication of users through third-party identity providers.

To use Amazon Cognito Identity, you must first create an identity pool in the Amazon Cognito console. An identity pool represents the group of identities that your application provides to your users. The identities given to users uniquely identify each user account. Amazon Cognito identities are not credentials. They are exchanged for credentials using web identity federation support in AWS Security Token Service (AWS STS).

Amazon Cognito helps you manage the abstraction of identities across multiple identity providers. The identity that is loaded is then exchanged for credentials in AWS STS.

### Configure the Amazon Cognito Identity credentials object

If you have not yet created one, create an identity pool to use with your browser scripts in the [Amazon Cognito console](https://console.aws.amazon.com/cognito) before you configure your Amazon Cognito client. Create and associate both authenticated and unauthenticated IAM roles for your identity pool. For more information, see [Tutorial: Creating an identity pool](https://docs.aws.amazon.com/cognito/latest/developerguide/tutorial-create-identity-pool.html) in the *Amazon Cognito Developer Guide*.

Unauthenticated users don't have their identity verified, making this role appropriate for guest users of your app or in cases when it doesn't matter if users have their identities verified. Authenticated users log in to your application through a third-party identity provider that verifies their identities. Make sure you scope the permissions of resources appropriately so you don't grant access to them from unauthenticated users.

After you configure an identity pool, use the `fromCognitoIdentityPool` method from the `@aws-sdk/credential-providers` to retrieve the credentials from the identity pool. In the following example of creating an Amazon S3 client, replace {{AWS\_REGION}} with the region and {{IDENTITY\_POOL\_ID}} with the identity pool ID.

```javascript
// Import required AWS SDK clients and command for Node.js
import {S3Client} from "@aws-sdk/client-s3";
import {fromCognitoIdentityPool} from "@aws-sdk/credential-providers";

const REGION = {{AWS_REGION}};

const s3Client = new S3Client({
  region: REGION,
  credentials: fromCognitoIdentityPool({
    clientConfig: { region: REGION }, // Configure the underlying CognitoIdentityClient.
    identityPoolId: '{{IDENTITY_POOL_ID}}',
    logins: {
            // Optional tokens, used for authenticated login.
        },
  })
});
```

The optional `logins` property is a map of identity provider names to the identity tokens for those providers. How you get the token from your identity provider depends on the provider you use. For example, if you are using an Amazon Cognito user pool as your authentication provider, you could use a method similar to the one below.

Adapted (not in the official docs): the official example assigned `window.getToken` after calling `getToken()`, which fails with a `ReferenceError`; `getToken` is now a function declaration placed before the call, and the client is built with `region`, `identityPoolId` and `logins`.

```javascript
// Strips the token ID from the URL after authentication.
function getToken() {
  var idtoken = window.location.href;
  var idtoken1 = idtoken.split("=")[1];
  var idtoken2 = idtoken1.split("&")[0];
  var idtoken3 = idtoken2.split("&")[0];
  return idtoken3;
}

// Get the Amazon Cognito ID token for the user.
let idToken = getToken();
let COGNITO_ID = "COGNITO_ID"; // 'COGNITO_ID' has the format 'cognito-idp.{{REGION}}.amazonaws.com/{{COGNITO_USER_POOL_ID}}'
let loginData = {
  [COGNITO_ID]: idToken,
};
const s3Client = new S3Client({
  region: REGION,
  credentials: fromCognitoIdentityPool({
    clientConfig: { region: REGION }, // Configure the underlying CognitoIdentityClient.
    identityPoolId: '{{IDENTITY_POOL_ID}}',
    logins: loginData
  })
});
```

### Switch Unauthenticated Users to Authenticated Users

Amazon Cognito supports both authenticated and unauthenticated users. Unauthenticated users receive access to your resources even if they aren't logged in with any of your identity providers. This degree of access is useful to display content to users prior to logging in. Each unauthenticated user has a unique identity in Amazon Cognito even though they have not been individually logged in and authenticated.

#### Initially Unauthenticated User

Users typically start with the unauthenticated role, for which you set the credentials property of your configuration object without a `logins` property. In this case, your default credentials might look like the following:

```javascript
// Import the required AWS SDK for JavaScript v3 modules.
import {fromCognitoIdentityPool} from "@aws-sdk/credential-providers";
// Set the default credentials.
const creds = fromCognitoIdentityPool({
  identityPoolId: '{{IDENTITY_POOL_ID}}',
  clientConfig: { region: {{REGION}} } // Configure the underlying CognitoIdentityClient.
});
```

#### Switch to Authenticated User

When an unauthenticated user logs in to an identity provider and you have a token, you can switch the user from unauthenticated to authenticated by calling a custom function that creates a new credentials provider with the `logins` token.

Adapted (not in the official docs): the official example mutated `creds.params.Logins` and `creds.expired`, which are AWS SDK for JavaScript v2 properties that the v3 provider does not have. In v3, create a new `fromCognitoIdentityPool` provider with `logins` and use it for new clients.

```javascript
// Called when an identity provider has a token for a logged in user
function userLoggedIn(providerName, token) {
  return fromCognitoIdentityPool({
    identityPoolId: '{{IDENTITY_POOL_ID}}',
    clientConfig: { region: {{REGION}} }, // Configure the underlying CognitoIdentityClient.
    logins: { [providerName]: token },
  });
}

// Use the returned provider for clients created after login.
const s3Client = new S3Client({
  region: {{REGION}},
  credentials: userLoggedIn(providerName, token),
});
```

### Set credentials in a web browser

There are several ways to supply your credentials to the SDK from browser scripts. Some of these are more secure and others afford greater convenience while developing a script.

 Here are the ways you can supply your credentials, in order of recommendation:

1. Using Amazon Cognito Identity to authenticate users and supply credentials

1. Using web federated identity

> [!WARNING]
> We do not recommend hard coding your AWS credentials in your scripts. Hard coding credentials poses a risk of exposing your access key ID and secret access key.

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/loading-browser-credentials-cognito.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/loading-browser-credentials-cognito.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- Adapted from the official docs: the `getToken` example defines the function before calling it (the official example assigned `window.getToken` after the call).
- Adapted from the official docs: the official "Switch to Authenticated User" example used the v2 `creds.params.Logins` / `creds.expired` properties; it now builds a new `fromCognitoIdentityPool` provider with `logins`.
- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/setting-credentials-browser.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/setting-credentials-browser.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10): merged as "Set credentials in a web browser" (decision 2026-12-02).

## Related

- [configure-the-sdk-for-javascript](./README.md)
- [Set credentials in Node.js](./setting-credentials-node.md)
- [Node.js considerations](./node-js-considerations.md)
