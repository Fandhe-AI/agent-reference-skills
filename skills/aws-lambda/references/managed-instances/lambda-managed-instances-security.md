---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-security.html
---

# Security and permissions

## Signature / Usage

Lambda Managed Instances use **capacity providers as trust boundaries**. Lambda Event Functions execute in containers within these instances, but containers do not provide security isolation between workloads. All functions assigned to the same capacity provider must be mutually trusted.

### Key Security Concepts
- **Capacity Provider**: The security boundary that defines trust levels for Lambda functions
- **Container Isolation**: Containers are not a security boundary - do not rely on them for security between untrusted workloads
- **Trust Separation**: Separate workloads that are not mutually trusted by using different capacity providers

### Required Permissions

#### PassCapacityProvider Action

Users need the `lambda:PassCapacityProvider` permission to assign functions to capacity providers. This permission acts as a security gate, ensuring only authorized users can place functions in specific capacity providers.

Account administrators control which functions can use specific capacity providers through the `lambda:PassCapacityProvider` IAM action. This action is required when:
- Creating functions that use Lambda Managed Instances
- Updating function configurations to use a capacity provider
- Deploying functions by using infrastructure as code

**Example IAM Policy**

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "lambda:PassCapacityProvider",
      "Resource": "arn:aws:lambda:*:*:capacity-provider:trusted-workloads-*"
    }
  ]
}
```

#### Service-Linked Role

AWS Lambda uses the `AWSServiceRoleForLambda` service-linked role to manage Lambda Managed Instances ec2 resources in your capacity providers.

### Best Practices

1. **Separate by Trust Level**: Create different capacity providers for workloads with different security requirements

1. **Use Descriptive Names**: Name capacity providers to clearly indicate their intended use and trust level (for example, `production-trusted`, `dev-sandbox`)

1. **Apply Least Privilege**: Grant `PassCapacityProvider` permissions only for necessary capacity providers

1. **Monitor Usage**: Use AWS CloudTrail to monitor capacity provider assignments and access patterns

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-security.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-security.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- The policy example uses wildcards in the `Resource` ARN (Region, account and name prefix); the example is intentionally broad and must be narrowed to your own accounts and capacity providers for real use.

## Related

- [README](./README.md)
- [Lambda Managed Instances](./lambda-managed-instances.md)
- [Scaling Lambda Managed Instances](./lambda-managed-instances-scaling.md)
- [Lambda operator role for Lambda Managed Instances](./lambda-managed-instances-operator-role.md)
