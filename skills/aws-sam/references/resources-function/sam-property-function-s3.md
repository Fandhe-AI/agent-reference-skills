---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-s3.html
---

# S3

## Signature / Usage

The object describing an `S3` event source type.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 3 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
  Bucket: String
  Events: String | List
  Filter: NotificationFilter
```

### Examples

#### S3-Event

Example of an S3 Event.

##### YAML

```yaml
Events:
  S3Event:
    Type: S3
    Properties:
      Bucket:
        Ref: ImagesBucket     # This must be the name of an S3 bucket declared in the same template file
      Events: s3:ObjectCreated:*
      Filter:
        S3Key:
          Rules:
          - Name: prefix      # or "suffix"
            Value: value      # The value to search for in the S3 object key names
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Bucket` | String | Yes | — | S3 bucket name. This bucket must exist in the same template.<br>*CloudFormation compatibility*: This property is similar to the [`BucketName`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3-bucket.html#cfn-s3-bucket-name) property of an `AWS::S3::Bucket` resource. This is a required field in SAM. This field only accepts a reference to the S3 bucket created in this template |
| `Events` | String \| List | Yes | — | The Amazon S3 bucket event for which to invoke the Lambda Event Function. See [Amazon S3 supported event types](https://docs.aws.amazon.com/AmazonS3/latest/dev/NotificationHowTo.html#supported-notification-event-types) for a list of valid values.<br>*CloudFormation compatibility*: This property is passed directly to the [`Event`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3-bucket-notificationconfig-lambdaconfig.html#cfn-s3-bucket-notificationconfig-lambdaconfig-event) property of the `AWS::S3::Bucket` `LambdaConfiguration` data type. |
| `Filter` | [NotificationFilter](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3-bucket-notificationconfiguration-config-filter.html) | No | — | The filtering rules that determine which Amazon S3 objects invoke the Lambda function. For information about Amazon S3 key name filtering, see [Configuring Amazon S3 Event Notifications](https://docs.aws.amazon.com/AmazonS3/latest/dev/NotificationHowTo.html) in the *Amazon Simple Storage Service User Guide*.<br>*CloudFormation compatibility*: This property is passed directly to the [`Filter`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-s3-bucket-notificationconfiguration-config-filter.html) property of the `AWS::S3::Bucket` `LambdaConfiguration` data type. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-s3.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-s3.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Links to `docs.aws.amazon.com` that the source Markdown twin writes with `http://` are written with `https://` on this page.
- Adapted from the official docs: the source Markdown twin wraps 3 placeholder values in the code on this page in double curly braces (for example `{{String}}`); only the braces were removed, leaving the values unchanged.

## Related

- [resources-function](./README.md)
