---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_agent-workload-credentials.html
---

# IAM: Allow an agent or workload to get a JWT-SVID or X.509 certificate

## Signature / Usage

**Preview release**  
Agent and workload identity is in preview release for AWS Identity and Access Management (IAM) and is subject to change.

This example policy lets a role request JSON Web Token SPIFFE Verifiable Identity Documents (JWT-SVIDs) and X.509 SPIFFE Verifiable Identity Documents (X.509-SVIDs) only for the agent and workload identity that its own session carries, here any pod in one EKS cluster. A role can't get a credential for a different identity. The second statement lets AWS Security Token Service (AWS STS) issue certificates from your CA in AWS Private Certificate Authority (AWS Private CA) for the role, whether the CA is in the same account or a different one. The condition `aws:ViaAWSService` is `true` only when a request is made on the role's behalf by an AWS service, so the role can't call AWS Private CA directly.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "GetCredentialsForOwnIdentity",
      "Effect": "Allow",
      "Action": ["sts:GetWebIdentityToken", "sts:GetCertificate"],
      "Resource": "*",
      "Condition": {
        "StringLike": {
          "aws:OriginIdentity/Subject": "spiffe://111122223333.aws.internal/us-east-1/eks/prod-cluster-1/*"
        }
      }
    },
    {
      "Sid": "IssueCertificatesThroughSts",
      "Effect": "Allow",
      "Action": ["acm-pca:IssueCertificate", "acm-pca:GetCertificate"],
      "Resource": "arn:aws:acm-pca:*:111122223333:certificate-authority/0a1b2c3d-4e5f-6a7b-8c9d-0e1f2a3b4c5d",
      "Condition": { "Bool": { "aws:ViaAWSService": "true" } }
    }
  ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_agent-workload-credentials.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_agent-workload-credentials.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Note: agent and workload identity is a preview release (see the source). The `iam:*WorkloadIdentity*` actions in this policy are not listed in the `iam-actions` pages of this skill, so confirm each action's resource types and condition keys in the Service Authorization Reference before narrowing `Resource`.
- Caution: the first statement uses `"Resource": "*"`, limited only by an `aws:OriginIdentity/Subject` condition (a `StringLike` pattern with a trailing wildcard). `sts:GetWebIdentityToken` lists no resource type in the Service Authorization Reference (see the `aws-iam` skill's `references/iam-actions/sts.md`), so `*` is required for it.
- Corrected from the official docs: the source says "It works only through AWS STS"; the `aws:ViaAWSService` entry of the global condition context keys (https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-viaawsservice, retrieved 2026-12-04) shows that the key "returns `true` when a service uses forward access sessions to make a request on behalf of the original IAM principal" and `false` for a direct call, so the second statement's condition denies direct calls but does not limit the calling service to AWS STS. The key is `true` for every forward access session (FAS) request made by any AWS service; to limit the call to a specific service, use `aws:CalledVia` (see `access-forward-access-sessions.md`).

## Related

- [access-management](./README.md)
- [IAM: Manage agent and workload identity resources](./reference-policies-examples-agent-workload-manage.md)
- [IAM: Allow turning on agent and workload identity from the Amazon EKS and AgentCore consoles](./reference-policies-examples-agent-workload-enable-console.md)
- [IAM: Create templates in a member account under an organization-level provider](./reference-policies-examples-agent-workload-member-templates.md)
