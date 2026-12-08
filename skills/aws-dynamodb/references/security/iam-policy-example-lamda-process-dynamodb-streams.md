---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-example-lamda-process-dynamodb-streams.html
---

# IAM policy to allow an AWS Lambda function to access DynamoDB stream records

## Signature / Usage

If you want certain actions to be performed based on events in a DynamoDB stream, you can write an AWS Lambda function that is triggered by these events. A Lambda function such as this needs permissions to read data from a DynamoDB stream. For more information about using Lambda with DynamoDB Streams, see [DynamoDB Streams and AWS Lambda triggers](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.Lambda.html).

To grant permissions to Lambda, use the permissions policy that is associated with the Lambda function's IAM role (also known as an execution role). Specify this policy when you create the Lambda function.

For example, you can associate the following permissions policy with an execution role to grant Lambda permissions to perform the DynamoDB Streams actions listed.

### JSON

Adapted (not in the official docs): `dynamodb:ListStreams` does not support resource-level permissions, so it is in a separate statement with `"Resource": "*"`.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "APIAccessForDynamoDBStreams",
            "Effect": "Allow",
            "Action": [
                "dynamodb:GetRecords",
                "dynamodb:GetShardIterator",
                "dynamodb:DescribeStream"
            ],
            "Resource": "arn:aws:dynamodb:us-west-2:123456789012:table/GameScores/stream/*"
        },
        {
            "Sid": "ListStreamsWithoutResourceTypes",
            "Effect": "Allow",
            "Action": "dynamodb:ListStreams",
            "Resource": "*"
        }
    ]
}
```

For more information, see [AWS Lambda permissions](https://docs.aws.amazon.com/lambda/latest/dg/intro-permission-model.html) in the *AWS Lambda Developer Guide*.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-example-lamda-process-dynamodb-streams.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-example-lamda-process-dynamodb-streams.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Mechanical change (MD039): spaces inside link text such as `[ text]` were removed; the wording is unchanged.
- Adapted from the official docs: `dynamodb:ListStreams` was in the stream-ARN statement in the source; it supports no resource types (see ../iam-actions/dynamodb.md), so it is moved to a separate `"Resource": "*"` statement.

## Related

- [Using identity-based policies with Amazon DynamoDB](./using-identity-based-policies.md)
- [IAM policy to grant read access for a DynamoDB stream only (not for the table)](./iam-policy-read-stream-only.md)
- [IAM policy for read and write access to a DynamoDB Accelerator (DAX) cluster](./iam-policy-example-read-write-dax-access.md)
- [security](./README.md)
