---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/event-detail-resource-sync-status-change.html
---

# Resource Sync Status Change event detail

## Signature / Usage

Below are the detail fields for Resource Sync Status Change events.

The `source` and `detail-type` fields are included because they contain specific values for events.

```json
{
  . . .,
  "detail-type": "Git Sync Resource Sync Status Change",
  "source": "aws.codeconnections",
  . . .,
  "detail": {
    "providerType" : "string",
    "commit" : "string",
    "repositoryName": "string",
    "branch": "string",
    "syncType": "string",
    "syncTarget": "string",
    "status": "string",
    "previousSync": "string"
  }
}
```

`detail-type`
Identifies the type of event.  
For Resource Sync status events, this value is `Git Sync Resource Sync Status Change`.

`source`
Identifies the service that generated the event. For Git sync events, this value is `aws.codeconnections`.

`detail`
A JSON object that contains information about the event. The service generating the event determines the content of this field.  
For resource sync status events, this data includes:    
`providerType`
The Git provider connected to CloudFormation.  
*Valid values*: `GitHub` \| `GitHub Enterprise` \| `GitLab` \| `BitBucket`  
`commit`
The unique ID associated with the repository commit.  
`repositoryName`
The Git repository name.  
`branch`
The unique ID associated with the repository branch.  
`syncType`
The type of sync being performed.  
`syncTarget`
The target stack for the resource sync.  
`status`
The current repository sync status.  
*Valid values*: `FAILED` \| `INITIATED` \| `IN_PROGRESS` \| `SUCCEEDED`  
`previousSync`
The sync status previous to the current status.  
*Valid values*: `FAILED` \| `INITIATED` \| `IN_PROGRESS` \| `SUCCEEDED`

**Example: Resource Sync Status Change event**
The following is an example resource sync status change event. The event details that AWS CodeConnections has successfully synchronized the resource.  

Adapted (not in the official docs): corrected the `detail-type` wording, `previousStatus` to `previousSync`, and the duplicated `arn:aws:aws:` ARN prefix to `arn:aws:`.

```json
{
  "version": "0",
  "id": "1b5d8feb-agbv-4cf7-a9f1-bf3703467718",
  "detail-type": "Git Sync Resource Sync Status Change",
  "source": "aws.codeconnections",
  "account": "111122223333",
  "time": "2023-12-22T18:43:48Z",
  "region": "us-east-1",
  "resources": ["arn:aws:cloudformation:us-east-1:111122223333:stack/targetStack1"],
  "detail": {
    "providerType": "GitHub",
    "commit": "sample-commit-id",
    "repositoryName": "sample-repository-name",
    "branch": "main",
    "syncType": "CFN_STACK_SYNC",
    "syncTarget": "arn:aws:cloudformation:us-east-1:111122223333:stack/targetStack1",
    "status": "SUCCEEDED",
    "previousSync": "IN_PROGRESS"
  }
}
```

## Notes

- Corrected from the official docs: the source's `detail-type` description names Repository Sync (corrected to `Git Sync Resource Sync Status Change`); the example used `previousStatus` where the field list defines `previousSync` (aligned to `previousSync`); `arn:aws:aws:` in the example ARNs was corrected to `arn:aws:`.
- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/event-detail-resource-sync-status-change.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/event-detail-resource-sync-status-change.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [monitoring-with-eventbridge](./README.md)
- [Creating a custom event pattern for an EventBridge rule](./eventbridge-using-events-rules-patterns.md)
- [CloudFormation events detail reference](./events-detail-reference.md)
- [Resource Status Change event detail](./event-detail-resource-status-change.md)
- [Stack Status Change event detail](./event-detail-stack-status-change.md)
- [Drift Detection Status Change event detail](./event-detail-stack-drift-detection-change.md)
- [StackSet Status Change event detail](./event-detail-stackset-status-change.md)
- [StackSet Stack Instance Status Change event detail](./event-detail-stackset-stack-instance-status-change.md)
- [StackSet Operation Status Change event detail](./event-detail-stackset-operation-status-change.md)
- [Repository Sync Status Change event detail](./event-detail-respository-sync-status-change.md)
