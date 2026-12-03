---
source: https://docs.aws.amazon.com/cli/latest/reference/configservice/subscribe.html
---

# subscribe

## Signature / Usage

### Description

Subscribes user to AWS Config by creating an AWS Config delivery channel and configuration recorder to track AWS resource configurations. The names of the default channel and configuration recorder will be default.

### Synopsis

```
  subscribe
--s3-bucket <value>
--sns-topic <value>
--iam-role <value>
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Examples

**To subscribe to AWS Config**

The following `subscribe` example creates the default delivery channel and configuration recorder. The command also specifies the Amazon S3 bucket and Amazon SNS topic to which AWS Config will deliver configuration information.

```bash
aws configservice subscribe \
    --s3-bucket amzn-s3-demo-bucket \
    --sns-topic arn:aws:sns:us-west-2:123456789012:config-topic \
    --iam-role arn:aws:iam::123456789012:role/ConfigRole-A1B2C3D4E5F6
```

Output:

```
Using existing S3 bucket: amzn-s3-demo-bucket
Using existing SNS topic: arn:aws:sns:us-west-2:123456789012:config-topic
Subscribe succeeded:

Configuration Recorders: [
    {
        "recordingGroup": {
            "allSupported": true,
            "resourceTypes": [],
            "includeGlobalResourceTypes": false
        },
        "roleARN": "arn:aws:iam::123456789012:role/ConfigRole-A1B2C3D4E5F6",
        "name": "default"
    }
]

Delivery Channels: [
    {
        "snsTopicARN": "arn:aws:sns:us-west-2:123456789012:config-topic",
        "name": "default",
        "s3BucketName": "amzn-s3-demo-bucket"
    }
]
```

For more information, see [Setting Up AWS Config with the AWS CLI](https://docs.aws.amazon.com/config/latest/developerguide/gs-cli.html) in the *AWS Config Developer Guide*.

## Options / Props

### Options

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--s3-bucket` | string | yes | The S3 bucket that the AWS Config delivery channel will use. If the bucket does not exist, it will be automatically created. The value for this argument should follow the form bucket/prefix. Note that the prefix is optional. |
| `--sns-topic` | string | yes | The SNS topic that the AWS Config delivery channel will use. If the SNS topic does not exist, it will be automatically created. Value for this should be a valid SNS topic name or the ARN of an existing SNS topic. |
| `--iam-role` | string | yes | The IAM role that the AWS Config configuration recorder will use to record current resource configurations. Value for this should be the ARN of the desired IAM role. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/configservice/subscribe.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/configservice/subscribe.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in `## Options / Props` as a table; the source lists them as prose, so the text is kept verbatim in the Description column (extra lines joined with `<br>`) and the syntax blocks follow the table.

## Related

- [cli-service-customizations](./README.md)
- [configservice-get-status](./configservice-get-status.md)
