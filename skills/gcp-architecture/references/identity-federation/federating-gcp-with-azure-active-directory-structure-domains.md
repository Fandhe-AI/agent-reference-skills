---
source: https://docs.cloud.google.com/architecture/identity/federating-gcp-with-azure-active-directory
---

# Federating Google Cloud with Microsoft Entra ID: Federation, Tenants and DNS Domains

Part 1 of 2: configuring Cloud Identity or Google Workspace to use Microsoft Entra ID (formerly Azure AD) as IdP and source for identities, mapping Entra ID tenants, and mapping DNS domains. Users and groups are in `federating-gcp-with-azure-active-directory-users-groups.md`.

## Signature / Usage

### Implement federation

Federation automates maintenance of Google identities and ties their lifecycle to existing Entra ID users. Two pieces:

- **Provisioning users:** relevant users and groups are synchronized periodically from Entra ID to Cloud Identity / Google Workspace, including users created in Entra ID or synchronized from Active Directory to Entra ID, so they can be referenced in Google Cloud before first login; user deletions are being propagated. One-way (Entra ID to Google Cloud) and no passwords.
- **Single sign-on (SSO):** Google Cloud delegates authentication to Entra ID using SAML. Depending on the Entra ID configuration, Entra ID might perform authentication itself, use pass-through authentication or password hash synchronization, or delegate to an on-premises AD FS server. This avoids synchronizing passwords to Google Cloud and ensures Entra ID / AD FS policies and multi-factor authentication (MFA) are enforced.

The document refers to the *Google Cloud/G Suite Connector by Microsoft* gallery app from the Microsoft Azure Marketplace, "a Microsoft product and is not maintained or supported by Google".

### Logical structure of Microsoft Entra ID

