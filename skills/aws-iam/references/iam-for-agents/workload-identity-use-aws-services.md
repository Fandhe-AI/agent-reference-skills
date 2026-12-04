---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/workload-identity-use-aws-services.html
---

# Use agent and workload identity with AWS services

## Signature / Usage

**Preview release**  
Agent and workload identity is in preview release for AWS Identity and Access Management (IAM) and is subject to change.

AWS services that run your workloads attest them and deliver their credentials. You don't install anything for managed services. On Amazon Elastic Kubernetes Service (Amazon EKS), the EKS Pod Identity Agent does this work on the cluster.

### How a service uses your template

Each service stores a reference to a template on its own resource, such as a Pod Identity association, an agent runtime, or a gateway. The reference is always explicit. IAM never chooses a template for you.

1. You associate the reference. When you configure the resource, you choose a template. In the service's console, you can also let the console create a template from the service's definition. Before storing it, the service checks that you're allowed to pass it (`iam:PassWorkloadIdentityTemplate`). For more information, see [Permission to assign a template](https://docs.aws.amazon.com/IAM/latest/UserGuide/workload-identity-attestation-policies.html#wi-ap-pass).

1. The service attests at runtime. When a workload starts, the service sends its facts and the stored reference to AWS Security Token Service (AWS STS).

1. The service delivers credentials. It assumes the workload's role with the identity attached and gives the workload its credentials. It renews them before they expire.

### Find templates for a service

A service console lists the templates whose attestation policy names that service. You can run the same query:

```bash
aws iam list-workload-identity-templates \
  --workload-identity-provider-arn arn:aws:iam::111122223333:workload-identity-provider/payments-prod \
  --resource-scope ACCOUNT \
  --filter 'service_principal = "bedrock-agentcore.amazonaws.com"'
```

If the list is empty, the console offers to create a template from the service's definition. If there's more than one, it asks you to choose.

## Options / Props

### Supported services

| Service | Attestation | Template definitions | Default identifier | 
| --- | --- | --- | --- | 
| Amazon EKS | EKS control plane. The Pod Identity Agent delivers credentials. | `org-provider-account-template-default`, `account-provider-default`, `account-provider-mesh` | Region, cluster, namespace, and service account | 
| AgentCore runtime, a capability of Amazon Bedrock AgentCore | AgentCore control plane | `runtime/org-provider-account-template-default`, `runtime/org-provider-account-template-session`, `runtime/account-provider-default`, `runtime/account-provider-session` | Region, runtime name, and runtime ID. The session definitions also add the session ID. | 
| AgentCore Gateway, a capability of Amazon Bedrock AgentCore | AgentCore control plane | `gateway/org-provider-account-template-default`, `gateway/account-provider-default` | Region, gateway name, and gateway ID | 

Each service guide also describes its own setup. For Amazon EKS, see IAM for agents in EKS in the Amazon EKS User Guide. For AgentCore runtime, see Agent and workload identity for AgentCore Runtime (preview), and for AgentCore Gateway, see Set up workload identity for a gateway, in the Amazon Bedrock AgentCore Developer Guide.

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/workload-identity-use-aws-services.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/workload-identity-use-aws-services.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)

## Related

- [iam-for-agents](./README.md)
- [Write attestation policies](./workload-identity-attestation-policies.md)
- [Amazon EKS](./workload-identity-eks.md)
