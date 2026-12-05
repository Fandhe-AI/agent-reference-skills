---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/event-detail-stackset-stack-instance-status-change.html
---

# StackSet Stack Instance Status Change event detail

## Signature / Usage

Below are the detail fields for StackSet stack instance status events.

The `source` and `detail-type` fields are included because they contain specific values for events.

```json
{
  . . .,
  "detail-type": "CloudFormation StackSet StackInstance Status Change",
  "source": "aws.cloudformation",
  . . .,
  "detail": {
    "stack-set-arn" : "string",
    "stack-id" : "string",
    "action" : "string",       
    "status-details": {
        "status": "string",
        "status-reason": "string",
        "detailed-status": "string"
      }
    }
  }
}
```

`detail-type`
Identifies the type of event.  
For StackSet stack instance status events, this value is `CloudFormation StackSet StackInstance Status Change`.

`source`
Identifies the service that generated the event. For CloudFormation events, this value is `aws.cloudformation`.

`detail`
A JSON object that contains information about the event. The service generating the event determines the content of this field.  
For StackSet stack instance status events, this data includes:    
`stack-set-arn`
The Amazon Resource Name (ARN) associated with the StackSet.  
`stack-id`
The unique stack ID that's associated with the stack instance.  
`action`
The type of stack set operation.  
*Valid values*: `CREATE` \| `UPDATE`\| `DELETE` \| `DETECT_DRIFT`  
`status-details`  
`status`
The StackSet instance status.  
For more details, see [Stack instance status codes](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-concepts.html#stack-instance-status-codes).  
*Valid values*: `CURRENT` \| `OUTDATED`\| `INOPERABLE`  
`status-reason`
Status reason of the StackSet instance.  
`detailed-status`
The detailed StackSet instance detailed status.  
*Valid values*: `CANCELLED` \| `FAILED` \| `FAILED_IMPORT` \| `INOPERABLE` \| `PENDING` \| `RUNNING` \| `SKIPPED_SUSPENDED_ACCOUNT` \| `SUCCEEDED`

**Example: StackSet Stack Instance Status Change event**
The following is an example StackSet Stack Instance Status Change event.   

```json
{
  "version": "0",
  "id": "42h6hb90-hg0w-11op-b01v-0xhnh0934z09",
  "detail-type": "CloudFormation StackSet StackInstance Status Change",
  "source": "aws.cloudformation",
  "account": "111122223333",
  "time": "2021-09-22T19:19:23Z",
  "region": "us-east-1",
  "resources": [
    "arn:aws:cloudformation:us-east-1:111122223333:stackset/test1234:e5f54eea-d041-44ad-94f8-b8268aca1e59"
  ],
  "detail": {
     "stack-set-arn": "arn:aws:cloudformation:us-east-1:111122223333:stackset/test1234:e5f54eea-d041-44ad-94f8-b8268aca1e59",
    "stack-id": "arn:aws:cloudformation:us-west-1:111122223333:stack/teststack",
    "status-details": {
        "status": "OUTDATED",
        "status-reason": "User Initiated",
        "detailed-status": "PENDING"
    }
  }
}
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/event-detail-stackset-stack-instance-status-change.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/event-detail-stackset-stack-instance-status-change.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [monitoring-with-eventbridge](./README.md)
- [Creating a custom event pattern for an EventBridge rule](./eventbridge-using-events-rules-patterns.md)
- [CloudFormation events detail reference](./events-detail-reference.md)
- [Resource Status Change event detail](./event-detail-resource-status-change.md)
- [Stack Status Change event detail](./event-detail-stack-status-change.md)
- [Drift Detection Status Change event detail](./event-detail-stack-drift-detection-change.md)
- [StackSet Status Change event detail](./event-detail-stackset-status-change.md)
- [StackSet Operation Status Change event detail](./event-detail-stackset-operation-status-change.md)
- [Repository Sync Status Change event detail](./event-detail-respository-sync-status-change.md)
- [Resource Sync Status Change event detail](./event-detail-resource-sync-status-change.md)
