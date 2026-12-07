---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/streams-abac-example-2.html
---

# Example 2: Allow tagging a stream using aws:RequestTag

## Signature / Usage

Using the `aws:RequestTag/tag-key` condition key, you can compare the tag key-value pair that's passed in your request with the tag pair specified in the IAM policy. For example, you can allow tagging a stream only if the request includes a specific tag.

### Using the AWS CLI

1. Create an [inline policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html#inline-policies) and add it to a role, as shown in the following example.

   ```json
   {
     "Version": "2012-10-17",
     "Statement": [
       {
         "Effect": "Allow",
         "Action": [
           "dynamodb:TagResource"
         ],
         "Resource": "arn:aws:dynamodb:*:*:table/*/stream/*",
         "Condition": {
           "StringEquals": {
             "aws:RequestTag/CostCenter": "12345"
           }
         }
       }
     ]
   }
   ```

1. Tag the stream with the required tag key-value pair.

   ```bash
   aws dynamodb tag-resource \
     --resource-arn arn:aws:dynamodb:us-east-1:123456789012:table/myMusicTable/stream/2024-01-01T00:00:00.000 \
     --tags Key=CostCenter,Value=12345
   ```

### Behavior with and without Streams ABAC

Without Streams ABAC
If Streams ABAC isn't enabled for your AWS account, the tag conditions in the inline policy and the request aren't matched. The `TagResource` action returns an `AccessDeniedException`.

With Streams ABAC
If Streams ABAC is enabled for your AWS account, the tag request completes successfully. Because the tag key-value pair of `"CostCenter": "12345"` is present in the `TagResource` request, the inline policy allows the action.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/streams-abac-example-2.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/streams-abac-example-2.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)

## Related

- [Example 1: Allow stream read access using aws:ResourceTag](./streams-abac-example-1.md)
- [Example 3: Deny stream access unless a specific tag is present](./streams-abac-example-3.md)
- [security](./README.md)
