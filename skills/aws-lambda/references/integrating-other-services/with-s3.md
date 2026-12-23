---
source: https://docs.aws.amazon.com/lambda/latest/dg/with-s3.html
---

# Process Amazon S3 event notifications with Lambda

## Signature / Usage

You can use Lambda to process [event notifications](https://docs.aws.amazon.com/AmazonS3/latest/userguide/NotificationHowTo.html) from Amazon Simple Storage Service. Amazon S3 can send an event to a Lambda Event Function when an object is created or deleted. You configure notification settings on a bucket, and grant Amazon S3 permission to invoke a function on the function's resource-based permissions policy.

> [!WARNING]
> If your Lambda Event Function uses the same bucket that triggers it, it could cause the function to run in a loop. For example, if the bucket triggers a function each time an object is uploaded, and the function uploads an object to the bucket, then the function indirectly triggers itself. To avoid this, use two buckets, or configure the trigger to only apply to a prefix used for incoming objects.

Amazon S3 invokes your function [asynchronously](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html) with an event that contains details about the object. The following example shows an event that Amazon S3 sent when a deployment package was uploaded to Amazon S3.

**Example Amazon S3 notification event**

```
{
  "Records": [
    {
      "eventVersion": "2.1",
      "eventSource": "aws:s3",
      "awsRegion": "us-east-2",
      "eventTime": "2019-09-03T19:37:27.192Z",
      "eventName": "ObjectCreated:Put",
      "userIdentity": {
        "principalId": "AWS:AIDAINPONIXQXHT3IKHL2"
      },
      "requestParameters": {
        "sourceIPAddress": "205.255.255.255"
      },
      "responseElements": {
        "x-amz-request-id": "D82B88E5F771F645",
        "x-amz-id-2": "vlR7PnpV2Ce81l0PRw6jlUpck7Jo5ZsQjryTjKlc5aLWGVHPZLj5NeC6qMa0emYBDXOo6QBU0Wo="
      },
      "s3": {
        "s3SchemaVersion": "1.0",
        "configurationId": "828aa6fc-f7b5-4305-8584-487c791949c1",
        "bucket": {
          "name": "amzn-s3-demo-bucket",
          "ownerIdentity": {
            "principalId": "A3I5XTEXAMAI3E"
          },
          "arn": "arn:aws:s3:::lambda-artifacts-deafc19498e3f2df"
        },
        "object": {
          "key": "b21b84d653bb07b05b1e6b33684dc11b",
          "size": 1305107,
          "eTag": "b21b84d653bb07b05b1e6b33684dc11b",
          "sequencer": "0C0F6F405D6ED209E1"
        }
      }
    }
  ]
}
```

To invoke your function, Amazon S3 needs permission from the function's [resource-based policy](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html). When you configure an Amazon S3 trigger in the Lambda console, the console modifies the resource-based policy to allow Amazon S3 to invoke the function if the bucket name and account ID match. When you add a Lambda function destination to an event notification in the Amazon S3 console, the Amazon S3 console also sets up this permission for you. For more information about the permissions that Amazon S3 needs to invoke a function, see [Granting permissions to publish event notification messages to a destination](https://docs.aws.amazon.com/AmazonS3/latest/userguide/grant-destinations-permissions-to-s3.html) in the *Amazon S3 User Guide*.

If you configure the notification with the Amazon S3 API, the AWS CLI, or an infrastructure as code tool, first add a statement to the function's resource-based policy that allows Amazon S3 to invoke the function. Amazon S3 checks for this permission when you save the notification configuration. We recommend that you attach a full JSON policy. A full JSON policy can use the full range of IAM global condition keys, hold multiple statements, and include explicit deny statements. To attach the policy, use the `put-resource-policy` AWS CLI command or the [PutResourcePolicy](https://docs.aws.amazon.com/lambda/latest/api/API_PutResourcePolicy.html) API action. In CloudFormation, use the [AWS::Lambda::ResourcePolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-resourcepolicy.html) resource. Don't use it together with `AWS::Lambda::Permission` for the same function. CloudFormation can overwrite the permissions that `AWS::Lambda::Permission` defines. Some tools, such as AWS SAM, create `AWS::Lambda::Permission` resources for you. If your tool does this for the function, don't also add `AWS::Lambda::ResourcePolicy` for it. With the AWS CLI or the [AddPermission](https://docs.aws.amazon.com/lambda/latest/api/API_AddPermission.html) API action, you can also add a single statement without replacing the policy. For the permissions that you need to manage the policy, see [Required permissions](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html#access-control-resource-based-permissions).

Bucket ARNs don't include an account ID. If you delete a bucket, another account might create a bucket with the same name. To prevent this, add an `aws:SourceAccount` condition so that only a bucket in your account can invoke the function. The following example resource-based policy allows Amazon S3 to invoke a function named `my-function` only for events from one bucket in your account:

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "allow-s3-invoke",
            "Effect": "Allow",
            "Principal": {
                "Service": "s3.amazonaws.com"
            },
            "Action": "lambda:InvokeFunction",
            "Resource": "arn:aws:lambda:{{us-east-2}}:{{123456789012}}:function:{{my-function}}",
            "Condition": {
                "StringEquals": {
                    "aws:SourceAccount": "{{123456789012}}"
                },
                "ArnLike": {
                    "aws:SourceArn": "arn:aws:s3:::{{amzn-s3-demo-bucket}}"
                }
            }
        }
    ]
}
```

> [!IMPORTANT]
> `put-resource-policy`, PutResourcePolicy, and `AWS::Lambda::ResourcePolicy` replace the function's entire resource-based policy. This includes statements that the Lambda console or the Amazon S3 console added for you, and statements that you added with `add-permission`. Before you attach a policy, get the current policy and keep its statements. In CloudFormation, include them in the `PolicyDocument` property.

To move existing `AWS::Lambda::Permission` resources to `AWS::Lambda::ResourcePolicy`, follow the migration steps on the `AWS::Lambda::ResourcePolicy` reference page. The first step is to set a deletion policy of `Retain` on those resources, so that Lambda doesn't delete the existing statements when you delete those resources.

To add the Amazon S3 statement with the AWS CLI, first get the revision ID of the current policy. Then save the current policy in a file named `policy.json`. If the function doesn't have a policy yet, skip these commands. Save the example policy as `policy.json` instead, and leave out `--revision-id` when you attach it. To get the revision ID and the current policy, run the following commands:

```bash
aws lambda get-resource-policy \
  --resource-arn arn:aws:lambda:{{us-east-2}}:{{123456789012}}:function:{{my-function}} \
  --query RevisionId --output text
