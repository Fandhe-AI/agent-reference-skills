---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-considerations.html
---

# DynamoDB resource-based policy considerations

## Signature / Usage

When you define resource-based policies for your DynamoDB resources, the following considerations apply:

**General considerations**
- The maximum size supported for a resource-based policy document is 20 KB. DynamoDB counts whitespaces when calculating the size of a policy against this limit.
- Subsequent updates to a policy for a given resource are blocked for 15 seconds after a successful update of the policy for the same resource.
- Currently, you can only attach a resource-based policy to existing streams. You can't attach a policy to a stream while creating it.

**Global table considerations**
- Resource-based policies aren't supported for [Global table version 2017.11.29 (Legacy)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables_HowItWorks.html) replicas.
- Within a resource-based policy, if the action for a DynamoDB service-linked role (SLR) to replicate data for a global table is denied, adding or deleting a replica will fail with an error.
- The [AWS::DynamoDB::GlobalTable](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dynamodb-globaltable.html) resource doesn’t support creating a replica and adding a resource-based policy to that replica in the same stack update in Regions other than the Region where you deploy the stack update.

**Cross-account considerations**
- Cross-account access using resource-based policies doesn't support encrypted tables with AWS managed keys because you can't grant cross-account access to the AWS managed KMS policy.

**CloudFormation considerations**
- Resource-based policies don't support [drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-drift.html#). If you update a resource-based policy outside of the AWS CloudFormation stack template, you'll need to update the CloudFormation stack with the changes.
- Resource-based policies don't support out of band changes. If you add, update, or delete a policy outside of the CloudFormation template, the change won't be overwritten if there are no changes to the policy within the template.

  For example, say that your template contains a resource-based policy which you later update outside of the template. If you don't make any changes to the policy in the template, the updated policy in DynamoDB won’t be synced with the policy in the template.

  Conversely, say that your template doesn’t contain a resource-based policy, but you add a policy outside of the template. This policy won’t be removed from DynamoDB as long as you don’t add it to the template. When you add a policy to the template and update the stack, the existing policy in DynamoDB will be updated to match the one defined in the template.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-create-table.html

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "AWS": "arn:aws:iam::{{123456789012}}:user/{{username}}"
      },
      "Action": [
        "dynamodb:RestoreTableToPointInTime",
        "dynamodb:GetItem",
        "dynamodb:PutItem"
      ],
      "Resource": "arn:aws:dynamodb:us-east-1:{{123456789012}}:table/{{MusicCollection}}"
    }
  ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-considerations.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-considerations.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-create-table.html (retrieved 2026-12-02): a resource-based policy of the kind these considerations apply to.
- Source inconsistency: this page says that a resource-based policy can only be attached to existing streams, not while a stream is created; the CloudFormation example of `rbac-create-table.md` (retrieved 2026-12-02) puts `ResourcePolicy` in `StreamSpecification` of a template that creates the table and its stream together. Both are kept as in the source.
- The templates and policies on this page are for AWS CloudFormation (see the aws-cloudformation skill); Google Cloud's IaC (gcp-iac) is a different product.

## Related

- [DynamoDB resource-based policy examples](./rbac-examples.md)
- [DynamoDB resource-based policy best practices](./rbac-best-practices.md)
- [security](./README.md)
