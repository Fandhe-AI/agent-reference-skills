---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html
---

# Troubleshoot Amazon Cognito

## Signature / Usage

This chapter provides solutions to common problems you might encounter while working with Amazon Cognito. Amazon Cognito implementations can face various challenges across authentication flows, user pool configurations, and identity federation setups. Whether you're developing a new application or maintaining an existing one, this troubleshooting guide helps you identify and resolve common issues quickly.

To use this page, find your error message or symptom in the following index and choose the linked section. Each entry describes the problem, its likely causes, and a solution. The entries are grouped by the area of Amazon Cognito where the problem occurs, such as sign-in, tokens, or federation.

| Error message or symptom | Section | 
| --- | --- | 
| Invalid refresh token during token refresh | [`Invalid refresh token` error](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_invalid_refresh_token) | 
| NotAuthorizedException: Incorrect username or password. | [`Incorrect username or password.`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_incorrect_username_password) | 
| InvalidParameterException: auth flow not enabled for this client | [`USER_PASSWORD_AUTH flow not enabled for this client`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_auth_flow_not_enabled) | 
| UserNotConfirmedException: User is not confirmed. | [`User is not confirmed.`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_user_not_confirmed) | 
| NEW\_PASSWORD\_REQUIRED challenge for a new user | [`NEW_PASSWORD_REQUIRED` challenge and `FORCE_CHANGE_PASSWORD` status](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_new_password_required) | 
| InvalidParameterException: Invalid attributes given, {{attribute\_name}} is missing | [`NEW_PASSWORD_REQUIRED` challenge and `FORCE_CHANGE_PASSWORD` status](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_new_password_required) | 
| NotAuthorizedException: Invalid session for the user, session can only be used once. | [`NEW_PASSWORD_REQUIRED` challenge and `FORCE_CHANGE_PASSWORD` status](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_new_password_required) | 
| NotAuthorizedException: Invalid session for the user, session is expired. | [`NEW_PASSWORD_REQUIRED` challenge and `FORCE_CHANGE_PASSWORD` status](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_new_password_required) | 
| LimitExceededException: Attempt limit exceeded, please try after some time. | [`Attempt limit exceeded, please try after some time.`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_attempt_limit_exceeded) | 
| NotAuthorizedException: SECRET\_HASH was not received | [`Client {{client-id}} is configured with secret but SECRET_HASH was not received`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_secret_hash_missing) | 
| NotAuthorizedException: Unable to verify secret hash | [`Unable to verify secret hash for client {{client-id}}`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_secret_hash_mismatch) | 
| InvalidParameterException: not configured for secret but secret hash was received | [`App client {{client-id}} is not configured for secret but secret hash was received`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_secret_hash_not_configured) | 
| redirect\_mismatch at the authorization endpoint | [`redirect_mismatch` at the authorization endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_oauth_redirect_mismatch) | 
| invalid\_grant at the token endpoint | [`invalid_grant` at the token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_oauth_invalid_grant) | 
| invalid\_request with Proof Key for Code Exchange (PKCE) at the token endpoint | [`invalid_request` with PKCE at the token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_oauth_invalid_request_pkce) | 
| invalid\_client or unauthorized\_client at the token endpoint | [`invalid_client` and `unauthorized_client` at the token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_oauth_invalid_client) | 
| CORS error calling the token endpoint from a browser | [CORS error calling the token endpoint from a browser](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_oauth_cors) | 
| JWT signature or claim validation fails | [JWT signature or claim validation fails](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_jwt_validation) | 
| NotAuthorizedException: Access Token does not have required scopes | [`Access Token does not have required scopes`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_token_missing_scopes) | 
| 401 Unauthorized from an API Gateway user pool authorizer | [`401 Unauthorized` from an API Gateway user pool authorizer](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_apigw_401) | 
| Managed login users can't select an MFA factor | [Managed login users can't select an MFA factor](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_mfa_factor_selection) | 
| Passwordless and passkey users can't use MFA | [Passwordless and passkey users can't use MFA](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_passwordless_mfa) | 
| Password reset code not received by email or SMS | [Not able to receive password reset code through email or SMS](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_password_reset_delivery) | 
| Could not reset password for the account | [Password reset fails with unverified recovery attributes: `Could not reset password for the account, please contact support or try again`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_password_reset_unverified_recovery) | 
| LimitExceededException: Exceeded daily email limit | [`Exceeded daily email limit for the operation or the account. If a higher limit is required, please configure your user pool to use your own Amazon SES configuration for sending email.`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_daily_email_limit) | 
| UsernameExistsException or AliasExistsException | [`UsernameExistsException` and `AliasExistsException`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_username_exists) | 
| CodeMismatchException or ExpiredCodeException | [`Invalid verification code provided, please try again.` and `Invalid code provided, please request a code again.`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_code_mismatch) | 
| InvalidParameterException: username cannot be of email format | [`Username cannot be of email format, since user pool is configured for email alias.`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_username_email_format) | 
| InvalidParameterException: attribute cannot be updated | [`Invalid user attributes: {{attribute}}: Attribute cannot be updated.`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_immutable_attribute) | 
| InvalidParameterException: Invalid phone number format. | [`Invalid phone number format.`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_invalid_phone_format) | 
| Amazon Cognito console chooses a default configuration | [The Amazon Cognito console chooses a default configuration for a new user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_console_default_config) | 
| InvalidLambdaResponseException or UnexpectedLambdaException | [`InvalidLambdaResponseException` and `UnexpectedLambdaException`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_lambda_timeout_response) | 
| Lambda trigger invocation failed due to error AccessDeniedException. | [`{{trigger name}} invocation failed due to error AccessDeniedException.`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_lambda_access_denied) | 
| Migrate user trigger errors | [Migrate user trigger errors](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_lambda_user_migration) | 
| Invalid user attributes: Required attribute (SAML) | [`Invalid user attributes: Required attribute`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_saml_required_attribute) | 
| SAML Response signature is invalid | [`Invalid SAML response received: SAML Response signature is invalid`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_saml_signature_invalid) | 
| Audience restriction or Application with identifier not found | [`Audience restriction` or `Application with identifier not found`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_saml_audience_restriction) | 
| An error was encountered with the requested page (SAML ACS URL) | [`An error was encountered with the requested page`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_saml_acs_url) | 
| Invalid relayState from identity provider | [`Invalid relayState from identity provider`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_saml_relay_state) | 
| Social or OIDC federation: attributes required: [email] | [`attributes required: [email]` for social and OIDC providers](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_social_oidc_attributes) | 
| Token is not from a supported provider of this identity pool. | [`Token is not from a supported provider of this identity pool.`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_idp_unsupported_provider) | 
| Invalid identity pool configuration. Check assigned IAM roles for this pool. | [`Invalid identity pool configuration. Check assigned IAM roles for this pool.`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_idp_invalid_config) | 
| Unauthenticated access is not supported for this identity pool. | [`Unauthenticated access is not supported for this identity pool.`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_idp_unauth_not_supported) | 
| Custom domain is not a valid subdomain | [`Custom domain is not a valid subdomain`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_custom_domain_subdomain) | 
| Domain already associated with another user pool | [`Domain already associated with another user pool`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_domain_already_associated) | 
| One or more of the CNAMEs that you provided are already associated with a different resource | [`One or more of the CNAMEs that you provided are already associated with a different resource`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_cname_already_associated) | 
| The specified SSL certificate doesn't exist | [`The specified SSL certificate doesn't exist`](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_ssl_certificate_not_exist) | 
| TooManyRequestsException and throttling | [`TooManyRequestsException` and throttling](https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html#troubleshoot_too_many_requests) | 

### Sign-in and authentication

The following errors occur during sign-in and token refresh with Amazon Cognito user pools.

#### `Invalid refresh token` error

You receive this error when you exchange a refresh token for new ID and access tokens with the `InitiateAuth` or `AdminInitiateAuth` API operation.

**Problem**  
The token refresh request fails with an `Invalid refresh token` error.

**Cause**  
- The refresh request uses a different app client ID than the one that generated the refresh token.
- Device tracking is enabled, but the user's device isn't confirmed, or the request doesn't include the device key.
- Device tracking is enabled, but the initial authentication didn't use a flow that supports device tracking (`USER_SRP_AUTH`, `USER_PASSWORD_AUTH`, or `CUSTOM_AUTH`).

**Solution**  
Apply the following steps based on your user pool configuration and API usage:  
- **Use a consistent app client ID:** When you call the `InitiateAuth` or `AdminInitiateAuth` API for token refresh, use the exact same app client ID that was used during the initial authentication that generated the refresh token.
- **Confirm the device:** If you have [device tracking](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html) enabled on your user pool, but the user's device isn't confirmed, call the [ConfirmDevice](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_ConfirmDevice.html) API first. After the user confirms their device, you can exchange the refresh token.
- **Include the device key in the refresh request:** If device tracking is enabled, include the unique device key as an `AuthParameter` when you use the `REFRESH_TOKEN_AUTH` flow:

  ```
  {
    "AuthFlow": "REFRESH_TOKEN_AUTH",
    "AuthParameters": {
      "REFRESH_TOKEN": "example_refresh_token",
      "SECRET_HASH": "example_secret_hash",
      "DEVICE_KEY": "example_device_key"
    }
  }
  ```

  Include `SECRET_HASH` only if your app client has a client secret.
- **Use a supported flow for device tracking:** If you use device tracking, choose an `AuthFlow` of `USER_SRP_AUTH`, `USER_PASSWORD_AUTH`, or `CUSTOM_AUTH` for the initial authentication.

For more information, see [Working with user devices in your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html).

#### `Incorrect username or password.`

A sign-in request returns this error when Amazon Cognito can't authenticate the user with the credentials provided.

**Problem**  
The request returns `NotAuthorizedException` with the message `Incorrect username or password.`

**Cause**  
- The password is wrong.
- The user doesn't exist and the app client has **Prevent user existence errors** enabled. Amazon Cognito returns this same generic message so that it doesn't reveal whether the user exists. The legacy setting instead returns `UserNotFoundException` with `User does not exist.`
- The request uses the wrong app client, or it's missing the `SECRET_HASH` for a client that has a client secret.
- The user's status prevents password sign-in.

**Solution**  
- Verify the password and confirm that the request uses the correct app client.
- Confirm that the user exists and check the user's status with administrative tools.
- Include a valid `SECRET_HASH` if the app client has a client secret.
We recommend that you keep **Prevent user existence errors** enabled. It protects your user pool against user enumeration. To investigate sign-in failures, use AWS CloudTrail and user pool sign-in activity instead of turning it off.

For more information, see [Managing error responses](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-managing-errors.html).

#### `USER_PASSWORD_AUTH flow not enabled for this client`

An authentication request fails because the requested authentication flow isn't enabled on the app client.

**Problem**  
The request returns `InvalidParameterException`. The message varies by flow: `USER_PASSWORD_AUTH flow not enabled for this client` for the client-side password flow, `Auth flow not enabled for this client` for admin flows, or `USER_AUTH flow not enabled for this client` for choice-based authentication.

**Cause**  
The authentication flow in the request isn't in the app client's list of allowed authentication flows.

**Solution**  
Enable the matching flow on the app client: `ALLOW_USER_PASSWORD_AUTH` for `USER_PASSWORD_AUTH`, `ALLOW_ADMIN_USER_PASSWORD_AUTH` for admin password authentication, or `ALLOW_USER_AUTH` for choice-based authentication.  
Password-based flows send the user's password to Amazon Cognito instead of using Secure Remote Password (SRP). We recommend SRP or choice-based authentication where possible, and that you use `ADMIN_USER_PASSWORD_AUTH` only from server-side code.

For more information, see [Authentication with user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication.html).

#### `User is not confirmed.`

A user who signed up but never confirmed their account can't sign in.

**Problem**  
A sign-in request returns `UserNotConfirmedException` with the message `User is not confirmed.`

**Cause**  
The user completed sign-up but never confirmed their account, so their status is `UNCONFIRMED`.

**Solution**  
- Have the user confirm their account. Call `ResendConfirmationCode` to send a new code, then call `ConfirmSignUp` with that code.
- An administrator can confirm the user directly with `AdminConfirmSignUp`.
- A pre sign-up Lambda trigger can automatically confirm users.
Automatic confirmation skips email and phone number verification. We recommend that you auto-confirm users only for trusted or migration scenarios.

For more information, see [Pre sign-up Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-pre-sign-up.html).

#### `NEW_PASSWORD_REQUIRED` challenge and `FORCE_CHANGE_PASSWORD` status

A user that an administrator created with the `AdminCreateUser` API operation must set a new password the first time they sign in.

**Problem**  
During sign-in, Amazon Cognito returns a `NEW_PASSWORD_REQUIRED` challenge and the user can't complete authentication with only their user name and temporary password.

**Cause**  
The user has the `FORCE_CHANGE_PASSWORD` status because an administrator created them with a temporary password. Amazon Cognito requires a permanent password before it issues tokens.

**Solution**  
Respond to the challenge with the [RespondToAuthChallenge](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_RespondToAuthChallenge.html) API operation (or the `AdminRespondToAuthChallenge` variant). In your response:  
- In `ChallengeResponses`, provide `NEW_PASSWORD` and `USERNAME`. Include `SECRET_HASH` if your app client has a client secret.
- Include every attribute that the challenge lists in `requiredAttributes`, each as `userAttributes.{{attribute_name}}`. If one is missing or empty, the request returns `InvalidParameterException` with the message `Invalid attributes given, {{attribute_name}} is missing`.
- You can only set attributes that are mutable and that the app client has write access to.
- Include the `Session` value from the challenge response. The `Session` from the challenge can be used only once and expires. Reusing or sending an expired session returns `NotAuthorizedException` with `Invalid session for the user, session can only be used once.` or `Invalid session for the user, session is expired.` Start sign-in again to get a new session.

For more information, see [Authentication with user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication.html).

#### `Attempt limit exceeded, please try after some time.`

Amazon Cognito temporarily blocks further attempts after repeated failures for a user.

**Problem**  
A request returns `LimitExceededException` with the message `Attempt limit exceeded, please try after some time.`

**Cause**  
Repeated failed password or verification code attempts for the same user cause Amazon Cognito to temporarily block further attempts. This protection defends against brute-force attacks.

**Solution**  
Wait before you retry, and add exponential backoff to your client. Don't automatically resubmit failed credentials, because repeated attempts extend the block. Ask the user to try again later or to reset their password.

### App client secret (`SECRET_HASH`) errors

App clients that have a client secret require a `SECRET_HASH` value in authentication API requests. The following errors occur when the secret hash is missing, incorrect, or sent to a client that has no secret.

Your application calculates the `SECRET_HASH` for the current user, app client, and client secret with the following method:

```
Base64 ( HMAC_SHA256 ( "Client Secret Key", "Username" + "Client Id" ) )
```

For sign-in operations, the `Username` can be the value of any user pool sign-in attribute that the request sent. For the `REFRESH_TOKEN_AUTH` flow, use the `username` claim from the user's access token (the `cognito:username` claim in the ID token) when `username` is a sign-in attribute (even if the user signed in with an email address or phone number alias), and use the user's `sub` claim when `username` isn't a sign-in attribute. To get the client secret, you can:

1. Open the Amazon Cognito console and navigate to your app client from the **App clients** menu. In the **App client information** section, locate **Client secret**. Choose **Show client secret** and your app client secret appears.

1. Generate a [DescribeUserPoolClient](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_DescribeUserPoolClient.html) request. The client secret is included in the response.

Client secrets are for confidential (server-side) clients only. Never put a client secret or the secret hash routine in a browser or mobile app.

#### `Client {{client-id}} is configured with secret but SECRET_HASH was not received`

**Problem**  
An authentication API request returns `NotAuthorizedException` with a message such as `Client {{client-id}} is configured with secret but SECRET_HASH was not received`.

**Cause**  
The app client has a client secret, but the request didn't include a `SECRET_HASH`.

**Solution**  
Compute the secret hash with the formula in this section and include it in the request.

#### `Unable to verify secret hash for client {{client-id}}`

**Problem**  
An authentication API request returns `NotAuthorizedException` with the message `Unable to verify secret hash for client {{client-id}}`.

**Cause**  
The `SECRET_HASH` value is wrong. The calculation used the wrong user name, client ID, or client secret, or the client secret was rotated or deleted.

**Solution**  
- Recompute the secret hash with the exact user name sent in the request, the correct client ID, and the current client secret.
- For the `REFRESH_TOKEN_AUTH` flow, use the `username` claim from the user's access token (the `cognito:username` claim in the ID token) when `username` is a sign-in attribute, and the user's `sub` claim when it isn't, as the user name in the calculation. Do not use the email address or phone number the user signed in with.
- If the client secret was rotated or deleted, get the current secret and recalculate.

#### `App client {{client-id}} is not configured for secret but secret hash was received`

**Problem**  
An authentication API request returns `InvalidParameterException` with the message `App client {{client-id}} is not configured for secret but secret hash was received`.

**Cause**  
The request sent a `SECRET_HASH` to an app client that doesn't have a client secret.

**Solution**  
Remove the `SECRET_HASH` parameter from requests to this app client.

For more information, see [Computing secret hash values](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html#cognito-user-pools-computing-secret-hash).

### OAuth 2.0 and managed login

The following errors come from the Amazon Cognito OAuth 2.0 endpoints that managed login uses.

#### `redirect_mismatch` at the authorization endpoint

**Problem**  
The `/oauth2/authorize` endpoint returns an error with `redirect_mismatch`.

**Cause**  
The `redirect_uri` in the request doesn't exactly match a callback URL that is registered on the app client.

**Solution**  
Register the exact callback URL on the app client and send an identical `redirect_uri`. The URI must be absolute and must not include a fragment (`#`). It must use HTTPS, except that you can use `http://localhost` (and `127.0.0.1` and `[::1]`) for testing.

