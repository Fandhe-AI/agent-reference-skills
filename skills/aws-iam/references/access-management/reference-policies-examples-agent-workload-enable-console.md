---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_agent-workload-enable-console.html
---

# IAM: Allow turning on agent and workload identity from the Amazon EKS and AgentCore consoles

## Signature / Usage

**Preview release**  
Agent and workload identity is in preview release for AWS Identity and Access Management (IAM) and is subject to change.

This example policy lets a platform administrator turn on agent and workload identity from the Amazon Elastic Kubernetes Service (Amazon EKS) and Amazon Bedrock AgentCore consoles. The console creates a template from the service's own template definition, and the service then stores the template on its resource. The `iam:PassedToService` condition limits which services can receive a template. This policy doesn't limit how a template is built, so the administrator can also create templates with a custom path pattern and attestation policy. The administrator also needs the service's own permissions, such as `eks:CreatePodIdentityAssociation`. To create templates under an organization-level provider, also allow `iam:AssociateWorkloadIdentityTemplate` on the provider.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "CreateTemplates",
      "Effect": "Allow",
      "Action": [
        "iam:CreateWorkloadIdentityTemplate",
        "iam:PutWorkloadIdentityTemplateAttestationPolicy"
      ],
      "Resource": "*"
    },
    {
      "Sid": "FindProvidersAndTemplates",
      "Effect": "Allow",
      "Action": [
        "iam:GetWorkloadIdentityProvider",
        "iam:ListWorkloadIdentityProviders",
        "iam:GetWorkloadIdentityTemplate",
        "iam:GetWorkloadIdentityTemplateAttestationPolicy",
        "iam:ListWorkloadIdentityTemplates"
      ],
      "Resource": "*"
    },
    {
      "Sid": "PassTemplatesToServices",
      "Effect": "Allow",
      "Action": "iam:PassWorkloadIdentityTemplate",
      "Resource": "*",
      "Condition": {
        "StringEquals": {
          "iam:PassedToService": ["pods.eks.amazonaws.com", "bedrock-agentcore.amazonaws.com"]
        }
      }
    }
  ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_agent-workload-enable-console.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_agent-workload-enable-console.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Note: agent and workload identity is a preview release (see the source). The `iam:*WorkloadIdentity*` actions in this policy are listed with their resource types and condition keys in `references/iam-actions/iam-1.md` of this skill; check them before narrowing `Resource`. `iam:ListWorkloadIdentityProviders` lists no resource type there, so it needs `*`.
- Caution: the statements use `"Resource": "*"`; only `iam:PassWorkloadIdentityTemplate` is limited, by `iam:PassedToService`. The source states that the policy does not limit how a template is built, so check who it is granted to before real use.

## Related

- [access-management](./README.md)
- [IAM: Manage agent and workload identity resources](./reference-policies-examples-agent-workload-manage.md)
- [IAM: Create templates in a member account under an organization-level provider](./reference-policies-examples-agent-workload-member-templates.md)
- [IAM: Allow an agent or workload to get a JWT-SVID or X.509 certificate](./reference-policies-examples-agent-workload-credentials.md)
