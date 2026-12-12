---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/using-pkce-in-authorization-code.html
---

# Using PKCE in authorization code grants

## Signature / Usage

Amazon Cognito supports Proof Key for Code Exchange (PKCE) authentication in authorization code grants. PKCE is an extension to the OAuth 2.0 authorization code grant for public clients. PKCE guards against the redemption of intercepted authorization codes.

### How Amazon Cognito uses PKCE

To start authentication with PKCE, your application must generate a unique string value. This string is the code verifier, a secret value that Amazon Cognito uses to compare the client requesting the initial authorization grant to the client exchanging the authorization code for tokens. 

Your app must apply an SHA256 hash to the code verifier string and encode the result as unpadded base64url. Pass the hashed string to the [Authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html) as a `code_challenge` query string parameter of the HTTPS GET request. When your app exchanges the authorization code for tokens, it must include the code verifier string in plaintext as a `code_verifier` parameter in the request body to the [Token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html). Amazon Cognito performs the same hash-and-encode operation on the code verifier. Amazon Cognito only returns ID, access, and refresh tokens if it determines that the code verifier results in the same code challenge that it received in the authorization request.

**To implement Authorization Grant Flow with PKCE**

1. Open the [Amazon Cognito console](https://console.aws.amazon.com/cognito/home). If prompted, enter your AWS credentials.

1. Choose **User Pools**.

1. Choose an existing user pool from the list, or create a user pool. If you create a user pool, you will be prompted to set up an app client and configure managed login during the wizard.

   1. If you create a new user pool, set up an app client and configure managed login during the guided setup.

   1. If you configure an existing user pool, add a [domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain.html) and a [public app client](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html), if you haven’t already.

1. Generate a random alphanumeric string, such as the 128-character string that the following Python example generates with the `secrets` module, to create a code challenge for the PKCE. This string is the value of the `code_verifier` parameter that you will submit in your request to the [Token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html). 

1. Hash the `code_verifier` string with the SHA256 algorithm. Encode the result of the hashing operation as unpadded base64url. This string is the value of the `code_challenge` parameter that you will submit in your request to the [Authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html). 

   The following Python example generates a `code_verifier` and calculates the `code_challenge`:

   ```
   #!/usr/bin/env python3
   
   import secrets
   from base64 import urlsafe_b64encode
   from hashlib import sha256
   from string import ascii_letters
   from string import digits
   
   # use the secrets module for cryptographically strong random values
   alphabet = ascii_letters + digits
   code_verifier = ''.join(secrets.choice(alphabet) for _ in range(128))
   code_verifier_hash = sha256(code_verifier.encode()).digest()
   code_challenge = urlsafe_b64encode(code_verifier_hash).decode().rstrip('=')
   
   print(f"code challenge: {code_challenge}")
   print(f"code verifier: {code_verifier}")
   ```

1. Complete managed login sign-in with an authorization code grant request with PKCE. The following is an example URL:

   ```
   https://{{mydomain.auth.us-east-1.amazoncognito.com}}/oauth2/authorize?response_type=code&client_id={{1example23456789}}&redirect_uri={{https://www.example.com}}&code_challenge={{Eh0mg-OZv7BAyo-tdv_vYamx1boOYDulDklyXoMDtLg}}&code_challenge_method=S256
   ```

1. Collect the authorization `code` and redeem it for tokens with the token endpoint. The following is an example request:

   ```
   POST /oauth2/token HTTP/1.1
   Host: {{mydomain.auth.us-east-1.amazoncognito.com}}
   Content-Type: application/x-www-form-urlencoded
   Content-Length: 296
   
   redirect_uri={{https%3A%2F%2Fwww.example.com}}&
   client_id={{1example23456789}}&
   code={{7378f445-c87f-400c-855e-0297d072ff03}}&
   grant_type=authorization_code&
   code_verifier={{9D-aW_iygXrgQcWJd0y0tNVMPSXSChIc2xceDhvYVdGLCBk-JWFTmBNjvKSdOrjTTYazOFbUmrFERrjWx6oKtK2b6z_x4_gHBDlr4K1mRFGyE8yA-05-_v7Dxf3EIYJH}}
   ```

1. Review the response. It contains ID, access, and refresh tokens. For more information about using Amazon Cognito user pool tokens, see [Understanding user pool JSON web tokens (JWTs)](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-tokens-with-identity-providers.html).

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/using-pkce-in-authorization-code.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/using-pkce-in-authorization-code.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; list markers are unchanged; the wording is unchanged.
- Omitted: the sentence "The following is an example output from the Python script:" and its output (the `code challenge:` and `code verifier:` lines), because the verifier shown contains `-` and `_`, but the script on the same page draws `code_verifier` only from `ascii_letters + digits`, so the output cannot come from that script.
- Corrected from the official docs: the source says "to base64. Pass the hashed string to the [Authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html) as a `code_challenge` parameter in the request body."; https://docs.aws.amazon.com/cognito/latest/developerguide/using-pkce-in-authorization-code.html (retrieved 2026-12-11) shows, on the same page, the Python example `code_challenge = urlsafe_b64encode(code_verifier_hash).decode().rstrip('=')` (unpadded base64url) and the example authorize URL `.../oauth2/authorize?response_type=code&...&code_challenge=...&code_challenge_method=S256` (a query string parameter), and https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html (retrieved 2026-12-11) shows "The `/oauth2/authorize` endpoint only supports `HTTPS GET`."
- Corrected from the official docs: the source says "to base64."; https://docs.aws.amazon.com/cognito/latest/developerguide/using-pkce-in-authorization-code.html (retrieved 2026-12-11) shows, on the same page, the Python example `code_challenge = urlsafe_b64encode(code_verifier_hash).decode().rstrip('=')`, which encodes the hash as unpadded base64url.
- Corrected from the official docs: the source says "typically a universally unique identifier ([UUID](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-terms.html#terms-uuid)),"; https://docs.aws.amazon.com/cognito/latest/developerguide/using-pkce-in-authorization-code.html (retrieved 2026-12-11) shows, on the same page, a Python example that generates the `code_verifier` with `code_verifier = ''.join(secrets.choice(alphabet) for _ in range(128))` under the comment "use the secrets module for cryptographically strong random values", so the step refers to that 128-character string instead of a UUID.
- Distinction: this page describes the OAuth 2.0 / OpenID Connect endpoints of an Amazon Cognito user pool. For other authentication libraries and services see the `better-auth` skill, the `supabase` skill (Auth) and the `gcp-security` skill (Identity Platform).

## Related

- [README](./README.md)
- [The redirect and authorization endpoint](./authorization-endpoint.md)
- [The token endpoint](./token-endpoint.md)
- [OAuth 2.0 grants](./federation-endpoints-oauth-grants.md)
