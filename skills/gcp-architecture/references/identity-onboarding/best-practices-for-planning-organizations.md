---
source: https://docs.cloud.google.com/architecture/identity/best-practices-for-planning
---

# Best Practices for Planning Organizations and Billing Accounts

Best practices for deciding how many Google Cloud organizations and billing accounts to use. Part 2 of 2 of the planning guide (accounts are in `best-practices-for-planning-accounts.md`).

## Signature / Usage

### Organizations

An organization is the root of a hierarchy of projects and folders, is associated with a Cloud Identity or Google Workspace account and takes its name from that account's primary domain. It is created automatically when a user from the account creates a first project. Each account can have only a single organization, and an organization cannot exist without an account. Users from multiple different accounts can still be granted access to resources in one organization, so the decision on the number of accounts can be separated from the decision on the number of organizations. The number and purpose of organizations profoundly impact security posture, team autonomy, and consistency and efficiency of administration.

### Use as few organizations as possible, but as many as necessary

Policies set at folder or organization level apply consistently via inheritance and avoid repetitive configuration, so use as few organizations as possible. Multiple organizations give flexibility and autonomy; consider all requirements that suggest multiple organizations, then use the smallest number that satisfies them.

### Use organizations to delineate administrative authority

- The organization is the ultimate scope of administrative authority. An Organization Administrator has full control over the organization, its resources and IAM policies, and can delegate administrative access. They cannot access resources in other organizations unless explicitly granted permission, and no user outside the organization can take control away from them.
- Right number depends on the number of independent groups of administrative users: if a single department oversees all Google Cloud deployments (company organized by function), use a single organization and folders to structure resources and grant different access levels to teams.
- If a company is organized by division or owns autonomously-run subsidiaries, there may be no single department in charge. Centralizing in one organization might cause friction: a single department managing it may face resistance; co-ownership makes it hard to maintain a consistent resource hierarchy and consistent IAM and organizational policies. Use multiple organizations with separate folder structures to establish boundaries between groups of administrative users.

### Use a separate staging organization

- Policies that apply to many projects have far-reaching consequences when changed, so test policy changes before applying them in the main organization. "We recommend that you create a separate staging organization" to test resource hierarchy changes, IAM policies, organizational policies, or other organization-wide configuration such as Access Context Manager access levels and policies.
- Configure the staging organization with the same folder structure as the main organization but only a small number of projects. At any point its IAM and organizational policies should either match production or reflect the next version intended for production.
- Base the staging organization on the staging Cloud Identity or Google Workspace account. Use the staging account (or the external IdP it is integrated with) to create dedicated test users and a group structure that mirrors production groups so IAM policies can be tested without impacting existing users.

### Avoid using a separate testing organization

- Test environments should be cleanly separated from production, yet configured as similarly as possible to production; any divergence raises the risk that a deployment that worked in test fails in production. Test environments may have looser IAM policies than production.
- Use folders within the same organization to manage testing and production: apply common IAM / organizational policies at organization level (or a common parent folder); use individual folders for policies that differ between environment types.
- Don't use the staging organization to manage testing environments: that would restrict using it to experiment with policy changes (changes might disrupt development and DevOps teams) and "undermine the purpose of your staging organization."

### Use a separate organization for experimenting

- Let development, DevOps and operations teams learn the platform and try new features in a separate sandbox organization, unencumbered by production policies, configuration or automation.
- Avoid using the staging organization for experimenting: staging should use IAM and organization policies similar to production; relaxing policies for experiments would undermine its purpose.
- To prevent disorder, excessive cost or security risk: issue guidelines on how teams may use the organization and who is responsible for maintaining it; consider automation that deletes resources, or whole projects, after a certain number of days.
- Create a dedicated Cloud Identity account for the experiment organization, then use existing users from the main Cloud Identity or Google Workspace account to grant access. Managing the extra account needs at least one super admin user account; see Super administrator account best practices.

### Use domain-restricted sharing to enforce trust relationships

