---
source: https://docs.cloud.google.com/architecture/identity/federating-gcp-with-active-directory-introduction
---

# Federating Google Cloud with Active Directory: Map Users, Groups and Organizational Units

Part 2 of 2: how to map Active Directory users, security groups and organizational units to Cloud Identity or Google Workspace. Forests and DNS domains are in `federating-gcp-with-active-directory-forests-dns.md`.

## Signature / Usage

### Map users

#### Identify users in Active Directory

- Internal unique identifiers: `objectGUID` (globally unique, generated at creation, never changes) and `objectSID` (used for all access checks; unique and stable within a domain, but a user moved to a different domain in the forest might get a new SID).
- Human-friendly identifiers: UPN (`userPrincipalName`, RFC 822 format, username plus UPN suffix domain, for example `johndoe@corp.example.com`; preferred but optional, and Active Directory doesn't enforce that it is a valid email address) and the pre-Windows 2000 logon name (`sAMAccountName`, NetBIOS domain name plus username such as `corp\johndoe`; legacy but the only mandatory identifier).
- Active Directory doesn't use `mail` to identify users; that field is neither mandatory nor required to be unique in a forest. All identifiers can be changed at any time.

#### Map user identities

Each user needs: a stable unique ID for tracking during synchronization (`objectGUID` suits this) and an email address whose domain is a primary, secondary or alias domain of the account. Because the address is used throughout Google Cloud it should be meaningful; addresses derived from `objectGUID` or otherwise auto-generated are impractical. Candidates: `userPrincipalName` and `mail`.

**Map by user principal name** requires, for all synchronized users:

- UPNs must be valid email addresses: all UPN suffix domains must also be MX domains set up so mail to a user's UPN reaches their inbox.
- UPN assignments must be complete: all synchronized users must have a UPN. Command to find users lacking a UPN:

```powershell
Get-ADUser -LDAPFilter "(!userPrincipalName=*)"
```

If both hold, map UPNs safely: use one UPN suffix domain as primary domain and add other suffix domains as secondary domains. Otherwise caveats: UPNs that aren't valid emails might mean users miss Google Cloud notification emails; users without UPNs are ignored during synchronization; the sync can replace the UPN suffix domain with another domain, but with multiple suffix domains in a forest this can create duplicates and only a single user can be synchronized. Advantage: UPNs are unique across a forest and use a curated set of domains.

**Map by email address** requires, for all synchronized users:

- Email assignments must be complete (`mail` populated). Command:

```powershell
Get-ADUser -LDAPFilter "(!mail=*)"
```

- Addresses must use a curated set of domains all owned by you (partner companies or consumer email providers can't be used).
- All addresses must be unique across the forest; Active Directory doesn't enforce uniqueness, so custom checks or policies may be needed.

If met, use the domains found as primary and secondary domains. Otherwise caveats: users without email addresses, or with domains not associated with the account, are ignored; with two users sharing an address only one is synchronized; domain replacement can create duplicates, in which case only one user is synchronized.

### Map groups

Groups are commonly used in Google Cloud to manage access across projects: define groups that model common roles and assign them to IAM roles; changing membership controls access to a set of resources. Active Directory has distribution groups (email lists; relevant for migrating from Microsoft Exchange to Google Workspace, GCDS handles regular and dynamic distribution groups) and security groups (the focus here). Mapping groups is optional: once users are provisioned, groups can be managed directly in Cloud Identity / Google Workspace (Active Directory then remains central for identity management but not access management). "To maintain Active Directory as the central system for identity management and access management, we recommend that you synchronize security groups from Active Directory instead of managing them in Cloud Identity or Google Workspace" so IAM can use Active Directory group memberships.

#### Security groups in Active Directory

- **Domain local groups:** relevant only within one domain; member list not replicated across the forest; most flexible regarding member types.
- **Global groups:** can be referenced in other domains; member list not replicated; can only include users and other global groups from the same domain.
- **Universal groups:** replicated with member lists across the forest; can include users, other universal groups and global groups from all domains.

With a single domain, GCDS can synchronize all three types. In a multi-domain forest, global catalog servers hold incomplete information about domain local and global groups: with GCDS using a global catalog as source, groups from all domains are found, but only groups in the same domain as the global catalog server carry a membership list. Synchronizing domain local or global groups in a multi-domain forest needs a separate GCDS instance per domain; universal groups don't have this restriction (a single GCDS instance can synchronize them across domains). Not all groups need synchronizing, so look at how types are used.

#### Usage of security groups in Active Directory

- **Resource groups:** Windows uses an ACL model; resource groups bundle frequently used resources so ACLs are maintained once. Usually single-domain, therefore typically implemented as domain local groups.
- **Role and organization groups:** aggregate permissions required by a role (for example Engineering Documentation Viewer) or department (for example Engineering); typically members of resource groups. They matter beyond a domain, so usually implemented as global groups, sometimes complemented by universal groups.

#### Groups in Cloud Identity and Google Workspace

- Only one type of group; not confined to the account where defined; can include users from different accounts, be referenced and nested across accounts, and used across any Google Cloud organization.
- Identified by email address (need not correspond to a mailbox, must use a domain registered for the account). Members are not implicitly allowed to list other members; querying membership generally requires explicit authorization.
- Google Cloud uses a role-based access model: roles apply to all resources of a type within a scope, so there is little need to synchronize resource groups. Role and organization groups are as relevant as in Active Directory; synchronizing them helps maintain Active Directory as the primary place for managing access.
- If resource groups are consistently domain local and role / organization groups global or universal, group type ensures only role and organization groups are synchronized. A single GCDS instance per multi-domain forest suffices if all role and organization groups are universal; otherwise one GCDS instance per domain.

#### Map group identities

Needs a common identifier: an email address whose domain is a primary, secondary or alias domain, human-readable (it will be used throughout Google Cloud), without needing a mailbox. In Active Directory, groups are identified by common name (`cn`) or `sAMAccountName`; `mail` is optional and uniqueness isn't verified.

- **Map by common name:** `cn` is guaranteed available and unique at least within an organizational unit; it needs an `@DOMAIN` suffix, which GCDS can append automatically; because Active Directory keeps group and user names from conflicting, derived addresses rarely conflict. Multi-domain caveats: two groups in different domains with the same common name produce conflicting addresses and one group is ignored; only groups from domains of a single forest can be synchronized, because with several forests and separate GCDS instances the derived addresses don't reflect the forest and a GCDS instance deletes any group previously created from another forest by another instance; you cannot map groups by common name if you use domain substitution for mapping users.
- **Map by email address:** same criteria as for users: complete assignment (security groups often lack `mail`), a curated set of domains you own, forest-wide uniqueness. Command:

```powershell
Get-ADGroup -LDAPFilter "(!mail=*)"
```

  If met, ensure the domains registered in Cloud Identity / Google Workspace cover them. Otherwise: groups without email addresses (or with domains not associated with the account) are ignored; with two groups sharing an address only one is synchronized. Not supported if the forest has more than one domain and you use domain substitution for mapping users.

### Map organizational units

Active Directory OUs cluster resources, control access and enforce policies; Google Cloud folders and projects serve a similar purpose but manage very different resources, so the folder hierarchy tends to differ significantly. Automatically mapping OUs to folders and projects is rarely practical and not supported by GCDS. Cloud Identity / Google Workspace OUs cluster users only (not groups); GCDS can synchronize Active Directory OUs to them, but when Cloud Identity only extends Active Directory identity management to Google Cloud, mapping OUs is usually not necessary.

### Choose the right mapping

No single best mapping exists. The source gives two decision graphs: one to determine the number of Cloud Identity / Google Workspace accounts, GCDS instances and AD FS instances or fleets; one to determine the domains to configure in the account.

## Options / Props

| Choice | Criteria | Caveats if not met |
|---|---|---|
| Users by UPN | Valid email UPNs (suffix domains are MX domains); all users have a UPN | Missed notifications; users without UPN ignored; duplicates after suffix replacement |
| Users by `mail` | `mail` populated; curated owned domains; unique | Missing / foreign-domain users ignored; duplicate addresses synchronize once |
| Groups by common name | Appended `@DOMAIN`; single forest | Cross-domain name conflicts; deletion across forests; not with domain substitution for users |
| Groups by `mail` | `mail` populated; curated owned domains; unique | Missing groups ignored; duplicates synchronize once; unsupported with multi-domain forest + domain substitution |

| AD group type | Member scope | GCDS implication in a multi-domain forest |
|---|---|---|
| Domain local | Single domain; flexible members | One GCDS instance per domain |
| Global | Same-domain users and global groups | One GCDS instance per domain |
| Universal | Forest-wide, replicated | One GCDS instance can cover multiple domains |

## Notes

- Source wording: in the section on mapping groups by email address, the source says "If one of the criteria is not met, you can still map UPNs to Cloud Identity or Google Workspace email addresses, with the following caveats"; the caveats that follow are about groups, and this page states them for groups.
- Source inconsistency: the source says "Synchronizing role and organization groups helps maintain Active Directory as the primary place for managing access"; the IAM groups best practices (https://docs.cloud.google.com/iam/docs/groups-best-practices, retrieved 2026-11-30) state that external-IdP provisioning should be avoided for access groups (it causes delays of hours and divergence) and that only organizational and enforcement groups should be provisioned externally. Do not synchronize every role group as an access group by default. Keep externally synchronized groups to organizational and enforcement groups and manage access groups with self-service tooling. IAM groups are covered by gcp-foundation.
- Source: https://docs.cloud.google.com/architecture/identity/federating-gcp-with-active-directory-introduction (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Page 2 of 2 of this source. The three PowerShell lines are copied verbatim from the source's indented / fenced blocks (language tag `powershell` added).
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Source text quirk: the pre-Windows 2000 logon name format appears as `domain<var>user` in the source, with the example `corp\johndoe`.

## Related

- [federating-gcp-with-active-directory-forests-dns.md](./federating-gcp-with-active-directory-forests-dns.md)
- [best-practices-for-federating-map-identities.md](./best-practices-for-federating-map-identities.md)
- [federating-gcp-with-azure-active-directory-users-groups.md](./federating-gcp-with-azure-active-directory-users-groups.md)
