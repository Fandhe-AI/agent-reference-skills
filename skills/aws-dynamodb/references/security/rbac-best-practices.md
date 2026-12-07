---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-best-practices.html
---

# DynamoDB resource-based policy best practices

## Signature / Usage

This topic describes the best practices for defining access permissions for your DynamoDB resources and the actions allowed on these resources.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-examples.html

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "1111",
        "Effect": "Allow",
        "Principal": {
          "AWS": [
            "arn:aws:iam::{{111122223333}}:user/{{username}}",
            "arn:aws:iam::{{111122223333}}:user/{{Jane}}"
          ]
        },
        "Action": [
          "dynamodb:GetItem",
          "dynamodb:BatchGetItem"
        ],
        "Resource": [
          "arn:aws:dynamodb:{{us-east-1}}:{{123456789012}}:table/{{MusicCollection}}"
        ]
    }
  ]
}
```

### Simplify access control to DynamoDB resources

If the AWS Identity and Access Management principals that need access to a DynamoDB resource are part of the same AWS account as the resource owner, an IAM identity-based policy is not required for each principal. A resource-based policy that is attached to the given resources will suffice. This type of configuration simplifies access control.

### Protect your DynamoDB resources with resource-based policies

 For all DynamoDB tables and streams, create resource-based policies to enforce access control for these resources. Resource-based policies enable you to centralize permissions at the resource level, simplify access control to DynamoDB tables, indexes, and streams, and reduce administration overhead. If no resource-based policy is specified for a table or a stream, access to the table or stream will be implicitly denied, unless identity-based policies associated with the IAM principals allow access.

### Apply least-privilege permissions

When you set permissions with resource-based policies for DynamoDB resources, grant only the permissions required to perform an action. You do this by defining the actions that can be taken on specific resources under specific conditions, also known as least-privilege permissions. You might start with broad permissions while you explore the permissions that are required for your workload or use case. As your use case matures, you can work to reduce the permissions that you grant to work toward least privilege.

### Analyze cross-account access activity for generating least-privilege policies

IAM Access Analyzer reports cross-account access to external entities specified in resource-based policies, and provides visibility to help you refine permissions and conform to least privilege. For more information about policy generation, see [IAM Access Analyzer policy generation](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-generation.html).

### Use IAM Access Analyzer to generate least-privilege policies

To grant only the permissions required to perform a task, you can generate policies based on your access activity that is logged in AWS CloudTrail. IAM Access Analyzer analyzes the services and actions that your policies use.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-best-practices.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-best-practices.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-examples.html (retrieved 2026-12-02): a resource-based policy that grants specific actions to specific principals on a specific resource (least privilege).

## Related

- [DynamoDB resource-based policy considerations](./rbac-considerations.md)
- [Using attribute-based access control with DynamoDB](./attribute-based-access-control.md)
- [security](./README.md)
