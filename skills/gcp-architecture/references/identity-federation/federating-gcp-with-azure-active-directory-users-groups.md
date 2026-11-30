---
source: https://docs.cloud.google.com/architecture/identity/federating-gcp-with-azure-active-directory
---

# Federating Google Cloud with Microsoft Entra ID: Map Users and Groups

Part 2 of 2: mapping Entra ID users and groups to Cloud Identity or Google Workspace, and the provisioning lifecycle behavior. Tenants and DNS domains are in `federating-gcp-with-azure-active-directory-structure-domains.md`.

## Signature / Usage

### Map users

Each user needs: a stable unique ID for tracking during synchronization; and an email address whose domain is a Cloud Identity primary, secondary or alias domain (human-readable, used throughout Google Cloud). Entra ID identifies users internally by ObjectId (random, globally unique, stable) but it is meaningless to humans and not an email format, so the practical options are mapping by UPN or by email address.

Sign-on experience: the user enters an email address of an account configured for SSO with Entra ID, is redirected to the Entra ID sign-on screen (which asks for a UPN, because Entra ID identifies users by UPN); if the tenant uses AD FS for sign-on, another redirect leads to AD FS, which identifies users by Active Directory UPN or pre-Windows 2000 logon name (`domain\user`). If the Cloud Identity email address, Entra ID UPN and Active Directory UPN all differ, the sequence of sign-on screens can become confusing; if all three are identical (for example `johndoe@example.com`), users aren't exposed to the differences.

#### Map by UPN

Best from a user-experience perspective; Entra ID guarantees UPN uniqueness, avoiding naming clashes. Requirements:

- UPNs should be valid email addresses so Google Cloud notifications are delivered (alias email addresses might help if not).
- UPNs of all relevant users must use a custom domain suffix; UPNs on the initial domain (`user@tenant.onmicrosoft.com`) can't be mapped because Microsoft owns that domain.
- All custom domains used for UPNs must also be registered in Cloud Identity, requiring DNS zone access for validation. To avoid overriding existing `TXT` records used for Entra ID verification, a `CNAME` record can be used to verify domain ownership in Cloud Identity.

#### Map users by email address

An alternative when UPN mapping isn't an option. The email stored in the `mail` attribute in Active Directory is synchronized by Entra ID Connect to the `Mail` attribute in Entra ID, which is available for provisioning so that it can be mapped to the email address in Cloud Identity or `cloudid_name_short` (the source's unresolved placeholder; see Notes). The Entra ID `Mail` attribute isn't shown in the Azure portal and can only be viewed and edited through APIs or PowerShell; the UI's email and alternate email values aren't stored in `Mail` and can't be used for provisioning to Cloud Identity or `cloudid_name_short`. Mapping by email is practical only when most user creation and editing is done in Active Directory. Requirements:

- Complete email assignments: users lacking a value in `Mail` are silently ignored during synchronization (`mail` is optional in Active Directory).
- Addresses unique across the tenant: Active Directory doesn't check uniqueness, but Entra ID Connect detects collisions by default, which might make synchronization of affected users fail.
- Domains need not be registered in Entra ID but must be registered in Cloud Identity / Google Workspace (DNS zone access needed); rules out domains you don't own such as `gmail.com`.

#### Map the user lifecycle

Decide which users to provision (see best practices on mapping identity sets). Provision a subset with user assignments or scoping filters. Default provisioning behavior is in the "User provisioning behavior" table below.

### Map groups

Mapping groups is optional; groups can be managed directly in Cloud Identity / Google Workspace, leaving Active Directory / Entra ID central for identity management but not Google Cloud access management. "To maintain Active Directory or Microsoft Entra ID as the central system for identity management and access management, we recommend that you synchronize groups from Microsoft Entra ID instead of managing them in Cloud Identity or Google Workspace" so IAM can use Entra ID group memberships. Groups are commonly used in Google Cloud to model common roles and assign them to IAM roles.

#### Groups in Cloud Identity and Google Workspace

One group type; not confined to the account where defined (can include users from other accounts, be referenced and nested across accounts, used across any organization). Identified by email address (no mailbox needed, but a domain registered for the account). Since IAM often refers to groups by email address, groups should have a meaningful, recognizable email address.

#### Groups in Microsoft Entra ID

Several group types; scoped to a single tenant, identified by Object ID; can be nested; can contain users of the tenant or users invited via B2B; dynamic groups (members determined by a query) are supported. Two properties matter: **security-enabled** (manages access to resources in Entra ID, so potentially relevant to Google Cloud) and **mail-enabled** (has an email address, which Cloud Identity / Google Workspace require). Entra ID groups are Security or Office 365 (unified); when synchronized from on-premises Active Directory or using Office 365 type, Distribution list groups can also exist.

Unlike for users, Entra ID requires group email addresses to use a domain registered as a custom domain in Entra ID. Default behavior: an Active Directory group email on a registered domain is maintained during synchronization; one on an unregistered domain gets an auto-generated email on the tenant's default domain (if the initial domain is default: `[name]@[tenant].onmicrosoft.com`); an Office 365 group created in Entra ID also gets an auto-generated address on the default domain.

