---
source: https://docs.cloud.google.com/architecture/identity/best-practices-for-federating
---

# Best Practices for Federating: Single Sign-On and Multi-Factor Authentication

Part 4 of 4 of the federation best practices: SSO settings (SAML assertion attributes, issuer, session lengths, super admins) and multi-factor authentication.

## Signature / Usage

### How Google sign-in works with SSO

All Google products use Google Sign-In. A service redirects the user to `accounts.google.com`, which prompts for an email address; depending on the domain, the account is looked up in Gmail, the consumer account directory, or (for primary, secondary or alias domains) a Cloud Identity / Google Workspace account. With SSO configured, users are redirected to the external IdP, and the result returns as a SAML assertion containing the user's email address, signed by the IdP's certificate. This is *service provider-initiated SSO* and applies to all users except super admins, who are never redirected and are prompted for a password. Some IdPs support *IdP-initiated SSO*: if SSO is enabled for the account, all users including super admins may use it.

### Minimize the set of attributes passed in SAML assertions

- The `NameID` value is expected to contain the primary email address of the user account; it is case sensitive; aliases and alternate addresses are not considered. Automatically provision accounts to avoid spelling or casing mismatches.
- Additional attributes (forename, surname, group memberships) are ignored; the Cloud Identity / Google Workspace account is the only source for user information. Configure the IdP to omit attributes not required by Google Sign-In.

### Use google.com as the issuer

Sessions are valid across all Google services the user has access to (for example Google Cloud, Google Ads, Google Search, YouTube). By default Google uses `google.com` as the `Issuer` in SAML requests and expects `google.com` as the `Audience` in the SAML response. Enable **Use a domain-specific issuer** only if you have more than one Cloud Identity / Google Workspace account (multiple domains) and the IdP must distinguish sign-ons initiated by different accounts; then `google.com/a/DOMAIN` (primary domain) is issuer and audience. Otherwise keep the default and configure the IdP to specify `google.com` as audience (the IdP setting may be called *issuer*, *relying party trust identifier* or *entity ID*).

### Align the length of Google sessions and IdP sessions

- Default session length for Google services is 14 days. With a Cloud Identity Premium or Google Workspace Business license you can change it (for example 8 hours). The Google Cloud session length (console, Google Cloud CLI and other API clients) can be set in all Cloud Identity and Google Workspace account types.
- If the IdP session outlasts the Google session, re-authentication may be silent, undermining the intent of shorter Google sessions. Configure the IdP session length to be shorter than the Google session length.
- Google Admin console sessions have a fixed length of 1 hour; this cannot be customized.

### Disable single sign-on for super-admin users

SSO is optional for super admins: they can use IdP-initiated SSO or sign in with username and password. If you don't plan IdP-initiated SSO for them, reduce risk by adding a dedicated organizational unit for super admins and assigning an SSO profile that disables SSO to that OU. If you plan IdP-initiated SSO, enforce post-SSO verification for super admins.

### Multi-factor authentication

SSO improves user experience, but compromised credentials then have a wider impact across Google services; use multi-factor authentication for all user accounts.

- **Enforce multi-factor authentication for users:** non-super-admin users authenticate at the external IdP; configure the IdP to require a second factor (one-time code, USB key). If the IdP doesn't support MFA, consider enabling post-SSO verification so Google performs additional verification after the IdP. Avoid network masks because they could sidestep MFA.
- **Enforce Google 2-step authentication for super-admin users:** super admins authenticate by username and password and aren't subject to the IdP's MFA policies, so enforce Google 2-step verification for all of them.
  - *Personalized super-admin users* (single administrator): enforce 2-step verification.
  - *Machine super-admin users* (best avoided; sometimes needed by tools such as Cloud Directory Sync or the Entra ID gallery app): limit their number and enable 2-step verification whenever possible.
  - For users not using SSO, enforcement can be global, by organizational unit or by group. If no machine super-admin user is unable to use 2-step verification, turn on enforcement for all users (avoids missing anyone). Otherwise use a dedicated group: create a group, turn on enforcement for it, add the relevant super users.
- **Enforce post-SSO verification for super-admin users:** super admins may still use IdP-initiated SSO, so turn on additional SSO verifications and 2-Step verification for all super admins. It may look redundant when the IdP enforces MFA, but helps if the IdP is compromised.
- **Don't restrict single sign-on by network mask:** with a network mask, only users with matching IP addresses are subject to SSO; others are prompted for a password. Users may control whether the mask applies by changing location or using a VPN, circumventing IdP MFA policies. Avoid network masks; to restrict access by IP address use an IP allow list at the external IdP or context-aware access for Google Cloud and Google Workspace.

## Options / Props

| Setting | Recommendation |
|---|---|
| SAML `NameID` | Primary email address (case sensitive) |
| Extra SAML attributes | Omit those not required by Google Sign-In |
| Issuer / audience | `google.com` by default; `google.com/a/DOMAIN` only for multiple accounts |
| IdP session vs Google session | IdP session shorter than Google session |
| Super-admin SSO | Disable via dedicated OU and SSO profile, or enforce post-SSO verification |
| Network masks | Avoid |

## Notes

- Source inconsistency: this source says to "keep the default setting to use `google.com` as the issuer and configure your external IdP to specify `google.com` as the audience in SAML assertions"; the source page https://docs.cloud.google.com/architecture/identity/single-sign-on gives `google.com` (or `google.com/a/DOMAIN`) as the Entity ID only for the legacy SAML profile, and for SAML profiles requires the "Unique entity ID of your SAML profile" (`https://accounts.google.com/samlrp/metadata?rpid=ID` or `https://accounts.google.com/samlrp/ID`, depending on the creation date). Apply the `google.com` issuer / audience recommendation, and the Issuer / audience row in Options / Props, to the legacy SAML profile only; for a SAML profile configure the IdP with the unique entity ID and ACS URL shown for that profile.
- Source: https://docs.cloud.google.com/architecture/identity/best-practices-for-federating (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Page 4 of 4 of this source. Default Google service session length is 14 days as stated by the source.
- Distance: Cloud Identity / Workspace admin settings and context-aware access (Chrome Enterprise Premium) are product topics of `gcp-foundation` and `gcp-security`.

## Related

- [best-practices-for-federating-lifecycles.md](./best-practices-for-federating-lifecycles.md)
- [best-practices-for-federating-map-identities.md](./best-practices-for-federating-map-identities.md)
- [patterns-for-authenticating-corporate-users-in-a-hybrid-environment.md](./patterns-for-authenticating-corporate-users-in-a-hybrid-environment.md)
