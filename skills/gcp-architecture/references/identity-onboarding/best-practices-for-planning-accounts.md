---
source: https://docs.cloud.google.com/architecture/identity/best-practices-for-planning
---

# Best Practices for Planning Accounts (Cloud Identity / Google Workspace)

Best practices for deciding how many Cloud Identity or Google Workspace accounts to use, and how to secure them. Part 1 of 2 of the planning guide; the organizations and billing-account decisions are in `best-practices-for-planning-organizations.md`. The guide is intended primarily for customers setting up enterprise environments.

## Signature / Usage

### Two pillars of identity and access management in Google Cloud

- Cloud Identity and Google Workspace accounts are containers for users and groups; key to authenticating corporate users and managing access to Google Cloud resources. An account denotes a directory of users, not an individual user account.
- Organizations are containers for projects and resources within Google Cloud; they structure resources hierarchically and are key to central, efficient management.

### Cloud Identity and Google Workspace accounts

Google Workspace is an integrated suite of collaboration and productivity apps that includes user, group and authentication management. Cloud Identity provides a subset of Workspace features (users, groups, authentication) without all collaboration and productivity features. They share a technical platform, APIs, admin tools and the account concept (a container identified by a domain name such as `example.com`); for users, groups and authentication they can be considered equivalent.

#### Combine Cloud Identity and Google Workspace in a single account

- To let more users use Google Cloud without assigning everyone a Workspace license, add Cloud Identity Free to the existing Workspace account; onboard more users without additional charge and assign Workspace licenses only to chosen users.
- Conversely, add Google Workspace to an existing Cloud Identity Free or Premium account instead of creating separate Workspace accounts for selected users.

#### Use as few accounts as possible, but as many as necessary

Managing all users through a single account, with a single user account per individual, minimizes administrative overhead and ensures settings such as password policies, single sign-on and two-step verification apply consistently. Multiple accounts give flexibility and administrative autonomy: consider all requirements that suggest multiple accounts, then use the smallest number that satisfies them.

#### Use separate accounts for staging and production

- Most settings can be scoped (by user, group or organizational unit), so a new configuration can be verified on a small scope first. Integrating with an external IdP has global impact: enabling single sign-on is a global setting that applies to all users other than super admins, and user provisioning can have global impact (an accidental IdP misconfiguration might lead to users being modified, suspended, or even deleted).
- Mitigation: separate staging and production accounts. Use staging to verify risky configuration changes first; create a few test users for administrators, "But don't grant your users access to the staging account."
- With separate staging and production IdP instances, integrate staging account with staging IdP and production with production IdP.
- Active Directory example: integrate the staging account with the test forest and production with the main forest; apply the same mapping approach for DNS domains, users and groups to both pairs. If DNS domains don't allow the same domain mapping, consider registering more User Principal Name (UPN) suffix domains in the staging forest.
- Microsoft Entra ID: staging account with a staging Entra ID tenant, production with the main tenant; same mapping approach; if domains differ, consider adding an extra domain to the staging tenant.

#### Use disjoint DNS domains among Cloud Identity and Google Workspace accounts

After verifying a domain such as `example.com`, subdomains (`marketing.example.com`) can be added without individual verification, but this can cause conflicts if another account already uses that subdomain. Prefer disjoint domains for each account (avoid two domains where one is a subdomain of the other). Applies to the primary domain and to secondary domains.

#### Don't separate Google Workspace and Google Cloud

