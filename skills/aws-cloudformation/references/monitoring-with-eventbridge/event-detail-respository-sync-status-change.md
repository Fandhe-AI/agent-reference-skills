---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/event-detail-respository-sync-status-change.html
---

# Repository Sync Status Change event detail

## Signature / Usage

Below are the detail fields for Repository Sync Status Change events.

The `source` and `detail-type` fields are included because they contain specific values for events.

```json
{
  . . .,
  "detail-type": "Git Sync Repository Sync Status Change",
  "source": "aws.codeconnections",
  . . .,
  "detail": {
    "connectionArn" : "string",
    "providerType" : "string",
    "repositoryName": "string",
    "providerType": "string",
    "repositoryName": "string",
    "repositoryArn": "string",
    "repositoryLinkId": "string",
    "ownerId": "string",
    "commit": "string",
    "branch": "string",
    "syncType": "string",
    "status": "string",
    "previousSync": "string"
    }
  }
}
```

`detail-type`
Identifies the type of event.  
For Repository Sync status events, this value is `Git Sync Repository Sync Status Change`.

`source`
Identifies the service that generated the event. For Git sync events, this value is `aws.codeconnections`.

`detail`
A JSON object that contains information about the event. The service generating the event determines the content of this field.  
For Repository sync status events, this data includes:    
`connectionArn`
The Amazon Resource Name (ARN) associated with AWS CodeConnections.  
`providerType`
The Git provider connected to CloudFormation.  
*Valid values*: `GitHub` \| `GitHub Enterprise` \| `GitLab` \| `BitBucket`  
`repositoryName`
The Git repository name.  
`repositoryArn`
The ARN associated with the Git repository.  
`repositoryLinkId`
The unique ID associated with repository link.  
`ownerId`
The unique ID associated with repository owner.  
`commit`
The unique ID associated with the repository commit.  
`branch`
The unique ID associated with the repository branch.  
`syncType`
The type of sync being performed.  
`status`
The current repository sync status.  
*Valid values*: `FAILED` \| `INITIATED` \| `IN_PROGRESS` \| `SUCCEEDED`  
`previousSync`
The sync status previous to the current status.  
*Valid values*: `FAILED` \| `INITIATED` \| `IN_PROGRESS` \| `SUCCEEDED`

**Example: Repository Sync Status Change event**
The following is an example Repository Sync Status Change event. The event details that AWS CodeConnections has successfully synchronized the repository.  

Adapted (not in the official docs): corrected the `detail-type` to `Git Sync Repository Sync Status Change`, `previousStatus` to `previousSync`, the `arn:aws:aws:` ARN prefix to `arn:aws:`, and fixed the JSON commas.

```json
{
  "version": "0",
  "id": "1b5d8feb-agbv-4cf7-a9f1-bf3703467718",
  "detail-type": "Git Sync Repository Sync Status Change",
  "source": "aws.codeconnections",
  "account": "111122223333",
  "time": "2023-12-22T18:43:48Z",
  "region": "us-east-1",
  "resources": ["arn:aws:codestar-connections:us-east-1:111122223333:repository-link/550e8400-e29b-41d4-a716-446655440000"],
  "detail": {
    "connectionArn": "arn:aws:codestar-connections:us-east-1:111122223333:connection/sample-connection-id",
    "providerType": "GitHub",
    "repositoryName": "sample-repository-name",
    "repositoryArn": "arn:aws:codestar-connections:us-east-1:111122223333:repository-link/550e8400-e29b-41d4-a716-446655440000",
    "repositoryLinkId": "550e8400-e29b-41d4-a716-446655440000",
    "ownerId": "sample-owner-id",
    "commit": "sample-commit-id",
    "branch": "main",
    "syncType": "CFN_STACK_SYNC",
    "status": "SUCCEEDED",
    "previousSync": "IN_PROGRESS"
  }
}
```

## Notes

- Corrected from the official docs: the example `detail-type` read `GitSync Repository Sync Status Change` (aligned to `Git Sync Repository Sync Status Change`); `previousStatus` in the example was aligned to the defined `previousSync`; `arn:aws:aws:` in the example ARNs was corrected to `arn:aws:`; the example JSON's trailing commas were removed and missing commas added.
- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/event-detail-respository-sync-status-change.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/event-detail-respository-sync-status-change.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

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
- [Resource Sync Status Change event detail](./event-detail-resource-sync-status-change.md)
