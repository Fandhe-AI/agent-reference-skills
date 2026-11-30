---
source: https://docs.cloud.google.com/architecture/blueprints/security-foundations/authentication-authorization
---

# Enterprise Foundations Blueprint: Authentication and Authorization

How to use Cloud Identity to manage the identities that employees use to access Google Cloud services, how to organize IAM access through groups, and which Cloud Identity administrative controls are not automated by the blueprint's Terraform code.

## Signature / Usage

### External identity provider as the source of truth

- "We recommend federating your Cloud Identity account with your existing identity provider." Federation helps ensure existing account management processes apply to Google Cloud and other Google services.
- If you don't have an existing identity provider, you can create user accounts directly in Cloud Identity.
- If you already use Google Workspace, Cloud Identity uses the same console, administrative controls, and user accounts as your Google Workspace account.
- Best practices in the federation diagram: user identities are managed in an on-premises Active Directory domain federated to Cloud Identity, and Active Directory uses Google Cloud Directory Sync to provision identities to Cloud Identity. Users signing in to Google services are redirected to the external identity provider for single sign-on with SAML, using existing credentials. "No passwords are synchronized with Cloud Identity."
- "We strongly recommend that you enforce multi-factor authentication at your identity provider with a phishing-resistant mechanism such as a Titan Security Key."
- The recommended Cloud Identity settings aren't automated through the blueprint's Terraform code; configure them in addition to deploying it (see Administrative controls below).

### Groups for access control

- A principal is an identity that can be granted access to a resource (Google Accounts for users, Google groups, Google Workspace accounts, Cloud Identity domains, service accounts). Some services also let you grant access to all users who authenticate with a Google Account, or to all users on the internet. Principals need IAM roles to interact with Google Cloud services.
- "To manage IAM roles at scale, we recommend that you assign users to groups based on their job functions and access requirements, then grant IAM roles to those groups." Add users to groups using the group creation and membership processes of your existing identity provider.
- "We don't recommend granting IAM roles to individual users" because individual assignments increase the complexity of managing and auditing roles.
- The blueprint configures groups and roles for view-only access to foundation resources. Deploy all blueprint resources through the foundation pipeline, and don't grant roles to users or groups to modify foundation resources outside of the pipeline.
- For your own workloads on top of the foundation, create additional groups and grant IAM roles based on each workload's access requirements.
- "We strongly recommend that you avoid basic roles (such as Owner, Editor, or Viewer) and use predefined roles instead." Basic roles are overly permissive and a potential security risk; Owner and Editor can lead to privilege escalation and lateral movement, and Viewer includes access to read all data.

### Super admin accounts

- Super admin accounts bypass the organization's SSO settings and authenticate directly to Cloud Identity. This is by design, so the super admin can still reach the Cloud Identity console during an SSO misconfiguration or outage, which means additional protection is needed.
- "We recommend that you always enforce 2-step verification with security keys in Cloud Identity."

### Issues with consumer user accounts

- If you didn't use Cloud Identity or Google Workspace before Google Cloud, employees may already use consumer accounts tied to corporate email identities (for example for Google Marketing Platform or YouTube). Those are owned and managed by the individuals and might include personal and corporate data, so you must decide how to consolidate them.
- "We recommend that you consolidate existing consumer user accounts as part of onboarding to Google Cloud." If you aren't using Google Workspace for all user accounts already, "we recommend blocking access to consumer accounts."

## Options / Props

### Identity provider setup guidance

| Identity provider | Guidance |
|---|---|
| Active Directory | - Active Directory user account provisioning - Active Directory single sign-on |
| Microsoft Entra ID (formerly Azure AD) | - Federating Google Cloud with Microsoft Entra ID |
| Other external identity providers (for example, Ping or Okta) | - Integrating Ping Identity Solutions with Google Identity Services - Okta user provisioning and single sign-on - Best practices for federating Google Cloud with an external identity provider |

### Groups configured by the blueprint for viewing foundation resources

| Name | Description | Roles | Scope |
|---|---|---|---|
| `grp-gcp-org-admin@example.com` | Highly privileged administrators who can grant IAM roles at the organization level. They can access any other role. This privilege is not recommended for daily use. | Organization Administrator | organization |
| `grp-gcp-billing-admin@example.com` | Highly privileged administrators who can modify the Cloud Billing account. This privilege is not recommended for daily use. | Billing Account Admin | organization |
| `grp-gcp-billing-viewer@example.com` | The team who is responsible for viewing and analyzing the spending across all projects. | Billing Account Viewer | organization |
| `grp-gcp-billing-viewer@example.com` | The team who is responsible for viewing and analyzing the spending across all projects. | BigQuery User | billing project |
| `grp-gcp-audit-viewer@example.com` | The team who is responsible for auditing security-related logs. | Logs Viewer BigQuery User | logging project |
| `grp-gcp-security-reviewer@example.com` | The team who is responsible for reviewing cloud security. | Security Reviewer | organization |
| `grp-gcp-network-viewer@example.com` | The team who is responsible for viewing and maintaining network configurations. | Compute Network Viewer | organization |
| `grp-gcp-scc-admin@example.com` | The team who is responsible for configuring Security Command Center. | Security Center Admin Editor | organization |
| `grp-gcp-secrets-admin@example.com` | The team who is responsible for managing, storing, and auditing credentials and other secrets that are used by applications. | Secret Manager Admin | secrets projects |
| `grp-gcp-kms-admin@example.com` | The team who is responsible for enforcing encryption key management to meet compliance requirements. | Cloud KMS Viewer | kms projects |