For more information, see [Authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html) and [Application-specific settings with app clients](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html).

#### `invalid_grant` at the token endpoint

**Problem**  
The `/oauth2/token` endpoint returns `invalid_grant` when it exchanges an authorization code or a refresh token.

**Cause**  
The authorization code was already redeemed or doesn't exist. Authorization codes are single-use and short-lived. The error also occurs when the refresh token was revoked.

**Solution**  
Exchange each authorization code only once, and guard against a double exchange, such as a component that runs twice or a page refresh that replays the callback. If a refresh token was revoked, have the user sign in again.

For more information, see [Token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html).

#### `invalid_request` with PKCE at the token endpoint

**Problem**  
The `/oauth2/token` endpoint returns `invalid_request` when your app client uses Proof Key for Code Exchange (PKCE).

**Cause**  
The token request is missing the `code_verifier` (the `error_description` is `invalid_code_verifier`), or the `code_verifier` doesn't match the `code_challenge` that was sent to `/oauth2/authorize`.

**Solution**  
Send the original `code_verifier` that corresponds to the `code_challenge` from the authorize request, and keep it for the duration of the flow.

For more information, see [Token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html).

#### `invalid_client` and `unauthorized_client` at the token endpoint

**Problem**  
The `/oauth2/token` endpoint returns `invalid_client` or `unauthorized_client`.

