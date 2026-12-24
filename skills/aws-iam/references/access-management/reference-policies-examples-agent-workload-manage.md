---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_agent-workload-manage.html
---

# IAM: Manage agent and workload identity resources

## Signature / Usage

**Preview release**  
Agent and workload identity is in preview release for AWS Identity and Access Management (IAM) and is subject to change.

This example policy lets an identity administrator create and manage workload identity providers and templates in an account, including their policies and signers. It also lets the administrator assign templates to resources (`iam:PassWorkloadIdentityTemplate`). It doesn't allow turning organization-level resources on or off. The acm-pca statement covers attaching, rotating, and removing an X.509 signer. IAM reads the certificate authority (CA), creates its association with the provider, and removes the association of a signer that is retired or deleted.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ManageWorkloadIdentityResources",
      "Effect": "Allow",
      "Action": [
        "iam:CreateWorkloadIdentityProvider",
        "iam:GetWorkloadIdentityProvider",
        "iam:ListWorkloadIdentityProviders",
        "iam:DeleteWorkloadIdentityProvider",
        "iam:GetWorkloadIdentityProviderDeletionStatus",
        "iam:PutWorkloadIdentityProviderResourcePolicy",
        "iam:GetWorkloadIdentityProviderResourcePolicy",
        "iam:DeleteWorkloadIdentityProviderResourcePolicy",
        "iam:CreateWorkloadIdentityProviderOutboundSigner",
        "iam:UpdateWorkloadIdentityProviderOutboundSigner",
        "iam:DisableWorkloadIdentityProviderOutboundSigner",
        "iam:EnableWorkloadIdentityProviderOutboundSigner",
        "iam:ListWorkloadIdentityProviderOutboundSigners",
        "iam:CreateWorkloadIdentityTemplate",
        "iam:AssociateWorkloadIdentityTemplate",
        "iam:DisassociateWorkloadIdentityTemplate",
        "iam:GetWorkloadIdentityTemplate",
        "iam:ListWorkloadIdentityTemplates",
        "iam:DeleteWorkloadIdentityTemplate",
        "iam:PutWorkloadIdentityTemplateAttestationPolicy",
        "iam:GetWorkloadIdentityTemplateAttestationPolicy",
        "iam:DeleteWorkloadIdentityTemplateAttestationPolicy",
        "iam:PassWorkloadIdentityTemplate",
        "iam:TagWorkloadIdentityProvider",
        "iam:UntagWorkloadIdentityProvider",
        "iam:ListWorkloadIdentityProviderTags",
        "iam:TagWorkloadIdentityTemplate",
        "iam:UntagWorkloadIdentityTemplate",
        "iam:ListWorkloadIdentityTemplateTags"
      ],
      "Resource": "*"
    },
    {
      "Sid": "ReadCaForX509Signer",
      "Effect": "Allow",
      "Action": [
        "acm-pca:GetCertificateAuthorityCertificate",
        "acm-pca:DescribeCertificateAuthority",
        "acm-pca:CreateCertificateAuthorityAssociation",
        "acm-pca:DeleteCertificateAuthorityAssociation"
      ],
      "Resource": "arn:aws:acm-pca:us-east-1:111122223333:certificate-authority/*"
    }
  ]
}
```

To let a platform team work only under its own path prefix, add a Condition on `iam:WorkloadIdentityPathPrefix` to the template actions. To deny deleting a CA signer, which immediately stops existing certificates from verifying, omit `iam:DeleteWorkloadIdentityProviderOutboundSigner`, as this example does.

For more examples, see [Control access with agent and workload identity](https://docs.aws.amazon.com/IAM/latest/UserGuide/workload-identity-control-access.html).

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_agent-workload-manage.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_agent-workload-manage.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Note: agent and workload identity is a preview release (see the source). The `iam:*WorkloadIdentity*` actions in this policy are listed with their resource types and condition keys in `references/iam-actions/iam-1.md` of this skill; check them before narrowing `Resource`. `iam:ListWorkloadIdentityProviders` lists no resource type there, so it needs `*`.
- Caution: the first statement allows create, update and delete actions on `"Resource": "*"`, and the `acm-pca` statement uses a `certificate-authority/*` wildcard; it is an intentionally broad official example, so scope `Resource` and add the `iam:WorkloadIdentityPathPrefix` condition mentioned in the source before real use.

## Related

- [access-management](./README.md)
- [IAM: Allow turning on agent and workload identity from the Amazon EKS and AgentCore consoles](./reference-policies-examples-agent-workload-enable-console.md)
- [IAM: Create templates in a member account under an organization-level provider](./reference-policies-examples-agent-workload-member-templates.md)
- [IAM: Allow an agent or workload to get a JWT-SVID or X.509 certificate](./reference-policies-examples-agent-workload-credentials.md)
