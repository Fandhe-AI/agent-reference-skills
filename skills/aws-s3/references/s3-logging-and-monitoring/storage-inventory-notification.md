---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory-notification.html
---

# Setting up Amazon S3 Event Notifications for inventory completion

## Signature / Usage

You can set up an Amazon S3 event notification to receive notice when the manifest checksum file is created, which indicates that an inventory list has been added to the destination bucket. The manifest is an up-to-date list of all the inventory lists at the destination location.

Amazon S3 can publish events to an Amazon Simple Notification Service (Amazon SNS) topic, an Amazon Simple Queue Service (Amazon SQS) queue, or an AWS Lambda function. For more information, see [Amazon S3 Event Notifications](https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventNotifications.html).

The following notification configuration defines that all `manifest.checksum` files newly added to the destination bucket are processed by the AWS Lambda `cloud-function-list-write`.

Adapted (not in the official docs): the Lambda notification uses `CloudFunctionConfiguration` instead of `QueueConfiguration`, and the Lambda ARN includes the `function:` resource type.

```xml
<NotificationConfiguration>
  <CloudFunctionConfiguration>
      <Id>1</Id>
      <Filter>
          <S3Key>
              <FilterRule>
                  <Name>prefix</Name>
                  <Value>{{destination-prefix}}/{{source-bucket}}</Value>
              </FilterRule>
              <FilterRule>
                  <Name>suffix</Name>
                  <Value>checksum</Value>
              </FilterRule>
          </S3Key>
     </Filter>
     <CloudFunction>arn:aws:lambda:{{us-west-2}}:{{222233334444}}:function:cloud-function-list-write</CloudFunction>
     <Event>s3:ObjectCreated:*</Event>
  </CloudFunctionConfiguration>
  </NotificationConfiguration>
```

For more information, see [Using AWS Lambda with Amazon S3](https://docs.aws.amazon.com/lambda/latest/dg/with-s3.html) in the *AWS Lambda Developer Guide*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory-notification.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory-notification.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: Lambda targets are configured with `CloudFunctionConfiguration` (not `QueueConfiguration`), and a Lambda function ARN has the form `arn:aws:lambda:region:account:function:name`.
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.

## Related

- [README](./README.md)
- [Cataloging and analyzing your data with S3 Inventory](./storage-inventory.md)
- [Configuring Amazon S3 Inventory](./configure-inventory.md)
- [Locating your inventory list](./storage-inventory-location.md)
- [Querying Amazon S3 Inventory with Amazon Athena](./storage-inventory-athena-query.md)
- [Converting empty version ID strings in Amazon S3 Inventory reports to null strings](./inventory-configure-bops.md)
- [Working with the Object ACL field](./objectacl.md)