One or more tenants (also called directories) are the top-level structure, administrative boundaries and containers for users, groups, resources and resource groups. Each tenant has at least one DNS domain, reflected in user principal names (UPNs, `name@domain`, where `domain` is one of the tenant's DNS domains). Multiple tenants are common to distinguish parts of the organization, to separate production from development and testing resources, or to integrate multiple forests of an on-premises Active Directory.

### Logical structure of Google Cloud

- Organizations (segmented by folders and projects) are containers for all resources but, except for service accounts, aren't used to manage users and groups, unlike tenants.
- For users and groups Google Cloud relies on Cloud Identity / Google Workspace, whose account is a private directory; administrators control the lifecycle and configuration of users and groups and how authentication is performed.
- Creating an account automatically creates a Google Cloud organization with the same name, tied to it; the organization may reference users and groups from other accounts.

### Integrate Microsoft Entra ID and Google Cloud

No single mapping works equally well in all scenarios; the right approach depends on: how to map Entra ID tenants to Cloud Identity / Google Workspace accounts; how to map DNS domains; how to map users; how to map groups. Google Cloud interacts only with Entra ID, not with your on-premises Active Directory, so how you mapped the forests and domains of on-premises Active Directory to Entra ID is of minor concern.

### Map Microsoft Entra ID tenants

- **Single tenant:** map to a single Cloud Identity / Google Workspace account and federate; it is the basis for a single Google Cloud organization.
- **Multiple tenants:** mapping several tenants to one account (N:1) is possible but can weaken tenant isolation: tenants allowed to create and modify users in one account can interfere with each other's changes. "Typically, a better approach" is a separate account per tenant, federated pairwise. Each account creates a separate organization; usually select one organization and associate it with the other accounts (the others remain unused), which is often more practical than several organizations.
- **External users (Entra ID B2B):** guests get a generated UPN of the form `prefix#EXT#@tenant.onmicrosoft.com`. Limitations when provisioning guests: their UPN can't map to Cloud Identity / Google Workspace email addresses because `onmicrosoft.com` can't be added and verified there, so map users by an attribute other than the UPN; if a guest is suspended in its home tenant, the corresponding user in Cloud Identity / Google Workspace might remain active and access might not be properly revoked. Better: multiple Cloud Identity / Google Workspace accounts, each federated with a different tenant (see "Microsoft Entra ID B2B user provisioning and single sign-on"). An external user needs no user account in Cloud Identity / Google Workspace to get access: unless restricted by policy, add the external user directly as a member to projects, folders or the organization if they have a Google identity.

### Map DNS domains

DNS plays a crucial role both for Entra ID and for Cloud Identity and Google Workspace; the second factor to look at is how to share or map DNS domains.

#### Usage of DNS domains in Google Cloud

Google Sign-In uses email addresses to identify users (globally unique and used for notifications) and picks the directory or IdP from the domain part. Cloud Identity / Google Workspace accounts are associated with custom domains of three kinds:

- **Primary domain:** identifies the account; names the Google Cloud organization.
- **Secondary domain:** other domains; `johndoe@example.com` and `johndoe@secondary.example.com` are separate users.
- **Alias domain:** alternate name of another domain; `johndoe@example.com` and `johndoe@alias.example.com` are the same user.

All domains must be valid global DNS names (DNS zone administrative access might be needed to verify ownership); a domain such as `example.com` can refer to only one directory (subdomains may refer to different ones); primary and secondary domains should have a valid MX record.

#### Usage of DNS domains in Microsoft Entra ID

Cloud Identity and Google Workspace use DNS similarly to how Entra ID relies on DNS to distinguish tenants and associate usernames with tenants. Two notable differences:

1. **Initial domains:** an Entra ID tenant has an *initial domain*, a subdomain of `onmicrosoft.com`, which you don't own. Cloud Identity requires that you own all associated domains, so an `onmicrosoft.com` subdomain can't be registered.
2. **Domains used in user identifiers:** Entra ID distinguishes email addresses (MOERAs, Microsoft Online Email Routing Addresses, used only for delivering email) and UPNs (identify users, used in the sign-on form); both are RFC 822 format. The UPN suffix must match a registered tenant domain; the email address needn't. Cloud Identity / Google Workspace use the email address as identifier, so its domain must match a registered domain of the account.

A tenant and an account can use the same DNS domains; if not possible, configure user provisioning and SSO to substitute domain names. Base the domain mapping on how you map users.

## Options / Props

| Entra ID topology | Recommended mapping | Notes |
|---|---|---|
| Single tenant | One Cloud Identity / Workspace account, one organization | |
| Multiple tenants | Separate account per tenant, federated pairwise; associate one organization with the others | N:1 mapping weakens tenant isolation |
| Guest (B2B) users | Multiple accounts, one per home tenant; or add the external user directly in IAM | UPN `prefix#EXT#@tenant.onmicrosoft.com` can't be mapped to email; suspension in home tenant may not propagate |

| Identifier | Entra ID | Cloud Identity / Google Workspace |
|---|---|---|
| Sign-on name | UPN (suffix must be a registered tenant domain) | Email address (domain must be a registered account domain) |
| Mail delivery | MOERA (domain need not be registered) | Same email address |
| Initial domain | `*.onmicrosoft.com`, not owned | None; all domains must be owned |

## Notes

- Source inconsistency: the source says "user deletions are being propagated"; the same source (https://docs.cloud.google.com/architecture/identity/federating-gcp-with-azure-active-directory, retrieved 2026-11-30) also says "When you delete a group in Microsoft Entra ID, Microsoft Entra ID doesn't propagate the deletion to Cloud Identity or Google Workspace", and its user table maps "Soft-delete user" in Entra ID to "Suspend user" in Cloud Identity. Do not assume deletions of groups, or of users in Entra ID, remove the Google account or group; follow the member-removal sequence in federating-gcp-with-azure-active-directory-users-groups.md. Cloud Identity is covered by gcp-foundation.
- Source wording: in the multiple-tenants section of this Microsoft Entra ID guide, the source says the associated organization is "effectively creating an organization that is federated with multiple Active Directory forests"; this page describes the association in terms of the accounts and tenants.
- Source: https://docs.cloud.google.com/architecture/identity/federating-gcp-with-azure-active-directory (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Page 1 of 2 of this source. The Google Cloud/G Suite Connector gallery app is a Microsoft product, not maintained or supported by Google.
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Distance: Entra ID provisioning and SSO configuration steps are in a separate official guide (https://docs.cloud.google.com/architecture/identity/federating-gcp-with-azure-ad-configuring-provisioning-and-single-sign-on) not covered here.

## Related

- [federating-gcp-with-azure-active-directory-users-groups.md](./federating-gcp-with-azure-active-directory-users-groups.md)
- [federating-gcp-with-active-directory-forests-dns.md](./federating-gcp-with-active-directory-forests-dns.md)
- [best-practices-for-federating-map-identities.md](./best-practices-for-federating-map-identities.md)