**Cause**  
- `invalid_client` means client authentication failed. A client that has a secret must authenticate with an `Authorization: Basic` header or `client_secret_post`, or the client ID is unknown.
- `unauthorized_client` means the grant type isn't enabled on the app client. It also occurs when the `redirect_uri` on the token request doesn't match the one used at `/oauth2/authorize` (the `error_description` is `invalid_redirect`).

**Solution**  
- For confidential clients, send valid client credentials.
- Enable the grant type on the app client.
- Use the same `redirect_uri` in the authorize request and the token request.
Public clients don't have a secret. We recommend that public clients use the authorization code grant with PKCE.

For more information, see [Token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html).

#### CORS error calling the token endpoint from a browser

**Problem**  
Browser calls to the `/oauth2/token` endpoint fail with a cross-origin resource sharing (CORS) error.

**Cause**  
The token endpoint returns `Access-Control-Allow-Origin: *`. It doesn't support custom CORS origin policies, and confidential clients aren't meant to call it from a browser.

**Solution**  
For browser-based apps, use a public client with the authorization code grant and PKCE. For confidential clients, exchange the authorization code for tokens from server-side code.

For more information, see [Token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html).

### Tokens and JWT validation

The following issues occur when your application validates Amazon Cognito tokens or passes them to other services.

