---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-read-stream-only.html
---

# IAM policy to grant read access for a DynamoDB stream only (not for the table)

## Signature / Usage

When you enable DynamoDB Streams on a table, information is captured about every modification to items in the table. For more information, see [Change data capture for DynamoDB Streams](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.html).

In some cases, you might want to prevent an application from reading data from a DynamoDB table, but still allow access to that table's streams. For example, you can configure AWS Lambda to poll a stream and invoke a Lambda function when item updates are detected, and then perform additional processing.

The following actions are available for controlling access to DynamoDB streams:
- `dynamodb:DescribeStream`
- `dynamodb:GetRecords`
- `dynamodb:GetShardIterator`
- `dynamodb:ListStreams`

The following example policy grants users permissions to access the streams of a table named `GameScores`. The wildcard character (\*) in the ARN matches any stream associated with that table.

### JSON

Adapted (not in the official docs): `dynamodb:ListStreams` does not support resource-level permissions, so it is in a separate statement with `"Resource": "*"`.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AccessGameScoresStreamOnly",
            "Effect": "Allow",
            "Action": [
                "dynamodb:DescribeStream",
                "dynamodb:GetRecords",
                "dynamodb:GetShardIterator"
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

Note that this policy grants access to the `GameScores` table's streams, but not to the table itself.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-read-stream-only.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-read-stream-only.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted from the official docs: `dynamodb:ListStreams` was in the stream-ARN statement in the source; it supports no resource types (see ../iam-actions/dynamodb.md), so it is moved to a separate `"Resource": "*"` statement.

## Related

- [Using identity-based policies with Amazon DynamoDB](./using-identity-based-policies.md)
- [IAM policy to allow an AWS Lambda function to access DynamoDB stream records](./iam-policy-example-lamda-process-dynamodb-streams.md)
- [IAM policy to prevent the purchase of DynamoDB reserved capacity](./iam-prevent-purchase-reserved-capacity.md)
- [security](./README.md)
