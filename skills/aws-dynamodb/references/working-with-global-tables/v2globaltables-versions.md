---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_versions.html
---

# DynamoDB global tables versions

## Signature / Usage

There are two versions of DynamoDB global tables available: Global Tables version 2019.11.21 (Current) and Global tables version 2017.11.29 (Legacy). We recommend using Global Tables version 2019.11.21 (Current), as it is easier to use, supported in more Regions, and lower cost for most workloads compared to version 2017.11.29 (Legacy).

### Determining the version of a global table

#### Determining the version using the AWS CLI

##### Identifying a version 2019.11.21 (Current) global table replica

To determine if a table is a global tables version 2019.11.21 (Current) replica, invoke the `describe-table` command for the table. If the output contains the `GlobalTableVersion` attribute with a value of "2019.11.21", the table is a version 2019.11.21 (Current) global table replica.

An example CLI command for `describe-table`:

```
aws dynamodb describe-table \
--table-name users \
--region us-east-2
```

The (abridged) output contains the `GlobalTableVersion` attribute with a value of "2019.11.21", so this table is a version 2019.11.21 (Current) global table replica.

```json
{
    "Table": {
        "AttributeDefinitions": [
            {
                "AttributeName": "id",
                "AttributeType": "S"
            },
            {
                "AttributeName": "name",
                "AttributeType": "S"
            }
        ],
        "TableName": "users",
        ...
        "GlobalTableVersion": "2019.11.21",
        "Replicas": [
            {
                "RegionName": "us-west-2",
                "ReplicaStatus": "ACTIVE",
            }
        ],
        ...
    }
}
```

##### Identifying a version 2017.11.29 (Legacy) global table replica

Global tables version 2017.11.29 (Legacy) uses a dedicated set of commands for global table management. To determine if a table is a global tables version 2017.11.29 (Legacy) replica, invoke the `describe-global-table` command for the table. If you receive a successful response, the table is a version 2017.11.29 (Legacy) global table replica. If the `describe-global-table` command returns a `GlobalTableNotFoundException` error, the table is not a version 2017.11.29 (Legacy) replica.

An example CLI command for `describe-global-table`:

```
aws dynamodb describe-global-table \
--global-table-name users \
--region us-east-2
```

The command returns a successful response, so this table is a version 2017.11.29 (Legacy) global table replica.

```json
{
    "GlobalTableDescription": {
        "ReplicationGroup": [
            {
                "RegionName": "us-west-2"
            },
            {
                "RegionName": "us-east-2"
            }
        ],
        "GlobalTableArn": "arn:aws:dynamodb::123456789012:global-table/users",
        "CreationDateTime": "2025-06-10T13:55:53.630000-04:00",
        "GlobalTableStatus": "ACTIVE",
        "GlobalTableName": "users"
    }
}
```

#### Determining the version using the DynamoDB Console

To identify the version of a global table replica, perform the following:

1. Open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/home](https://console.aws.amazon.com/dynamodb/home).

1. In the navigation pane on the left side of the console, choose **Tables**.

1. Choose the table you want to identify the global tables version for.

1. Choose the **Global Tables** tab.

   The *Summary* section displays the version of global tables in use.

### Differences in behavior between Legacy and Current versions

The following list describes the differences in behavior between the Legacy and Current versions of global tables.
- version 2019.11.21 (Current) consumes less write capacity for several DynamoDB operations compared to version 2017.11.29 (Legacy), and therefore, is more cost-effective for most customers. The differences for these DynamoDB operations are as follows:
  - Invoking [PutItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_PutItem.html) for a 1KB item in a Region and replicating to other Regions requires 2 rWRUs per region for 2017.11.29 (Legacy), but only 1 rWRU for 2019.11.21 (Current).
  - Invoking [UpdateItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateItem.html) for a 1KB item requires 2 rWRUs in the source Region and 1 rWRU per destination Region for 2017.11.29 (Legacy), but only 1 rWRU for both source and destination Regions for 2019.11.21 (Current).
  - Invoking [DeleteItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DeleteItem.html) for a 1KB item requires 1 rWRU in the source Region and 2 rWRUs per destination Region for 2017.11.29 (Legacy), but only 1 rWRU for both source or destination Region for 2019.11.21 (Current).

  The following table shows the rWRU consumption of 2017.11.29 (Legacy) and 2019.11.21 (Current) tables for a 1KB item in two Regions.

<table>
<thead>
  <tr><th>Operation</th><th>2017.11.29 (Legacy)</th><th>2019.11.21 (Current)</th><th>Savings</th></tr>
</thead>
<tbody>
  <tr><td><a href="https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_PutItem.html">PutItem</a></td><td>4 rWRUs</td><td>2 rWRUs</td><td>50%</td></tr>
  <tr><td><a href="https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateItem.html">UpdateItem</a></td><td>3 rWRUs</td><td>2 rWRUs</td><td>33%</td></tr>
  <tr><td><a href="https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DeleteItem.html">DeleteItem</a></td><td>3 rWRUs</td><td>2 rWRUs</td><td>33%</td></tr>
</tbody>
</table>

- version 2017.11.29 (Legacy) is available in only 11 AWS Regions. However, version 2019.11.21 (Current) is available in all the AWS Regions.
- You create version 2017.11.29 (Legacy) global tables by first creating a set of empty Regional tables, then invoking the [CreateGlobalTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_CreateGlobalTable.html) API to form the global table. You create version 2019.11.21 (Current) global tables by invoking the [UpdateTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateTable.html) API to add a replica to an existing Regional table.
- version 2017.11.29 (Legacy) requires you to empty all replicas in the table before adding a replica in a new Region (including during creation). version 2019.11.21 (Current) supports you to add and remove replicas to Regions on a table that already contains data.
- version 2017.11.29 (Legacy) uses the following dedicated set of control plane APIs for managing replicas:
  - [CreateGlobalTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_CreateGlobalTable.html)
  - [DescribeGlobalTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeGlobalTable.html)
  - [DescribeGlobalTableSettings](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeGlobalTableSettings.html)
  - [ListGlobalTables](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ListGlobalTables.html)
  - [UpdateGlobalTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateGlobalTable.html)
  - [UpdateGlobalTableSettings](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateGlobalTableSettings.html)

  version 2019.11.21 (Current) uses the [DescribeTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeTable.html) and [UpdateTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateTable.html) APIs to manage replicas.
- version 2017.11.29 (Legacy) publishes two DynamoDB Streams records for each write. version 2019.11.21 (Current) only publishes one DynamoDB Streams record for each write.
- version 2017.11.29 (Legacy) populates and updates the `aws:rep:deleting`, `aws:rep:updateregion`, and `aws:rep:updatetime` attributes. version 2019.11.21 (Current) does not populate or update these attributes.
- version 2017.11.29 (Legacy) does not synchronize [Using time to live (TTL) in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TTL.html) settings across replicas. version 2019.11.21 (Current) synchronizes TTL settings across replicas.
- version 2017.11.29 (Legacy) does not replicate TTL deletes to other replicas. version 2019.11.21 (Current) replicates TTL deletes to all replicas.
- version 2017.11.29 (Legacy) does not synchronize [auto scaling](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.html) settings across replicas. version 2019.11.21 (Current) synchronizes auto scaling settings across replicas.
- version 2017.11.29 (Legacy) does not synchronize [global secondary index (GSI)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GSI.html) settings across replicas. version 2019.11.21 (Current) synchronizes GSI settings across replicas.
- version 2017.11.29 (Legacy) does not synchronize [encryption at rest](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/encryption.usagenotes.html) settings across replicas. version 2019.11.21 (Current) synchronizes encryption at rest settings across replicas.
- version 2017.11.29 (Legacy) publishes the `PendingReplicationCount` metric. version 2019.11.21 (Current) does not publish this metric.

### Upgrading to the current version

#### Required permissions for global tables upgrade

To upgrade to version 2019.11.21 (Current), you must have `dynamodb:UpdateGlobalTableversion` permissions in all Regions with replicas. These permissions are required in addition to the permissions needed for accessing the DynamoDB console and viewing tables.

The following IAM policy grants permissions to upgrade any global table to version 2019.11.21 (Current).

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "dynamodb:UpdateGlobalTableversion",
            "Resource": "*"
        }
    ]
}
```

The following IAM policy grants permissions to upgrade only the `Music` global table with replicas in two Regions to version 2019.11.21 (Current).

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "dynamodb:UpdateGlobalTableversion",
            "Resource": [
                "arn:aws:dynamodb::123456789012:global-table/Music",
                "arn:aws:dynamodb:ap-southeast-1:123456789012:table/Music",
                "arn:aws:dynamodb:us-east-2:123456789012:table/Music"
            ]
        }
    ]
}
```