#### Map group identities

The common identifier must be an email address: either the group's email address in Entra ID, or one derived from the group name.

- **Map by email address:** all synchronized groups must have an email address (only mail-enabled groups can be synchronized; others are ignored); addresses unique across the tenant (Entra ID doesn't enforce uniqueness, custom checks or policies might be needed); domains registered in both Entra ID and Cloud Identity / Google Workspace (groups on unregistered domains, including `tenant.onmicrosoft.com`, fail to synchronize).
- **Map by name:** useful when many security groups aren't mail-enabled; derive an address from the display name. Challenges: a derived address might clash with a user's address (overcome by using a different domain for groups, for example `groups.example.com`; registering subdomains doesn't require verification so the DNS zone needn't exist); duplicate group names clash and only one group synchronizes (technically solved by deriving from Object ID, but those names are cryptic, so identify and rename duplicates in Entra ID before provisioning).

#### Map the group lifecycle

Decide which groups to provision (group assignments or scoping filters). Default behavior in the table below. "When you delete a group in Microsoft Entra ID, Microsoft Entra ID doesn't propagate the deletion" and disabling provisioning leaves the group active, so users might inadvertently retain Google Cloud access rights. To prevent this, remove all members from a group first, wait for the changes to propagate, and only then delete the group in Entra ID or disable provisioning for it.

## Options / Props

### User provisioning behavior

| Provisioning enabled for Microsoft Entra ID user | User state in Cloud Identity or Google Workspace | Action performed in Microsoft Entra ID | Action performed in Cloud Identity or Google Workspace |
|---|---|---|---|
| No | (does not exist) | Enable provisioning | Create new user (\*) |
| No | Exists (active) | Enable provisioning | Update existing user |
| No | Exists (suspended) | Enable provisioning | Update existing user, keep suspended |
| Yes | Exists | Modify user | Update existing user |
| Yes | Exists | Rename UPN/email address | Change primary email address, keep previous address as alias |
| Yes | Exists | Disable provisioning | Suspend user |
| Yes | Exists | Soft-delete user | Suspend user |

*(\*) If a consumer account with the same email address exists, the consumer account is evicted (see "Assessing your existing Google accounts").*

### Entra ID group types

| Source | Active Directory group type | Microsoft Entra ID group type | Mail-enabled | Security-enabled |
|---|---|---|---|---|
| Microsoft Entra ID | - | Office 365 group | Always | Optional |
| Microsoft Entra ID | - | Security group | Optional | Always |
| on-premises | Security group (with email) | Security group | Yes | Yes |
| on-premises | Security group (without email) | Security group | No | Yes |
| on-premises | Distribution list (with email) | Distribution list | Yes | No |
| on-premises | Distribution list (without email) | (ignored by Microsoft Entra ID Connect) | | |

### Group provisioning behavior

| Provisioning enabled for Microsoft Entra ID group | Group state in Cloud Identity or Google Workspace | Action performed in Microsoft Entra ID | Action performed in Cloud Identity or Google Workspace |
|---|---|---|---|
| No | (does not exist) | Enable provisioning | Create new group |
| No | Exists | Enable provisioning | Add member, retain all existing members |
| Yes | Exists | Rename group | Rename group |
| Yes | Exists | Modify description | Update description |
| Yes | Exists | Add member | Add member, retain all existing members |
| Yes | Exists | Remove member | Remove member |
| Yes | Exists | Disable provisioning | Group left as-is (incl. members) |
| Yes | Exists | Delete group | Group left as-is (incl. members) |

## Notes

- Source inconsistency: the source says "we recommend that you synchronize groups from Microsoft Entra ID instead of managing them in Cloud Identity or Google Workspace" so IAM can use Entra ID group memberships; the IAM groups best practices (https://docs.cloud.google.com/iam/docs/groups-best-practices, retrieved 2026-11-30) state that external-IdP provisioning should be avoided for access groups (it causes delays of hours and divergence) and that only organizational and enforcement groups should be provisioned externally. Do not synchronize groups that grant IAM access without weighing that delay. Keep externally synchronized groups to organizational and enforcement groups and manage access groups with self-service tooling. IAM groups are covered by gcp-foundation.
- Source: https://docs.cloud.google.com/architecture/identity/federating-gcp-with-azure-active-directory (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Page 2 of 2 of this source. Deleting a group in Entra ID, or disabling its provisioning, does not remove access in Google Cloud; follow the member-removal sequence above.
- The source text contains the unresolved placeholder `cloudid_name_short` twice in the `Mail` attribute paragraph ("Cloud Identity or cloudid_name_short"); it is kept as written because the source does not resolve it.

## Related

- [federating-gcp-with-azure-active-directory-structure-domains.md](./federating-gcp-with-azure-active-directory-structure-domains.md)
- [federating-gcp-with-active-directory-users-groups.md](./federating-gcp-with-active-directory-users-groups.md)
- [best-practices-for-federating-identity-sets.md](./best-practices-for-federating-identity-sets.md)
