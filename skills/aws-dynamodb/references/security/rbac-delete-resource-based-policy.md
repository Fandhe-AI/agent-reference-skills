---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-delete-resource-based-policy.html
---

# Remove a resource-based policy from a DynamoDB table

## Signature / Usage

You can delete a resource-based policy from an existing table by using the DynamoDB console, [DeleteResourcePolicy](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DeleteResourcePolicy.html) API, the AWS CLI, AWS SDK, or an CloudFormation template.

### AWS CLI

The following example uses the `delete-resource-policy` AWS CLI command to remove a resource-based policy from a table named {{MusicCollection}}.

Remember to replace the {{italicized}} text with your resource-specific information.

```
aws dynamodb delete-resource-policy \
    --resource-arn arn:aws:dynamodb:us-west-2:{{123456789012}}:table/{{MusicCollection}}
```

### AWS Management Console

1. Sign in to the AWS Management Console and open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/).

1. On the DynamoDB console dashboard, choose **Tables** and then select an existing table.

1. Choose **Permissions**.

1. From the **Manage policy** dropdown, choose **Delete policy**.

1. In the **Delete resource-based policy for table** dialog box, type **confirm** to confirm the delete action.

1. Choose **Delete**.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-delete-resource-based-policy.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-delete-resource-based-policy.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Caution: `delete-resource-policy` removes the resource-based policy of the resource named by `--resource-arn`; keep the `--resource-arn` argument and check the ARN before you run it.

## Related

- [Attach a resource-based policy to a DynamoDB stream](./rbac-attach-resource-policy-streams.md)
- [Cross-account access with resource-based policies in DynamoDB](./rbac-cross-account-access.md)
- [security](./README.md)
