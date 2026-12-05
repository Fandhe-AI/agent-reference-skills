---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/event-detail-stackset-status-change.html
---

# StackSet Status Change event detail

## Signature / Usage

Below are the detail fields for StackSet Status Change events.

The `source` and `detail-type` fields are included because they contain specific values for events.

```json
{
  . . .,
  "detail-type": "CloudFormation StackSet Status Change",
  "source": "aws.cloudformation",
  . . .,
  "detail": {
    "stack-set-arn" : "string",
    "status-details": {
        "status":"string"
    }
  }
}
```

`detail-type`
Identifies the type of event.  
For StackSet status event events, this value is `CloudFormation StackSet Status Change`.

`source`
Identifies the service that generated the event. For CloudFormation events, this value is `aws.cloudformation`.

`detail`
A JSON object that contains information about the event. The service generating the event determines the content of this field.  
For StackSet status event events, this data includes:    
`stack-set-arn`
The Amazon Resource Name (ARN) associated with the stack set.  
`status-details`  
`status`
The StackSet status.   
*Valid values*: `ACTIVE` \| `DELETED`

**Example: StackSet Status Change event**
The following is an example StackSet Status Change event. This event details that CloudFormation has deleted the specified stack set.  

```json
{
  "version": "0",
  "id": "42h6hb90-hg0w-11op-b01v-0xhnh0934z09",
  "detail-type": "CloudFormation StackSet Status Change",
  "source": "aws.cloudformation",
  "account": "111122223333",
  "time": "2021-09-23T17:06:18Z",
  "region": "us-east-1",
  "resources": [
    "arn:aws:cloudformation:us-east-1:111122223333:stackset/test12345:3f3a3fbe-c937-4eb3-a87d-e36a0af3f663"
  ],
  "detail": {
    "stack-set-arn" : "arn:aws:cloudformation:us-east-1:111122223333:stackset/test12345:3f3a3fbe-c937-4eb3-a87d-e36a0af3f663",
    "status-details": {
        "status":"DELETED"
    }
  }
}
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/event-detail-stackset-status-change.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/event-detail-stackset-status-change.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [monitoring-with-eventbridge](./README.md)
- [Creating a custom event pattern for an EventBridge rule](./eventbridge-using-events-rules-patterns.md)
- [CloudFormation events detail reference](./events-detail-reference.md)
- [Resource Status Change event detail](./event-detail-resource-status-change.md)
- [Stack Status Change event detail](./event-detail-stack-status-change.md)
- [Drift Detection Status Change event detail](./event-detail-stack-drift-detection-change.md)
- [StackSet Stack Instance Status Change event detail](./event-detail-stackset-stack-instance-status-change.md)
- [StackSet Operation Status Change event detail](./event-detail-stackset-operation-status-change.md)
- [Repository Sync Status Change event detail](./event-detail-respository-sync-status-change.md)
- [Resource Sync Status Change event detail](./event-detail-resource-sync-status-change.md)
