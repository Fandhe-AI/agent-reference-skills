---
source: https://docs.cloud.google.com/architecture/identity/reference-architectures
---

# Reference Architectures for Corporate Identity Management

Typical architectures for managing corporate identities. When using Google Cloud or other Google services you must decide which system is the identity provider (IdP) and which is the authoritative source.

## Signature / Usage

### Two core tenets

- An **authoritative source for identities**: the sole system used to create, manage and delete employee identities; identities may be propagated to other systems.
- A central **identity provider (IdP)**: the sole system for authentication, providing a single sign-on experience across applications.

### Use Google as an IdP

With Cloud Identity Premium or Google Workspace, Google can be the primary IdP. Google provides many ready-to-use integrations for popular third-party applications (Google Workspace Marketplace), and standard protocols (SAML, OAuth, OpenID Connect) integrate custom applications.

#### Google as IdP and authoritative source

- Cloud Identity Premium or Google Workspace manages users and groups.
- All Google services use it as the IdP; corporate applications and other SaaS services are configured to use Google as the IdP.
- User experience: redirect to Google Sign-In (email and password); if 2-step verification is enabled, a second factor such as a USB key or code; then redirect back to the protected resource.
- Advantages: full use of Google's multi-factor authentication and mobile device management features; no additional IdP, which might save money.
- Consider when: you already use Google Workspace for collaboration and productivity; there is no existing on-premises infrastructure or IdP to integrate with, or you want to keep it separate from all your resources on Google (Google Cloud, Google Ads, and so on); you don't need a human resources information system (HRIS) integration to manage identities.

#### Google as IdP with an HRIS as authoritative source

- Cloud Identity and Google Workspace provide APIs that let an HRIS and other systems take control of managing users and groups. The HRIS remains the single source of truth and automatically provisions users (optionally groups) to Cloud Identity or Google Workspace.
- All Google services use Cloud Identity Premium or Google Workspace as the IdP; apps and SaaS use Google as the IdP.
- User experience is equivalent to Google as IdP and authoritative source.
- Advantages: minimized administrative overhead by reusing existing HRIS workflows; full use of Google MFA and mobile device management; no additional IdP.
- Consider when: you have an existing HRIS or other system as the authoritative source; you already use Google Workspace; there is no existing on-premises infrastructure or IdP to integrate with or that you want to keep separate from your Google estate.

### Use an external IdP

If the organization already uses an IdP such as Active Directory, Microsoft Entra ID (formerly Azure AD), ForgeRock, Okta, or Ping Identity, integrate Google Cloud with it by federation. Federating a Cloud Identity or Google Workspace account lets employees use existing credentials to sign in to Google services such as Google Cloud, Google Marketing Platform, and Google Ads.

#### External IDaaS as IdP and authoritative source

- Cloud Identity or Google Workspace uses the identity-as-a-service (IDaaS) provider (for example ForgeRock, Okta, Ping Identity) as the IdP for SSO; the IDaaS automatically provisions users and groups; existing corporate apps and SaaS keep using the IDaaS as IdP. For Okta see "Okta user provisioning and single sign-on".
- User experience: Google Sign-In asks for the email address, redirects to the IDaaS sign-in page, the user authenticates (possibly with a second factor), then is redirected back to the protected resource.
- Advantages: SSO across Google services and other IDaaS-integrated apps; IDaaS multi-factor configuration automatically applies to Google Cloud; no password or credential synchronization with Google; the free version of Cloud Identity can be used.
- Consider when: you already use an IDaaS provider such as ForgeRock, Okta, or Ping Identity as your IdP.

#### Active Directory as IdP and authoritative source

- Google Cloud Directory Sync (GCDS) provisions users and groups from Active Directory to Cloud Identity or Google Workspace. GCDS is a free Google-provided tool that can run on Google Cloud or on-premises; synchronization is one-way so Active Directory remains the source of truth.
- Cloud Identity or Google Workspace uses Active Directory Federation Services (AD FS) for SSO; existing apps and SaaS can keep using AD FS as IdP.
- Variation: Active Directory Lightweight Directory Services (AD LDS) or a different LDAP directory with AD FS or another SAML-compliant IdP.
- User experience: Google Sign-In asks for the email address and redirects to AD FS; depending on AD FS configuration the employee sees a username/password screen, or AD FS tries to sign them in automatically from their Windows login; then redirect back.
- Advantages: SSO across Google services and the on-premises environment; AD FS multi-factor configuration applies to Google Cloud; no password sync; free Cloud Identity; because the APIs GCDS uses are publicly accessible, no hybrid connectivity between on-premises and Google Cloud is needed.
- Consider when: you have an existing Active Directory infrastructure; you want a seamless sign-in experience for Windows users.
- Best practices:
  - Active Directory and Cloud Identity use a different logical structure; understand the differences and assess which method of mapping domains, identities and groups suits you.
  - Synchronize groups in addition to users so IAM can use Active Directory group memberships to control access to Google Cloud resources.
  - Deploy and expose AD FS so corporate users can access it, "but don't expose it more than necessary"; AD FS need not be reachable from Cloud Identity / Google Workspace or from applications on Google Cloud.
  - Consider enabling Integrated Windows Authentication (IWA) in AD FS for automatic sign-in based on the Windows login.
  - If AD FS becomes unavailable, users might not be able to use the Google Cloud console or any resource that uses Google as IdP, so deploy and size AD FS and the domain controllers it relies on to meet availability objectives.
  - If you use Google Cloud for business continuity, relying on an on-premises AD FS might undermine the intent of an independent copy. Consider deploying replicas on Google Cloud: extend the existing Active Directory domain to Google Cloud and run GCDS there; run dedicated AD FS servers on Google Cloud using domain controllers running there; configure Cloud Identity to use those AD FS servers for SSO.

