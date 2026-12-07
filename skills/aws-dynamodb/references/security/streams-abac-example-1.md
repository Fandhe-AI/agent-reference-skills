---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/streams-abac-example-1.html
---

# Example 1: Allow stream read access using aws:ResourceTag

## Signature / Usage

Using the `aws:ResourceTag/tag-key` condition key, you can compare the tag key-value pair specified in an IAM policy with the key-value pair attached to a DynamoDB stream. For example, you can allow stream `GetRecords` operations if the tag conditions match.

### Using the AWS CLI

1. Create a table with a stream enabled and add a tag.

   ```bash
   aws dynamodb create-table \
     --table-name myMusicTable \
     --attribute-definitions AttributeName=id,AttributeType=S \
     --key-schema AttributeName=id,KeyType=HASH \
     --provisioned-throughput ReadCapacityUnits=5,WriteCapacityUnits=5 \
     --stream-specification StreamEnabled=true,StreamViewType=NEW_AND_OLD_IMAGES \
     --region us-east-1
   ```

1. Add a tag to the stream. First, get the stream ARN from the table description.

   Adapted (not in the official docs): the stream ARN is read from `describe-table` into `STREAM_ARN` and passed to `tag-resource` as a quoted `"${STREAM_ARN}"`.

   ```bash
   STREAM_ARN=$(aws dynamodb describe-table \
     --table-name myMusicTable \
     --query "Table.LatestStreamArn" \
     --output text \
     --region us-east-1)

   aws dynamodb tag-resource \
     --resource-arn "${STREAM_ARN}" \
     --tags Key=Team,Value=Analytics \
     --region us-east-1
   ```

1. Create an [inline policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html#inline-policies) and add it to a role, as shown in the following example.

   ```json
   {
     "Version": "2012-10-17",
     "Statement": [
       {
         "Effect": "Allow",
         "Action": [
           "dynamodb:DescribeStream",
           "dynamodb:GetRecords"
         ],
         "Resource": "arn:aws:dynamodb:*:*:table/*/stream/*",
         "Condition": {
           "StringEquals": {
             "aws:ResourceTag/Team": "Analytics"
           }
         }
       }
     ]
   }
   ```

   This policy allows the `DescribeStream` and `GetRecords` operations when the stream's tag matches the key "Team" and value "Analytics" specified in the policy.

1. Assume the role with the policy described in Step 3.

1. Use the `describe-stream` AWS CLI command on the stream.

   Adapted (not in the official docs): the command is `aws dynamodbstreams describe-stream` (there is no `aws dynamodb describe-stream`), and `${STREAM_ARN}` is quoted here and in the `tag-resource` command above.

   ```bash
   aws dynamodbstreams describe-stream \
     --stream-arn "${STREAM_ARN}" \
     --region us-east-1
   ```

### Behavior with and without Streams ABAC

Without Streams ABAC
If Streams ABAC isn't enabled for your AWS account, the tag conditions in the IAM policy and the DynamoDB stream aren't matched. The `DescribeStream` action returns an `AccessDeniedException` because no policy allows the action without matching tag conditions.

With Streams ABAC
If Streams ABAC is enabled for your AWS account, the `DescribeStream` action completes successfully. This is because the inline policy allows the action when the tag conditions in the IAM policy and the stream match.

## Notes

- Adapted from the official docs: `aws dynamodb describe-stream` does not exist; `aws dynamodbstreams describe-stream` is used (`describe-stream` is a command of `aws dynamodbstreams`: https://docs.aws.amazon.com/cli/latest/reference/dynamodbstreams/describe-stream.html, retrieved 2026-12-08; see also `references/api/dynamodb-streams/operations-1.md`). `$STREAM_ARN` is quoted as `"${STREAM_ARN}"`.
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/streams-abac-example-1.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/streams-abac-example-1.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)

## Related

- [Using ABAC with DynamoDB Streams](./abac-implementation-streams.md)
- [Example 2: Allow tagging a stream using aws:RequestTag](./streams-abac-example-2.md)
- [security](./README.md)