aws lambda get-resource-policy \
  --resource-arn arn:aws:lambda:{{us-east-2}}:{{123456789012}}:function:{{my-function}} \
  --query Policy --output text > policy.json
```

If you got the current policy, add the Amazon S3 statement to the `Statement` array in `policy.json`. Then attach the policy, and pass the revision ID that you got with `--revision-id`. If the policy changed after you got the revision ID, `put-resource-policy` fails with a `PreconditionFailedException` error instead of overwriting the change. In that case, get the revision ID and the policy again, add the statement, and run `put-resource-policy` again. To attach the policy, run the following command:

```bash
aws lambda put-resource-policy \
  --resource-arn arn:aws:lambda:{{us-east-2}}:{{123456789012}}:function:{{my-function}} \
  --policy file://policy.json \
  --revision-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```

You can also grant permission to another account, or restrict permission to an alias. To restrict permission to an alias, use the alias ARN in the notification configuration, in `--resource-arn`, and in the statement's `Resource` element.

If your function uses the AWS SDK to manage Amazon S3 resources, it also needs Amazon S3 permissions in its [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/with-s3.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/with-s3.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.
- Distance: Amazon S3 here is AWS object storage and invokes AWS Lambda; for Cloudflare R2, Google Cloud Storage and Supabase Storage see `cloudflare-storage`, `gcp-storage` and `supabase`.

## Related

- [integrating-other-services](./README.md)
- [with-s3-example](./with-s3-example.md)
- [lambda-services](./lambda-services.md)
- [access-control-resource-based](../permissions/access-control-resource-based.md)
