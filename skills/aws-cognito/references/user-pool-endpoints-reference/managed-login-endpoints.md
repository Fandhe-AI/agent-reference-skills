---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-endpoints.html
---

# User-interactive managed login and classic hosted UI endpoints

## Signature / Usage

Amazon Cognito activates the managed login endpoints in this section when you add a domain to your user pool. They are webpages where your users can complete the core authentication operations of a user pool. They include pages for password management, multi-factor authentication (MFA), and attribute verification.

The webpages that make up managed login are a front-end web application for interactive user sessions with your customers. Your app must invoke managed login in your users' browsers. Amazon Cognito doesn't support programmatic access to the webpages in this chapter. Those federation endpoints in the [Identity provider and relying party endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/federation-endpoints.html) that return a JSON response can be queried directly in your app code. The [Authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html) redirects either to managed login or to an IdP sign-in page and also must be opened in users' browsers.

All user pool endpoints accept traffic from IPv4 and IPv6 source IP addresses.

The topics in this guide describe frequently used managed login and classic hosted UI endpoints in detail. The difference between managed login and the hosted UI is visible, not functional. Except for `/passkeys/add`, all paths are shared between the two versions of managed login branding.

Amazon Cognito makes the webpages that follow available when you assign a domain to your user pool.

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/login-endpoint.html

```
GET https://mydomain.auth.us-east-1.amazoncognito.com/login?
                response_type=code&
                client_id=1example23456789&
                redirect_uri=https://YOUR_APP/redirect_uri&
                state=STATE&
                scope=openid+profile+aws.cognito.signin.user.admin
```

## Options / Props

### Managed login endpoints

| Endpoint URL | Description | How it's accessed | 
| --- | --- | --- | 
| https://{{Your user pool domain}}/login | Signs in user pool local and federated users. | Redirect from endpoints like [Authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html), `/logout`, and `/confirmforgotPassword`. See [Login endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/login-endpoint.html). | 
| https://{{Your user pool domain}}/logout | Signs out user pool users. | Direct link. See [Logout endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/logout-endpoint.html). | 
| https://{{Your user pool domain}}/confirmUser | Confirms users who have selected an email link to verify their user account. | User selected link in an email message. | 
| https://{{Your user pool domain}}/signup | Signs up a new user. The /login page directs your user to /signup when they select Sign up. | Direct link with same parameters as `/oauth2/authorize`. | 
| https://{{Your user pool domain}}/confirm | After your user pool sends a confirmation code to a user who signed up, prompts your user for the code. | Redirect-only from `/signup`. | 
| https://{{Your user pool domain}}/forgotPassword | Prompts your user for their username and sends a password-reset code. The /login page directs your user to /forgotPassword when they select Forgot your password?. |  1.  From **Forgot password** link at `/login`. <br />2.  Direct link with same parameters as `/oauth2/authorize`.   | 
| https://{{Your user pool domain}}/confirmforgotPassword | Prompts your user for their password-reset code and a new password. The /forgotPassword page directs your user to /confirmforgotPassword when they select Reset your password. After your user submits a valid reset code and new password, /confirmforgotPassword redirects them to /login to sign in with their new password. | Redirect-only from /forgotPassword. | 
| https://{{Your user pool domain}}/resendcode | Sends a new confirmation code to a user who has signed up in your user pool. | Redirect-only from **Send a new code** link at `/confirm`. | 
| https://{{Your user pool domain}}/passkeys/add | Registers a new [passkey](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-authentication-flow-methods.html#amazon-cognito-user-pools-authentication-flow-methods-passkey). Only available in managed login. |  +  In the sign-up flow after confirmation in app clients that support passkey authentication. <br />+  Direct link with same parameters as `/oauth2/authorize`.   | 

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-endpoints.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-endpoints.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/login-endpoint.html (retrieved 2026-12-11): the source page has no code, so the request to the `/login` endpoint, the first endpoint in its table, is borrowed.
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link list is omitted; the wording is unchanged.
- Distinction: this page describes the OAuth 2.0 / OpenID Connect endpoints of an Amazon Cognito user pool. For other authentication libraries and services see the `better-auth` skill, the `supabase` skill (Auth) and the `gcp-security` skill (Identity Platform).

## Related

- [README](./README.md)
- [The managed login sign-in endpoint: `/login`](./login-endpoint.md)
- [The managed login sign-out endpoint: `/logout`](./logout-endpoint.md)
- [User pool endpoints and managed login reference](./cognito-userpools-server-contract-reference.md)
