---
source: https://docs.cloud.google.com/architecture/identity/overview-google-authentication
---

# Overview of Google Authentication and Identity Domain Model

Google Sign-In authenticates users for all Google services, including Google Cloud, Google Marketing Platform and Google Ads. This page explains the domain model Google Sign-In relies on: how it works in a corporate context, how identities are managed, and how to integrate an external identity provider (IdP).

## Signature / Usage

### Domain model areas

At the center is the Google identity, related to entities in four areas:

- **Google for consumers:** entities for consumer-focused usage of Google services such as Gmail.
- **Google for organizations:** entities managed by Cloud Identity or Google Workspace; most relevant for corporate identities.
- **Google Cloud:** entities specific to Google Cloud.
- **External:** entities relevant if you integrate Google with an external IdP.

Solid arrows in the diagram mean entities reference or contain each other; dashed arrows denote a federation relationship.

### Google identities: identity vs user account

- An identity is a name that uniquely identifies the person interacting with a Google service. Google uses email addresses; a person with multiple email addresses has multiple identities. Verifying the association between person and identity is authentication / sign-in.
- A user account is a data structure tracking attributes, activities and configuration applied whenever an identity interacts with a Google service. Accounts must be provisioned before the first sign-on. Accounts are identified by an ID not exposed externally; UIs and APIs reference the account indirectly through its identity. Data and configuration are associated with the user account, not the identity.
- Edge cases: the relationship is not fixed (changing the primary email address associates a different identity; an administrator can even swap the primary addresses of two users, after which each uses the other's configuration and data; in a non-federated setup passwords must also be reset, in a federated setup they do not); and it might not be 1:1 (a consumer account can be intentionally associated with multiple identities; one identity can refer to two user accounts through a conflicting user account, which "we recommend that you avoid", and the user sees a ballot screen to choose).
- Google differentiates *consumer user accounts* and *managed user accounts*.

### Google for consumers

- **Consumer account:** created by self-service, intended primarily for private purposes. The creator has full control of the account and its data. The sign-up email is the primary email address and identity; additional emails can be added and used to sign in. When the primary email corresponds to the primary or secondary domain of a Cloud Identity or Google Workspace account, it is called an *unmanaged personal account*. A consumer account can be a member of any number of groups.

### Google for organizations

If your organization uses Google services, "it's best to use *managed user accounts*" (lifecycle and configuration fully controlled by the organization). They are a feature of Cloud Identity and Google Workspace.

- **Cloud Identity or Google Workspace account:** top-level container for users, groups, configuration and data (a tenant), identified by a domain name. The two products share a platform, APIs and admin tools; for users, groups and authentication they are largely equivalent. It contains groups and one or more organizational units. "A Cloud Identity or Google Workspace account is not a user account, but a directory of user accounts."
- **Organizational unit (OU):** sub-container that segments user accounts into disjoint sets. Hierarchical with a root OU; can be nested. Configuration applied per OU (for example license assignment, 2-step verification) is inherited by child OUs. A user account cannot belong to more than one OU (unlike groups). OUs are not intended for managing access; "we recommend that you use groups." OUs resemble Google Cloud folders but are unrelated.
- **Managed user account:** fully controllable by administrators. Identity is the primary email address, whose domain must be a primary, secondary or alias domain of the account. Alias and recovery email addresses are not identities and cannot be used to sign in (example: only `alice@example.com` can sign in even if `ally@example.com` is an alias and `alice@gmail.com` the recovery address). Contained by an OU, member of any number of groups. Intended for human users, not machine users (use service accounts for machines). Other docs sometimes drop "managed"; consumer accounts are always qualified.
- **Unmanaged user account:** an account created with a corporate email address; not under the organization's administrative control. Two categories: *unmanaged personal accounts* (individuals using corporate email for consumer Google services) and *unmanaged work accounts / unmanaged teams* (created for business services such as Google Workspace Essentials or Google Cloud). Creating a managed account with the same email causes an account conflict. To resolve and take over, an administrator must: verify domain ownership (after which users can no longer use their corporate email to create unmanaged accounts), resolve duplicate account errors, transfer unmanaged personal accounts, transfer unmanaged work accounts.
- **Group:** bundles users for mailing lists or common access control / configuration. Identified by email address (domain must be a primary, secondary or alias domain); no mailbox needed unless used as a mailing list; users cannot sign in with a group address. Members: users (managed or consumer), other groups, service accounts. Unlike an OU, a group is not a container: a user or group can be in any number of groups, and deleting a group deletes no members. Groups can include members from any Cloud Identity / Workspace account and consumer accounts; the "disallow members outside your organization" setting restricts members to the same account.

### External identities

Federating with an external IdP lets employees sign in with existing credentials. At the most basic level this is SAML single sign-on, which links identities. To enable `alice@example.com` for SSO there are two prerequisites: the external IdP recognizes and allows that identity for SSO; the Cloud Identity / Workspace account contains a user account with that identity, existing before the first SSO attempt. Combine SAML SSO with automatic user provisioning (synchronizing all or a subset of users and groups from an external authoritative source) instead of creating accounts manually. The model distinguishes a *SAML identity provider* from an *external authoritative source*, because they may be separate components.

- **External SAML identity provider:** sole system for authentication; Cloud Identity / Workspace acts as the SAML service provider trusting the IdP. Commonly used: Active Directory Federation Services (AD FS), Entra ID, Okta, Ping Identity.
- **External authoritative source:** sole system to create, manage and delete employee identities; provisions accounts and groups (itself or via provisioning middleware). Users must be provisioned with an identity the SAML IdP recognizes; if identities are mapped (for example `alice@example.com` to `u12345@corp.example.com`), both the IdP and the provisioning middleware must perform the same mapping.
- **External user account:** assumed to hold name, attributes and configuration. Often only a subset of attributes (email, first name, last name) needs propagating, limiting data redundancy.
- **External group:** optional mapping to Cloud Identity / Workspace groups; not required for SSO but useful to reuse groups for access control.

### Google Cloud entities

Google Cloud relies on Google Sign-In and integrates with Workspace and Cloud Identity.

- **Organization node:** root of the resource hierarchy; container for projects and folders. Each organization belongs to a single Cloud Identity / Workspace account and is named after its primary domain. Unrelated to organizations in Google Marketing Platform.
- **Folder:** node in the resource hierarchy that can contain projects, other folders, or both; groups resources sharing IAM policies or organizational policies, which apply automatically to all projects in the folder and are inherited by child folders. Similar to but unrelated to OUs: OUs manage users, folders manage projects.
- **Project:** container for resources; manages APIs, billing and access; relevant here as the container of service accounts.
- **Service account:** special user account for applications and machine users; belongs to a project; lifecycle and configuration fully controllable by administrators. Uses an email address on a Google-owned domain such as `developer.gserviceaccount.com`. Service accounts don't participate in federation and have no password. On Google Cloud, use IAM to control a service account's permission for a compute resource such as a VM or Cloud Run function, removing credential management; outside Google Cloud, service account keys let an application authenticate.
- **Kubernetes service account:** Kubernetes concept, relevant with Google Kubernetes Engine (GKE); for applications, not humans. Authenticates calls to the cluster's Kubernetes API but cannot be used outside the cluster and is not recognized by Google APIs, so not a replacement for a Google Cloud service account. Associating a Pod with one avoids managing certificates. Workload Identity links a Kubernetes service account to a Google Cloud service account so the application can authenticate to Google APIs without maintaining credentials.

## Options / Props

| Entity | Area | Contains / identified by |
|---|---|---|
| Consumer account | Google for consumers | Self-service; email identity(ies); groups |
| Cloud Identity / Workspace account | Google for organizations | Domain name; groups, OUs |
| Organizational unit | Google for organizations | Hierarchical; one OU per user |
| Managed user account | Google for organizations | Primary email on account domain |
| Group | Google for organizations | Email address; users, groups, service accounts |
| External SAML IdP / authoritative source | External | Authentication / identity lifecycle |
| Organization / folder / project | Google Cloud | Resource hierarchy |
| Service account | Google Cloud | Google-owned domain email; belongs to a project |
| Kubernetes service account | Google Cloud (GKE) | Authenticates calls to the cluster's Kubernetes API; cannot be used outside the cluster |

## Notes

- Source inconsistency: this source says "After your domain is verified, users can no longer use their corporate email address to create unmanaged accounts"; the source page https://docs.cloud.google.com/architecture/identity/best-practices-for-federating says "Adding a domain such as `example.com` to your Cloud Identity or Google Workspace account doesn't prevent employees from signing up for new consumer accounts using the same domain" and that these accounts "are surfaced as unmanaged users" that "aren't allowed to use single sign-on". Do not treat domain verification alone as preventing unmanaged personal accounts; the second page blocks new sign-ups by provisioning Cloud Identity or Google Workspace users for the corporate email addresses in advance and by limiting single sign-on to relevant users.
- Source inconsistency: the source says Kubernetes service accounts "are not recognized by any Google APIs" and that with Workload Identity "you can link a Kubernetes service account to a Google Cloud service account"; the GKE Workload Identity Federation documentation (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/workload-identity, retrieved 2026-11-30) states that with Workload Identity Federation for GKE you grant IAM roles directly to Kubernetes ServiceAccount principals (`principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/PROJECT_ID.svc.id.goog/subject/ns/NAMESPACE/sa/KSA_NAME`), and that linking a Kubernetes ServiceAccount to an IAM service account is an alternative for target APIs with limitations. Prefer direct IAM grants to the Kubernetes ServiceAccount principal; do not create an IAM service account and impersonation permissions only to reach Google APIs. Workload Identity Federation for GKE is covered by gcp-gke.
- Source inconsistency: the source says that outside Google Cloud you can use service account keys "to let an application authenticate by using a service account"; the IAM documentation (https://docs.cloud.google.com/iam/docs/best-practices-service-accounts and https://docs.cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys, retrieved 2026-11-30) states that outside Google Cloud with an external IdP that supports workload identity federation you should configure Workload Identity Federation, and that a service account key is the last resort because user-managed keys are long-lived secrets. Prefer Workload Identity Federation and create a key only when nothing else works. Service accounts are covered by gcp-foundation.
- Source: https://docs.cloud.google.com/architecture/identity/overview-google-authentication (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Distance: IAM, resource hierarchy and Workforce Identity Federation product setup belong to `gcp-foundation`; GKE Workload Identity to `gcp-gke`.

## Related

- [identity.md](./identity.md)
- [reference-architectures.md](./reference-architectures.md)
- [single-sign-on.md](./single-sign-on.md)
