---
source: https://docs.cloud.google.com/architecture/patterns-for-authenticating-corporate-users-in-a-hybrid-environment
---

# Patterns for Authenticating Workforce Users in a Hybrid Environment

Second part of a series on extending an identity management solution to Google Cloud so workforce users can authenticate and consume services in a hybrid environment (the first part is "Authenticating workforce users in a hybrid environment"). When extending the IT landscape to Google Cloud in a hybrid strategy, "we recommend that you take a consistent approach to managing identities across environments".

## Signature / Usage

### Two categories of patterns

- **Patterns for federating an external identity provider (IdP) with Google Cloud:** Google becomes an IdP for workforce users; Google identities are maintained automatically and your IdP remains the source of truth.
- **Patterns for extending an IdP to Google Cloud:** applications on Google Cloud reuse your IdP, either by connecting to it directly or by maintaining a replica of the IdP on Google Cloud.

### Patterns for federating an external IdP with Google Cloud

Access to the Google Cloud console, the Google Cloud CLI or any resource using Google as IdP requires a Google identity. Federation automates Google Account maintenance and ties its lifecycle to existing accounts, ensuring: your IdP remains the single source of truth; a Google Account is created automatically for all (or a selected subset of) accounts the IdP manages; if an account is disabled or deleted in your IdP, the corresponding Google Account is suspended or deleted; authentication is delegated to the IdP so passwords or credentials aren't copied.

#### Federate Active Directory with Cloud Identity by using Google Cloud Directory Sync and AD FS

- GCDS: free Google-provided synchronization tool; communicates over SSL; usually runs in the existing environment. AD FS: part of Windows Server; lets Active Directory be used for federated authentication; usually runs in the existing environment. Variation: AD LDS or another LDAP directory with AD FS or another SAML-compliant IdP.
- User experience: request the protected resource, get the Google sign-on screen asking for the email address; if it belongs to an account synchronized from Active Directory, redirect to AD FS; AD FS shows a username/password screen, or attempts to sign in automatically from the Windows login (IWA); then redirect back.
- Advantages: SSO across on-premises applications and Google Cloud; AD FS MFA configuration applies to Google Cloud; no password or credential synchronization; because the Cloud Identity API is publicly accessible, no hybrid connectivity needed.
- Best practices:
  - Active Directory and Cloud Identity use different logical structures; assess how to map domains, identities and groups.
  - Synchronize groups in addition to users so IAM can use Active Directory group memberships.
  - Deploy and expose AD FS so workforce users can access it, "but don't expose it more than necessary"; it need not be reachable from Google or from applications on Google Cloud.
  - Consider enabling Integrated Windows Authentication (IWA) in AD FS.
  - If AD FS is unavailable, users might not be able to use the Google Cloud console or other resources using Google as IdP; deploy and size AD FS and its domain controllers to meet availability objectives.
  - If Google Cloud is used for business continuity, relying on an on-premises AD FS might undermine the intent of an independent copy; consider replicas of all relevant systems on Google Cloud: replicate Active Directory to Google Cloud and run GCDS there; run dedicated AD FS servers on Google Cloud using domain controllers running there; configure Cloud Identity to use those AD FS servers for SSO.

#### Federate Entra ID with Cloud Identity

For Microsoft Office 365 or Azure customers with on-premises Active Directory connected to Microsoft Entra ID (formerly Azure AD), when all accounts that might need Google Cloud are already synchronized to Entra ID, reuse the integration by federating Cloud Identity with Entra ID.

- User experience: Google sign-on screen asks for the email address; if associated with an account synchronized from Entra ID, redirect to Entra ID; Entra ID might prompt for username and password or redirect to an on-premises AD FS; then redirect back.
- Advantages: no additional on-premises software; SSO across Office 365, Azure and Google Cloud; Entra ID MFA applies to Google Cloud; reuse of multi-domain / multi-forest Entra ID Connect configuration; no password sync; no hybrid connectivity needed (Cloud Identity API is publicly accessible); Google Cloud console can be surfaced as a tile in the Office 365 portal.
- Best practices: different logical structures, assess mapping; synchronize groups in addition to users; if Google Cloud is for business continuity, relying on Entra ID for authentication might undermine the intent of an independent copy.

### Patterns for extending an external IdP to Google Cloud

Some applications on Google Cloud might need authentication protocols not offered by Cloud Identity, so they must be allowed to use your IdP from within Google Cloud.

#### Expose an on-premises AD FS to Google Cloud

For applications requiring WS-Trust or WS-Federation, or AD FS-specific features or claims with OpenID Connect, let the application use AD FS directly. Because authentication isn't based on a Google identity, the application can't make API calls authenticated with user credentials; calls to Google Cloud APIs must be authenticated using a service account.