#### What to expect during the upgrade
- All global table replicas will continue to process read and write traffic while upgrading.
- The upgrade process requires between a few minutes to several hours depending on the table size and number of replicas.
- During the upgrade process, the value of [TableStatus](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_TableDescription.html#DDB-Type-TableDescription-TableStatus) will change from `ACTIVE` to `UPDATING`. You can view the status of the table by invoking the [DescribeTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DescribeTable.html) API, or with the **Tables** view in the DynamoDB console.
- Auto scaling will not adjust the provisioned capacity settings for a global table while the table is being upgraded. We strongly recommend that you set the table to [on-demand](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/capacity-mode.html#capacity-mode-on-demand) capacity mode during the upgrade.
- If you choose to use [provisioned](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/provisioned-capacity-mode.html) capacity mode with auto scaling during the upgrade, you must increase the minimum read and write throughput on your policies to accommodate any expected increases in traffic to avoid throttling during the upgrade.
- The `ReplicationLatency` metric can temporarily report latency spikes or stop reporting metric data during the upgrade process. See, [ReplicationLatency](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/metrics-dimensions.html#ReplicationLatency), for more information.
- When the upgrade process is complete, your table status will change to `ACTIVE`.

#### DynamoDB Streams behavior before, during, and after upgrade

- ****Put or Update****
  - **Replica Region:** **Source** / **Behavior before upgrade:** Timestamp population happens using [UpdateItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateItem.html). / **Behavior during upgrade:** Timestamp population happens using [PutItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_PutItem.html). / **Behavior after upgrade:** No customer visible timestamp is generated.
  - **Behavior before upgrade:** Two Streams records are generated. The first record contains the customer written attributes. The second record contains the aws:rep:\* attributes. / **Behavior during upgrade:** Two Streams records are generated. The first record contains the customer written attributes. The second record contains the aws:rep:\* attributes. / **Behavior after upgrade:** A single Streams record is generated containing the customer-writen attributes.
  - **Behavior before upgrade:** Two rWCUs are consumed for each customer write. / **Behavior during upgrade:** Two rWCUs are consumed for each customer write. / **Behavior after upgrade:** One rWCU is consumed for each customer write.
  - **Behavior before upgrade:** ReplicationLatency and PendingReplicationCount metrics are published in CloudWatch. / **Behavior during upgrade:** ReplicationLatency and PendingReplicationCount metrics are published in CloudWatch. / **Behavior after upgrade:** ReplicationLatency metric is published in CloudWatch.
  - **Replica Region:** **Destination** / **Behavior before upgrade:** Replication happens using PutItem. / **Behavior during upgrade:** Replication happens using PutItem. / **Behavior after upgrade:** Replication happens using PutItem.
  - **Behavior before upgrade:** A single Streams record is generated, which contains both the customer-written attributes and the aws:rep:\* attributes. / **Behavior during upgrade:** A single Streams record is generated, which contains both the customer-written attributes and the aws:rep:\* attributes. / **Behavior after upgrade:** A single Streams record is generated, which contains the customer-written attributes only and no replication attributes.
  - **Behavior before upgrade:** One rWCU is consumed if the item exists in the destination Region. Two rWCUs are consumed if the item doesn't exist in the destination Region. / **Behavior during upgrade:** One rWCU is consumed if the item exists in the destination Region. Two rWCUs are consumed if the item doesn't exist in the destination Region. / **Behavior after upgrade:** One rWCU is consumed for each customer write.
  - **Behavior before upgrade:** ReplicationLatency and PendingReplicationCount metrics are published in CloudWatch. / **Behavior during upgrade:** ReplicationLatency and PendingReplicationCount metrics are published in CloudWatch. / **Behavior after upgrade:** ReplicationLatency metric is published in CloudWatch.

- ****Delete****
  - **Replica Region:** **Source** / **Behavior before upgrade:** Delete any item with smaller timestamp using [DeleteItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DeleteItem.html). / **Behavior during upgrade:** Delete any item with smaller timestamp using DeleteItem. / **Behavior after upgrade:** Delete any item with smaller timestamp using DeleteItem.
  - **Behavior before upgrade:** A single Streams record is generated, which contains both the customer-written attributes and the aws:rep:\* attributes. / **Behavior during upgrade:** A single Streams record is generated, which contains both the customer-written attributes and the aws:rep:\* attributes. / **Behavior after upgrade:** A single Streams record is generated, which contains the customer-written attributes.
  - **Behavior before upgrade:** One rWCU is consumed for each customer delete. / **Behavior during upgrade:** One rWCU is consumed for each customer delete. / **Behavior after upgrade:** One rWCU is consumed for each customer delete.
  - **Behavior before upgrade:** ReplicationLatency and PendingReplicationCount metrics are published in CloudWatch. / **Behavior during upgrade:** ReplicationLatency and PendingReplicationCount metrics are published in CloudWatch. / **Behavior after upgrade:** ReplicationLatency metric is published in CloudWatch.
  - **Replica Region:** **Destination** / **Behavior before upgrade:** Two-phase deletes take place:+  In Phase 1, UpdateItem sets the deleting flag. <br />+  In Phase 2, DeleteItem deletes the item.  / **Behavior during upgrade:** Deletes the item using DeleteItem. / **Behavior after upgrade:** Deletes the item using DeleteItem.
  - **Behavior before upgrade:** Two Streams records are generated. The first record contains the change to the aws:rep:deleting field. The second record contains the customer-written attributes and the aws:rep:\* attributes. / **Behavior during upgrade:** A single Stream record is generated, which contains the customer-written attributes. / **Behavior after upgrade:** A single Stream record is generated, which contains the customer-written attributes.
  - **Behavior before upgrade:** Two rWCUs are consumed for each customer delete. / **Behavior during upgrade:** One rWCU is consumed for each customer delete. / **Behavior after upgrade:** One rWCU is consumed for each customer delete.
  - **Behavior before upgrade:** ReplicationLatency and PendingReplicationCount metrics are published in CloudWatch. / **Behavior during upgrade:** ReplicationLatency metric is published in CloudWatch. / **Behavior after upgrade:** ReplicationLatency metric is published in CloudWatch.

#### Upgrading to version 2019.11.21 (Current)

Perform the following steps to upgrade your version of DynamoDB global tables using the AWS Management Console.

**To upgrade global tables to version 2019.11.21 (Current)**

1. Open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/home](https://console.aws.amazon.com/dynamodb/home).

1. In the navigation pane on the left side of the console, choose **Tables**, and then select the global table that you want to upgrade to version 2019.11.21 (Current).

1. Choose the **Global Tables** tab.

1. Choose **Update version**.

1. Read and agree to the new requirements, and then choose **Update version**.

1. After the upgrade process is complete, the global tables version that appears on the console changes to **2019.11.21**.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_versions.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_versions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Figures of the source page (a console screenshot of the Update version button) are not reproduced; the sentence that refers to it is kept verbatim.
- Caution: the example policy uses `"Resource": "*"`, which is intentionally broad in the source; narrow it to specific resource ARNs (for example the table ARNs in the Regions that hold replicas) before using it in a real account.
- Source inconsistency: the policy examples write the action as `dynamodb:UpdateGlobalTableversion`; this skill's references/iam-actions/dynamodb.md lists the action as `dynamodb:UpdateGlobalTableVersion`. The source text is kept as written.
- IAM policy syntax and the AWS KMS key policy model in general are covered by the aws-iam skill; this skill covers DynamoDB only.

## Related

- [working-with-global-tables](./README.md)
- [globaltables](./globaltables.md)
- [globaltables-coreconcepts](./globaltables-coreconcepts.md)
- [v2globaltables-howitworks](./v2globaltables-howitworks.md)
- [global-tables-billing](./global-tables-billing.md)
