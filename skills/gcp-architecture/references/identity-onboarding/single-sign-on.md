---
source: https://docs.cloud.google.com/architecture/identity/single-sign-on
---

# Single Sign-On with an External IdP

When single sign-on (SSO) is enabled for a Cloud Identity or Google Workspace account, users aren't prompted for a password when they access Google services; they are redirected to an external identity provider (IdP) to authenticate.

## Signature / Usage

### Advantages

- Better user experience: existing credentials are used and entered less often.
- The existing IdP remains the system of record for authenticating users.
- No password synchronization to Cloud Identity or Google Workspace.

A user needs a user account in Cloud Identity or Google Workspace and a corresponding identity in the external IdP, so SSO is commonly combined with an external authoritative source that automatically provisions users.

"Users with super-admin privileges can bypass single sign-on" so super admins can reach the account even if the SSO configuration is incorrect or the external IdP is unavailable.

### Single sign-on process

Cloud Identity and Google Workspace support SAML 2.0. The external IdP is the SAML IdP and Google is the SAML service provider. Google implements SAML 2.0 HTTP POST binding. Flow for accessing the Google Cloud console:

1. The browser goes to the Google Cloud console (or any Google resource requiring authentication).
2. Not authenticated, the console redirects to Google Sign-In.
3. Google Sign-In returns a Sign-In page asking for the email address.
4. The user submits the email address.
5. Google Sign-In looks up the Cloud Identity / Google Workspace account associated with the address.
6. Because SSO is enabled, Google Sign-In redirects the browser to the configured external IdP URL, adding two parameters, `RelayState` (an identifier the IdP is expected to pass back) and `SAMLRequest` (the SAML authentication request: an XML document that is deflated, base64-encoded and URL-encoded). Decoded:

```text
<samlp:AuthnRequest
        ProviderName="google.com"
        IsPassive="false"
        AssertionConsumerServiceURL="https://www.google.com/a/example.com/acs"
        ...>
  <saml:Issuer xmlns:saml="...">google.com</saml:Issuer>
  <samlp:NameIDPolicy
        AllowCreate="true"
        Format="urn:oasis:names:tc:SAML:1.1:nameid-format:unspecified"/>
</samlp:AuthnRequest>
```

   The request tells the IdP to authenticate the user, create a SAML assertion for the audience `google.com`, and post it to the assertion consumer service (ACS) at `https://www.google.com/a/example.com/acs`. The domain in the ACS URL (`example.com`) is the primary domain of the Google Workspace / Cloud Identity account. With the domain-specific issuer feature, the issuer is `google.com/a/DOMAIN` instead of `google.com`. The IdP's authentication steps depend on the IdP (login dialog, MFA, fingerprint).
7. The IdP returns an HTML page that makes the browser immediately POST to the ACS URL with `RelayState` and `SAMLResponse` (base64-encoded SAML assertion stating the IdP successfully authenticated the user). Decoded:

```text
<samlp:Response ...>
  ...
  <Assertion x...>
    <Issuer>https://idp.example.org/</Issuer>
    <Signature ...>
      ...
    </Signature>
    <Subject>
      <NameID Format="...:nameid-format:emailAddress">bob@example.org</NameID>
      ...
    </Subject>
    <Conditions NotBefore="..." NotOnOrAfter="...">
      <AudienceRestriction>
        <Audience>google.com</Audience>
      </AudienceRestriction>
    </Conditions>
    <AttributeStatement>
      ...
    </AttributeStatement>
    <AuthnStatement AuthnInstant="..." ...>
      <AuthnContext>
        <AuthnContextClassRef>urn:oasis:names:tc:SAML:2.0:ac:classes:Password</AuthnContextClassRef>
      </AuthnContext>
    </AuthnStatement>
  </Assertion>
</samlp:Response>
```

   The example assertion is issued for audience `google.com` (matching the request issuer) and states that IdP `https://idp.example.org/` authenticated `bob@example.org`. It carries a digital signature made with the private key of a signing certificate known only to the IdP; the public key is part of the SSO configuration in Cloud Identity / Google Workspace, shared with Google Sign-In, and lets the service provider verify authenticity.
8. The browser posts the assertion to the Google ACS endpoint.
9. The ACS endpoint verifies the digital signature (the assertion comes from the trusted IdP and was not tampered with), then analyzes the contents: verifies audience information and reads `NameID`.
10. The endpoint matches `NameID` to the user's primary email address and starts a session.
11. Using `RelayState`, the endpoint determines the originally requested URL and redirects to the console.

