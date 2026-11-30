---
source: https://docs.cloud.google.com/architecture/identity/best-practices-for-federating
---

# Best Practices for Federating: Map User Account Lifecycles

Part 3 of 4 of the federation best practices: keep the lifecycle of user accounts in Cloud Identity / Google Workspace aligned with the lifecycle in the external IdP.

## Signature / Usage

### IdP lifecycle

Typically mirrors employment: (1) a new account is created for a joiner; (2) the account might be suspended temporarily and reactivated (for example leave); (3) when the user leaves, the account is deleted or kept suspended for a retention period before final deletion.

### Designate your external IdP as the source of truth

Many HR information systems (HRIS), IdPs and adapters only support one-way provisioning (changes propagate to Cloud Identity / Google Workspace, not back). To prevent inconsistencies, exclusively use the external IdP (or HRIS) to create, modify or delete users and rely on automated provisioning; this limits inconsistencies and manual modifications being overridden.

### Automate user provisioning to Cloud Identity or Google Workspace

An account must exist in Cloud Identity / Google Workspace before a user can use SSO. Automating provisioning: keeps Cloud Identity / Google Workspace identities always a subset of the IdP identities; minimizes mismatches (for example a misspelled email address causing sign-in problems); minimizes manual effort.

- With an HRIS managing onboarding: configure the HRIS to provision accounts to both the external IdP and Cloud Identity / Google Workspace. The HRIS must provision so accounts properly map to each other and decide which accounts to provision.
- Independent of an HRIS: use the external IdP as the authoritative source for provisioning; mapping of user accounts and account sets is managed in the IdP or by the adapter.
- With Active Directory as IdP, use Google Cloud Directory Sync. Other IdPs such as Entra ID or Okta have built-in adapters for provisioning to Google Workspace; because Google Workspace and Cloud Identity share a platform and APIs, the adapters also work for Cloud Identity.

### Propagate suspension events to Cloud Identity or Google Workspace

Suspending the employee in the external IdP revokes SSO but might not fully revoke access:

- An active browser session continues to work; already obtained OAuth tokens remain valid.
- With super-admin privileges, or if network masks are configured, the employee might still sign on with a password.
- The account may still receive notifications from Google Cloud, including budget alerts.
- With a Google Workspace license, email keeps being delivered, the user stays in the address book and may still be listed as available in Google Calendar.
- If you allow less secure apps, the user might still access Gmail, Google Calendar and other data with app passwords.

To fully revoke access: whenever an account is suspended in the IdP, suspend the corresponding Cloud Identity / Google Workspace account (this terminates active browser sessions, invalidates tokens and revokes all other access); likewise reactivate it when reactivated in the IdP. Suspension is non-destructive: data is retained, Workspace licenses stay attached, roles in Google Cloud remain unchanged.

### Propagate deletion events to Cloud Identity or Google Workspace

If a user is deleted in the IdP but not in Cloud Identity / Google Workspace, identities stop being a subset of the IdP's. A new employee with the same name might reuse the username and map to the old account, gaining access to the old employee's data and settings. Avoid orphans by deleting the Cloud Identity / Google Workspace user as soon as the IdP account is deleted.

"Deleting a Cloud Identity or Google Workspace user is a destructive operation that can only be undone within a certain time period." Depending on the services used, deletion might permanently delete data and might not meet compliance requirements. To retain settings and data for a period before permanent deletion, either:

- Delay deletion in the IdP by keeping the user suspended for a retention period; delete in both after it elapses.
- When deleting in the IdP, suspend the Cloud Identity / Google Workspace user and change its primary email address to a name unlikely to cause a conflict (for example rename `alice@example.com` to `obsolete-yyyymmdd-alice@example.com`, where `yyyymmdd` is the deletion date in the IdP); keep it suspended for the retention period, then delete.

To preserve Google Workspace data for suspended users, keep the Workspace license assigned or switch it to an Archived User license so that Google Workspace Vault retention rules continue to apply and the user's data is preserved.

## Options / Props

| Event in the external IdP | Action in Cloud Identity / Google Workspace |
|---|---|
| Account created | Provision automatically (HRIS to both, or IdP as authoritative source / GCDS / built-in adapter) |
| Account suspended | Suspend the corresponding account (terminates sessions, invalidates tokens, non-destructive) |
| Account reactivated | Reactivate the corresponding account |
| Account deleted | Delete the corresponding account as soon as the IdP account is deleted; to retain data for a retention period, keep the user suspended in the IdP first, or suspend and rename (`obsolete-yyyymmdd-<name>`) before deleting |

## Notes

- Source: https://docs.cloud.google.com/architecture/identity/best-practices-for-federating (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Page 3 of 4 of this source. Deletion is destructive and reversible only within a limited period; check compliance requirements before deleting.

## Related

- [best-practices-for-federating-identity-sets.md](./best-practices-for-federating-identity-sets.md)
- [best-practices-for-federating-sso-mfa.md](./best-practices-for-federating-sso-mfa.md)
- [federating-gcp-with-active-directory-forests-dns.md](./federating-gcp-with-active-directory-forests-dns.md)
- [federating-gcp-with-active-directory-users-groups.md](./federating-gcp-with-active-directory-users-groups.md)
