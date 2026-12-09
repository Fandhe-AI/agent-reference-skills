---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/ev-mapping-troubleshooting.html
---

# Amazon EventBridge mapping and troubleshooting

## Signature / Usage

The following table describes how Amazon S3 event types are mapped to Amazon EventBridge event types.

### Amazon EventBridge troubleshooting

For information about how to troubleshoot EventBridge, see [Troubleshooting Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-troubleshooting.html) in the *Amazon EventBridge User Guide*.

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

### S3 event type

|  S3 event type |  Amazon EventBridge detail type  | 
| --- | --- | 
| [ObjectCreated:Put](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html)<br />[ObjectCreated:Post](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTObjectPOST.html)<br />[ObjectCreated:Copy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CopyObject.html)<br />[ObjectCreated:CompleteMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CompleteMultipartUpload.html) | Object Created | 
| MultipartUpload:PartUploaded | Object Multipart Upload Part Created | 
| MultipartUpload:PartCopied | Object Multipart Upload Part Created | 
| MultipartUpload:Aborted | Object Multipart Upload Aborted | 
| ObjectRemoved:Delete<br />ObjectRemoved:DeleteMarkerCreated<br />LifecycleExpiration:Delete<br />LifecycleExpiration:DeleteMarkerCreated | Object Deleted | 
| [ObjectRestore:Post](https://docs.aws.amazon.com/AmazonS3/latest/API/API_RestoreObject.html) | Object Restore Initiated | 
| ObjectRestore:Completed | Object Restore Completed | 
| ObjectRestore:Delete | Object Restore Expired | 
| LifecycleTransition | Object Storage Class Changed | 
| IntelligentTiering | Object Access Tier Changed | 
| [ObjectTagging:Put](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectTagging.html) | Object Tags Added | 
| [ObjectTagging:Delete](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteObjectTagging.html) | Object Tags Deleted | 
| [ObjectAcl:Put](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectAcl.html) | Object ACL Updated | 
| ObjectAnnotation:Put | Object Annotation Created | 
| ObjectAnnotation:Delete | Object Annotation Removed | 
| ObjectRetention:Put | Object Retention Updated | 

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/ev-mapping-troubleshooting.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/ev-mapping-troubleshooting.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/ev-events.html (retrieved 2026-12-02): the source page has no code, so an example of an Object Created event message is borrowed from the page "EventBridge event message structure" of this skill.

## Related

- [README](./README.md)
- [Using EventBridge](./eventbridge.md)
- [Enabling Amazon EventBridge](./enable-event-notifications-eventbridge.md)
- [EventBridge event message structure](./ev-events.md)
