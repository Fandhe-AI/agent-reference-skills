---
source: https://docs.cloud.google.com/architecture/landing-zones/decide-how-to-onboard-identities
---

# Decide how to onboard identities to Google Cloud

Identity provisioning options for Google Cloud and the decisions to make when onboarding users to Cloud Identity or Google Workspace. Two decisions: your identity architecture, and how to consolidate existing user accounts. Part of the landing zone series; for architects and technical practitioners managing identities.

## Signature / Usage

### Decision points for identity onboarding

- Your identity architecture.
- How to consolidate existing user accounts.

### Overview

- Google Cloud uses Google Sign-In to authenticate users, the same identity provider (IdP) that other Google services such as Gmail or Google Ads use.
- Some users might already have a private Google account, but "we strongly advise against letting them use their private accounts when they access Google Cloud." Onboard users to Cloud Identity or Google Workspace to control the lifecycle and security of accounts.
- Provisioning identities is complex; your strategy might need more detail than this guide. See the identity and access management overview in Architecture Center.

### Decide on your identity architecture

#### Option 1: Use Google as your primary source for identities (no federation)

- Create user accounts directly in Cloud Identity or Google Workspace; Google is your source of identities and primary IdP. Both offer ready-to-use integrations for popular third-party applications and standard protocols (SAML, OAuth, OpenID Connect) for custom applications.
- Use when: your organization already has identities in Google Workspace; has no existing IdP; or has an IdP but wants to start quickly with a small subset of users and federate later.
- Avoid when you have an existing IdP that you want to use as the authoritative source for identities.

#### Option 2: Use Cloud Identity federation with an external identity provider

- Federation establishes trust between IdPs so a user's identities in different systems can be linked. Users use their existing identity and credentials to sign in to Google Cloud and other Google services.
- "Super administrator accounts always bypass single-sign-on (SSO)."
- Use when: you have an existing IdP such as Active Directory, Microsoft Entra ID, ForgeRock, Okta or Ping Identity; and you want employees to use existing credentials to sign in to Google Cloud and other Google services such as Google Ads and Google Marketing Platform.
- Avoid when your organization doesn't have an existing IdP.

#### Option 3: Use Workforce Identity Federation with an external identity provider

- Federates a Google Cloud organization with an external IdP directly, without Cloud Identity or Google Workspace.
- Use when: you don't want to federate with Cloud Identity; you have an existing IdP; your Google services support Workforce Identity Federation.
- Avoid when your organization has no existing IdP or users require access to other Google services such as Google Workspace or Google Ads.

### Decide how to consolidate existing user accounts

- If you haven't used Cloud Identity or Google Workspace, employees might use *consumer accounts*: accounts fully owned and managed by the people who created them. They're not under organizational control and might hold both personal and corporate data, so decide how to consolidate them. Assess them first (Assessing existing user accounts).

#### Option 1: Consolidate a relevant subset of consumer accounts

- To keep consumer accounts and manage them under corporate policy, migrate them to Cloud Identity or Google Workspace. Because this can be time consuming, first evaluate which users are relevant for your planned Google Cloud deployment and consolidate only those.
- Use when: the transfer tool for unmanaged user accounts shows many consumer accounts but only a subset will use Google Cloud; you want to save time.
- Avoid when: you have no consumer accounts in your domain; or you want all data from all consumer accounts consolidated to managed accounts before starting Google Cloud.

#### Option 2: Consolidate all accounts through migration

- Migrate all consumer accounts to managed accounts.
- Use when: the transfer tool shows only a few consumer accounts; you want to restrict the use of consumer accounts.
- Avoid when you want to save time in the consolidation process.

#### Option 3: Consolidate all accounts through eviction

- Evict when users who created consumer accounts should keep full control of their accounts and data, and you don't want to transfer any data to be managed by your organization. To evict, create a managed user identity of the same name without migrating the user account first.
- Use when: you want new managed accounts without transferring existing consumer data; you want to restrict the Google services available in your organization while users keep their data and keep using services with the consumer accounts they created.
- Avoid when consumer accounts have been used for corporate purposes and might have access to corporate data.

### Best practices for onboarding identities

- **Select a suitable onboarding plan that works for your organization**: choose a high-level plan to onboard identities (see Assessing onboarding plans). If you plan to use an external IdP and have user accounts to migrate, see Assessing the impact of user account consolidation on federation.
- **Protect user accounts** after onboarding:
  - Implement security best practices for Cloud Identity administrative accounts.
  - Implement 2-Step Verification and follow best practices when combined with federating identities.
  - Export your Google Workspace or Cloud Identity audit logs to Cloud Logging by enabling data sharing.

## Options / Props

### Identity architecture options

| Option | Use when | Avoid when |
|---|---|---|
| Google as primary IdP (no federation) | Identities already in Google Workspace; no existing IdP; existing IdP but want to start quickly with a small subset and federate later | You have an existing IdP to use as the authoritative source |
| Cloud Identity federation with an external IdP | Existing IdP (Active Directory, Microsoft Entra ID, ForgeRock, Okta, Ping Identity); employees should use existing credentials for Google Cloud and other Google services | No existing IdP |
| Workforce Identity Federation | Don't want to federate with Cloud Identity; have an IdP; your Google services support Workforce Identity Federation | No existing IdP, or users need other Google services such as Google Workspace or Google Ads |

### Consumer account consolidation options

| Option | Use when | Avoid when |
|---|---|---|
| Consolidate a relevant subset | Many consumer accounts but only a subset will use Google Cloud; want to save time | No consumer accounts; want all data consolidated before starting Google Cloud |
| Consolidate all through migration | Only a few consumer accounts; want to restrict consumer account use | Want to save time |
| Consolidate all through eviction | New managed accounts without transferring data; restrict Google services while users keep consumer data | Consumer accounts were used for corporate purposes and might access corporate data |

## Notes

- Source inconsistency: the source says "Super administrator accounts always bypass single-sign-on (SSO)."; the federation best practices page (https://docs.cloud.google.com/architecture/identity/best-practices-for-federating, retrieved 2026-11-30) states that super admins "are never redirected to an external IdP and are prompted for a password instead" for service provider-initiated single sign-on, but that if single sign-on has been enabled for the account, "all users of that account are allowed to use IdP-initiated single sign-on, including super admins." Do not assume that the external IdP can never authenticate super admins: if you do not plan IdP-initiated SSO for them, assign a dedicated organizational unit with an SSO profile that disables SSO; otherwise enforce post-SSO verification and 2-Step Verification for super admins (see identity-federation/best-practices-for-federating-sso-mfa.md in this skill).
- Source: https://docs.cloud.google.com/architecture/landing-zones/decide-how-to-onboard-identities (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Further reading linked by the source: https://docs.cloud.google.com/architecture/identity, https://docs.cloud.google.com/architecture/identity/best-practices-for-federating, https://docs.cloud.google.com/architecture/identity/assessing-onboarding-plans, https://docs.cloud.google.com/architecture/identity/overview-consolidating-accounts, https://docs.cloud.google.com/architecture/identity/migrating-consumer-accounts, https://docs.cloud.google.com/architecture/identity/evicting-consumer-accounts
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Workforce Identity Federation product docs: https://docs.cloud.google.com/iam/docs/workforce-identity-federation (gcp-foundation).

## Related

- [landing-zones.md](./landing-zones.md)
- [decide-resource-hierarchy.md](./decide-resource-hierarchy.md)
