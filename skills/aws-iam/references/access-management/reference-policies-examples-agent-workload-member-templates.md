---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_agent-workload-member-templates.html
---

# IAM: Create templates in a member account under an organization-level provider

## Signature / Usage

**Preview release**  
Agent and workload identity is in preview release for AWS Identity and Access Management (IAM) and is subject to change.

This example policy lets a platform team in a member account create and manage templates under its organization's provider, only under a path prefix that starts with the account ID. The provider's resource policy must also allow the account and prefix. The default resource policy that the IAM console writes allows each member account to use its own account ID as the prefix. This policy doesn't allow creating providers, which are managed in the account that owns the organization-level provider. For an account-level provider, use the first example on this page.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "CreateTemplatesUnderOwnAccountPrefix",
      "Effect": "Allow",
      "Action": [
        "iam:CreateWorkloadIdentityTemplate",
        "iam:AssociateWorkloadIdentityTemplate"
      ],
      "Resource": "*",
      "Condition": {
        "StringLike": {
          "iam:WorkloadIdentityPathPrefix": ["${aws:PrincipalAccount}", "${aws:PrincipalAccount}/*"]
        }
      }
    },
    {
      "Sid": "ManageOwnTemplates",
      "Effect": "Allow",
      "Action": [
        "iam:GetWorkloadIdentityTemplate",
        "iam:DeleteWorkloadIdentityTemplate",
        "iam:PutWorkloadIdentityTemplateAttestationPolicy",
        "iam:GetWorkloadIdentityTemplateAttestationPolicy",
        "iam:DeleteWorkloadIdentityTemplateAttestationPolicy"
      ],
      "Resource": "arn:aws:iam::${aws:PrincipalAccount}:workload-identity-template/*"
    },
    {
      "Sid": "ReadProvidersAndUnlinkTemplates",
      "Effect": "Allow",
      "Action": [
        "iam:GetWorkloadIdentityProvider",
        "iam:ListWorkloadIdentityProviders",
        "iam:ListWorkloadIdentityTemplates",
        "iam:DisassociateWorkloadIdentityTemplate"
      ],
      "Resource": "*"
    }
  ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_agent-workload-member-templates.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_agent-workload-member-templates.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Note: agent and workload identity is a preview release (see the source). The `iam:*WorkloadIdentity*` actions in this policy are listed with their resource types and condition keys in `references/iam-actions/iam-1.md` of this skill; check them before narrowing `Resource`. `iam:ListWorkloadIdentityProviders` lists no resource type there, so it needs `*`.
- Caution: the first and third statements use `"Resource": "*"`; only the first is limited by an `iam:WorkloadIdentityPathPrefix` condition built from `${aws:PrincipalAccount}`. Check the provider's resource policy as well, as the source states.

## Related

- [access-management](./README.md)
- [IAM: Manage agent and workload identity resources](./reference-policies-examples-agent-workload-manage.md)
- [IAM: Allow turning on agent and workload identity from the Amazon EKS and AgentCore consoles](./reference-policies-examples-agent-workload-enable-console.md)
- [IAM: Allow an agent or workload to get a JWT-SVID or X.509 certificate](./reference-policies-examples-agent-workload-credentials.md)
