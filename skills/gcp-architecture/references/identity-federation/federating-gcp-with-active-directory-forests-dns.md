---
source: https://docs.cloud.google.com/architecture/identity/federating-gcp-with-active-directory-introduction
---

# Federating Google Cloud with Active Directory: Federation, Forests and DNS Domains

Part 1 of 2: how to configure Cloud Identity or Google Workspace to use Active Directory as IdP and authoritative source, how to map Active Directory forests, and how to map DNS domains. Assumes familiarity with Active Directory. Users, groups and organizational units are in `federating-gcp-with-active-directory-users-groups.md`.

## Signature / Usage

### Implement federation

Federating user identities lets you automate maintenance of Google identities and tie their lifecycle to existing Active Directory users. Two pieces:

- **Provisioning users:** relevant users and groups are synchronized periodically from Active Directory to Cloud Identity / Google Workspace, so a new user can be referenced in Google Cloud before first login and deletions are propagated. Provisioning is one way (Active Directory to Google Cloud, not back) and does not include passwords; Active Directory remains the only system managing credentials.
- **Single sign-on:** Google Cloud delegates authentication to Active Directory using SAML, so only Active Directory manages credentials and enforces policies or multi-factor authentication (MFA). The user must have been provisioned before sign-on succeeds.

Tools: Google Cloud Directory Sync (GCDS), a free Google-provided tool that synchronizes, communicates with Google Cloud over SSL and usually runs in the existing environment; and Active Directory Federation Services (AD FS), part of Windows Server, usually run in the existing environment. Because the APIs are public and SAML is open, many other tools exist; this guide focuses on GCDS and AD FS.

### Logical structure of Active Directory

The top-level component is the *forest*, a container for one or more domains that derives its name from the forest root domain. Domains in a forest trust each other, so users authenticated in one domain can access resources in another. Unless forests are connected by cross-forest trusts, separate forests don't trust each other by default. Domains are containers for managing resources and are considered administrative boundaries; multiple domains in a forest are one way to simplify administration or enforce additional structure, but domains don't represent security boundaries.

### Logical structure of Google Cloud

- Organizations (further segmented by folders and projects) are containers for all resources and serve a purpose similar to Active Directory domains.
- Active Directory treats users as resources, so user management and authentication are tied to domains. Google Cloud doesn't manage users in an organization (except service accounts) and relies on Cloud Identity or Google Workspace, whose account is a private directory of users and groups; administrators control the lifecycle and configuration of users and groups and how authentication is performed.
- Creating a Cloud Identity / Google Workspace account automatically creates a Google Cloud organization; the two share the same name and are tied to each other. A Google Cloud organization may reference users and groups from other accounts.

### Integrate Active Directory and Google Cloud

Despite certain similarities, no single mapping between the two structures works equally well in all scenarios; the right approach depends on: how to map domains and forests to Cloud Identity / Google Workspace accounts; how to map DNS domains; how to map users; how to map groups.

### Map forests

- **Single forest, single domain:** map the forest to a single Cloud Identity / Google Workspace account (basis for one Google Cloud organization). Typically one GCDS instance and one AD FS instance or fleet.
- **Single forest, multiple domains:** (one or more domain trees) map the whole forest to a single account. Domain controllers serve only their local domain; global catalog servers serve all domains in the forest but with partial data lacking certain LDAP attributes, which can affect how GCDS synchronizes groups. Requires one or more GCDS instances (depending on group mapping) but only a single AD FS instance or fleet.
- **Multiple forests with cross-forest trust:** if all forests have a bidirectional trust, map everything to a single account. Global catalog scope is limited to a single forest, so at least one GCDS instance per forest is needed; a single AD FS instance or fleet suffices because cross-forest trusts allow authentication across forests. The same applies if forests lack cross-forest trust but all relevant domains are connected through external trusts.
- **Multiple forests without cross-forest trust:** a single AD FS instance can't handle all forests, so each forest must map to a separate Cloud Identity / Google Workspace account, with at least one GCDS instance and one AD FS server or fleet per forest. Each account creates a separate organization; usually select one organization and associate it with the other accounts, creating an organization federated with multiple forests; the other organizations remain unused.

### Map DNS domains

DNS plays a crucial role both in Active Directory and for Cloud Identity and Google Workspace; the second factor to look at is how to share or map DNS domains.

#### Usage of DNS domains in Active Directory

DNS domains in an Active Directory forest are used in multiple places:

- **Active Directory DNS domains:** each AD domain corresponds to a DNS domain (global like `corp.example.com` or local like `corp.local`, `corp.internal`).
- **Mail exchange (MX) domains:** email address domains; sometimes the AD DNS domain, often a different shorter domain such as `example.com`. Ideally users have the address in the optional `mail` attribute.
- **UPN suffix domains:** used for User Principal Names (UPN), default is the user's AD DNS domain (`john@corp.example.com`); a forest can use additional suffix domains matching neither AD DNS nor MX domains. UPNs are optional, stored in `userPrincipalName`.
- **Endpoint domains:** names of public-facing servers such as AD FS (for example `login.external.example.com`); may overlap with the others or be entirely different.

#### Usage of DNS domains in Google Cloud

Google Sign-In identifies users by email addresses (globally unique and usable for notifications) and chooses the directory or IdP from the domain part (for `gmail.com`, the Gmail directory). A Cloud Identity / Google Workspace account must be associated with custom domains of three kinds:

- **Primary domain:** identifies the account and names the Google Cloud organization; specified at sign-up.
- **Secondary domain:** other domains associated with the account; each user belongs to the primary or a secondary domain. `johndoe@example.com` and `johndoe@secondary.example.com` are separate users when `example.com` is primary and `secondary.example.com` secondary.
- **Alias domain:** an alternate name for another domain; `johndoe@example.com` and `johndoe@alias.example.com` are the same user if `alias.example.com` is an alias domain of `example.com`.

Requirements for all domains: valid global DNS names (administrative access to the DNS zones may be needed to verify ownership); a domain such as `example.com` can refer to only one directory (different subdomains can refer to different directories); primary and secondary domains should have a valid MX record so mail to addresses on them can be delivered.

## Options / Props

| Forest topology | Cloud Identity / Workspace accounts | GCDS instances | AD FS instance / fleet |
|---|---|---|---|
| Single forest, single domain | 1 | Typically 1 | 1 |
| Single forest, multiple domains | 1 | One or more (depends on group mapping) | 1 |
| Multiple forests with cross-forest trust (or external trusts) | 1 | At least 1 per forest | 1 |
| Multiple forests without cross-forest trust | 1 per forest | At least 1 per forest | 1 per forest |

| Cloud Identity / Workspace domain type | Role |
|---|---|
| Primary | Identifies the account; names the organization |
| Secondary | Additional domain; its users are separate users |
| Alias | Alternate name of another domain; same users |

## Notes

- Source: https://docs.cloud.google.com/architecture/identity/federating-gcp-with-active-directory-introduction (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Page 1 of 2 of this source. The source includes decision graphs (number of accounts / GCDS / AD FS instances, and domains to configure); only the text criteria above are available here.
- Distance: GCDS and AD FS configuration steps (synchronizing accounts, configuring SSO) are separate official guides not covered here; product-level setup belongs to `gcp-foundation`.

## Related

- [federating-gcp-with-active-directory-users-groups.md](./federating-gcp-with-active-directory-users-groups.md)
- [federating-gcp-with-azure-active-directory-structure-domains.md](./federating-gcp-with-azure-active-directory-structure-domains.md)
- [best-practices-for-federating-map-identities.md](./best-practices-for-federating-map-identities.md)
