---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-iam-actions.html
---

# DynamoDB API operations supported by resource-based policies

## Signature / Usage

This topic lists the API operations that are supported by resource-based policies. However, for cross-account access, you can only use a certain set of DynamoDB APIs through resource-based policies. You can't attach resource-based policies to resource types, such as backups and imports. The IAM actions, which correspond with the APIs operating on these resource types, are excluded from the supported IAM actions in resource-based policies. Because table administrators configure internal table settings within the same account, APIs, such as [UpdateTimeToLive](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateTimeToLive.html) and [DisableKinesisStreamingDestination](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DisableKinesisStreamingDestination.html), don't support cross-account access through resource-based policies.

The DynamoDB data plane and control plane APIs that support cross-account access also support table name overloading, which lets you specify the table ARN instead of the table name. You can specify table ARN in the `TableName` parameter of these APIs. However, not all of these APIs support cross-account access.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-examples.html

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "1111",
      "Effect": "Allow",
      "Principal": {
        "AWS": [
          "arn:aws:iam::{{111122223333}}:user/{{username}}",
          "arn:aws:iam::{{111122223333}}:user/{{Jane}}"
        ]
      },
      "Action": [
        "dynamodb:DescribeStream",
        "dynamodb:GetRecords",
        "dynamodb:GetShardIterator"
      ],
      "Resource": [
        "arn:aws:dynamodb:{{us-east-1}}:{{123456789012}}:table/{{MusicCollection}}/stream/{{2024-02-12T18:57:26.492}}"
      ]
    }
  ]
}
```

### Data plane API operations

The following table lists the API-level support provided by [data plane](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.API.html#HowItWorks.API.DataPlane) API operations for resource-based policies and cross-account access.

### PartiQL API operations

The following table lists the API-level support provided by [PartiQL](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.API.html#HowItWorks.API.DataPlane.partiql) API operations for resource-based policies and cross-account access.

### Control plane API operations

The following table lists the API-level support provided by [control plane](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.API.html#HowItWorks.API.ControlPlane) API operations for resource-based policies and cross-account access.

### Version 2019.11.21 (Current) global tables API operations

The following table lists the API-level support provided by [Version 2019.11.21 (Current) global tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html) API operations for resource-based policies and cross-account access.

### Version 2017.11.29 (Legacy) global tables API operations

The following table lists the API-level support provided by [Version 2017.11.29 (Legacy) global tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables.V1.html) API operations for resource-based policies and cross-account access.

### Tags API operations

The following table lists the API-level support provided by API operations related to [tags](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tagging.Operations.html) for resource-based policies and cross-account access.

### Backup and Restore API operations

The following table lists the API-level support provided by API operations related to [backup and restore](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Backup-and-Restore.html) for resource-based policies and cross-account access.

### Continuous Backup/Restore (PITR) API operations

The following table lists the API-level support provided by API operations related to [Continuous Backup/Restore (PITR)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Point-in-time-recovery.html) for resource-based policies and cross-account access.

### Contributor Insights API operations

The following table lists the API-level support provided by API operations related to [Continuous Backup/Restore (PITR)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Point-in-time-recovery.html) for resource-based policies and cross-account access.

### Export API operations

The following table lists the API-level support provided by Export API operations for resource-based policies and cross-account access.

### Import API operations

The following table lists the API-level support provided by Import API operations for resource-based policies and cross-account access.

### Amazon Kinesis Data Streams API operations

The following table lists the API-level support provided by Kinesis Data Streams API operations for resource-based policies and cross-account access.

### Resource-based policy API operations

The following table lists the API-level support provided by resource-based policy API operations for resource-based policies and cross-account access.

### Time-to-Live API operations

The following table lists the API-level support provided by [time to live](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TTL.html) (TTL) API operations for resource-based policies and cross-account access.

### Other API operations

The following table lists the API-level support provided by other miscellaneous API operations for resource-based policies and cross-account access.

### DynamoDB Streams API operations

The following table lists the API-level support of DynamoDB Streams APIs for resource-based policies and cross-account access.

## Options / Props

### Data plane API operations

| Data Plane - Tables/indexes APIs | Resource-based policy support | Cross-account support |
| --- | --- | --- |
|  [DeleteItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DeleteItem.html)  | Yes | Yes |
|  [GetItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_GetItem.html)  | Yes | Yes |
|  [PutItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_PutItem.html)  | Yes | Yes |
|  [Query](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_Query.html)  | Yes | Yes |
|  [Scan](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_Scan.html)  | Yes | Yes |
|  [SearchVectors](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_SearchVectors.html)  | Yes | Yes |
|  [UpdateItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateItem.html)  | Yes | Yes |
|  [TransactGetItems](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_TransactGetItems.html)  | Yes | Yes |
|  [TransactWriteItems](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_TransactWriteItems.html)  | Yes | Yes |
|  [BatchGetItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_BatchGetItem.html)  | Yes | Yes |
|  [BatchWriteItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_BatchWriteItem.html)  | Yes | Yes |

### PartiQL API operations

| PartiQL APIs | Resource-based policy support | Cross-account support |
| --- | --- | --- |
|  [BatchExecuteStatement](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_BatchExecuteStatement.html)  | Yes | No |
|  [ExecuteStatement](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ExecuteStatement.html)  | Yes | No |
|  [ExecuteTransaction](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ExecuteTransaction.html)  | Yes | No |

### Control plane API operations

| Control Plane - Tables APIs | Resource-based policy support | Cross-account support |
| --- | --- | --- |
|  [CreateTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_CreateTable.html)  | No | No |
|  [DeleteTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DeleteTable.html)  | Yes | Yes |
|  [DescribeTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeTable.html)  | Yes | Yes |
|  [UpdateTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateTable.html)  | Yes | Yes |

### Version 2019.11.21 (Current) global tables API operations

| Version 2019.11.21 (Current) global tables APIs | Resource-based policy support | Cross-account support |
| --- | --- | --- |
|  [DescribeTableReplicaAutoScaling](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeTableReplicaAutoScaling.html)  | Yes | No |
|  [UpdateTableReplicaAutoScaling](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateTableReplicaAutoScaling.html)  | Yes | No |

### Version 2017.11.29 (Legacy) global tables API operations

| Version 2017.11.29 (Legacy) global tables APIs | Resource-based policy support | Cross-account support |
| --- | --- | --- |
|  [CreateGlobalTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_CreateGlobalTable.html)  | No | No |
|  [DescribeGlobalTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeGlobalTable.html)  | No | No |
|  [DescribeGlobalTableSettings](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeGlobalTableSettings.html)  | No | No |
|  [ListGlobalTables](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ListGlobalTables.html)  | No | No |
|  [UpdateGlobalTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateGlobalTable.html)  | No | No |
|  [UpdateGlobalTableSettings](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateGlobalTableSettings.html)  | No | No |

### Tags API operations

| Tags APIs | Resource-based policy support | Cross-account support |
| --- | --- | --- |
|  [ListTagsOfResource](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ListTagsOfResource.html)  | Yes | Yes |
|  [TagResource](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_TagResource.html)  | Yes | Yes |
|  [UntagResource](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UntagResource.html)  | Yes | Yes |

### Backup and Restore API operations

| Backup and Restore APIs | Resource-based policy support | Cross-account support |
| --- | --- | --- |
|  [CreateBackup](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_CreateBackup.html)  | Yes | No |
|  [DescribeBackup](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeBackup.html)  | No | No |
|  [DeleteBackup](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DeleteBackup.html)  | No | No |
|  [RestoreTableFromBackup](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_RestoreTableFromBackup.html)  | No | No |

### Continuous Backup/Restore (PITR) API operations

| Continuous Backup/Restore (PITR) APIs | Resource-based policy support | Cross-account support |
| --- | --- | --- |
|  [DescribeContinuousBackups](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeContinuousBackups.html)  | Yes | No |
|  [RestoreTableToPointInTime](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_RestoreTableToPointInTime.html)  | Yes | No |
|  [UpdateContinuousBackups](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateContinuousBackups.html)  | Yes | No |

### Contributor Insights API operations

| Contributor Insights APIs | Resource-based policy support | Cross-account support |
| --- | --- | --- |
|  [DescribeContributorInsights](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeContributorInsights.html)  | Yes | No |
|  [ListContributorInsights](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ListContributorInsights.html)  | No | No |
|  [UpdateContributorInsights](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateContributorInsights.html)  | Yes | No |

### Export API operations

| Export APIs | Resource-based policy support | Cross-account support |
| --- | --- | --- |
|  [DescribeExport](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeExport.html)  | No | No |
|  [ExportTableToPointInTime](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ExportTableToPointInTime.html)  | Yes | No |
|  [ListExports](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ListExports.html)  | No | No |

### Import API operations

| Import APIs | Resource-based policy support | Cross-account support |
| --- | --- | --- |
|  [DescribeImport](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeImport.html)  | No | No |
|  [ImportTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ImportTable.html)  | No | No |
|  [ListImports](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ListImports.html)  | No | No |

### Amazon Kinesis Data Streams API operations

| Kinesis APIs | Resource-based policy support | Cross-account support |
| --- | --- | --- |
|  [DescribeKinesisStreamingDestination](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeKinesisStreamingDestination.html)  | Yes | No |
|  [DisableKinesisStreamingDestination](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DisableKinesisStreamingDestination.html)  | Yes | No |
|  [EnableKinesisStreamingDestination](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_EnableKinesisStreamingDestination.html)  | Yes | No |
|  [UpdateKinesisStreamingDestination](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateKinesisStreamingDestination.html)  | Yes | No |

### Resource-based policy API operations

| Resource-based policy APIs | Resource-based policy support | Cross-account support |
| --- | --- | --- |
|  [GetResourcePolicy](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_GetResourcePolicy.html)  | Yes | No |
|  [PutResourcePolicy](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_PutResourcePolicy.html)  | Yes | No |
|  [DeleteResourcePolicy](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DeleteResourcePolicy.html)  | Yes | No |

### Time-to-Live API operations

| TTL APIs | Resource-based policy support | Cross-account support |
| --- | --- | --- |
|  [DescribeTimeToLive](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeTimeToLive.html)  | Yes | No |
|  [UpdateTimeToLive](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateTimeToLive.html)  | Yes | No |

### Other API operations

| Other APIs | Resource-based policy support | Cross-account support |
| --- | --- | --- |
|  [DescribeLimits](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeLimits.html)  | No | No |
|  [DescribeEndpoints](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeEndpoints.html)  | No | No |
|  [ListBackups](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ListBackups.html)  | No | No |
|  [ListTables](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ListTables.html)  | No | No |

### DynamoDB Streams API operations

| DynamoDB Streams APIs | Resource-based policy support | Cross-account support |
| --- | --- | --- |
|  [DescribeStream](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_streams_DescribeStream.html)  | Yes | Yes |
|  [GetRecords](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_streams_GetRecords.html)  | Yes | Yes |
|  [GetShardIterator](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_streams_GetShardIterator.html)  | Yes | Yes |
|  [ListStreams](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_streams_ListStreams.html)  | No | No |

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-iam-actions.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-iam-actions.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Source inconsistency: the intro of the "Contributor Insights API operations" section repeats the PITR section's sentence ("related to [Continuous Backup/Restore (PITR)]"); the table under it lists the Contributor Insights APIs. The sentence is kept as written in the source.
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-examples.html (retrieved 2026-12-02): a resource-based policy for a stream, one of the resource types whose API operations this page lists.

## Related

- [Blocking public access with resource-based policies in DynamoDB](./rbac-bpa-rbp.md)
- [DynamoDB resource-based policy examples](./rbac-examples.md)
- [security](./README.md)
