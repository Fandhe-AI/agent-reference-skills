---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-event-notifications-eventbridge.html
---

# Enabling Amazon EventBridge

## Signature / Usage

You can enable Amazon EventBridge by using the S3 console, AWS Command Line Interface (AWS CLI), or Amazon S3 REST API.

> [!NOTE]
> After you enable EventBridge, it takes around five minutes for the changes to take effect.

### Using the S3 console

**To enable EventBridge event delivery in the S3 console.**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **General purpose buckets**.

1. In the buckets list, choose the name of the bucket that you want to enable events for.

1. Choose **Properties**.

1. Navigate to the **Event Notifications** section and find the **Amazon EventBridge** subsection. Choose **Edit**.

1. Under **Send notifications to Amazon EventBridge for all events in this bucket** choose **On**.

### Using the AWS CLI

The following example creates a bucket notification configuration for bucket {{`amzn-s3-demo-bucket1`}} with Amazon EventBridge enabled.

Adapted (not in the official docs): the command replaces the bucket's entire notification configuration, so existing SNS, SQS, and Lambda notifications are removed; run it only on a bucket with no other notification configuration, or first retrieve the current one with `get-bucket-notification-configuration` and include it with `EventBridgeConfiguration` in the request.

```
aws s3api put-bucket-notification-configuration --bucket {{amzn-s3-demo-bucket1}} --notification-configuration='{ "EventBridgeConfiguration": {} }'
```

### Using the REST API

You can programmatically enable Amazon EventBridge on a bucket by calling the Amazon S3 REST API. For more information, see [PutBucketNotificationConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketNotificationConfiguration.html) in the *Amazon Simple Storage Service API Reference*.

The following example shows the XML used to create a bucket notification configuration with Amazon EventBridge enabled.

Adapted (not in the official docs): this XML replaces the whole notification configuration; include any existing topic, queue, and Lambda configurations alongside `EventBridgeConfiguration` to keep them.

```xml
<NotificationConfiguration xmlns="http://s3.amazonaws.com/doc/2006-03-01/">
  <EventBridgeConfiguration>
  </EventBridgeConfiguration>
</NotificationConfiguration>
```

### Creating EventBridge rules

Once enabled you can create Amazon EventBridge rules for certain tasks. For example, you can send email notifications when an object is created. For a full tutorial, see [Tutorial: Send a notification when an Amazon S3 object is created](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-s3-object-created-tutorial.html) in the *Amazon EventBridge User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-event-notifications-eventbridge.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-event-notifications-eventbridge.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
<!-- markdownlint-disable-next-line MD037 -->
- Adapted (not in the official docs): the source says "Under** Send notifications to Amazon EventBridge for all events in this bucket**"; changed to "Under **Send notifications to Amazon EventBridge for all events in this bucket**" (only the spaces around the bold markers) so that the Markdown renders as bold and passes markdownlint MD037.
- Adapted from the official docs: PutBucketNotificationConfiguration replaces the whole configuration; warnings about existing notifications were added before the examples.

## Related

- [README](./README.md)
- [Using EventBridge](./eventbridge.md)
- [EventBridge event message structure](./ev-events.md)
- [Amazon EventBridge mapping and troubleshooting](./ev-mapping-troubleshooting.md)
