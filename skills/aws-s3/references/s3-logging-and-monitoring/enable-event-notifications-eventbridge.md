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

### Using the REST API

You can programmatically enable Amazon EventBridge on a bucket by calling the Amazon S3 REST API. For more information, see [PutBucketNotificationConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketNotificationConfiguration.html) in the *Amazon Simple Storage Service API Reference*.

### Creating EventBridge rules

Once enabled you can create Amazon EventBridge rules for certain tasks. For example, you can send email notifications when an object is created. For a full tutorial, see [Tutorial: Send a notification when an Amazon S3 object is created](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-s3-object-created-tutorial.html) in the *Amazon EventBridge User Guide*.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/ev-events.html

```json
{
  "version": "0",
  "id": "17793124-05d4-b198-2fde-7ededc63b103",
  "detail-type": "Object Created",
  "source": "aws.s3",
  "account": "111122223333",
  "time": "2021-11-12T00:00:00Z",
  "region": "ca-central-1",
  "resources": [
    "arn:aws:s3:::amzn-s3-demo-bucket1"
  ],
  "detail": {
    "version": "0",
    "event-version": "1.3",
    "bucket": {
      "name": "amzn-s3-demo-bucket1",
      "aws-generated-tags": {
        "aws:cloudformation:stack-id": "arn:aws:cloudformation:us-east-1:111122223333:stack/amzn-s3-demo-stack/51af3dc0-da77-11e4-872e-1234567db123",
        "aws:cloudformation:logical-id": "S3DemoBucket",
        "aws:cloudformation:stack-name": "amzn-s3-demo-stack"
      }
    },
    "object": {
      "key": "example-key",
      "size": 5,
      "etag": "b1946ac92492d2347c6235b4d2611184",
      "version-id": "IYV3p45BT0ac8hjHg1houSdS1a.Mro8e",
      "sequencer": "617f08299329d189"
    },
    "request-id": "N4N7GDK58NMKJ12R",
    "requester": "123456789012",
    "source-ip-address": "192.0.2.1",
    "reason": "PutObject"
  }
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-event-notifications-eventbridge.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-event-notifications-eventbridge.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
<!-- markdownlint-disable-next-line MD037 -->
- Adapted (not in the official docs): the source says "Under** Send notifications to Amazon EventBridge for all events in this bucket**"; changed to "Under **Send notifications to Amazon EventBridge for all events in this bucket**" (only the spaces around the bold markers) so that the Markdown renders as bold and passes markdownlint MD037.
- Omitted: the "Using the AWS CLI" section (its `put-bucket-notification-configuration` example), because the example replaces the bucket's entire notification configuration (PutBucketNotificationConfiguration), removing existing notifications.
- Omitted: the REST API XML example and its introductory sentence, because the example replaces the bucket's entire notification configuration (PutBucketNotificationConfiguration), removing existing notifications.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/ev-events.html (retrieved 2026-12-02): after the omissions the page has no code, so the "Object created" event message example that Amazon S3 sends to Amazon EventBridge is borrowed from the page "EventBridge event message structure" of this skill.

## Related

- [README](./README.md)
- [Using EventBridge](./eventbridge.md)
- [EventBridge event message structure](./ev-events.md)
- [Amazon EventBridge mapping and troubleshooting](./ev-mapping-troubleshooting.md)