IAM policies accept any valid Google identity: users from the associated account and service accounts from the same organization; users from other Cloud Identity or Google Workspace accounts; service accounts from other organizations; consumer user accounts, including `gmail.com` users and consumer accounts using a corporate email address. This helps collaboration with affiliates, but "In most other cases, it's best to constrain IAM policies to only allow members from trusted sources."

Use domain-restricted sharing to define the set of trusted accounts, as an organizational policy at the organization level (applies to all projects) or at a folder near the top of the hierarchy (allows certain projects to be exempted). With separate accounts and organizations for staging, production and experimenting, enforce the segregation as shown in the table below.

### Use neutral domain names for organizations

Organization names derive from the primary domain of the associated account. If a canonical company-wide DNS domain exists, use it as primary domain in the production account so employees recognize the organization node. With several subsidiaries or brands and no canonical domain, consider registering a new neutral DNS domain dedicated to Google Cloud rather than picking one brand arbitrarily (a preference could negatively affect cloud adoption); add brand-specific domains as secondary domains so they can be used in user IDs and for SSO.

### Use billing accounts across Google Cloud organizations

- Billing accounts define who pays for a set of resources. Associated with an organization, they are a sub-resource subject to the organization's IAM policies, so Billing IAM roles control who may administer or use an account.
- A user with the `Billing Account User` role can link a project to a billing account, within the same organization and across organizations. So the number of billing accounts is decided independently of the number of organizations.
- The right number depends exclusively on commercial or contractual requirements such as currency, payment profile, and the number of separate invoices. Use the smallest number that satisfies them.
- To break down costs across multiple organizations, export billing data to BigQuery; each exported record includes the project name and ID and the ID of the associated organization (in the `project.ancestry_numbers` field).

## Options / Props

| Organization | Trusted Cloud Identity or Google Workspace account |
|---|---|
| Staging | Staging |
| Production | Production |
| Experiments | Production |

| Organization purpose | Recommendation |
|---|---|
| Production | Use as few organizations as possible, but as many as necessary; multiple organizations delineate administrative authority |
| Staging | Recommended separate organization to test policy / hierarchy changes |
| Testing environments | Avoid a separate organization; use folders in the same organization |
| Experimenting | Use a separate sandbox organization with a dedicated Cloud Identity account |

## Notes

- Source inconsistency: the source says domain-restricted sharing lets you "define a set of trusted Cloud Identity or Google Workspace accounts from which you want to allow members to be added to IAM policies"; the IAM groups best practices (https://docs.cloud.google.com/iam/docs/groups-best-practices, retrieved 2026-11-30) state that domain-restricted sharing constraints apply to groups, not to group members, so access groups with external members can bypass it. Do not assume the constraint blocks external members of an allowed group; use Cloud Identity security groups and group restrictions. Domain-restricted sharing is covered by gcp-foundation.
- Source: https://docs.cloud.google.com/architecture/identity/best-practices-for-planning (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says an organization is "created automatically when a user from the Cloud Identity or Google Workspace account creates a first project"; the Resource Manager documentation (https://docs.cloud.google.com/resource-manager/docs/creating-managing-organization, retrieved 2026-11-30) states that the organization resource is created automatically once the account or domain exists, on first console login with accepted terms for new users or when an existing user creates a project or billing account, and that projects created earlier appear under the No organization node and must be migrated. Do not assume creating a first project is the only trigger or that earlier projects join the organization on their own; plan the migration of existing projects. Organization resources are covered by gcp-foundation.
- The second table in Options / Props summarizes the source's prose; the source has no such table.
- Distance: resource hierarchy, organization policies (domain-restricted sharing) and billing belong to `gcp-foundation`; the blueprint's resource hierarchy design is in the enterprise-foundations categories of this skill.

## Related

- [best-practices-for-planning-accounts.md](./best-practices-for-planning-accounts.md)
- [assessing-onboarding-plans.md](./assessing-onboarding-plans.md)
- [overview-google-authentication.md](./overview-google-authentication.md)