#### Entra ID as IdP with Active Directory as authoritative source

For Microsoft 365 or Azure customers whose on-premises Active Directory is connected to Entra ID, when all user accounts that might need Google Cloud access are already synchronized to Entra ID, reuse the integration by federating Cloud Identity with Entra ID.

- Entra ID provisions users and groups to Cloud Identity or Google Workspace (Entra ID itself might be integrated with on-premises Active Directory); Cloud Identity or Google Workspace uses Entra ID for SSO; existing apps and SaaS keep using Entra ID as IdP.
- User experience: Google Sign-In asks for the email address and redirects to the sign-in page of AD FS (as the source words it); depending on how on-premises Active Directory is connected to Entra ID, Entra ID may prompt for username and password or redirect to an on-premises AD FS; then redirect back.
- Advantages: SSO across Google services, Entra and on-premises; Entra ID MFA configuration applies to Google Cloud; no additional on-premises software; reuse of multi-domain / multi-forest Entra ID Connect configuration; no password sync; free Cloud Identity; the Google Cloud console can be surfaced as a tile in the Office 365 portal; because the APIs Entra ID uses are publicly accessible, no hybrid connectivity between Entra and Google Cloud is needed.
- Consider when: you already use Entra ID integrated with an existing Active Directory; you want a seamless sign-in experience across Entra and Google Cloud.
- Best practices: Entra ID and Cloud Identity use a different logical structure, so assess how to map domains, identities and groups; synchronize groups in addition to users; if you use Google Cloud for business continuity, relying on Entra ID for authentication might undermine the intent of an independent copy.

## Options / Props

| Architecture | IdP | Authoritative source | Provisioning / SSO | Consider when |
|---|---|---|---|---|
| Google as IdP and authoritative source | Cloud Identity Premium / Google Workspace | Cloud Identity Premium / Google Workspace | Users and groups managed in Cloud Identity Premium / Google Workspace | Already on Google Workspace; no on-premises IdP to integrate; no HRIS integration needed |
| Google as IdP with HRIS | Cloud Identity Premium / Google Workspace | HRIS | HRIS uses Cloud Identity / Workspace APIs | Existing HRIS is the source of identities |
| External IDaaS | IDaaS (ForgeRock, Okta, Ping Identity) | IDaaS | IDaaS provisions; SAML SSO | Already use an IDaaS |
| Active Directory | AD FS | Active Directory | GCDS (one-way sync); AD FS SSO | Existing Active Directory; seamless Windows sign-in |
| Entra ID with Active Directory | Entra ID | Active Directory (via Entra ID) | Entra ID provisions and SSO | Entra ID already integrated with Active Directory |

## Notes

- Source inconsistency: the source says "Synchronize groups in addition to users" so IAM can use group memberships in Active Directory or Entra ID to control access; the IAM groups best practices (https://docs.cloud.google.com/iam/docs/groups-best-practices, retrieved 2026-11-30) state that external-IdP provisioning should be avoided for access groups (it causes delays of hours and divergence) and that only organizational and enforcement groups should be provisioned externally. Do not synchronize groups that grant IAM access without weighing that delay. Keep externally synchronized groups to organizational and enforcement groups and manage access groups with self-service tooling. IAM groups are covered by gcp-foundation.
- Source: https://docs.cloud.google.com/architecture/identity/reference-architectures (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Distance: federation setup steps are in the federation pages of this category (`identity-federation`); product-level Cloud Identity / Workforce Identity Federation setup belongs to `gcp-foundation`.

## Related

- [identity.md](./identity.md)
- [overview-google-authentication.md](./overview-google-authentication.md)
- [single-sign-on.md](./single-sign-on.md)
- [best-practices-for-planning-accounts.md](./best-practices-for-planning-accounts.md)
- [best-practices-for-planning-organizations.md](./best-practices-for-planning-organizations.md)
