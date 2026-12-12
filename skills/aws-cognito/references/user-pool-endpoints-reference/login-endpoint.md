---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/login-endpoint.html
---

# The managed login sign-in endpoint: `/login`

## Signature / Usage

The login endpoint is an authentication server and a redirect destination from [Authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html). It's the entry point to managed login when you don't specify an identity provider. When you generate a redirect to the login endpoint, it loads the login page and presents the authentication options configured for the client to the user.

> [!NOTE]
> The login endpoint is a component of managed login. In your app, invoke federation and managed login pages that redirect to the login endpoint. Direct access by users to the login endpoint isn't a best practice.

### GET /login

The `/login` endpoint only supports `HTTPS GET` for your user's initial request. Your app invokes the page in a browser like Chrome or Firefox. When you redirect to `/login` from the [Authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html), it passes along all the parameters that you provided in your initial request. The login endpoint supports all the request parameters of the authorize endpoint. You can also access the login endpoint directly. As a best practice, originate all your users' sessions at `/oauth2/authorize`.

**Example – prompt the user to sign in**

This example displays the login screen.

```
GET https://mydomain.auth.us-east-1.amazoncognito.com/login?
                response_type=code&
                client_id=1example23456789&
                redirect_uri=https://YOUR_APP/redirect_uri&
                state=STATE&
                scope=openid+profile+aws.cognito.signin.user.admin
```

**Example – response**  
The authentication server redirects to your app with the authorization code and state. The server must return the code and state in the query string parameters and not in the fragment.

```
HTTP/1.1 302 Found
                    Location: https://YOUR_APP/redirect_uri?code=AUTHORIZATION_CODE&state=STATE
```

### User-initiated sign-in request

After your user loads the `/login` endpoint, they can enter a user name and password and choose **Sign in**. When they do this, they generate an `HTTPS POST` request with the same header request parameters as the `GET` request, and a request body with their username, password, and a device fingerprint.

## Options / Props

### Step-up authentication request

> [!NOTE]
> Authentication levels with ACR and AMR claims is rolling out gradually. This feature might not yet be available to your user pool. If the behavior described here isn't available, check back later as the rollout continues.

The `/login` endpoint accepts the following URL parameters for step-up authentication. These parameters have the same behavior as on the [authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html#authorization-endpoint-step-up). For more information about ACR levels and AMR values, see [Authentication levels with ACR and AMR claims](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-step-up-authentication.html).

| Step-up authentication request | Details |
| --- | --- |
| `acr_values` | A space-separated, URL-encoded list of target ACR authentication level URIs, from highest to lowest. Amazon Cognito evaluates the list from left to right, enforces the first valid level that the user can satisfy, and ignores values that it doesn't recognize. This parameter behaves the same as the `TARGET_ACR_VALUES` API parameter. Requires the Essentials or Plus feature plan. |
| `max_age` | A non-negative integer that specifies the maximum number of seconds since the user last authenticated. If the current time minus `auth_time` is greater than `max_age`, the user must authenticate again from scratch instead of only stepping up. This behavior is identical to the `MAX_AGE` API parameter. |

For an example request that uses these parameters, see the [authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html#authorization-endpoint-step-up).

Combine `acr_values` with `max_age` to require a specific authentication level with recent authentication for a sensitive operation.

The behavior on an insufficient feature plan differs from the API. The managed login `/login` endpoint silently ignores `acr_values` and proceeds with normal authentication, without an error. The API returns a `FeatureUnavailableInTierException`. For more information, see [Feature plan requirements](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-step-up-authentication.html#cognito-user-pools-step-up-authentication-tiers).

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/login-endpoint.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/login-endpoint.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Availability: the page states "Authentication levels with ACR and AMR claims is rolling out gradually. This feature might not yet be available to your user pool."
- Mechanical change: heading levels are shifted under the template sections; callouts are written as GitHub alerts; definition lists are written as tables; the wording is unchanged.
- Distinction: this page describes the OAuth 2.0 / OpenID Connect endpoints of an Amazon Cognito user pool. For other authentication libraries and services see the `better-auth` skill, the `supabase` skill (Auth) and the `gcp-security` skill (Identity Platform).

## Related

- [README](./README.md)
- [The managed login sign-out endpoint: `/logout`](./logout-endpoint.md)
- [The redirect and authorization endpoint](./authorization-endpoint.md)
- [User-interactive managed login and classic hosted UI endpoints](./managed-login-endpoints.md)
