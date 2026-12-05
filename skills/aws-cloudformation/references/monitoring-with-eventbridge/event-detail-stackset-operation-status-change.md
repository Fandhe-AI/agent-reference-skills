---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/event-detail-stackset-operation-status-change.html
---

# StackSet Operation Status Change event detail

## Signature / Usage

Below are the detail fields for StackSet Operation Status Change events.

The `source` and `detail-type` fields are included because they contain specific values for events.

```json
{
  . . .,
  "detail-type": "CloudFormation StackSet Operation Status Change",
  "source": "aws.cloudformation",
  . . .,
  "detail": {
    "stack-set-arn" : "string",
    "stack-set-operation-id" : "string",
    "status-details": {
        "status": "string"
      }
    }
  }
}
```

`detail-type`
Identifies the type of event.  
For StackSet operation status events, this value is `CloudFormation StackSet Operation Status Change`.

`source`
Identifies the service that generated the event. For CloudFormation events, this value is `aws.cloudformation`.

`detail`
A JSON object that contains information about the event. The service generating the event determines the content of this field.  
For StackSet operation status events, this data includes:    
`stack-set-arn`
The Amazon Resource Name (ARN) associated with the StackSet.  
`stack-set-operation-id`
The unique ID that's associated with the StackSet operation.  
`status-details`  
`status`
The StackSet operation status.  
For more details, see [StackSets status codes](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-concepts.html#stackset-status-codes).  
*Valid values*: `RUNNING` \| `SUCCEEDED` \| `FAILED` \| `STOPPING` \| `STOPPED` \| `QUEUED`

**Example: StackSet Operation Status Change event**
The following is an example StackSet Operation Status Change event. The event details that CloudFormation has successfully completed the requested operation on the specified stack set.  

```json
{
  "version": "0",
  "id": "4de89905-fd92-6a6b-9509-23c04bcb6a21",
  "detail-type": "CloudFormation StackSet Operation Status Change",
  "source": "aws.cloudformation",
  "account": "111122223333",
  "time": "2021-09-22T05:46:24Z",
  "region": "us-east-1",
  "resources": [
    "arn:aws:cloudformation:us-east-1:111122223333:stackset/test1234:e5f54eea-d041-44ad-94f8-b8268aca1e59"
  ],
  "detail": {
    "stack-set-arn": "arn:aws:cloudformation:us-east-1:111122223333:stackset/test1234:e5f54eea-d041-44ad-94f8-b8268aca1e59",
    "stack-set-operation-id": "ce69adce-2221-4483-8c4b-c51f284f25e8",
    "status-details": {
        "status": "SUCCEEDED"
    }
  }
}
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/event-detail-stackset-operation-status-change.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/event-detail-stackset-operation-status-change.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [monitoring-with-eventbridge](./README.md)
- [Creating a custom event pattern for an EventBridge rule](./eventbridge-using-events-rules-patterns.md)
- [CloudFormation events detail reference](./events-detail-reference.md)
- [Resource Status Change event detail](./event-detail-resource-status-change.md)
- [Stack Status Change event detail](./event-detail-stack-status-change.md)
- [Drift Detection Status Change event detail](./event-detail-stack-drift-detection-change.md)
- [StackSet Status Change event detail](./event-detail-stackset-status-change.md)
- [StackSet Stack Instance Status Change event detail](./event-detail-stackset-stack-instance-status-change.md)
- [Repository Sync Status Change event detail](./event-detail-respository-sync-status-change.md)
- [Resource Sync Status Change event detail](./event-detail-resource-sync-status-change.md)
