---
source: https://docs.cloud.google.com/architecture/identity/assessing-onboarding-plans
---

# Assessing Onboarding Plans

Onboarding existing and new identities to Cloud Identity or Google Workspace involves: preparing the accounts; setting up federation (if you use an external identity provider, IdP); creating user accounts for corporate identities; consolidating existing user accounts. This page helps decide the order of these steps and presents four plans.

## Signature / Usage

### Select an onboarding plan

Critical decisions:

- **Select a target architecture:** make Google your primary IdP, or use an external IdP.
- **Decide whether to migrate existing consumer accounts:** employees who haven't been on Cloud Identity / Google Workspace might use consumer accounts for Google services; to keep those accounts and their data you must migrate them.
- **Third decision (external IdP and migrating consumer accounts): federation first or migration first.**
  - Migrating consumer accounts requires the owner's consent; the more accounts, the longer it may take.
  - 100 or more consumer accounts: consider setting up federation before migrating. All new identities and each migrated account immediately benefit from single sign-on, two-step verification and other security features, quickly improving security posture. Downside: the IdP must be configured so existing user accounts can still be migrated, which can increase overall complexity.
  - Fewer than 100 consumer accounts: migration is expected to be reasonably quick; consider migrating before setting up federation, avoiding the extra IdP configuration complexity. Downside: delaying federation might slow improving the security posture.

Decision paths:

- Using Google as an IdP: plan 1.
- Not using Google as IdP and not migrating existing accounts: plan 2.
- Not using Google as IdP, migrating existing accounts, federation first: plan 3.
- Not using Google as IdP, migrating existing accounts, not federation first: plan 4.

### Plan 1: No federation

Use if you want to use Google as your primary IdP and might need to migrate existing user accounts.

1. Set up the required Cloud Identity or Google Workspace accounts (see best practices for planning accounts and organizations; see "Prepare your Cloud Identity or Google Workspace accounts" for creation and stakeholders).
2. If some identities have existing consumer accounts, don't create user accounts for them (that would result in a conflicting account). Start by creating user accounts for only a small initial set of identities, using the Admin Console rather than the API or batch upload, because the Admin Console warns about an impending creation of a conflicting account.
3. Start consolidating existing user accounts (see "Consolidating existing user accounts"). Steps 2 and 3 can be done in any order or in parallel.
4. Create user accounts for all remaining identities: manually in the Admin Console, or for many identities create users in batches by CSV file, automate with open source tools such as Google Apps Manager (GAM), or use the Directory API.

### Plan 2: Federation without user account consolidation

Use if you want an external IdP and don't need to migrate any existing user accounts.

1. Set up the required Cloud Identity or Google Workspace accounts.
2. Set up federation with the external IdP (typically automatic user account provisioning and SSO), following the best practices for federating.
3. Use the external IdP to create user accounts for all identities to onboard.
4. Ensure the identities in Cloud Identity or Google Workspace are a subset of the identities in the external IdP (see "Reconciling orphaned managed user accounts").

### Plan 3: Federation with user account consolidation

Use if you want an external IdP and need to migrate existing accounts but want federation first. Lets you start using SSO quickly: new and migrated accounts can immediately use SSO, and the IdP handles onboarding and offboarding. Compared with delayed federation, "this plan increases your risk of conflicting accounts or locked-out users" and requires careful attention when setting up federation.

1. Set up the required accounts.
2. Set up federation (provisioning and SSO). Because some identities have consumer accounts still to migrate, prevent the external IdP from interfering with consolidation; see "Assessing user account consolidation impact on federation". Follow the best practices for federating.
3. Use the external IdP to create user accounts for the initial set of identities, only for identities that don't have an existing user account.
4. Start consolidating existing user accounts. Steps 3 and 4 can be done in any order or in parallel.
5. Remove any special configuration applied to the federation setup to make it safe for account consolidation; all existing accounts are migrated, so it is no longer required.
6. Use the external IdP to create user accounts for all remaining identities.

### Plan 4: Delayed federation

Use if you want an external IdP and need to migrate existing accounts before setting up federation. Effectively a combination of no federation and federation without consolidation; key benefit over plan 3 is the lower risk of conflicting accounts or locked-out users. Downsides:

- SSO cannot be enabled before all relevant users have been migrated; depending on the number of unmanaged accounts and how quickly users react to transfer requests, migration might take days or weeks.
- During migration you create new user accounts in Cloud Identity / Google Workspace in addition to the external IdP, and disable or delete leavers in both. This redundant administration increases effort and can introduce inconsistencies.

Steps:

1. Set up the required accounts. If some identities have consumer accounts, don't create user accounts for them (conflicting accounts).
2. Create user accounts only for a small initial set of identities, using the Admin Console (it warns about conflicting accounts).
3. Start consolidating existing user accounts. Steps 2 and 3 can be done in any order or in parallel.
4. Set up federation (provisioning and SSO) following the best practices for federating. All existing accounts are already migrated, so no special configuration for account consolidation is needed.
5. Use the external IdP to create user accounts for all identities to onboard.

## Options / Props

| Plan | Google as IdP | Migrate existing accounts | Federation | Risk / trade-off named in the source |
|---|---|---|---|---|
| 1: No federation | Yes | Possibly | None | Create initial users in the Admin Console to avoid conflicting accounts |
| 2: Federation without user account consolidation | No | No | Set up before creating users | Identities in Cloud Identity / Workspace must be a subset of the IdP identities |
| 3: Federation with user account consolidation | No | Yes | First | Higher risk of conflicting accounts or locked-out users; quick SSO; IdP handles onboarding / offboarding |
| 4: Delayed federation | No | Yes | After migration | Lower conflict risk; SSO delayed (days or weeks); redundant administration |

| Number of consumer accounts to migrate (external IdP) | Suggested order |
|---|---|
| 100 or more | Consider setting up federation before migrating (plan 3) |
| Fewer than 100 | Consider migrating before setting up federation (plan 4) |

## Notes

- Source: https://docs.cloud.google.com/architecture/identity/assessing-onboarding-plans (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The tables in Options / Props summarize the source's prose; the source has no such table.
- "Consolidating existing user accounts", "Prepare your Cloud Identity or Google Workspace accounts", "Reconciling orphaned managed user accounts" and "Assessing user account consolidation impact on federation" are linked official pages not covered by this skill.

## Related

- [overview-assess-and-plan.md](./overview-assess-and-plan.md)
- [reference-architectures.md](./reference-architectures.md)
- [single-sign-on.md](./single-sign-on.md)
- [best-practices-for-planning-accounts.md](./best-practices-for-planning-accounts.md)