#### JWT signature or claim validation fails

**Problem**  
Your application rejects a valid Amazon Cognito JSON Web Token (JWT), or accepts a token that it shouldn't.

**Cause**  
The token's signature, claims, or type weren't validated correctly.

**Solution**  
- Verify the signature against the JSON Web Key Set (JWKS) for your user pool, at `https://cognito-idp.{{Region}}.amazonaws.com/{{userPoolId}}/.well-known/jwks.json`, and select the key whose `kid` matches the token header.
- Check the `iss` claim, the `exp` claim, and the `token_use` claim (`id` for ID tokens, `access` for access tokens).
- ID tokens carry `aud` equal to your app client ID. Access tokens carry `client_id`. An access token that is scoped to an API resource also carries `aud` with the resource.
- We recommend the `aws-jwt-verify` library. Never trust an unverified JWT.

For more information, see [Verifying a JSON Web Token](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-tokens-verifying-a-jwt.html).

#### `Access Token does not have required scopes`

**Problem**  
A self-service user pool operation such as `GetUser`, `UpdateUserAttributes`, or `AssociateSoftwareToken` returns `NotAuthorizedException` with `Access Token does not have required scopes`.

**Cause**  
These operations require the `aws.cognito.signin.user.admin` scope, which is missing from the access token. Tokens from SDK authentication (`InitiateAuth`) include this scope. Tokens from managed login include it when the app client allows the scope and the request asks for it, or when the request omits `scope`, in which case the authorization server uses all scopes associated with the app client. Client credentials tokens never include it.

