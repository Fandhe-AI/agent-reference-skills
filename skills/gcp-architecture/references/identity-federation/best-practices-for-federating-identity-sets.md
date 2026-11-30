---
source: https://docs.cloud.google.com/architecture/identity/best-practices-for-federating
---

# Best Practices for Federating: Map Identity Sets

Part 2 of 4 of the federation best practices: which set of identities may authenticate to Google services, how to avoid conflicting accounts during consumer account migration, and how to keep Cloud Identity / Google Workspace identities a subset of the external IdP's identities.

## Signature / Usage

### Effective set of identities

The identities that can authenticate to Google services are the intersection of: (1) external identities that map to an identity in Cloud Identity / Google Workspace; (2) external identities the external IdP allows for SSO to Cloud Identity / Google Workspace. How SSO permission is controlled depends on the IdP (for example, Entra ID uses assignments; AD FS uses access control policies).

### Limit the set of identities that can authenticate to Google services

If only a subset of employees need Google services, restrict authentication to that set; this adds a layer of defense if an access control rule is accidentally too lax. Ways:

- Minimize the number of user accounts in Cloud Identity / Google Workspace: with no mapped user account, authentication fails even if the IdP permits SSO.
- Configure SSO in the IdP to minimize the users allowed to sign in.

The best approach depends on whether consumer accounts still need migrating.

### Limit the set of identities that you provision if you still need to migrate consumer accounts

A consumer account can be migrated only if no user account with the same identity exists in Cloud Identity / Google Workspace. Guidelines:

- Create new user accounts only for users that need them and are known not to have an existing consumer account.
- Avoid locking out migrated accounts by allowing SSO not only for users with user accounts in Cloud Identity / Google Workspace but also for all consumer accounts yet to be migrated.

The three nested sets in the source diagram: identities with a user account in Cloud Identity / Google Workspace (smallest), contained in identities able to authenticate, contained in identities with a user account in your IdP (largest). IdP-specific configuration for Active Directory, Entra ID or Okta is in a separate best practices guide for migrating consumer accounts.

### Prevent new consumer account sign-ups

Adding a domain to the account doesn't stop employees signing up for new consumer accounts with that domain; these show up as unmanaged users but can't use SSO or other configuration. Creating a user account with the same email address blocks such sign-up (for example, once `alice@example.com` exists, a consumer sign-up with that identity fails); without a corresponding user the sign-up succeeds.

When there are no more consumer accounts to migrate, prevent new sign-ups by:

- Limiting authentication: permit only relevant users to use SSO.
- Provisioning Cloud Identity / Google Workspace users for all employees, with the corporate email address as primary email address or alias; if possible keep accounts not enabled for SSO in a suspended state.

While still migrating, temporarily monitor new consumer sign-ups by capturing verification emails with envelope sender matching `*@idverification.bounces.google.com`: set up a filter in your email system and hold them for internal review. "The sender address used by verification emails might change in the future."

### Make Cloud Identity or Google Workspace identities a subset of the identities in your external IdP

User accounts can lack an IdP counterpart when: you create a user with a primary email that maps to no IdP user; or the IdP identity is deleted (for example the employee leaves). With SSO enabled all users except super admins are forced to use SSO, so such accounts are defunct but still risky:

- If SSO is temporarily or permanently disabled, the account can be used again, possibly letting a former employee sign in.
- Names can be reused: a new employee with the same name might get the former employee's username; federation treats accounts as the same if they map to the same primary email address, so the new employee might "inherit" existing data, settings and permissions.

Super-admin users are exempt from SSO but may still use IdP-initiated SSO, which makes them sensitive to name squatting if they lack an IdP counterpart. Example: Alice has super-admin `alice-admin@example.com` without two-step verification; Mallory, who doesn't know her password, creates an IdP user mapping to `alice-admin@example.com` and can use IdP-initiated SSO to authenticate as that identity.

Mitigation: make Cloud Identity / Google Workspace identities a subset of the IdP identities, best by mapping the entire user account lifecycle of the IdP to Cloud Identity / Google Workspace.

### Use dedicated super-admin users

Super-admin accounts have powerful permissions that also apply to the associated Google Cloud organization. Limit the number of administrators with super-admin access and use less-privileged accounts for daily administration. Create dedicated accounts, for example `alice@example.com` (regular permissions, everyday use) and `alice-admin@example.com` (super-user privileges, used only when required). To receive notification emails, configure Google Workspace or your email system so `alice-admin@example.com` is an alias or forwards to `alice@example.com`. Ensure both identities are recognized by the external IdP so the subset rule holds. Follow a naming scheme (for example add `-admin`) so audit logs show where and how they are used.

### Limit the number of service users in Google Workspace and Cloud Identity

The external IdP may contain accounts for machine users. The preferred way on Google Cloud for applications to authenticate and access Google APIs:

- A web application or tool accessing Google APIs on an end user's behalf: OAuth 2.0 or OpenID Connect (the application first solicits the user's consent).
- Access on behalf of the application itself: Google Cloud service accounts for authentication, granted access via IAM. With appropriate roles they can use any Cloud API. For APIs outside Google Cloud (for example Directory API or Drive API) use Google Workspace domain-wide delegation, which lets a service account act on behalf of a user. "Because delegation is a powerful privilege, we recommend that you use Google Workspace domain-wide delegation only in cases where the OAuth approach is not practical."
- Use a dedicated Cloud Identity / Google Workspace user for every service account enabled for domain-wide delegation; create it in the external IdP and provision it, keeping the subset rule. Avoid creating service users you don't intend to use for domain-wide delegation.

## Options / Props

| Situation | Guidance |
|---|---|
| Only a subset of employees needs Google services | Restrict authentication: fewer mapped user accounts and/or IdP SSO permission for fewer users |
| Consumer accounts still to migrate | Create accounts only for users known to have no consumer account; allow SSO also for consumer accounts yet to be migrated |
| No more consumer accounts to migrate | Permit SSO only for relevant users; provision users (corporate email as primary or alias) for all employees; suspend those not enabled for SSO if possible |
| Service access on end user's behalf | OAuth 2.0 / OpenID Connect |
| Service access on application's own behalf | Google Cloud service accounts + IAM; domain-wide delegation only if OAuth is impractical |

## Notes

- Source: https://docs.cloud.google.com/architecture/identity/best-practices-for-federating (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Page 2 of 4 of this source; see also `best-practices-for-federating-map-identities.md`.
- Domain-wide delegation lets a service account act on behalf of a user; the source recommends it only where OAuth is impractical.

## Related

- [best-practices-for-federating-map-identities.md](./best-practices-for-federating-map-identities.md)
- [best-practices-for-federating-lifecycles.md](./best-practices-for-federating-lifecycles.md)
- [best-practices-for-federating-sso-mfa.md](./best-practices-for-federating-sso-mfa.md)