### IdP-initiated sign-in

The flow above is service provider-initiated sign-on. SAML also defines IdP-initiated sign-on; "Google does not support this flow", but similar results come from a URL that initiates a service provider-initiated sign-on (`DOMAIN` is the account's primary domain):

```text
https://www.google.com/a/DOMAIN/ServiceLogin?continue=https://console.cloud.google.com/
```

### Multi-factor authentication

Two ways with SSO:

1. If the external IdP supports MFA, it performs it as part of the SAML sign-on; no extra configuration in Cloud Identity / Google Workspace.
2. If the IdP does not support MFA, configure the Cloud Identity / Google Workspace account to perform two-step verification immediately after authentication with the external IdP.

Because super admins can bypass SSO, IdP-enforced MFA does not apply to them; enable two-step verification for these users.

### Networking

In SAML 2.0 HTTP Redirect binding, the IdP and service provider don't communicate directly. Instead, all communication is relayed through the user's browser, so given this architecture the IdP need not be exposed over the internet or even have internet access, as long as users can reach it from the corporate network.

### Configuration of the external IdP

- **SAML profiles:** one profile per IdP to integrate; per user, group or organizational unit you decide whether SSO is required and which SAML profile applies.
- **Legacy SAML profile** (formerly *organizational SSO profile*): integrates a single IdP; per user, group or OU you decide whether SSO is required.

## Options / Props

| Configuration | Required setting for the legacy SAML profile | Required setting for SAML profiles | Remarks |
|---|---|---|---|
| Name ID | Primary email address of a the user | Primary email address of a the user | |
| Name ID format | `urn:oasis:names:tc:SAML:1.1:nameid-format:emailAddress` | `urn:oasis:names:tc:SAML:1.1:nameid-format:emailAddress` | |
| Entity ID | If the domain-specific issuer feature is enabled: `google.com/a/DOMAIN` If the domain-specific issuer feature is disabled (default): `google.com` Use the domain-specific issuer feature if you want to integrate multiple Google Workspace or Cloud Identity accounts with the same IdP. Otherwise leave it disabled. | Unique entity ID of your SAML profile. Depending on the creation date of your SAML profile, the entity ID uses one of the following formats: `https://accounts.google.com/samlrp/metadata?rpid=ID` `https://accounts.google.com/samlrp/ID` | |
| ACS URL pattern (or Redirect URL) | `https://www.google.com/a/*` | Unique ACS URL of your SAML profile. Depending on the creation date of your SAML profile, the URL uses one of the following formats: `https://accounts.google.com/samlrp/acs?rpid=ID` `https://accounts.google.com/samlrp/ID/acs` | |
| Request signing | Off | Off | SAML authentication requests issued by Google Sign-In are never signed |
| Assertion signing | On | On | SAML assertions must be signed to enable Google Sign-In to verify their authenticity. When you set up SSO in the Admin Console, you must upload the public key of the token signing key-pair. |
| Assertion encryption | Off | Off | |
| Signing algorithm | RSA-SHA256 | RSA-SHA256 | RSA-SHA256 is sometimes abbreviated as RS256 |

## Notes

- Example values: the example request and assertion use the values that the source's own configuration table lists for the legacy SAML profile (audience and issuer `google.com`, ACS URL under `https://www.google.com/a/`); for SAML profiles the same table requires the unique entity ID and ACS URL of the profile (`https://accounts.google.com/samlrp/...`). Do not copy `google.com` as the audience into an IdP configured for a SAML profile.
- Source: https://docs.cloud.google.com/architecture/identity/single-sign-on (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says "Google does not support this flow" for IdP-initiated sign-on; the source page https://docs.cloud.google.com/architecture/identity/best-practices-for-federating (retrieved 2026-11-30) says that when single sign-on is enabled for a Cloud Identity or Google Workspace account, "all users of that account are allowed to use IdP-initiated single sign-on, including super admins", and describes mitigations for super admins. Do not assume IdP-initiated sign-on is unavailable; decide explicitly whether to allow it for super admins and apply the mitigations in best-practices-for-federating-sso-mfa.md. Cloud Identity is covered by gcp-foundation.
- Depending on the IdP, some settings may use different names or not be configurable at all.
- Fences use `text` because the source XML contains `...` elisions.

## Related

- [reference-architectures.md](./reference-architectures.md)
- [overview-google-authentication.md](./overview-google-authentication.md)
- [identity.md](./identity.md)