**Solution**  
Use an access token that carries `aws.cognito.signin.user.admin`. Authenticate with the Amazon Cognito API, or allow the scope on the app client and request it (or omit `scope` so that all of the client's scopes apply) in managed login. We recommend that you allow only the scopes each app client needs.

For more information, see [Scopes, M2M, and APIs with resource servers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html).

#### `401 Unauthorized` from an API Gateway user pool authorizer

**Problem**  
Requests to an Amazon API Gateway API that uses a Amazon Cognito user pool authorizer return `401 Unauthorized`.

**Cause**  
- You sent an access token when the method has no OAuth scopes configured, or an ID token when scopes are configured.
- The token is expired.
- The token came from a user pool that doesn't match the authorizer.
- The token's format or header doesn't match the authorizer's identity source.

**Solution**  
Send the token type the method expects, make sure the token hasn't expired, confirm it was issued by the authorizer's user pool, and match the identity source header. For a detailed walkthrough, see [How do I troubleshoot HTTP 401 Unauthorized errors from an API Gateway API with a Amazon Cognito user pool authorizer?](https://repost.aws/knowledge-center/api-gateway-cognito-401-unauthorized) in the AWS Knowledge Center on the AWS re:Post website.

For more information, see [Understanding user pool JSON web tokens (JWTs)](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-tokens-with-identity-providers.html).

### Multi-factor authentication (MFA)

The following issues affect multi-factor authentication in user pools.

#### Managed login users can't select an MFA factor

**Problem**  
Users can't choose their preferred MFA method when signing in through managed login, or they aren't prompted for the MFA method you expect.

**Cause**  
Amazon Cognito follows specific logic to determine which MFA factors are available to users, based on user pool settings, user attributes, and account recovery configuration. For example, users can't use email MFA if email is configured as their primary account recovery method.

**Solution**  
To override the default MFA factor selection, you can use either of these approaches:  
- For public applications, use [SetUserMFAPreference](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_SetUserMFAPreference.html) with a valid access token to let users set their own MFA preferences.
- For administrator-managed applications, use [AdminSetUserMFAPreference](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_AdminSetUserMFAPreference.html) with AWS credentials to configure user MFA preferences.
With both operations, you can enable or disable SMS, email, and TOTP MFA methods for individual users, and set one method as preferred.

For more information, see [Adding MFA to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-mfa.html).

#### Passwordless and passkey users can't use MFA

**Problem**  
Users who sign in with one-time password (OTP) authentication methods can't add or use multi-factor authentication.

**Cause**  
OTP sign-in flows don't support MFA.

**Solution**  
Passkey authentication with user verification can satisfy MFA requirements. Set `FactorConfiguration` to `MULTI_FACTOR_WITH_USER_VERIFICATION` in your user pool `WebAuthnConfiguration` to allow passkeys to count as multi-factor authentication.

For more information, see [Authentication with user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication.html).

### Email and SMS delivery

The following issues affect the email and SMS messages that Amazon Cognito sends, such as verification and account recovery codes.

#### Not able to receive password reset code through email or SMS

**Problem**  
Users can't receive verification codes during the forgot password workflow through their email or SMS.

**Cause**  
Codes might not be delivered for several reasons, including unverified contact attributes, messaging service limits, sandbox restrictions, or MFA conflicts.

**Solution**  
Follow this checklist to troubleshoot the issue:  
- Check the user's email spam and junk folders.
- Confirm that the user exists in the user pool.
- Verify that the user's status isn't `FORCE_CHANGE_PASSWORD`. If it is, an administrator created the user and Amazon Cognito prompts them to set a password when they sign in with their temporary password.
- Check that the user has a verified email or phone number attribute.
- Check your Amazon Simple Email Service (Amazon SES) message-sending quota.
- For SMS, check your delivery configuration and limits:
  - Confirm that you have moved out of the SMS sandbox. In the sandbox, you can send messages only to verified destination phone numbers.
  - Check your monthly SMS spend limit.
  - Confirm that you have an origination identity, which some destinations require, such as US phone numbers.
  - Confirm the permissions for your SMS path. Amazon Cognito sends SMS messages through AWS End User Messaging SMS, which needs permission for `sms-voice:SendTextMessage`, or through the legacy Amazon SNS path, which needs permission for `sns:Publish`.
- Check whether Amazon SES (if your user pool is configured to **Send email with Amazon SES**) has been moved out of sandbox. In the sandbox, addresses that Amazon SES hasn't verified can't receive messages.
- If the user has an active MFA factor, check that they aren't trying to generate a message to the same factor. For example, users with email MFA active can't send password reset codes by email.

For more information, see [Email settings for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-email.html) and [SMS message settings for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-sms-settings.html).

#### Password reset fails with unverified recovery attributes: `Could not reset password for the account, please contact support or try again`

**Problem**  
Users receive this error when they attempt to reset their password.

**Cause**  
The error occurs when the user's email or phone number attribute is unverified, or when their MFA settings prevent using the configured recovery method.

**Solution**  
Review your user pool's account recovery configuration and the affected user's verification status:  
- **Verify recovery settings:** In your user pool, navigate to **Sign In** > **User Account Recovery**. Ensure **Self service account recovery** is enabled and review your **Recovery message delivery method** setting.
- **Check user attribute verification:** Verify that the user has a verified email address or phone number that matches your recovery method configuration. In the console, go to the user's profile, select **User attributes** > **Edit**, and mark the appropriate attribute as verified.
- **Resolve MFA conflicts:** Users whose preferred MFA method is email can't receive password-reset codes by email, and users with SMS MFA can't receive codes by SMS. Update your **Recovery message delivery method** to provide alternative options such as **SMS if available, otherwise email** or **Email if available, otherwise SMS**.
- **Administrative verification:** Use the API operation [AdminUpdateUserAttributes](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_AdminUpdateUserAttributes.html) to programmatically verify user attributes when console access isn't available.

For more information, see [Passwords, account recovery, and password policies](https://docs.aws.amazon.com/cognito/latest/developerguide/managing-users-passwords.html).

#### `Exceeded daily email limit for the operation or the account. If a higher limit is required, please configure your user pool to use your own Amazon SES configuration for sending email.`

**Problem**  
Email operations return `LimitExceededException` with the message `Exceeded daily email limit for the operation or the account. If a higher limit is required, please configure your user pool to use your own Amazon SES configuration for sending email.`

**Cause**  
Your user pool sends email with the default Amazon Cognito email configuration, which has a limited daily volume.

**Solution**  
Configure your user pool to send email through Amazon SES (the **Send email with Amazon SES**, or `DEVELOPER`, email-sending account) with a verified identity in a supported Region.

For more information, see [Email settings for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-email.html) and [Quotas in Amazon Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html).

### Sign-up, verification codes, and attributes

The following errors occur during sign-up, attribute verification, and attribute updates.

#### `UsernameExistsException` and `AliasExistsException`

**Problem**  
Sign-up or administrative user creation fails because the user name or an alias is already in use. `SignUp` returns `UsernameExistsException` (`User already exists`, `An account with the given email already exists.`, or `An account with the given phone_number already exists.`). `AdminCreateUser` returns `User account already exists`. A request can also return `AliasExistsException`.

**Cause**  
The user name is already taken, or an email address or phone number that is configured as an alias is already associated with another user. With an alias, users can sign in with an email address or phone number in addition to their user name. A username attribute, by contrast, makes the email address or phone number the user name itself.

**Solution**  
- Use a different user name.
- If the alias is already taken, have the user sign in or recover the existing account instead of creating a new one.
`SignUp` returns `UsernameExistsException` for a user name that is already taken even when the app client has **Prevent user existence errors** enabled. We recommend verification-based aliases so that Amazon Cognito doesn't reveal whether an email address or phone number already exists.

For more information, see [Working with user attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html).

#### `Invalid verification code provided, please try again.` and `Invalid code provided, please request a code again.`

**Problem**  
Confirmation or verification fails. `CodeMismatchException` returns `Invalid verification code provided, please try again.` and `ExpiredCodeException` returns `Invalid code provided, please request a code again.` The MFA variant is `Invalid code or auth state for the user.`

**Cause**  
The submitted code doesn't match the latest code that Amazon Cognito sent, or the code expired.

**Solution**  
Request a new code and use the most recent one. Codes have a limited validity period: sign-up confirmation and attribute verification codes are valid for 24 hours, forgot-password (account recovery) codes for 1 hour, and MFA codes for 3–15 minutes.

For more information, see [Quotas in Amazon Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html).

#### `Username cannot be of email format, since user pool is configured for email alias.`

**Problem**  
`SignUp` returns `InvalidParameterException` with `Username cannot be of email format, since user pool is configured for email alias.` The phone number variant is `Username cannot be of phone number format, since user pool is configured for phone number alias.`

**Cause**  
Your user pool uses email (or phone number) as an alias attribute, so the user name can't itself be an email address (or phone number).

**Solution**  
Submit a user name that isn't an email address or phone number, such as a UUID, and pass the email address as an attribute. If you want users to sign in with an email address as the user name itself, create a new user pool with email as a username attribute. You can't change the username attributes after you create a user pool.

For more information, see [Working with user attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html).

#### `Invalid user attributes: {{attribute}}: Attribute cannot be updated.`

**Problem**  
An attribute update returns `InvalidParameterException` with `Invalid user attributes: {{attribute}}: Attribute cannot be updated.`

**Cause**  
The attribute is immutable. You set an attribute's mutability when you create the user pool, and you can't change it afterward.

**Solution**  
Write or map only mutable attributes. To list the immutable attributes in your user pool, run the following AWS CLI command:  

```bash
aws cognito-idp describe-user-pool --user-pool-id {{user-pool-id}} --query 'UserPool.SchemaAttributes[?Mutable==`false`].Name'
```

For more information, see [Standard attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html#how-to-edit-standard-attributes).

#### `Invalid phone number format.`

**Problem**  
A request returns `InvalidParameterException` with `Invalid phone number format.`

**Cause**  
The phone number isn't in E.164 format.

**Solution**  
Format phone numbers as E.164: a plus sign, the country code, and the subscriber number, with no spaces or other separators. For example, `+12065550100`.

For more information, see [Working with user attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html).

#### The Amazon Cognito console chooses a default configuration for a new user pool

**Problem**  
When you set up a new user pool in the console, Amazon Cognito chooses several default settings for you. Some settings can't be changed after the user pool is created. You need to know which settings Amazon Cognito chose for you so that you can make informed choices.

**Cause**  
The new user pool setup in the Amazon Cognito console is designed for rapid testing and prototyping. The console presents you with only the most critical configuration choices, those that can't be changed after user pool creation. You can modify all other settings that Amazon Cognito configures automatically later.

**Solution**  
We recommend the following approach:  

1. Use the console to create test user pools while you refine your implementation.

1. After you've determined your production configuration, apply those settings to your test user pools.

1. Use [DescribeUserPool](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_DescribeUserPool.html) and [DescribeUserPoolClient](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_DescribeUserPoolClient.html) API operations to generate JSON templates of your tested configuration.

1. Use these templates with deployment tools like the AWS SDKs, CDK, REST API, or CloudFormation to create your production resources.

For more information, see [Create a new application in the Amazon Cognito console](https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-user-pools-application.html).

### Lambda triggers

The following errors occur when Amazon Cognito invokes an AWS Lambda trigger in your user pool.

#### `InvalidLambdaResponseException` and `UnexpectedLambdaException`

**Problem**  
A Amazon Cognito Lambda trigger fails because the function didn't respond in time or returned output that Amazon Cognito couldn't use.

**Cause**  
Amazon Cognito must receive a response from a Lambda trigger within 5 seconds, and you can't change this limit. If the call can be retried, Amazon Cognito might retry it. A function that returns malformed or unrecognizable output causes `InvalidLambdaResponseException`. An invocation failure, such as a timeout, causes `UnexpectedLambdaException`.

**Solution**  
Return the event object with the response fields that the trigger expects. Keep trigger code fast, and offload slow work to an asynchronous process.

For more information, see [Things to know about Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#important-lambda-considerations).

#### `{{trigger name}} invocation failed due to error AccessDeniedException.`

**Problem**  
A trigger fails with `{{trigger name}} invocation failed due to error AccessDeniedException.`

**Cause**  
The function's resource-based policy doesn't allow the Amazon Cognito service principal to invoke it, or the function was deleted. This is common when you configure a trigger with the AWS CLI, an SDK, CloudFormation, or AWS CDK, because the console adds the invoke permission automatically but those paths don't.

**Solution**  
Add a resource-based policy permission that lets the Amazon Cognito service principal, `cognito-idp.amazonaws.com`, invoke the function. Scope the permission with the `aws:SourceArn` condition set to your user pool ARN and the `aws:SourceAccount` condition set to your account. If the function was deleted, point the trigger at an existing function.

For more information, see [Things to know about Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#important-lambda-considerations).

#### Migrate user trigger errors

**Problem**  
The migrate user Lambda trigger fails during sign-in or forgot-password migration. Errors include `Exception migrating user in app client {{client-id}}` (returned as `UserNotFoundException`), sometimes with a reason such as an invalid user name, a missing `email`, `phone_number`, or `preferred_username`, an invalid `messageAction`, or an invalid `deliveryMedium`. Another error is `Error during migration: invalid finalUserStatus`.

**Cause**  
The trigger isn't configured correctly, the app client doesn't allow the required flow, the function returned attributes that aren't in the pool schema, or `finalUserStatus` is invalid.

**Solution**  
- Grant Amazon Cognito permission to invoke the function.
- Allow `USER_PASSWORD_AUTH` or `ADMIN_USER_PASSWORD_AUTH` on the app client.
- Set `finalUserStatus` to `CONFIRMED` to let users sign in with their existing password, or to `RESET_REQUIRED` to require a password reset. Any other value returns `Error during migration: invalid finalUserStatus`.
- Return only attributes that exist in your pool schema, and prefix custom attributes with `custom:`.

For more information, see [Migrate user Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-migrate-user.html).

### Federation

The following errors occur when users federate into Amazon Cognito through SAML 2.0, social, or OpenID Connect (OIDC) identity providers.

#### Invalid SAML response errors in federation

Users receive various `Invalid SAML response` and similar errors when they attempt to federate into Amazon Cognito using SAML 2.0. These errors can occur because of attribute mapping issues, certificate problems, or configuration mismatches.

##### `Invalid user attributes: Required attribute`

**Problem**  
A user is missing a value for an attribute that is required in your user pool, or the IdP is attempting to remove or update an immutable attribute.

**Solution**  
- Check the [required attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html#how-to-edit-standard-attributes) defined in your user pool configuration.
- Using network capture tools in your browser, retrieve the SAML response. You might need to perform URL and base64 decoding. Verify the attribute is present in the SAML assertion.
- Sign in to your identity provider and review the attributes that it sends to Amazon Cognito. Verify that the IdP is configured to send the required attribute using the correct name.
- For immutable attributes, run the following AWS CLI command to identify them:

  ```bash
  aws cognito-idp describe-user-pool --user-pool-id {{user-pool-id}} --query 'UserPool.SchemaAttributes[?Mutable==`false`].Name'
  ```
- In the SAML attribute mappings of your IdP, delete any mapping that targets an immutable Amazon Cognito attribute. Alternately, update the destination attribute to a different, mutable attribute.

##### `Invalid SAML response received: SAML Response signature is invalid`

**Problem**  
Your IdP has updated its SAML signing certificate, causing a mismatch between the certificate in the SAML response and the metadata file stored in Amazon Cognito.

**Solution**  

1. Download the latest metadata file from your IdP.

1. In the Amazon Cognito console, navigate to the **Social and external providers** for your user pool, edit your SAML provider, and replace the existing metadata file with the newly downloaded file.

##### `Audience restriction` or `Application with identifier not found`

**Problem**  
An incorrect Entity ID is configured in your IdP, or the assertion uses another user pool's Uniform Resource Name (URN).

**Solution**  

1. Get your Amazon Cognito user pool ID from the **Overview** section in the console.

1. In the management console for your IdP, update the entity ID in the SAML application for your user pool. Configure the entity ID to match the format `urn:amazon:cognito:sp:{{user-pool-id}}`. Replace {{user-pool-id}} with the user pool ID from the previous step.

##### `An error was encountered with the requested page`

**Problem**  
The Assertion Consumer Service (ACS) URL registered with your IdP is incorrectly configured, or the IdP is not sending the SAML response using the required POST binding.

**Solution**  
- In the management console for your IdP, update the application with the correct ACS URL format, ensuring it uses the `HTTP POST` binding.
- **Default domain format:** `https://{{prefix}}.auth.{{Region}}.amazoncognito.com/saml2/idpresponse`
- **Custom domain format:** `https://{{auth.example.com}}/saml2/idpresponse`

##### `Invalid relayState from identity provider`

**Problem**  
The `RelayState` parameter is missing or invalid, or the URL is mismatched between the IdP and Amazon Cognito.

**Solution**  
- **For [service provider initiated (SP-initiated)](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-SAML-session-initiation.html#cognito-user-pools-saml-idp-authentication) flows:** Always start the authentication at your user pool `/oauth2/authorize` endpoint. SAML assertions that don't return `RelayState` parameters from the user's initial visit to Amazon Cognito are not valid SP-initiated requests.
- **For [identity provider initiated (IdP-initiated)](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-SAML-session-initiation.html#cognito-user-pools-SAML-session-initiation-idp-initiation) flows:** The IdP must include the `RelayState` parameter with the SAML assertion to the `/saml2/idpresponse` endpoint, using the required format: `identity_provider=IDP_NAME&client_id=CLIENT_ID&redirect_uri=REDIRECT_URI&response_type=code&scope=SCOPES`, URL-encoded as a whole (for example `identity_provider%3DMySAMLIdP%26client_id%3D1example23456789%26redirect_uri%3Dhttps%3A%2F%2Fwww.example.com%26response_type%3Dcode%26scope%3Demail%2Bopenid%2Bphone`) and sent as the `RelayState` field of an `HTTP POST` body together with the `SAMLResponse` field.

For more information, see [Using SAML identity providers with a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-saml-idp.html).

#### `attributes required: [email]` for social and OIDC providers

**Problem**  
Federated sign-in with a social or OIDC identity provider fails with `attributes required: [email]` (or `username attribute mapping required`).

**Cause**  
A user pool attribute that is required isn't mapped from the IdP, or the IdP didn't return it.

**Solution**  
- Request the scopes that return the attribute you need, such as `email`.
- Map the required attributes from the IdP to your user pool, and map the IdP `email_verified` claim.
- Remove a mapping only for an optional attribute that the IdP doesn't send. Don't unmap a required attribute to silence the error.

For more information, see [Mapping IdP attributes to profiles and tokens](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-specifying-attribute-mapping.html) and [Setting up a social IdP](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-social-idp.html).

### Identity pools

The following errors occur when an identity pool exchanges tokens for temporary AWS credentials.

#### `Token is not from a supported provider of this identity pool.`

**Problem**  
A `GetId` or `GetCredentialsForIdentity` request returns `NotAuthorizedException` with `Token is not from a supported provider of this identity pool.`

**Cause**  
The `Logins` map key or the token doesn't match a provider that is configured on the identity pool. For a user pool provider, the key is `cognito-idp.{{Region}}.amazonaws.com/{{userPoolId}}`, and the token's app client ID must be registered with that provider on the identity pool.

**Solution**  
Use a `Logins` key that matches a configured provider, and register the token's app client ID with that provider.

For more information, see [Identity pools external identity providers](https://docs.aws.amazon.com/cognito/latest/developerguide/external-identity-providers.html).

#### `Invalid identity pool configuration. Check assigned IAM roles for this pool.`

**Problem**  
A `GetCredentialsForIdentity` request returns `InvalidIdentityPoolConfigurationException` with `Invalid identity pool configuration. Check assigned IAM roles for this pool.`

**Cause**  
The identity pool has no role assigned for the authentication type, or the role's trust policy doesn't allow the identity pool to assume it. The role's trust policy must allow the `sts:AssumeRoleWithWebIdentity` action for the `cognito-identity.amazonaws.com` principal, with the `cognito-identity.amazonaws.com:aud` condition set to your identity pool ID and the `cognito-identity.amazonaws.com:amr` condition set to `authenticated` or `unauthenticated`.

**Solution**  
Assign a role for the authentication type, and set the role's trust policy to allow the identity pool to assume it with the conditions described.

For more information, see [IAM roles](https://docs.aws.amazon.com/cognito/latest/developerguide/iam-roles.html).

#### `Unauthenticated access is not supported for this identity pool.`

**Problem**  
A request returns `NotAuthorizedException` with `Unauthenticated access is not supported for this identity pool.`

**Cause**  
The request didn't include any `Logins`, but the identity pool doesn't allow guest (unauthenticated) access.

**Solution**  
Either send a `Logins` map with a valid provider token, or turn on guest access and assign an unauthenticated role. If you turn on guest access, anyone on the internet can get temporary AWS credentials. Grant the unauthenticated role only the minimum permissions it needs.

For more information, see [Using role-based access control](https://docs.aws.amazon.com/cognito/latest/developerguide/role-based-access-control.html).

### Custom domain configuration errors

When you configure custom domain names in Amazon Cognito, you might receive error messages. Common errors include validation issues, certificate problems, or domain conflicts.

#### `Custom domain is not a valid subdomain`

**Problem**  
Custom domain creation fails with `Custom domain is not a valid subdomain`.

**Cause**  
This error indicates an issue with DNS resolution for the parent domain. Amazon Cognito doesn't support top-level domains and requires the parent domain to have a DNS A record for validation.

**Solution**  
- **Create an A record for the parent domain:** You must create an A record in your DNS configuration for the parent domain of your custom domain.
  - **Example:** If your custom domain is `auth.xyz.example.com`, the parent domain is `xyz.example.com`. If you want to configure `xyz.example.com` as a custom domain, the parent is `example.com`.
  - The parent domain must resolve to a valid IP address. If it doesn't point to a real IP address, you can point its A record to a placeholder IP address, as described on the custom domain setup page.
- **(Optional) Verify DNS propagation:** To ensure your DNS provider has propagated the change, you can run a `dig` command.
  - If using `auth.xyz.example.com` as the custom domain: `dig A xyz.example.com +short`
  - If using `xyz.example.com` as the custom domain: `dig A example.com +short`
  - The command should return the IP address you configured. If it doesn't, wait until the change has fully propagated.
- **Remove the parent domain A record:** After you successfully create the custom domain in Amazon Cognito, you can remove the A record you created for the parent domain if it was a placeholder.

For more information, see [Using your own domain for managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-add-custom-domain.html).

#### `Domain already associated with another user pool`

**Problem**  
Custom domain creation fails because the domain name is already in use. Custom domain names must be unique across all AWS accounts and Regions.

**Cause**  
The domain name is already associated with another user pool.

**Solution**  
- To use the domain name for a new user pool, you must delete the custom domain from the user pool it's currently associated with.
- **Wait after deletion:** It takes time for the custom domain to fully delete from the first user pool. Creating a new custom domain with the same name immediately after deletion might still result in this error. Wait a few minutes before trying again.

#### `One or more of the CNAMEs that you provided are already associated with a different resource`

**Problem**  
Custom domain creation fails with `One or more of the CNAMEs that you provided are already associated with a different resource`.

**Cause**  
When you create a custom domain, Amazon Cognito creates an AWS-managed Amazon CloudFront distribution. A domain name can only be used with one Amazon CloudFront distribution. This error occurs if the domain name is already in use as an alternate domain for another Amazon CloudFront distribution.

**Solution**  
- **Option 1:** Use a different domain name for your Amazon Cognito custom domain.
- **Option 2:** If you use the domain name for Amazon Cognito, don't use it with another Amazon CloudFront distribution.

#### `The specified SSL certificate doesn't exist`

**Problem**  
Custom domain creation fails with `The specified SSL certificate doesn't exist`.

**Cause**  
Amazon Cognito uses Amazon CloudFront, which requires the AWS Certificate Manager (ACM) certificate to be in the `us-east-1` (N. Virginia) AWS Region, regardless of the user pool's Region.

**Solution**  
- **Ensure certificate Region:** Confirm the ACM certificate is in the `us-east-1` Region.
- **Check certificate validity:** Make sure the selected certificate isn't expired.
- **Imported certificates:** If you imported the certificate into ACM, ensure:
  - It was issued by a public certificate authority.
  - It includes the correct certificate chain.
- **AWS KMS policy check:** An explicit `deny` statement in an AWS Key Management Service (AWS KMS) policy for the IAM user or role creating the domain can cause this error. Specifically, check for explicit denials on `kms:DescribeKey`, `kms:CreateGrant`, or `kms:*` actions.

### Quotas and throttling

#### `TooManyRequestsException` and throttling

**Problem**  
Requests return `TooManyRequestsException`.

**Cause**  
Your request rate exceeded the quota for an operation category. `RespondToAuthChallenge` and `AdminRespondToAuthChallenge` have their own quota, which is three times the quota of the `UserAuthentication` category.

**Solution**  
Retry with exponential backoff and jitter, cache tokens instead of re-authenticating, and reduce redundant calls. If you need a higher limit, request a quota increase in Service Quotas.

For more information, see [Quotas in Amazon Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html).

### Additional troubleshooting resources

For additional troubleshooting guidance, you can also explore the following external resource:
- [AWS Knowledge Center Amazon Cognito articles](https://repost.aws/tags/knowledge-center/TA4IvCeWI1TE66q4jEj4Z-7A/amazon-cognito) - Curated troubleshooting articles

## Notes

- Corrected from the official docs: the source says "and supports browser calls only for public clients that use the authorization code grant with PKCE."; https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html (retrieved 2026-12-26) states "You can call the token endpoint cross-origin from a browser-based application. For example, you can complete an authorization code grant with Proof Key for Code Exchange (PKCE) from a public client." The clause is omitted.
- Corrected from the official docs: the source says "Tokens from managed login include it only if the app client allows the scope and the request asks for it." and "Authenticate with the Amazon Cognito API, or request the scope in managed login and allow it on the app client."; https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html (retrieved 2026-12-26) states "If the client doesn't request any scopes, the authentication server uses all scopes that are associated with the client."
- Corrected from the official docs: the source says "You sent an ID token when the method has no OAuth scopes configured, or an access token when scopes are configured."; https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-accessing-resources-api-gateway-and-lambda.html (retrieved 2026-12-11) states that "The OAuth 2.0 scopes in access tokens can authorize a method and path" and that "ID tokens can serve as generic authentication to an API", so the pairs are reversed here (an access token with scopes, an ID token without).
- Corrected from the official docs: the source says the default-domain ACS URL is `https://cognito-idp.{{Region}}.amazonaws.com/{{user-pool-id}}/saml2/idpresponse`; the SAML IdP page of this skill (`references/authentication/cognito-user-pools-saml-idp.md`) gives the ACS URL as `https://{{Your user pool domain}}/saml2/idpresponse`, which for a prefix domain is `https://<prefix>.auth.<region>.amazoncognito.com/saml2/idpresponse`, so the default-domain format is corrected to the user pool domain.
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.md; retrieved 2026-12-26; guide Document history latest entry 2026-12-14)
- Deprecated: https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html (retrieved 2026-12-11) states "The legacy setting instead returns `UserNotFoundException` with `User does not exist.`"
- Deprecated: https://docs.aws.amazon.com/cognito/latest/developerguide/troubleshooting.html (retrieved 2026-12-11) states "Amazon Cognito sends SMS messages through AWS End User Messaging SMS, which needs permission for `sms-voice:SendTextMessage`, or through the legacy Amazon SNS path, which needs permission for `sns:Publish`."
- Corrected from the official docs: the source says "The `Username` must be the value sent in the request" for the secret hash; the user pool sign-up and sign-in page https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html (retrieved 2026-12-11) states that for `REFRESH_TOKEN_AUTH` the username element comes from the `username` claim when `username` is a sign-in attribute, and from the `sub` claim otherwise. The text is corrected accordingly. The claim is `username` in the access token (https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-the-access-token.html, retrieved 2026-12-11: "The user's username in the user pool.") and `cognito:username` in the ID token (https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-the-id-token.html, retrieved 2026-12-11: "The username of your user in your user pool."), so the text names both.
- Corrected from the official docs: the source says "the initial authentication flow must be `USER_SRP_AUTH`"; the device tracking page https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html (retrieved 2026-12-11) states that "Choose an `AuthFlow` of `USER_SRP_AUTH`, `REFRESH_TOKEN_AUTH`, `USER_PASSWORD_AUTH`, or `CUSTOM_AUTH`." The text is corrected to list the flows that the device tracking page allows; `REFRESH_TOKEN_AUTH` isn't listed because these lines are about the initial authentication, which comes before a refresh token exists.
- Corrected from the official docs: the source says the IdP-initiated `RelayState` uses "the required format: `redirect_uri=REDIRECT_URI&state=STATE`"; https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-SAML-session-initiation.html (retrieved 2026-12-11) states that for IdP-initiated SAML "the details of your request must be formatted as a `RelayState` parameter in the body of an `HTTP POST` request" and shows `RelayState=identity_provider%3D...%26client_id%3D...%26redirect_uri%3D...%26response_type%3Dcode%26scope%3D...` (the example in the text follows that page, with `redirect_uri%3Dhttps%3A%2F%2Fwww.example.com` and `scope%3Demail%2Bopenid%2Bphone`), and https://docs.aws.amazon.com/cognito/latest/developerguide/saml2-idpresponse-endpoint.html lists `response_type`, `client_id`, `redirect_uri`, `identity_provider` (or `idp_identifier`), and `scope` as the contents, so the format is corrected to match.
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-`; in-page links (`#...`) are written as full page URLs so that they keep working after the heading shift; the wording is unchanged.
- Distinction: this page describes Amazon Cognito user pools as an AWS service. For a TypeScript authentication library see the `better-auth` skill, for Supabase Auth the `supabase` skill, and for Google Cloud Identity Platform the `gcp-security` skill. Lambda itself is covered by the `aws-lambda` skill (the Lambda triggers section), and IAM roles for identity pools by the `aws-iam` skill.

## Related

- [README](./README.md)
- [Quotas in Amazon Cognito](./quotas.md)
- [Multi-Region replication for user pools](./user-pool-multi-region.md)
- [Point-in-time recovery for user pools](./user-pool-point-in-time-recovery.md)
- [Tagging Amazon Cognito resources](./tagging.md)
- [Managing Amazon Cognito costs](./tracking-cost-managing.md)
