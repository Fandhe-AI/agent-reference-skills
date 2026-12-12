---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/developer-authenticated-identities.html
---

# Developer-authenticated identities

## Signature / Usage

Amazon Cognito supports developer-authenticated identities, in addition to web identity federation through [Setting up Facebook as an identity pools IdP](https://docs.aws.amazon.com/cognito/latest/developerguide/facebook.html), [Setting up Google as an identity pool IdP](https://docs.aws.amazon.com/cognito/latest/developerguide/google.html), [Setting up Login with Amazon as an identity pools IdP](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon.html), and [Setting up Sign in with Apple as an identity pool IdP](https://docs.aws.amazon.com/cognito/latest/developerguide/apple.html). With developer-authenticated identities, you can register and authenticate users through your own existing authentication process, while still using Amazon Cognito to synchronize user data and access AWS resources. Using developer-authenticated identities involves interaction between the end user device, your back end for authentication, and Amazon Cognito. For more details, see [Understanding Amazon Cognito Authentication Part 2: Developer Authenticated Identities](https://aws.amazon.com/blogs/mobile/understanding-amazon-cognito-authentication-part-2-developer-authenticated-identities/) in the AWS blog.

### Understanding the authentication flow

The [GetOpenIdTokenForDeveloperIdentity](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_GetOpenIdTokenForDeveloperIdentity.html) API operation can initiate developer authentication for both enhanced and basic authentication. This API authenticates a request with administrative credentials. The `Logins` map is an identity pool developer provider name like `login.mydevprovider` paired with a custom identifier.

Example:

```
"Logins": {
        "login.mydevprovider": "my developer identifier"
    }
```

**Enhanced authentication**

Call the [GetCredentialsForIdentity](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_GetCredentialsForIdentity.html) API operation with a `Logins` map where the key is the issuer of the token returned by `GetOpenIdTokenForDeveloperIdentity`, and the value is the token itself.

The issuer (and therefore the required logins key) depends on the Region of your identity pool. See [Token issuer by Region](https://docs.aws.amazon.com/cognito/latest/developerguide/developer-authenticated-identities.html#token-issuer-by-region) for the complete list of Regions and their token issuers.

Example for an identity pool in a Region that uses the global issuer:

```
"Logins": {
        "cognito-identity.amazonaws.com": "eyJra12345EXAMPLE"
    }
```

Example for an identity pool in a newer Region (such as eu-south-2):

```
"Logins": {
        "cognito-identity.eu-south-2.amazonaws.com": "eyJra12345EXAMPLE"
    }
```

> [!IMPORTANT]
> The logins map key must exactly match the `iss` (issuer) claim in the token. If they do not match, `GetCredentialsForIdentity` returns: `NotAuthorizedException: Invalid login token. Issuer doesn't match providerName`

> [!TIP]
> To determine the correct logins key programmatically, decode the token (a JWT) and read the `iss` claim value. Use that value as the logins map key.

`GetCredentialsForIdentity` with developer-authenticated identities returns temporary credentials for the default authenticated role of the identity pool.

**Basic authentication**

Call the [AssumeRoleWithWebIdentity](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithWebIdentity.html) API operation and request the `RoleArn` of any IAM role that has an appropriate [trust relationship defined](https://docs.aws.amazon.com/cognito/latest/developerguide/iam-roles.html#role-trust-and-permissions). Set the value of `WebIdentityToken` to the token obtained from `GetOpenIdTokenForDeveloperIdentity`.

For information on the developer-authenticated identities authflow and how they differ from external-provider identities, see [Identity pools authentication flow](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flow.html).

### Define a developer provider name and associate it with an identity pool

To use developer-authenticated identities, you'll need an identity pool associated with your developer provider. To do so, follow these steps:

**To add a custom developer provider**

1. Choose **Identity pools** from the [Amazon Cognito console](https://console.aws.amazon.com/cognito/home). Select an identity pool.

1. Choose the **User access** tab.

1. Select **Add identity provider**.

1. Choose **Custom developer provider**.

1. Enter a **Developer provider name**. You can't change or delete your developer provider after you add it.

1. Select **Save changes**.

Note: Once the provider name has been set, it cannot be changed.

### Implement an identity provider

#### JavaScript

Once you obtain an identity ID and session token from your back end, you will pass them to the `fromCognitoIdentity` provider from `@aws-sdk/credential-providers`. The logins key must match the token's `iss` claim. For identity pools in Regions that use the global issuer, use `cognito-identity.amazonaws.com`. For identity pools in other Regions, use `cognito-identity.{{region}}.amazonaws.com`. For more information, see [Regional token issuer format](https://docs.aws.amazon.com/cognito/latest/developerguide/developer-authenticated-identities.html#regional-token-issuer-format).

```javascript
import { fromCognitoIdentity } from "@aws-sdk/credential-providers";

const token = 'TOKEN_RETURNED_FROM_YOUR_PROVIDER';
const region = 'IDENTITY_POOL_REGION';

// Extract the issuer from the token
const payload = token.split('.')[1];
const claims = JSON.parse(Buffer.from(payload, 'base64url').toString());
const providerName = claims.iss;

// Your backend already established the identity, so use fromCognitoIdentity
// (which calls GetCredentialsForIdentity directly for the identity ID you pass)
// rather than fromCognitoIdentityPool (which would call GetId and resolve a new identity).
const credentials = fromCognitoIdentity({
   identityId: 'IDENTITY_ID_RETURNED_FROM_YOUR_PROVIDER',
   logins: {
      [providerName]: token
   },
   clientConfig: { region }
});

// Attach the provider to each service client that needs credentials.
const client = new SomeServiceClient({ region, credentials });
```

### Getting a token (server side)

You obtain a token by calling [GetOpenIdTokenForDeveloperIdentity](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_GetOpenIdTokenForDeveloperIdentity.html). This API must be invoked from your back end using AWS developer credentials. It must not be invoked from the client SDK. The API receives the Cognito identity pool ID; a logins map containing your identity provider name as the key and identifier as the value; and optionally a Cognito identity ID (for example, you are making an unauthenticated user authenticated). The identifier can be the username of your user, an email address, or a numerical value. The API responds to your call with a unique Cognito ID for your user and an OpenID Connect token for the end user.

A few things to keep in mind about the token returned by `GetOpenIdTokenForDeveloperIdentity`:
- You can specify a custom expiration time for the token so you can cache it. If you don't provide any custom expiration time, the token is valid for 15 minutes.
- The maximum token duration that you can set is 24 hours.
- Be mindful of the security implications of increasing the token duration. If an attacker obtains this token, they can exchange it for AWS credentials for the end user for the token duration.

Following the preceding steps, you should be able to integrate developer-authenticated identities in your app. If you have any issues or questions, post in our [forums](https://forums.aws.amazon.com/forum.jspa?forumID=173).

### Regional token issuer format

The OpenID Connect token returned by `GetOpenIdTokenForDeveloperIdentity` contains an `iss` (issuer) claim. The format of this claim depends on the AWS Region of the identity pool.

When you call `GetCredentialsForIdentity` (enhanced flow), the logins map key **must exactly match** the token's `iss` claim.

#### Token issuer by Region

The token issuer value depends on the Region of your identity pool.
- **Regions that use the global issuer** (us-east-1, us-east-2, us-west-1, us-west-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-southeast-1, ap-southeast-2, ca-central-1, eu-central-1, eu-north-1, eu-west-1, eu-west-2, eu-west-3, sa-east-1): `cognito-identity.amazonaws.com`
- **The China Regions** (cn-north-1): `cognito-identity.cn-north-1.amazonaws.com.cn`
- **All remaining commercial AWS Regions**: `cognito-identity.{{region}}.amazonaws.com`

#### Determining the logins key programmatically

Rather than hardcoding the logins key, you can extract it from the token:

**Python**

```python
import base64, json

payload = token.split('.')[1]
# Add padding if needed
payload += '=' * (4 - len(payload) % 4)
claims = json.loads(base64.urlsafe_b64decode(payload))
issuer = claims['iss']
# Use 'issuer' as the logins map key
```

**JavaScript**

```javascript
const payload = token.split('.')[1];
const claims = JSON.parse(Buffer.from(payload, 'base64url').toString());
const issuer = claims.iss;
// Use 'issuer' as the logins map key
```

#### Migration considerations

If you are migrating an identity pool to a Region that uses a regionalized issuer, be aware of the following:

1. Clients that hardcode `cognito-identity.amazonaws.com` as the logins key will fail against the new Region's identity pool.

1. Client code must be updated to use the regionalized issuer (`cognito-identity.{{new-region}}.amazonaws.com`), or to dynamically read the `iss` claim from the token (recommended).

1. Older versions of the AWS Mobile SDKs hardcode the global issuer. This includes the AWS SDK for Android 2.x and earlier, and the AWS SDK for iOS 2.x and earlier. If your identity pool uses a regionalized issuer, upgrade to a current SDK version.

### Connect to an existing social identity

All linking of providers when you are using developer-authenticated identities must be done from your back end. To connect a custom identity to a user's social identity (Login with Amazon, Sign in with Apple, Facebook, or Google), add the identity provider token to the logins map when you call [GetOpenIdTokenForDeveloperIdentity](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_GetOpenIdTokenForDeveloperIdentity.html). To make this possible, when you call your back end from your client SDK to authenticate your end user, additionally pass the end user's social provider token.

For example, if you are trying to link a custom identity to Facebook, you would add the Facebook token in addition to your identity provider identifier to the logins map when you call `GetOpenIdTokenForDeveloperIdentity`.

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/developer-authenticated-identities.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/developer-authenticated-identities.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; callouts are written as GitHub alerts; list markers `+` are written as `-`; links to anchors on the same page are written as absolute URLs; the wording is unchanged.
- Dropped languages: Android, Unity, iOS - objective-C, iOS - swift, Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Omitted: the sections "Updating the logins map (Android and iOS only)" and "Supporting transition between providers", because their content is Android, iOS and Unity code and the text that explains it; the sentence "The following Java snippet shows how to initialize an Amazon Cognito client and retrieve a token for a developer-authenticated identity." and the Java snippet it introduces, the Java example of "Determining the logins key programmatically" (Python and JavaScript are kept), and the Java-syntax `logins.put(...)` example of "Connect to an existing social identity".
- Distinction: this page describes Amazon Cognito identity pools, which exchange user identities for temporary AWS credentials. For IAM roles and policies and AWS STS see the `aws-iam` skill.

## Related

- [README](./README.md)
- [Identity pools authentication flow](./authentication-flow.md)
- [Switching unauthenticated users to authenticated users](./switching-identities.md)