### Administrative controls for Cloud Identity (not automated by the blueprint's Terraform)

"We recommend that you enforce each of these best practice security controls early in the process of building your foundation."

| Control | Description |
|---|---|
| Deploy 2-step verification | User accounts might be compromised through phishing, social engineering, password spraying, or various other threats. 2-step verification helps mitigate these threats. We recommend that you enforce 2-step verification for all user accounts in your organization with a phishing-resistant mechanism such as Titan Security Keys or other keys that are based on the phishing-resistant FIDO U2F (CTAP1) standards. |
| Set session length for Google Cloud services | Persistent OAuth tokens on developer workstations can be a security risk if exposed. We recommend that you set a reauthentication policy to require authentication every 16 hours using a security key. |
| Set session length for Google Services | *(Google Workspace customers only)* Persistent web sessions across other Google services can be a security risk if exposed. We recommend that you enforce a maximum web session length and align this with session length controls in your SSO provider. |
| Share data from Cloud Identity with Google Cloud services | Admin Activity audit logs from Google Workspace or Cloud Identity are ordinarily managed and viewed in the Admin Console, separately from your logs in your Google Cloud environment. These logs contain information that is relevant for your Google Cloud environment, such as user login events. We recommend that you share Cloud Identity audit logs to your Google Cloud environment to centrally manage logs from all sources. |
| Set up post SSO verification | The blueprint assumes that you set up SSO with your external identity provider. We recommend that you enable an additional layer of control based on Google's sign-in risk analysis. After you apply this setting, users might see additional risk-based login challenges at sign-in if Google deems that a user sign-in is suspicious. |
| Remediate issues with consumer user accounts | Users with a valid email address at your domain but no Google Account can sign up for unmanaged consumer accounts. These accounts might contain corporate data, but are not controlled by your account lifecycle management processes. We recommend that you take steps to ensure that all user accounts are managed accounts. |
| Disable account recovery for super admin accounts | Super admin account self-recovery is off by default for all new customers (existing customers might have this setting on). Turning this setting off helps to mitigate the risk that a compromised phone, compromised email, or social engineering attack could let an attacker gain super admin privileges over your environment. Plan an internal process for a super admin to contact another super admin in your organization if they have lost access to their account, and ensure that all super admins are familiar with the process for support-assisted recovery. |
| Enforce and monitor password requirements for users | In most cases, user passwords are managed through your external identity provider, but super admin accounts bypass SSO and must use a password to sign in to Cloud Identity. Disable password reuse and monitor password strength for any users who use a password to sign in to Cloud Identity, particularly super admin accounts. |
| Set organization-wide policies for using groups | By default, external user accounts can be added to groups in Cloud Identity. We recommend that you configure sharing settings so that group owners can't add external members. Note that this restriction doesn't apply to the super admin account or other delegated administrators with Groups admin permissions. Because federation from your identity provider runs with administrator privileges, the group sharing settings don't apply to this group synchronization. We recommend that you review controls in the identity provider and synchronization mechanism to ensure that non-domain members aren't added to groups, or that you apply group restrictions. |

## Notes

- Source inconsistency: the source says super admin accounts "bypass the organization's SSO settings and authenticate directly to Cloud Identity"; the federation best practices page (https://docs.cloud.google.com/architecture/identity/best-practices-for-federating, retrieved 2026-11-30) states that super admins "are never redirected to an external IdP and are prompted for a password instead" for service provider-initiated single sign-on, but that if single sign-on has been enabled for the account, "all users of that account are allowed to use IdP-initiated single sign-on, including super admins." If you do not plan IdP-initiated SSO for super admins, assign a dedicated organizational unit with an SSO profile that disables SSO; otherwise enforce post-SSO verification and 2-Step Verification for them (see identity-federation/best-practices-for-federating-sso-mfa.md in this skill).
- Workforce Identity Federation, IAM, and Cloud Identity product setup belong to the `gcp-foundation` skill.
- Source: https://docs.cloud.google.com/architecture/blueprints/security-foundations/authentication-authorization (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [organization-structure.md](./organization-structure.md)
- [blueprint-summary.md](./blueprint-summary.md)
- [security-foundations.md](./security-foundations.md)
