---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-example-read-write-dax-access.html
---

# IAM policy for read and write access to a DynamoDB Accelerator (DAX) cluster

## Signature / Usage

The following policy allows read, write, update, and delete access to a DynamoDB Accelerator (DAX) cluster, but not to the associated DynamoDB table. To use this policy, substitute the AWS Region name, your account ID, and the name of your DAX cluster.

> [!NOTE]
> This policy gives access to DAX cluster, but not to the associated DynamoDB table. Make sure that your DAX cluster has the correct policy to perform these same operations on the DynamoDB table on your behalf.

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AmazonDynamoDBDAXDataOperations",
            "Effect": "Allow",
            "Action": [
                "dax:GetItem",
                "dax:PutItem",
                "dax:ConditionCheckItem",
                "dax:BatchGetItem",
                "dax:BatchWriteItem",
                "dax:DeleteItem",
                "dax:Query",
                "dax:UpdateItem",
                "dax:Scan"
            ],
            "Resource": "arn:aws:dax:eu-west-1:123456789012:cache/MyDAXCluster"
        }
    ]
}
```

To expand this policy to cover DAX access for all AWS Regions for an account, use a wildcard character (\*) for the Region name.

```json
"Resource": "arn:aws:dax:*:123456789012:cache/MyDAXCluster"
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-example-read-write-dax-access.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-example-read-write-dax-access.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Caution: the policy in this page uses a wildcard Region in the `Resource` example (`arn:aws:dax:*:123456789012:cache/MyDAXCluster`); the source gives it as an intentionally broad example. Narrow the `Resource`, `Principal` and `Action` values before you use it.

## Related

- [Using identity-based policies with Amazon DynamoDB](./using-identity-based-policies.md)
- [IAM policy to allow an AWS Lambda function to access DynamoDB stream records](./iam-policy-example-lamda-process-dynamodb-streams.md)
- [IAM policy to grant access to search a vector index](./iam-policy-example-search-vectors.md)
- [security](./README.md)
