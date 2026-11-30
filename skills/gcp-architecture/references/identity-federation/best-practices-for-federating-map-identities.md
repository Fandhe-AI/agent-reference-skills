---
source: https://docs.cloud.google.com/architecture/identity/best-practices-for-federating
---

# Best Practices for Federating: Map Identities

Part 1 of 4 of the federation best practices: how to map identities between an external identity provider (IdP) and Cloud Identity or Google Workspace. The guidance builds on the best practices for planning Cloud Identity / Google Workspace accounts.

## Signature / Usage

### What federation entails

Instead of manually creating and maintaining user accounts for each employee, federate Cloud Identity or Google Workspace with an external IdP such as Active Directory or Microsoft Entra ID (formerly Azure Active Directory). Setting up federation typically means: automatically provisioning relevant user accounts from an external authoritative source to Cloud Identity / Google Workspace; enabling users to authenticate to Google services with an external IdP. A Cloud Identity or Google Workspace account is a directory of users; individual user accounts are "users" or "user accounts".

### Identity of a managed user account

- Defined by the primary email address (shown as **Google Account email**); valid only if it uses one of the domains added to the account.
- It is the username users enter when signing in. Alternate email addresses or aliases are not identities and can't be used to sign in.
- Administrator notifications (for example, announcing a potential security risk) are sent to the primary email address only.
- For SSO and automatic provisioning you must map identities in the external IdP to identities in Cloud Identity / Google Workspace.

### Use the same identity across all federated systems

- A mapping only requires that the SAML assertion supplied by the IdP contains a `NameID` claim whose value matches the primary email address of an existing Cloud Identity / Google Workspace user; the IdP may use any logic to derive `NameID`.
- Many IdPs use email addresses (RFC 822-compliant names): the `userPrincipalName` attribute in Active Directory (usable to sign in to Windows or AD FS); the `UserPrincipalName` attribute in Entra ID.
- If IdP users already rely on an email address as identity, use the same identity as the primary email address in Cloud Identity / Google Workspace. Advantages:
  - Sign-in screens: users first give the primary email address, are redirected to the IdP, and may see another sign-on screen. Different email addresses across steps can confuse end users; a common identity hides the technical differences between IdPs.
  - Easier correlation of Google Cloud audit logs with on-premises logs.
  - Applications on-premises and on Google Cloud exchanging user identities avoid the extra complexity of mapping identifiers.
- For mapping Active Directory or Entra ID users, see the respective federation guides.

### Ensure that identities use routable email addresses

Google Cloud delivers notification emails to the primary email address, for example: budget alerts (to Billing Admins and Billing Users when a threshold is crossed); payment notifications (to payment users configured for the billing account); project invitations (when the Project Admin role is assigned to a user in a different Cloud Identity / Google Workspace account than the project's organization, the user must accept the invite via a link before the role takes effect); replies to support cases and other Support notifications.

- Google Workspace with properly configured DNS MX records: notification emails reach the user's Gmail inbox.
- Cloud Identity users: Google Cloud also attempts delivery, but the email must be handled by your existing email infrastructure. Ensure all domains added to Cloud Identity have DNS MX records pointing to your existing email system, and that the primary email address of each Cloud Identity user matches an existing mailbox (otherwise configure an alias in your email system).
- If impractical, consider adding Google Workspace to the existing Cloud Identity account and assigning Workspace licenses to the key users in charge of billing or support.

### Assess migration options for existing consumer accounts

Employees who used Google services such as Google Ad Manager, Google AdSense or Google Analytics before your organization signed up for Cloud Identity / Google Workspace may use consumer accounts. Using consumer accounts for business purposes can be risky (see "Assessing your existing Google accounts"). Options:

- Keep the consumer accounts as they are, accepting potential risks.
- Migrate the accounts to Cloud Identity or Google Workspace by initiating a transfer.
- Force the owners of unmanaged user accounts to change their email address to use a different domain.

The decision influences how and in what sequence you set up federation: assess existing consumer accounts before creating user accounts or setting up SSO.

## Options / Props

| Notification type | Delivered to |
|---|---|
| Budget alerts | Billing Admins and Billing Users |
| Payment notifications | Payment users configured for the billing account |
| Project invitations | The invited user (must accept before the role takes effect) |
| Support replies and other Support notifications | The user's primary email address |

| Mail setup | What to ensure |
|---|---|
| Google Workspace | DNS MX records configured; mail goes to Gmail inbox |
| Cloud Identity | MX records for all added domains point to existing email system; primary address matches a mailbox or has an alias |

## Notes

- Source: https://docs.cloud.google.com/architecture/identity/best-practices-for-federating (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Pages 2 to 4 of this source: `best-practices-for-federating-identity-sets.md`, `best-practices-for-federating-lifecycles.md`, `best-practices-for-federating-sso-mfa.md`.
- Distance: Workforce Identity Federation (federation without Cloud Identity accounts) is a product topic of `gcp-foundation`; this guide is about federating Cloud Identity / Google Workspace.

## Related

- [best-practices-for-federating-identity-sets.md](./best-practices-for-federating-identity-sets.md)
- [best-practices-for-federating-lifecycles.md](./best-practices-for-federating-lifecycles.md)
- [best-practices-for-federating-sso-mfa.md](./best-practices-for-federating-sso-mfa.md)
- [federating-gcp-with-active-directory-forests-dns.md](./federating-gcp-with-active-directory-forests-dns.md)
- [federating-gcp-with-active-directory-users-groups.md](./federating-gcp-with-active-directory-users-groups.md)
- [federating-gcp-with-azure-active-directory-structure-domains.md](./federating-gcp-with-azure-active-directory-structure-domains.md)
- [federating-gcp-with-azure-active-directory-users-groups.md](./federating-gcp-with-azure-active-directory-users-groups.md)
