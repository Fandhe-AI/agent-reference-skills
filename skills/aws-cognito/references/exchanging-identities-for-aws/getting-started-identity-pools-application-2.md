---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-identity-pools-application.html
---

# Example application for identity pools (part 2 of 2)

## Signature / Usage

### OpenID Connect (OIDC) authentication

#### OIDC authentication with basic flow

This section shows how you can use an OIDC identity provider to sign in a user and, using the basic flow, exchange the OIDC token in an Amazon Cognito identity pool for temporary AWS credentials to call AWS services.

**Use OIDC sign-in with the identity pool basic flow**

1. In the demo application, navigate to **Interactive demo** section

1. Choose the **Authenticated access** tab.

1. Choose the **Basic flow** tab.

1. Choose **Sign in with OIDC provider**

1. Complete sign-in with your enterprise credentials.

1. The OIDC provider redirects back to the app with an authorization code

1. The application sends the OIDC token to your identity pool and retrieves temporary AWS credentials.

1. The app displays the **Results** panel in web interface

   After successful authentication, you will see the web interface displaying the **Results** panel, and you have two options to explore them:

   1. **View credentials only** button: Choose this button if you want to directly see temporary AWS credentials generated without the API flow details.

      ```json
      {
        "IdentityId": "us-east-1:a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "Credentials": {
          "AccessKeyId": "AKIAIOSFODNN7EXAMPLE",
          "SecretAccessKey": "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY",
          "SessionToken": "IQoJb3JpZ2luX2VjEEXAMPLE......",
          "Expiration": "2025-08-12T13:36:17-07:00"
        }
      }
      ```

   1. **View detailed API flow** button: Choose this button if you want to see the step-by-step API requests.
      - The app signs in the user with an OIDC IdP and obtains the ID token. Identity pools accept OIDC tokens from enterprise providers:

        <table>
        <thead>
          <tr><th>Identity provider</th><th>Cognito provider key</th><th>Purpose</th></tr>
        </thead>
        <tbody>
          <tr><td>OIDC Provider</td><td><code>example-provider.com/oauth2/default</code></td><td>OIDC ID tokens from enterprise IdPs</td></tr>
        </tbody>
        </table>

        After successful authentication with the OIDC provider, your app receives an OAuth 2.0 response containing the tokens:

        ```json
        {
          "token_type": "Bearer",
          "expires_in": 3600,
          "access_token": "eyJraWQiOiJFWAMPLE......",
          "scope": "openid email profile",
          "id_token": "eyJraWQiOiJFWAMPLE......"
        }
        ```
      - `GetId()` API request with your identity pool ID and a `Logins`map containing your OIDC provider token

        ```json
        POST GetId
        {
          "IdentityPoolId": "us-east-1:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
          "Logins": {
            "example-provider.com/oauth2/default": "eyJraWQiOiJFWAMPLE......"
          }
        }
        ```

        Response:

        ```json
        {
          "IdentityId": "us-east-1:a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
        }
        ```
      - `GetOpenIdToken()` with the returned IdentityID and the same `Logins`map

        ```json
        POST GetOpenIdToken
        {
          "IdentityId": "us-east-1:a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
          "Logins": {
            "example-provider.com/oauth2/default": "eyJraWQiOiJFWAMPLE......"
          }
        }
        ```

        Response:

        ```json
        {
          "IdentityId": "us-east-1:a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
          "Token": "eyJraWQiOiJFWAMPLE......"
        }
        ```
      - `AssumeRoleWithWebIdentity()` with the OpenID token

        Adapted (not in the official docs): added the `RoleSessionName` parameter, with the value from this page's user pool basic flow example.

        ```json
        POST AssumeRoleWithWebIdentity
        {
          "RoleArn": "arn:aws:iam::111122223333:role/Cognito_IdentityPoolAuth_Role",
          "WebIdentityToken": "eyJraWQiOiJFWAMPLE......",
          "RoleSessionName": "CognitoIdentityCredentials"
        }
        ```

        Response:

        ```json
        {
          "Credentials": {
            "AccessKeyId": "AKIAIOSFODNN7EXAMPLE",
            "SecretAccessKey": "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY",
            "SessionToken": "FwoGZXIvYXdzEEXAMPLE......",
            "Expiration": "2025-08-12T14:36:17-07:00"
          }
        }
        ```

**What happened**: Amazon Cognito validated the OIDC token against the configured provider and returned an OpenID token. The application called AWS STS directly to assume the appropriate IAM role and received short-lived credentials.

#### Understand OIDC authentication
- Standards-based: OIDC is built on OAuth 2.0 and provides standardized identity information.
- Token validation: ID tokens can be validated for authenticity.
- Claims-based access: OIDC claims can be used for role mapping and access control.
- Enterprise integration: Works with popular enterprise identity providers.

### Next steps

Now that you’ve set up and explored the demo application, you can:
- Configure additional identity providers you haven’t tested yet
- Experiment with both enhanced and basic authentication to understand their differences
- Customize the demo for your own use case
- Integrate Amazon Cognito Identity Pools into your own applications.

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-identity-pools-application.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-identity-pools-application.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Part 2 of 2 of https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-identity-pools-application.html: lines 1169-1311 of the Markdown twin.
- Mechanical change: heading levels are shifted under the template sections; tabs are written as sub-headings; list markers `+` are written as `-`; the wording is unchanged.
- Adapted (not in the official docs): the `AssumeRoleWithWebIdentity` request of "OIDC authentication with basic flow" adds `"RoleSessionName": "CognitoIdentityCredentials"`, as the request of "User pool authentication with basic flow" on the same page (part 1) does; basis: https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithWebIdentity.html (retrieved 2026-12-12) states "AWS STS returns ValidationError when the request omits the RoleSessionName parameter and the token carries no role_session_name claim, or when the two disagree."
- Omitted: the step "The application exchanges the authorization code with your user pool for JSON web tokens." (the same section states that "After successful authentication with the OIDC provider, your app receives an OAuth 2.0 response containing the tokens", and the `GetId` request uses the provider key `example-provider.com/oauth2/default`).
- Distinction: this page describes Amazon Cognito identity pools, which exchange user identities for temporary AWS credentials. For IAM roles and policies and AWS STS see the `aws-iam` skill.

## Related

- [README](./README.md)
- [Example application for identity pools (part 1 of 2)](./getting-started-identity-pools-application-1.md)