- User experience: redirect to the AD FS sign-on screen (accessing AD FS might require the company network or corporate VPN if it isn't publicly exposed); username/password or automatic Windows login; redirect back.
- Advantages: protocols not supported by Cloud Identity (including WS-Trust and WS-Federation); avoids risks of switching an application developed and tested against AD FS; no hybrid connectivity needed.
- Best practices: expose AD FS only as necessary; if AD FS is unavailable users might not be able to use the application, so size AD FS and domain controllers for availability; consider refactoring applications relying on WS-Trust / WS-Federation to SAML or OpenID Connect; if the application relies on group claims in `IdTokens` from AD FS, consider retrieving groups from another source such as the Directory API, a privileged operation that requires a service account enabled for Google Workspace domain-wide delegation.

#### Expose an on-premises LDAP directory to Google Cloud

For applications that take a username and password and attempt an LDAP bind and can't be modified to use means such as SAML, grant access to an on-premises LDAP directory.

- Advantage: no application changes.
- Best practices: use Cloud VPN or Cloud Interconnect so the LDAP directory isn't exposed over the internet; verify that the latency of querying the on-premises LDAP doesn't hurt user experience; ensure application-to-LDAP communication is encrypted (Cloud VPN, or Cloud Interconnect with LDAP/S); if the directory or private connectivity is unavailable users might not be able to use LDAP-based applications, so size servers and consider redundant VPN tunnels or interconnects; for business continuity consider replicating the LDAP directory instead; with Active Directory consider running a replica on Google Cloud, particularly if Windows machines on Google Cloud will be domain-joined.

#### Replicate an on-premises LDAP directory to Google Cloud

Keep a replica of the directory on Google Cloud for applications that verify usernames and passwords via LDAP.

- Advantages: no application changes; availability of LDAP-based applications on Google Cloud doesn't depend on the on-premises directory or connectivity; well-suited for business continuity hybrid scenarios.
- Best practices: Cloud VPN or Cloud Interconnect for hybrid connectivity so the directory isn't exposed over the internet; replicate over a secure channel; deploy multiple replicas across zones or regions (an internal load balancer can distribute LDAP connections among replicas in the same region); use a separate Google Cloud project with a Shared VPC for the replicas and grant access on a least-privilege basis.

#### Extend an on-premises Active Directory to Google Cloud

For workloads depending on Active Directory Domain Services (domain-joined Windows machines; Kerberos or NTLM applications; applications using Active Directory as LDAP to verify credentials), extend the forest to Google Cloud, for example by deploying a resource forest connected to the on-premises forest (see "Patterns for using Active Directory in a hybrid environment"), or by deploying additional domain controllers on Google Cloud.

- Advantages: full use of Active Directory including domain-joining Windows machines; availability doesn't depend on on-premises resources or connectivity; well-suited for business continuity hybrid scenarios.
- Best practices:
  - Cloud VPN or Cloud Interconnect for hybrid connectivity.
  - Create a separate Active Directory site for Google Cloud deployments (single site per Shared VPC, or one per Shared VPC and region to minimize inter-region communication).
  - Create a separate Active Directory domain dedicated to Google Cloud resources and add it to the existing forest (reduces replication overhead and partition sizes).
  - Deploy at least two domain controllers spread over multiple zones; with multiple regions consider domain controllers in each region.
  - Use a separate project with a Shared VPC for domain controllers with least-privilege access: by generating a password or accessing the serial console of domain controller instances, rogue project members might otherwise compromise the domain.
  - Consider deploying an AD FS server farm and GCDS on Google Cloud to federate Active Directory with Cloud Identity without depending on on-premises availability or connectivity.

## Options / Props

| Pattern | Category | Use when | Key trade-off |
|---|---|---|---|
| GCDS + AD FS (Active Directory with Cloud Identity) | Federate | Active Directory is the IdP | AD FS availability affects Google sign-in; no hybrid connectivity needed |
| Entra ID with Cloud Identity | Federate | Accounts already synchronized to Entra ID | No on-premises software; independence for business continuity is undermined |
| Expose on-premises AD FS | Extend | App needs WS-Trust / WS-Federation or AD FS claims | No Google identity; API calls need a service account |
| Expose on-premises LDAP | Extend | LDAP-bind apps that can't change | Needs private connectivity, encryption, latency check |
| Replicate LDAP to Google Cloud | Extend | LDAP apps on Google Cloud; business continuity | Replicas across zones / regions; separate project |
| Extend Active Directory to Google Cloud | Extend | Domain-joined Windows, Kerberos / NTLM, AD as LDAP | Separate site and domain; at least two domain controllers |

## Notes

- Source inconsistency: the source says "Synchronize groups in addition to users" so IAM can use group memberships in Active Directory or Entra ID to control access; the IAM groups best practices (https://docs.cloud.google.com/iam/docs/groups-best-practices, retrieved 2026-11-30) state that external-IdP provisioning should be avoided for access groups (it causes delays of hours and divergence) and that only organizational and enforcement groups should be provisioned externally. Do not synchronize groups that grant IAM access without weighing that delay. Keep externally synchronized groups to organizational and enforcement groups and manage access groups with self-service tooling. IAM groups are covered by gcp-foundation.
- Source: https://docs.cloud.google.com/architecture/patterns-for-authenticating-corporate-users-in-a-hybrid-environment (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says "If an account is disabled or deleted in your IdP, the corresponding Google Account is suspended or deleted"; the Microsoft Entra ID federation guide of the same source family (https://docs.cloud.google.com/architecture/identity/federating-gcp-with-azure-active-directory, retrieved 2026-11-30) says "When you delete a group in Microsoft Entra ID, Microsoft Entra ID doesn't propagate the deletion to Cloud Identity or Google Workspace", and its user table maps "Soft-delete user" to "Suspend user". Do not assume every IdP deletion removes the Google Account or group; verify the behavior of your IdP's provisioning and remove group members before deleting a group. Cloud Identity is covered by gcp-foundation.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Distance: hybrid connectivity products (Cloud VPN, Cloud Interconnect) belong to `gcp-networking`; Shared VPC and IAM to `gcp-foundation`.
- The source has a footnote pointing to "Geography and regions" for region-specific considerations of multi-zone domain controller placement.

## Related

- [federating-gcp-with-active-directory-forests-dns.md](./federating-gcp-with-active-directory-forests-dns.md)
- [federating-gcp-with-azure-active-directory-structure-domains.md](./federating-gcp-with-azure-active-directory-structure-domains.md)
- [best-practices-for-federating-sso-mfa.md](./best-practices-for-federating-sso-mfa.md)