- Super admins are implicitly permitted to modify the IAM policy of the organization node, can assign themselves the organization administrators role or any other role, and can delete the account, its Google Cloud organization and all resources. "You therefore have to assume that super admins have full access to all resources within an organization."
- If Workspace administrators differ from the Google Cloud administrators, you might create a separate Cloud Identity account dedicated to Google Cloud, but separation has unintended consequences. Creating separate users and restricting the organization to the Cloud Identity account (domain restriction) isolates fully, but duplicating users hurts user experience and administrative overhead, and notification emails from Google Cloud can't be received because the Cloud Identity domain must differ from the Workspace domain and is unsuitable for routing email.
- If you reference Workspace users in the Google Cloud organization instead, isolation is undermined: Workspace super admins can use domain-wide delegation to impersonate any user in the same account, so a rogue super admin could regain access to Google Cloud.
- More effective: segregate responsibilities between Workspace and Google Cloud administrators to reduce the number of super admins. Most Workspace admin duties don't need super admin privileges: use pre-built or custom administrator roles. Retain only a minimal number of super-admin users and discourage everyday usage. Use auditing to detect suspicious activity among administrative users.

#### Secure your external IdP when using single sign-on

- SSO advantages: existing credentials, no repeated password entry within an existing sign-on session, consistent multi-factor authentication policies across applications and all Google services.
- Risk: Google can verify the signed SAML assertion's authenticity and that the correct IdP was used, but "there is no way for Cloud Identity or Google Workspace to verify that the IdP made the right authentication decision". With SSO enabled, the security of your Google deployment hinges on the IdP; the account and all resources relying on its users are at risk if any of these are configured insecurely: the IdP itself, the machines it runs on, the user database it reads, any other system it depends on.
- Limit the number of users with administrative access to the IdP and its dependencies; don't grant administrative access to those systems to anyone you wouldn't also give super admin privileges; "Don't use single sign-on if you are unsure about the security controls in place for your external IdP."

#### Secure access to your DNS zones

Accounts are identified by a primary DNS domain verified through a special DNS record. DNS also matters beyond sign-up: Google Workspace uses DNS MX records for email routing (an attacker modifying them might route email elsewhere); an attacker able to add records to the zone might reset a super admin's password and gain access.

- Limit administrative access to the DNS server that manages the primary domain.
- Don't grant DNS administrative access to anyone you wouldn't give super admin privileges.
- If a Google Cloud workload has security requirements the existing DNS infrastructure doesn't meet, consider registering a new DNS domain for it that uses separate DNS servers or a managed DNS service.

#### Export audit logs to BigQuery

- Audit logs are available through the Admin Console or the Reports API; for most audit logs data is retained for 6 months. In regulated industries 6 months might not suffice: configure audit logs to be exported to BigQuery.
- Use a dedicated Google Cloud project for the BigQuery dataset; grant access to project and dataset on a least-privilege basis to keep audit data safe from tampering or deletion.
- Super admins can grant themselves any role within the organization, so "you can't prevent them from being able to modify or delete audit logs."
- The logs complement Cloud Audit Logs; collecting both in BigQuery lets you correlate login events with activities in Google Cloud or applications.
- Setting up BigQuery exporting requires a Google Workspace Enterprise license. Main audit logs are then exported for all users, including those without a Workspace license; certain logs such as the Drive and Mobile audit logs are exported for users with at least a Google Workspace Business license. With Cloud Identity Free for most users, add Google Workspace Enterprise to the existing account and buy licenses for a selected set of administrators.

## Options / Props

| Log | Activities captured |
|---|---|
| Admin | Actions performed in your Google Admin Console |
| Login | Successful, unsuccessful, and suspicious sign-in attempts to your domain |
| Token | Instances of authorizing or revoking access to third-party mobile or web applications |
| Groups | Changes to groups and group memberships |

## Notes

- Source: https://docs.cloud.google.com/architecture/identity/best-practices-for-planning (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- This page and `best-practices-for-planning-organizations.md` are the first and second part of the same source page; the source has the same `source:`.
- Distance: organization policies, super admin practices, Cloud Audit Logs and BigQuery setup belong to `gcp-foundation`, `gcp-observability` and `gcp-bigquery`.

## Related

- [best-practices-for-planning-organizations.md](./best-practices-for-planning-organizations.md)
- [single-sign-on.md](./single-sign-on.md)
- [assessing-onboarding-plans.md](./assessing-onboarding-plans.md)
