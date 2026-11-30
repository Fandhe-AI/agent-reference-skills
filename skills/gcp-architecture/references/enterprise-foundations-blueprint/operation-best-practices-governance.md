---
source: https://docs.cloud.google.com/architecture/blueprints/security-foundations/operation-best-practices
---

# Enterprise Foundations Blueprint: Operations Best Practices (Governance and Access)

Operations to consider as you deploy and operate additional workloads on the foundation: updating foundation resources, new project attributes, permissions at scale, coordination between networking and application teams, Active Assist, organization policy exceptions, VPC Service Controls, testing organization-wide changes, and remote VM access. Cost, SIEM, controls library, keys, secrets, and breakglass are in [operation-best-practices-cost-keys-breakglass.md](./operation-best-practices-cost-keys-breakglass.md). The section is not exhaustive of all operations.

## Signature / Usage

### Update foundation resources

"To modify foundation resources, we recommend that you make all changes through the foundation pipeline." Requirements may grow after the initial deployment (adjusted settings, new shared services). See the branching strategy in deployment-methodology.md for the flow of writing code, merging it, and triggering the deployment pipelines.

### Decide attributes for new workload projects

When creating projects through the project factory module of the automation pipeline, decide:

- Which Google Cloud APIs to enable
- Which Shared VPC to use, or whether to create a new VPC network
- Which IAM roles to create for the initial `project-service-account` created by the pipeline
- Which project labels to apply
- The folder the project is deployed to
- Which billing account to use
- Whether to add the project to a VPC Service Controls perimeter
- Whether to configure a budget and billing alert threshold for the project

### Manage permissions at scale

- Add users into a group managed by your existing identity provider, synchronize the groups with Cloud Identity, then apply IAM roles to the groups. Keep the principle of least privilege in mind.
- "We also recommend that you use IAM recommender to identify allow policies that grant over-privileged roles." Design a process to periodically review recommendations or automatically apply them in your deployment pipelines.

### Coordinate changes between the networking team and the application team

- The topologies assume a team managing network resources and separate teams deploying workload infrastructure. Workload teams must create firewall rules for the access paths between workload components but can't modify the network firewall policies themselves.
- Plan how teams coordinate. For example: a workload team requests tags for their applications; the networking team creates the tags, adds rules to the network firewall policy that allow traffic between resources with the tags, and delegates the IAM roles to use the tags to the workload team.

### Optimize your environment with the Active Assist portfolio

- In addition to IAM recommender, Active Assist makes recommendations to optimize your environment, for example firewall insights or the unattended project recommender, which give actionable recommendations that can tighten your security posture.
- Design a process to periodically review or automatically apply recommendations. Decide which are managed by a central team and which by workload owners, and apply IAM roles to access the recommendations accordingly.

### Grant exceptions to organization policies

- The blueprint enforces constraints recommended to most customers in most scenarios, but legitimate use cases may need limited exceptions.
- Example: `iam.disableServiceAccountKeyCreation` is an important control because a leaked service account key can have a significant negative impact and most scenarios should use more secure alternatives. However, some use cases can only authenticate with a service account key, such as an on-premises server that requires access to Google Cloud services and cannot use Workload Identity Federation. You might allow an exception "so long as additional compensating controls like best practices for managing service account keys are enforced."
- Design a process for workloads to request an exception, and ensure decision makers have the technical knowledge to validate the use case and decide whether additional compensating controls are needed. "When you grant an exception to a workload, modify the organization policy constraint as narrowly as possible." You can also conditionally add constraints by defining a tag that grants an exception or enforcement, then applying the tag to projects and folders.

### Protect your resources with VPC Service Controls

- The blueprint prepares prerequisite configurations like the restricted VIP, but initially deploys VPC Service Controls only in dry-run mode "because cutting over to enforced mode can be a disruptive process that requires planning unique to your organization".
- A perimeter denies access to restricted Google Cloud services from traffic originating outside the perimeter, including the console, developer workstations, and the foundation pipeline used to deploy resources. If you use VPC Service Controls, design exceptions that allow the intended access paths.
- A perimeter is for exfiltration controls between your organization and external sources, and isn't meant to replace or duplicate allow policies for granular access control. "We recommend using a common unified perimeter for lower management overhead."
- If you must design multiple perimeters to granularly control service traffic within your organization, clearly define the threats addressed by the more complex structure and the access paths between perimeters needed for intended operations.
- To adopt, evaluate: which use cases require VPC Service Controls; whether the required Google Cloud services support it; how to configure breakglass access to modify the perimeter in case it disrupts your automation pipelines; and how to use best practices for enabling VPC Service Controls.
- After moving from dry-run to enforced mode, design a process to consistently add new projects to the correct perimeter, and a process for exceptions when developers have a new use case denied by the current perimeter configuration.

### Test organization-wide changes in a separate organization

"We recommend that you never deploy changes to production without testing." Workload resources have separate development, non-production, and production environments, but some organization-level resources don't. For organization-level changes, or other changes that can affect production such as the configuration between your identity provider and Cloud Identity, consider creating a separate organization for test purposes.

### Control remote access to virtual machines

- Because infrastructure should be immutable and deployed through the foundation, infrastructure, and application pipelines, grant developers direct SSH or RDP access to a VM only for limited or exceptional use cases.
- Where possible, manage access using OS Login, which uses managed Google Cloud services to enforce access control, account lifecycle management, two-step verification, and audit logging.
- If you must allow access through SSH keys in metadata or RDP credentials, "it is your responsibility to manage the credential lifecycle and store credentials securely outside of Google Cloud."
- In any scenario, a user with SSH or RDP access to a VM can be a privilege escalation risk: they can run code with the privileges of the associated service account or query the metadata server to view the access token used to authenticate API requests, a risk if you didn't intend them to operate with the service account's privileges.

## Notes

- IAM recommender, Active Assist, VPC Service Controls, and OS Login product setup belong to `gcp-foundation`, `gcp-security`, and `gcp-compute`.
- An exception to `iam.disableServiceAccountKeyCreation` allows service account keys (persistent credentials) to be created where it is granted; the source says to allow it only with additional compensating controls such as best practices for managing service account keys, and to modify the constraint "as narrowly as possible".
- Source inconsistency: the source says OS Login uses managed Google Cloud services to enforce "two-step verification"; the OS Login documentation (https://docs.cloud.google.com/compute/docs/oslogin/set-up-oslogin, retrieved 2026-11-30) states that two-step verification is enforced only when both `enable-oslogin` and `enable-oslogin-2fa` metadata keys are set to `TRUE`, and that it is not enforced on service account users. Set `enable-oslogin-2fa` explicitly and do not count on it for service accounts. OS Login is covered by gcp-compute.
- Source: https://docs.cloud.google.com/architecture/blueprints/security-foundations/operation-best-practices (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [operation-best-practices-cost-keys-breakglass.md](./operation-best-practices-cost-keys-breakglass.md)
- [preventative-controls.md](./preventative-controls.md)
- [blueprint-summary.md](./blueprint-summary.md)
