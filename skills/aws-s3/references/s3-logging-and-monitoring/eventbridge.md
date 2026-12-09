---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventBridge.html
---

# Using EventBridge

## Signature / Usage

Amazon S3 can send events to Amazon EventBridge whenever certain events happen in your bucket. Unlike other destinations, you don't need to select which event types you want to deliver. After EventBridge is enabled, all events below are sent to EventBridge. You can use EventBridge rules to route events to additional targets. The following lists the events Amazon S3 sends to EventBridge.

> [!NOTE]
> For more information about how Amazon S3 event types map to EventBridge event types, see [Amazon EventBridge mapping and troubleshooting](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ev-mapping-troubleshooting.html).

You can use Amazon S3 Event Notifications with EventBridge to write rules that take actions when an event occurs in your bucket. For example, you can have it send you a notification. For more information, see [What is EventBridge?](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is.html) in the *Amazon EventBridge User Guide*.

For more information about the actions and data types you can interact with using the EventBridge API, see the [Amazon EventBridge API Reference](https://docs.aws.amazon.com/eventbridge/latest/APIReference/Welcome.html) in the *Amazon EventBridge API Reference*.

For information about pricing, see [Amazon EventBridge pricing](https://aws.amazon.com/eventbridge/pricing).

### Amazon EventBridge permissions

Amazon S3 does not require any additional permissions to deliver events to Amazon EventBridge.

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

## Options / Props

### Event type

|  Event type |  Description  | 
| --- | --- | 
| *Object Created* | An object was created.<br />The reason field in the event message structure indicates which S3 API was used to create the object: [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html), [POST Object](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTObjectPOST.html), [CopyObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CopyObject.html), or [CompleteMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CompleteMultipartUpload.html). | 
| *Object Multipart Upload Part Created* | A part was uploaded to a multipart upload.<br />The reason field is set to [UploadPart](https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPart.html), or to [UploadPartCopy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPartCopy.html) if the part was copied from an existing object.<br />To read the uploaded part, see [Downloading a part of an in progress multipart upload and after it completes (GetPart)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/download-objects.html#download-mpu-parts). | 
| *Object Multipart Upload Aborted* | A multipart upload was aborted. | 
| *Object Deleted (DeleteObject)*<br />*Object Deleted (Lifecycle expiration)* | An object was deleted.<br />When an object is deleted using an S3 API call, the reason field is set to DeleteObject. When an object is deleted by an S3 Lifecycle expiration rule, the reason field is set to Lifecycle Expiration. For more information, see [Expiring objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-expire-general-considerations.html).<br />When an unversioned object is deleted, or a versioned object is permanently deleted, the deletion-type field is set to Permanently Deleted. When a delete marker is created for a versioned object, the `deletion-type` field is set to Delete Marker Created. For more information, see [Deleting object versions from a versioning-enabled bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeletingObjectVersions.html). | 
| *Object Restore Initiated* | An object restore was initiated from S3 Glacier Flexible Retrieval or S3 Glacier Deep Archive storage class or from S3 Intelligent-Tiering Archive Access or Deep Archive Access tier. For more information, see [Working with archived objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/archived-objects.html). | 
| *Object Restore Completed* | An object restore was completed. | 
| *Object Restore Expired* | The temporary copy of an object restored from S3 Glacier Flexible Retrieval or S3 Glacier Deep Archive expired and was deleted. | 
| *Object Storage Class Changed* | An object was transitioned to a different storage class. For more information, see [Transitioning objects using Amazon S3 Lifecycle](https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-transition-general-considerations.html). | 
| *Object Access Tier Changed* | An object was transitioned to the S3 Intelligent-Tiering Archive Access tier or Deep Archive Access tier. For more information, see [Managing storage costs with Amazon S3 Intelligent-Tiering](https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering.html). | 
| *Object ACL Updated* | An object's access control list (ACL) was set using `PutObjectAcl`. An event is not generated when a request results in no change to an object's ACL. For more information, see [Access control list (ACL) overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html). | 
| *Object Tags Added* | A set of tags was added to an object using `PutObjectTagging`. For more information, see [Tagging your objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-tagging.html). | 
| *Object Tags Deleted* | All tags were removed from an object using `DeleteObjectTagging`. For more information, see [Tagging your objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-tagging.html). | 
| *Object Annotation Created* | An annotation was created or updated on an object using `PutObjectAnnotation`. For more information, see [Annotating your objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/annotations-overview.html). | 
| *Object Annotation Removed* | An annotation was deleted from an object using `DeleteObjectAnnotation`. For more information, see [Annotating your objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/annotations-overview.html). | 
| *Object Retention Updated* | Amazon S3 sends this event when an object's Object Lock retention settings are changed through a `PutObjectRetention` request. This includes setting fixed or variable retention, releasing an event hold, modifying an event hold duration, and setting or extending a retain-until-date. | 

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventBridge.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventBridge.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/ev-permissions.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/ev-permissions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Amazon EventBridge permissions" (decision 2026-12-02).
- Omitted: the `put-bucket-notification-configuration` command previously borrowed from https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-event-notifications-eventbridge.html, because the example replaces the bucket's entire notification configuration (PutBucketNotificationConfiguration), removing existing notifications.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/ev-events.html (retrieved 2026-12-02): the source page has no code, so the "Object created" event message example that Amazon S3 sends to Amazon EventBridge is borrowed from the page "EventBridge event message structure" of this skill.

## Related

- [README](./README.md)
- [Enabling Amazon EventBridge](./enable-event-notifications-eventbridge.md)
- [EventBridge event message structure](./ev-events.md)
- [Amazon EventBridge mapping and troubleshooting](./ev-mapping-troubleshooting.md)
