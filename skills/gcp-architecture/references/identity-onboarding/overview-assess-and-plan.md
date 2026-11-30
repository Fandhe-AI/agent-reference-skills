---
source: https://docs.cloud.google.com/architecture/identity/overview-assess-and-plan
---

# Assess and Plan: Overview

The Assess and plan documents help you assess requirements and develop a plan for onboarding corporate identities to Cloud Identity or Google Workspace. Each organization is unique, so assess requirements to determine the best way to use these products to manage corporate identities.

## Signature / Usage

### Before you begin

- Understand the domain model underpinning Cloud Identity and Google Workspace.
- Determine whether you need a single Google Cloud organization or multiple organizations (see best practices for planning accounts and organizations).
- Review the reference architectures and select the one closest to your requirements.
- If the selected architecture uses an external identity provider (IdP), review the best practices for federating Google Cloud with an external identity provider and incorporate them in the design.

### Assess and planning your deployment

1. If the architecture uses an external IdP, learn how to map the logical model of the external IdP to Cloud Identity or Google Workspace: for Active Directory, see federating with Active Directory (forests, domains, users, groups, configuration options); for Azure Active Directory (Microsoft Entra ID), see the Entra ID federation guide (tenants, domains, users, groups).
2. Identify and assess existing user accounts. If you haven't used Google Workspace or Cloud Identity, employees might have used consumer accounts to access Google services; "we recommend that you analyze user accounts that exist and how to best deal with them" before setting up (see "Assess existing user accounts").
3. Settle on a high-level onboarding plan (see Assess onboarding plans). If you plan to use an external IdP and have user accounts to migrate, additional requirements may apply when configuring the IdP (see "Assess user account consolidation impact on federation").

After the assessment and plan, you are ready to onboard corporate identities to Cloud Identity or Google Workspace.

## Notes

- Source: https://docs.cloud.google.com/architecture/identity/overview-assess-and-plan (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- "Assess existing user accounts" (https://docs.cloud.google.com/architecture/identity/assessing-existing-user-accounts) and "Assess user account consolidation impact on federation" (https://docs.cloud.google.com/architecture/identity/assessing-consolidation-impact-on-federation) are not covered by this skill.

## Related

- [assessing-onboarding-plans.md](./assessing-onboarding-plans.md)
- [reference-architectures.md](./reference-architectures.md)
- [best-practices-for-planning-accounts.md](./best-practices-for-planning-accounts.md)
- [overview-google-authentication.md](./overview-google-authentication.md)
