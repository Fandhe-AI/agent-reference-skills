---
source: https://docs.aws.amazon.com/lambda/latest/dg/logging-with-s3.html
---

# Sending Lambda Event Function logs to Amazon S3

## Signature / Usage

You can configure your Lambda Event Function to send logs directly to Amazon S3 using the Lambda console. This feature provides a cost-effective solution for long-term log storage and enables powerful analysis options using services like Athena.

> [!NOTE]
> You can configure Lambda Event Function logs to be sent to Amazon S3 using the Lambda console, AWS CLI, AWS CloudFormation, and all AWS SDKs.

### Pricing

For details on pricing, see [Amazon CloudWatch pricing](https://aws.amazon.com/cloudwatch/pricing/#Vended_Logs).

### Required permissions for Amazon S3 log destination

When using the Lambda console to configure Amazon S3 as your Event Function's log destination, you need:

1. The [required IAM permissions](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs.html#monitoring-cloudwatchlogs-prereqs) to use CloudWatch Logs with Lambda.

1. To [Set up a CloudWatch Logs subscriptions filter to send Lambda Event Function logs to Amazon S3](https://docs.aws.amazon.com/lambda/latest/dg/logging-with-s3.html#using-cwl-subscription-filter-lambda-s3). This filter defines which log events are delivered to your Amazon S3 bucket.

### Set up a CloudWatch Logs subscriptions filter to send Lambda Event Function logs to Amazon S3

To send logs from CloudWatch Logs to Amazon S3, you need to create a subscription filter. This filter defines which log events are delivered to your Amazon S3 bucket. Your Amazon S3 bucket must be in the same Region as your log group.

#### To create a subscription filter for Amazon S3

1. Create an Amazon Simple Storage Service (Amazon S3) bucket. We recommend that you use a bucket that was created specifically for CloudWatch Logs. However, if you want to use an existing bucket, skip to step 2.

   Run the following command, replacing the placeholder Region with the Region you want to use:

   ```bash
   aws s3api create-bucket --bucket amzn-s3-demo-bucket2 --create-bucket-configuration LocationConstraint=region
   ```

   > [!NOTE]
   > `amzn-s3-demo-bucket2` is an example Amazon S3 bucket name. It is *reserved*. For this procedure to work, you must to replace it with your unique Amazon S3 bucket name.

   The following is example output:

   ```json
   {
       "Location": "/amzn-s3-demo-bucket2"
   }
   ```

1. Create the IAM role that grants CloudWatch Logs permission to put data into your Amazon S3 bucket. This policy includes a aws:SourceArn global condition context key to help prevent the confused deputy security issue. For more information, see [Confused deputy prevention](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Subscriptions-confused-deputy.html).

   1. Use a text editor to create a trust policy in a file `~/TrustPolicyForCWL.json` as follows:

      ```json
      {
          "Statement": {
              "Effect": "Allow",
              "Principal": { "Service": "logs.amazonaws.com" },
              "Condition": { 
                  "StringLike": {
                      "aws:SourceArn": "arn:aws:logs:region:123456789012:*"
                  } 
               },
              "Action": "sts:AssumeRole"
          } 
      }
      ```

   1. Use the create-role command to create the IAM role, specifying the trust policy file. Note of the returned Role.Arn value, as you need it in a later step:

      Adapted (not in the official docs): the command and its output were separated into two fences (the source shows the output of `create-role` inside the command fence).

      ```bash
      aws iam create-role \
       --role-name CWLtoS3Role \
       --assume-role-policy-document file://~/TrustPolicyForCWL.json
      ```

      Adapted (not in the official docs): the output of the `create-role` command, separated from the command fence.

      ```json
      {
          "Role": {
              "AssumeRolePolicyDocument": {
                  "Statement": {
                      "Action": "sts:AssumeRole",
                      "Effect": "Allow",
                      "Principal": {
                          "Service": "logs.amazonaws.com"
                      },
                      "Condition": { 
                          "StringLike": {
                              "aws:SourceArn": "arn:aws:logs:region:123456789012:*"
                          } 
                      }
                  }
              },
              "RoleId": "AAOIIAH450GAB4HC5F431",
              "CreateDate": "2015-05-29T13:46:29.431Z",
              "RoleName": "CWLtoS3Role",
              "Path": "/",
              "Arn": "arn:aws:iam::123456789012:role/CWLtoS3Role"
          }
      }
      ```

1. Create a permissions policy to define what actions CloudWatch Logs can do on your account. Amazon S3 is not a supported `PutSubscriptionFilter` destination, so the role lets CloudWatch Logs write to a Firehose delivery stream that you create with this bucket as its Amazon S3 destination (the Firehose stream has its own service role with `s3:PutObject` on the bucket; see https://docs.aws.amazon.com/firehose/latest/dev/controlling-access.html#using-iam-s3). Adapted (not in the official docs): the permissions of the source (`s3:PutObject` on the bucket) were replaced by the Firehose permissions below. First, use a text editor to create a permissions policy in a file `~/PermissionsForCWL.json`:

   ```json
   {
     "Statement": [
       {
         "Effect": "Allow",
         "Action": ["firehose:PutRecord", "firehose:PutRecordBatch"],
         "Resource": ["arn:aws:firehose:REGION_NAME:123456789012:deliverystream/my-delivery-stream"]
       }
     ]
   }
   ```

   Associate the permissions policy with the role using the following `put-role-policy` command:

   ```bash
   aws iam put-role-policy --role-name CWLtoS3Role --policy-name Permissions-Policy-For-S3 --policy-document file://~/PermissionsForCWL.json
   ```

1. Create a `Delivery` log group or use a existing `Delivery` log group.

   ```bash
   aws logs create-log-group --log-group-name my-logs --log-group-class DELIVERY --region REGION_NAME
   ```

1. `PutSubscriptionFilter` to set up destination

   Adapted (not in the official docs): the `--destination-arn` is the ARN of a Firehose delivery stream that delivers to the Amazon S3 bucket, because `PutSubscriptionFilter` does not accept an Amazon S3 bucket ARN; the line-continuation backslashes missing at the end of the lines of the command were added so that the command runs as one command.

   ```bash
   aws logs put-subscription-filter \
   --log-group-name my-logs \
   --filter-name my-lambda-delivery \
   --filter-pattern "" \
   --destination-arn arn:aws:firehose:REGION_NAME:123456789012:deliverystream/my-delivery-stream \
   --role-arn arn:aws:iam::123456789012:role/CWLtoS3Role \
   --region REGION_NAME
   ```

### Sending Lambda Event Function logs to Amazon S3

In the Lambda console, you can send Event Function logs directly to Amazon S3 after creating a new Event Function. To do this, complete these steps:

1. Sign in to the AWS Management Console and open the Lambda console.

1. Choose your Event Function's name.

1. Choose the **Configuration** tab.

1. Choose the **Monitoring and operations tools** tab.

1. In the "Logging configuration" section, choose **Edit**.

1. In the "Log content" section, select a log format.

1. In the "Log destination" section, complete the following steps:

   1. Select a destination service.

   1. Choose to **Create a new log group** or use an **Existing log group**.

      > [!NOTE]
      > If choosing an existing log group for an Amazon S3 destination, ensure the log group you choose is a `Delivery` log group type.

   1. Choose an Amazon S3 bucket to be the destination for your Event Function logs.

   1. The CloudWatch `Delivery` log group appears.

1. Choose **Save**.

> [!NOTE]
> If the IAM role provided in the console doesn't have the required permissions, then the destination setup fails. To fix this, refer to [Required permissions for Amazon S3 log destination](https://docs.aws.amazon.com/lambda/latest/dg/logging-with-s3.html#logging-s3-permissions).

### Cross-Account Logging

You can configure Lambda to send logs to an Amazon S3 bucket in a different AWS account. This requires setting up a destination and configuring appropriate permissions in both accounts.

For detailed instructions on setting up cross-account logging, including required IAM roles and policies, see [Setting up a new cross-account subscription](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CrossAccountSubscriptions.html) in the CloudWatch Logs documentation.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/logging-with-s3.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/logging-with-s3.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Mechanical change (MD051): the in-page fragment links (`#using-cwl-subscription-filter-lambda-s3`, `#logging-s3-permissions`) were made absolute URLs of this page (https://docs.aws.amazon.com/lambda/latest/dg/logging-with-s3.html#<fragment>); the wording is unchanged.
- Corrected from the official docs: the source writes the `put-subscription-filter` command on several lines without line-continuation backslashes, which a shell runs as separate commands; a backslash was added at the end of each line except the last (https://awscli.amazonaws.com/v2/documentation/api/latest/reference/logs/put-subscription-filter.html, retrieved 2026-12-06, shows the options `--log-group-name`, `--filter-name`, `--filter-pattern`, `--destination-arn`, `--role-arn` as parts of one command).
- Adapted (not in the official docs): the `put-subscription-filter` command has a backslash at the end of each line but the last, and the `create-role` command and its JSON output are in two fences.
- Corrected from the official docs: the steps now use a Firehose delivery stream (with the Amazon S3 bucket as its destination) as the `--destination-arn` and give CloudWatch Logs `firehose:PutRecord` / `firehose:PutRecordBatch` instead of `s3:PutObject`, because of the inconsistency below.
- Source inconsistency: the source uses an Amazon S3 bucket ARN (`arn:aws:s3:::amzn-s3-demo-bucket2`) as the `--destination-arn` of `put-subscription-filter`; https://awscli.amazonaws.com/v2/documentation/api/latest/reference/logs/put-subscription-filter.html (retrieved 2026-12-06) states that "Currently, the supported destinations are:" and lists an Amazon Kinesis stream, a logical destination, a Kinesis Data Firehose delivery stream and a Lambda function, and does not list Amazon S3.
- Distance: this page configures Amazon S3 as a log destination of AWS Lambda; for Cloudflare R2 see `cloudflare-storage`, for Google Cloud Storage `gcp-storage`, and for Supabase Storage `supabase`.

## Related

- [monitoring-and-debugging](./README.md)
- [monitoring-logs](./monitoring-logs.md)
- [logging-with-firehose](./logging-with-firehose.md)
- [monitoring-cloudwatchlogs](./monitoring-cloudwatchlogs.md)
