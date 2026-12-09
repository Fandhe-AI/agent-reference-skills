---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables.tutorial.html
---

# Creating a global table (Version 2017.11.29)

## Signature / Usage

> [!IMPORTANT]
> This documentation is for version 2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use [Global Tables version 2019.11.21 (Current)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html) when possible, as it provides greater flexibility, higher efficiency and consumes less write capacity than 2017.11.29 (Legacy).
> To determine which version you are using, see [Determining the version of a global table](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_versions.html#globaltables.DetermineVersion). To update existing global tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see [DynamoDB global tables versions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_versions.html).

This section describes how to create a global table using the Amazon DynamoDB console or the AWS Command Line Interface (AWS CLI).

### Creating a global table (console)

Follow these steps to create a global table using the console. The following example creates a global table with replica tables in United States and Europe.

1. Open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/home](https://console.aws.amazon.com/dynamodb/home). For this example, choose the us-east-2 (US East Ohio) Region.

1. In the navigation pane on the left side of the console, choose **Tables**.

1. Choose **Create Table**.

   For **Table name**, enter **Music**.

   For **Primary key** enter **Artist**. Choose **Add sort key**, and enter **SongTitle**. (**Artist** and **SongTitle** should both be strings.)

   To create the table, choose **Create**. This table serves as the first replica table in a new global table. It is the prototype for other replica tables that you add later.

1. Choose the **Global Tables** tab, and then choose **Create a Version 2017.11.29 (Legacy) replica**.

1. From the **Available replication Regions** dropdown, choose **US West (Oregon)**.

   The console checks to make sure that a table with the same name doesn't exist in the selected Region. If a table with the same name does exist, you must delete the existing table before you can create a new replica table in that Region.

1. Choose **Create Replica**. This starts the table creation process in US West (Oregon);.

   The **Global Table** tab for the selected table (and for any other replica tables) shows that the table has been replicated in multiple Regions.

1. Now add another Region so that your global table is replicated and synchronized across the United States and Europe. To do this, repeat step 5, but this time, specify **Europe (Frankfurt)** instead of **US West (Oregon)**.

1. You should still be using the AWS Management Console in the US East (Ohio) Region. Select **Items** in the left navigation menu, select the **Music** table, then choose **Create Item**.

   1. For **Artist**, enter **item\_1**.

   1. For **SongTitle**, enter **Song Value 1**.

   1. To write the item, choose **Create item**.

1. After a short time, the item is replicated across all three Regions of your global table. To verify this, in the console, on the Region selector in the upper-right corner, choose **Europe (Frankfurt)**. The `Music` table in Europe (Frankfurt) should contain the new item.

1. Repeat step 9 and choose **US West (Oregon)** to verify replication in that region.

### Creating a global table (AWS CLI)

Follow these steps to create a global table `Music` using the AWS CLI. The following example creates a global table, with replica tables in the United States and in Europe.

1. Create a new table (`Music`) in US East (Ohio), with DynamoDB Streams enabled (`NEW_AND_OLD_IMAGES`).

   ```
   aws dynamodb create-table \
       --table-name Music \
       --attribute-definitions \
           AttributeName=Artist,AttributeType=S \
           AttributeName=SongTitle,AttributeType=S \
       --key-schema \
           AttributeName=Artist,KeyType=HASH \
           AttributeName=SongTitle,KeyType=RANGE \
       --provisioned-throughput \
           ReadCapacityUnits=10,WriteCapacityUnits=5 \
       --stream-specification StreamEnabled=true,StreamViewType=NEW_AND_OLD_IMAGES \
       --region us-east-2
   ```

1. Create an identical `Music` table in US East (N. Virginia).

   ```
   aws dynamodb create-table \
       --table-name Music \
       --attribute-definitions \
           AttributeName=Artist,AttributeType=S \
           AttributeName=SongTitle,AttributeType=S \
       --key-schema \
           AttributeName=Artist,KeyType=HASH \
           AttributeName=SongTitle,KeyType=RANGE \
       --provisioned-throughput \
           ReadCapacityUnits=10,WriteCapacityUnits=5 \
       --stream-specification StreamEnabled=true,StreamViewType=NEW_AND_OLD_IMAGES \
       --region us-east-1
   ```

1. Create a global table (`Music`) consisting of replica tables in the `us-east-2` and `us-east-1` Regions.

   ```
   aws dynamodb create-global-table \
       --global-table-name Music \
       --replication-group RegionName=us-east-2 RegionName=us-east-1 \
       --region us-east-2
   ```

> [!NOTE]
> The global table name (`Music`) must match the name of each of the replica tables (`Music`). For more information, see [Best practices for global tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables-bestpractices.html).

1. Create another table in Europe (Ireland), with the same settings as those you created in step 1 and step 2.

   ```
   aws dynamodb create-table \
       --table-name Music \
       --attribute-definitions \
           AttributeName=Artist,AttributeType=S \
           AttributeName=SongTitle,AttributeType=S \
       --key-schema \
           AttributeName=Artist,KeyType=HASH \
           AttributeName=SongTitle,KeyType=RANGE \
       --provisioned-throughput \
           ReadCapacityUnits=10,WriteCapacityUnits=5 \
       --stream-specification StreamEnabled=true,StreamViewType=NEW_AND_OLD_IMAGES \
       --region eu-west-1
   ```

   After doing this step, add the new table to the `Music` global table.

   ```
   aws dynamodb update-global-table \
       --global-table-name Music \
       --replica-updates 'Create={RegionName=eu-west-1}' \
       --region us-east-2
   ```

1. To verify that replication is working, add a new item to the `Music` table in US East (Ohio).

   ```
   aws dynamodb put-item \
       --table-name Music \
       --item '{"Artist": {"S":"item_1"},"SongTitle": {"S":"Song Value 1"}}' \
       --region us-east-2
   ```

1. Wait for a few seconds, and then check to see whether the item has been successfully replicated to US East (N. Virginia) and Europe (Ireland).

   ```
   aws dynamodb get-item \
       --table-name Music \
       --key '{"Artist": {"S":"item_1"},"SongTitle": {"S":"Song Value 1"}}' \
       --region us-east-1
   ```

   ```
   aws dynamodb get-item \
       --table-name Music \
       --key '{"Artist": {"S":"item_1"},"SongTitle": {"S":"Song Value 1"}}' \
       --region eu-west-1
   ```

### Monitoring global tables

You can use Amazon CloudWatch to monitor the behavior and performance of a global table. Amazon DynamoDB publishes `ReplicationLatency` and `PendingReplicationCount` metrics for each replica in the global table.
- **`ReplicationLatency`**—The elapsed time between when an updated item appears in the DynamoDB stream for one replica table, and when that item appears in another replica in the global table. `ReplicationLatency` is expressed in milliseconds and is emitted for every source- and destination-Region pair.

  During normal operation, `ReplicationLatency` should be fairly constant. An elevated value for `ReplicationLatency` could indicate that updates from one replica are not propagating to other replica tables in a timely manner. Over time, this could result in other replica tables *falling behind* because they no longer receive updates consistently. In this case, you should verify that the write capacity units (WCUs) are identical for each of the replica tables. In addition, when choosing WCU settings, follow the recommendations in [Global tables version](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables_reqs_bestpractices.html#globaltables_reqs_bestpractices.tables).

  `ReplicationLatency` can increase if an AWS Region becomes degraded and you have a replica table in that Region. In this case, you can temporarily redirect your application's read and write activity to a different AWS Region.
- **`PendingReplicationCount`**—The number of item updates that are written to one replica table, but that have not yet been written to another replica in the global table. `PendingReplicationCount` is expressed in number of items and is emitted for every source- and destination-Region pair.

  During normal operation, `PendingReplicationCount` should be very low. If `PendingReplicationCount` increases for extended periods, investigate whether your replica tables' provisioned write capacity settings are sufficient for your current workload.

  `PendingReplicationCount` can increase if an AWS Region becomes degraded and you have a replica table in that Region. In this case, you can temporarily redirect your application's read and write activity to a different AWS Region.

For more information, see [DynamoDB Metrics and dimensions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/metrics-dimensions.html).

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables.tutorial.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables.tutorial.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables_monitoring.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables_monitoring.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Monitoring global tables" (decision 2026-12-02).
- Omitted: the "Topics" link list of the source page; the sibling pages are listed in this category's README.
- Omitted: the legacy-version Important callout of the merged "Monitoring global tables" page, which repeats the callout at the top of this page.
<!-- markdownlint-disable-next-line MD037 -->
- Corrected from the official docs: the source says "** `PendingReplicationCount`**"; the space inside the opening emphasis marker is removed because Markdown does not render the text as bold (MD037).
- Caution: the console steps tell you to delete an existing table of the same name in a Region before you create the replica; delete only a table that you no longer need.
- This page describes version 2017.11.29 (Legacy) of global tables; the current version 2019.11.21 is described in the `working-with-global-tables` category of this skill.
- Corrected from the official docs: the source says "the read capacity units (RCUs) and write capacity units (WCUs) are identical"; the How it works page of the same guide (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables_HowItWorks.html, retrieved 2026-12-02) states that "Read capacity can differ between Regions because reads may not be equal.", so only the WCUs are to be identical.

## Related

- [Global tables: How it works](./globaltables-howitworks.md)
- [Best practices and requirements for managing global tables](./globaltables-reqs-bestpractices.md)
- [Using IAM with global tables](./gt-iam.md)
- [legacy-features](./README.md)
