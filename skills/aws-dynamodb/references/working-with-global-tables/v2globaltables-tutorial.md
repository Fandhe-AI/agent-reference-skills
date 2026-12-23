---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables.tutorial.html
---

# Tutorials: Creating global tables

## Signature / Usage

This section provides step-by-step instructions for creating DynamoDB global tables configured for your preferred consistency mode. Choose either Multi-Region Eventual Consistency (MREC) or Multi-Region Strong Consistency (MRSC) modes based on your application's requirements.

MREC global tables provide lower write latency with eventual consistency across AWS Regions. MRSC global tables provide strongly consistent reads across Regions with slightly higher write latencies than MREC. Choose the consistency mode that best meets your application's needs for data consistency, latency, and availability.

### Creating a global table configured for MREC

This section shows how to create a global table with Multi-Region Eventual Consistency (MREC) mode. MREC is the default consistency mode for global tables and provides low-latency writes with asynchronous replication across AWS Regions. Changes made to an item in one region are typically replicated to all other regions within a second. This makes MREC ideal for applications that prioritize low write latency and can tolerate brief periods where different Regions might return slightly different versions of data.

You can create MREC global tables with replicas in any AWS Region where DynamoDB is available and add or remove replicas at any time. The following examples show how to create an MREC global table with replicas in multiple regions.

#### Creating a MREC global table using the DynamoDB Console

Follow these steps to create a global table using the AWS Management Console. The following example creates a global table with replica tables in the United States and Europe.

1. Sign in to the AWS Management Console and open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/).

1. For this example, choose **US East (Ohio)** from the Region selector in the navigation bar.

1. In the navigation pane on the left side of the console, choose **Tables**.

1. Choose **Create Table**.

1. On the **Create table** page:

   1. For **Table name**, enter **Music**.

   1. For **Partition key**, enter **Artist**.

   1. For **Sort key**, enter **SongTitle**.

   1. Keep the other default settings and choose **Create table**.

      This new table serves as the first replica table in a new global table. It is the prototype for other replica tables that you add later.

1. After the table becomes active:

   1. Select the **Music** table from the tables list.

   1. Choose the **Global tables** tab.

   1. Choose **Create replica**.

1. From the **Available replication Regions** dropdown list, choose **US West (Oregon) us-west-2**.

   The console ensures that a table with the same name doesn't exist in the selected Region. If a table with the same name does exist, you must delete the existing table before you can create a new replica table in that Region.

1. Choose **Create replica**. This starts the table creation process in the US West (Oregon) us-west-2 Region.

   The **Global tables** tab for the **Music** table (and for any other replica tables) shows that the table has been replicated in multiple Regions.

1. Add another region by repeating the previous steps, but choose **Europe (Frankfurt) eu-central-1** as the region.

1. To test replication:

   1. Make sure you're using the AWS Management Console in the US East (Ohio) Region.

   1. Choose **Explore table items**.

   1. Choose **Create item**.

   1. Enter **item\_1** for **Artist** and **Song Value 1** for **SongTitle**.

   1. Choose **Create item**.

1. Verify replication by switching to the other regions:

   1. From the Region selector in the upper-right corner, choose **Europe (Frankfurt)**.

   1. Verify that the **Music** table contains the item you created.

   1. Repeat the verification for **US West (Oregon)**.

#### Creating a MREC global table using the AWS CLI or Java

##### CLI

The following code example shows how to manage DynamoDB global tables with multi-Region replication with eventual consistency (MREC).
- Create a table with multi-Region replication (MREC).
- Put and get items from replica tables.
- Remove replicas one-by-one.
- Clean up by deleting the table.

**AWS CLI with Bash script**
Create a table with multi-Region replication.

Adapted (not in the official docs): a `wait_active` function (polls `describe-table` until `TableStatus` and every `ReplicaStatus` / `WitnessStatus` are `ACTIVE`, and stops the script on failure or after about 15 minutes) was added, and `wait_active` calls were added after each create-table and update-table call (and before the cleanup of the MREC script), so the next request is not issued while the table or a replica is still `CREATING` or `UPDATING`. Run the cleanup only at least 24 hours after the replicas were added, because the table used as the source of a new replica cannot be deleted before then. `set -e` was added at the top so that a failed create-table / update-table / delete-table (for example because a table with the same name already exists) stops the script before any later update, write or cleanup delete reaches an existing table, so save the commands as a script and run it with bash. `wait_active` takes the expected replica count, witness count and consistency mode (`STRONG` for MRSC, `-` to skip) and returns only when `describe-table` shows exactly that state, because `DescribeTable` is eventually consistent and can still return the stale pre-update `ACTIVE` snapshot.

```bash
set -e

# wait_active TABLE REGION PROFILE(or "") EXPECTED_REPLICAS EXPECTED_WITNESSES EXPECTED_MODE(STRONG or -)
# DescribeTable is eventually consistent, so a stale ACTIVE snapshot taken right after a
# create / update must not pass: the replica count, the witness count and (for MRSC) the
# consistency mode have to match the expected state as well.
wait_active() {
    for i in $(seq 1 90); do
        read -r st nrep brep nwit bwit mode <<< "$(aws dynamodb describe-table --table-name "$1" --region "$2" ${3:+--profile "$3"} \
            --query '[Table.TableStatus, length(Table.Replicas || `[]`), length(Table.Replicas[?ReplicaStatus!=`ACTIVE`] || `[]`), length(Table.GlobalTableWitnesses || `[]`), length(Table.GlobalTableWitnesses[?WitnessStatus!=`ACTIVE`] || `[]`), Table.MultiRegionConsistency]' \
            --output text)" || return 1
        if [ "$st" = "ACTIVE" ] && [ "$nrep" = "$4" ] && [ "$brep" = "0" ] && [ "$nwit" = "$5" ] && [ "$bwit" = "0" ] && { [ "$6" = "-" ] || [ "$mode" = "$6" ]; }; then
            return 0
        fi
        sleep 10
    done
    return 1
}

# Step 1: Create a new table (MusicTable) in US East (Ohio), with DynamoDB Streams enabled (NEW_AND_OLD_IMAGES)
aws dynamodb create-table \
    --table-name MusicTable \
    --attribute-definitions \
        AttributeName=Artist,AttributeType=S \
        AttributeName=SongTitle,AttributeType=S \
    --key-schema \
        AttributeName=Artist,KeyType=HASH \
        AttributeName=SongTitle,KeyType=RANGE \
    --billing-mode PAY_PER_REQUEST \
    --stream-specification StreamEnabled=true,StreamViewType=NEW_AND_OLD_IMAGES \
    --region us-east-2

# Wait for the table to become ACTIVE
wait_active MusicTable us-east-2 "" 0 0 -  || exit 1

# Step 2: Create an identical MusicTable table in US East (N. Virginia)
aws dynamodb update-table --table-name MusicTable --cli-input-json \
'{
  "ReplicaUpdates":
  [
    {
      "Create": {
        "RegionName": "us-east-1"
      }
    }
  ]
}' \
--region us-east-2

# Wait for the table to return to ACTIVE before the next update
wait_active MusicTable us-east-2 "" 1 0 - || exit 1

# Step 3: Create a table in Europe (Ireland)
aws dynamodb update-table --table-name MusicTable --cli-input-json \
'{
  "ReplicaUpdates":
  [
    {
      "Create": {
        "RegionName": "eu-west-1"
      }
    }
  ]
}' \
--region us-east-2

# Wait for the table to return to ACTIVE before describing it
wait_active MusicTable us-east-2 "" 2 0 - || exit 1
```
Describe the multi-Region table.

```bash
# Step 4: View the list of replicas created using describe-table
aws dynamodb describe-table \
    --table-name MusicTable \
    --region us-east-2 \
    --query 'Table.{TableName:TableName,TableStatus:TableStatus,MultiRegionConsistency:MultiRegionConsistency,Replicas:Replicas[*].{Region:RegionName,Status:ReplicaStatus}}'
```
Put items in a replica table.

```bash
# Step 5: To verify that replication is working, add a new item to the Music table in US East (Ohio)
aws dynamodb put-item \
    --table-name MusicTable \
    --item '{"Artist": {"S":"item_1"},"SongTitle": {"S":"Song Value 1"}}' \
    --region us-east-2
```
Get items from replica tables.

```bash
# Step 6: Wait for a few seconds, and then check to see whether the item has been 
# successfully replicated to US East (N. Virginia) and Europe (Ireland)
aws dynamodb get-item \
    --table-name MusicTable \
    --key '{"Artist": {"S":"item_1"},"SongTitle": {"S":"Song Value 1"}}' \
    --region us-east-1

aws dynamodb get-item \
    --table-name MusicTable \
    --key '{"Artist": {"S":"item_1"},"SongTitle": {"S":"Song Value 1"}}' \
    --region eu-west-1
```
Remove replicas.

Adapted (not in the official docs): the `wait_active` calls between the replica removals and before the delete are the ones described above; run the cleanup at least 24 hours after the replicas were added.

```bash
# Step 7: Delete the replica table in Europe (Ireland) Region
aws dynamodb update-table --table-name MusicTable --cli-input-json \
'{
  "ReplicaUpdates":
  [
    {
      "Delete": {
        "RegionName": "eu-west-1"
      }
    }
  ]
}' \
--region us-east-2

# Wait for the table to return to ACTIVE before the next update
wait_active MusicTable us-east-2 "" 1 0 - || exit 1

# Delete the replica table in US East (N. Virginia) Region
aws dynamodb update-table --table-name MusicTable --cli-input-json \
'{
  "ReplicaUpdates":
  [
    {
      "Delete": {
        "RegionName": "us-east-1"
      }
    }
  ]
}' \
--region us-east-2

# Wait for the table to return to ACTIVE before deleting it
wait_active MusicTable us-east-2 "" 0 0 - || exit 1
```
Clean up by deleting the table.

```bash
# Clean up: Delete the primary table
aws dynamodb delete-table --table-name MusicTable --region us-east-2

echo "Global table demonstration complete."
```

For instructions on keeping a replica's table and data after you stop replication, see [Disassociating a global table replica](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables-disassociate.html). Disassociation applies to MREC global tables.

### Creating a global table configured for MRSC

This section shows you how to create a Multi-Region Strong Consistency (MRSC) global table. MRSC global tables synchronously replicate item changes across Regions, ensuring that strongly consistent read operations on any replica always return the latest version of an item.

You can convert an existing single-Region table to MRSC even when it contains data. The original table continues serving non-transactional reads and writes during conversion.

You can configure a MRSC global table with three replicas, or two replicas and one witness. When creating a MRSC global table, you choose the Regions where replicas and an optional witness are deployed. The following example creates an MRSC global table with replicas in the US East (N. Virginia) and US East (Ohio) Regions, with a witness in the US West (Oregon) Region.

> [!NOTE]
> Before creating a global table, verify that the Service Quota throughput limits are consistent across all target Regions, as this is required to create a global table. For more information about global table throughput limits, see [Global tables quotas](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#gt-limits-throughput).

For an existing table, confirm that it is `ACTIVE`, Time to Live (TTL) is disabled, and it has no local secondary indexes. Ensure that the application does not issue `TransactWriteItems` or `TransactGetItems` requests against the table, because MRSC does not support these operations. Test the intended MRSC Region configuration and its write and strongly consistent read latency before converting a production table.

#### Creating a MRSC global table using the DynamoDB Console

Follow these steps to create about MRSC global table using the AWS Management Console.

1. Sign in to the AWS Management Console and open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/).

1. From the Region selector in the navigation bar, choose a Region where global tables with MRSC is [supported](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_HowItWorks.html#V2globaltables_HowItWorks.consistency-modes), such as **us-east-2**.

1. In the navigation pane, choose **Tables**. If you are converting an existing single-Region table, select it from the **Tables** list and continue with its **Global tables** tab, and skip the steps for creating a new table.

1. Choose **Create table**.

1. On the **Create table** page:

   1. For **Table name**, enter **Music**.

   1. For **Partition key**, enter **Artist** and keep the default **String** type.

   1. For **Sort key**, enter **SongTitle** and keep the default **String** type.

   1. Keep the other default settings and choose **Create table**

      This new table serves as the first replica table in a new global table. It is the prototype for other replica tables that you add later.

1. Wait for the table to become active, then select it from the tables list.

1. Choose the **Global tables** tab, then choose **Create replica**.

1. On the **Create replica** page:

   1. Under **Multi-Region Consistency**, choose **Strong consistency**.

   1. For **Replication Region 1**, choose **US East (N. Virginia) us-east-1**.

   1. For **Replication Region 2**, choose **US West (Oregon) us-west-2**.

   1. Check **Configure as Witness** for the US West (Oregon) region.

   1. Choose **Create replicas**.

1. Wait for the replica and witness creation process to complete. The replica status will show as **Active** when the table is ready to use. When converting a table that contains data, preparation can take hours. Do not direct application traffic to the new replica until it is `ACTIVE`. The original table might report `ACTIVE` before conversion finishes, so also check the new replica and witness status.

#### Creating a MRSC global table using the AWS CLI or Java

Before you start, make sure that your IAM principal has the required permissions to create a MRSC global table with a witness Region.

The following sample IAM policy allows you to create a DynamoDB table (`MusicTable`) in US East (Ohio) with a replica in US East (N. Virginia) and a witness Region in US West (Oregon):

##### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "dynamodb:CreateTable",
                "dynamodb:CreateTableReplica",
                "dynamodb:CreateGlobalTableWitness",
                "dynamodb:DescribeTable",
                "dynamodb:UpdateTable",
                "dynamodb:DeleteTable",
                "dynamodb:DeleteTableReplica",
                "dynamodb:DeleteGlobalTableWitness",
                "dynamodb:Scan",
                "dynamodb:Query",
                "dynamodb:UpdateItem",
                "dynamodb:PutItem",
                "dynamodb:GetItem",
                "dynamodb:DeleteItem",
                "dynamodb:BatchWriteItem"
            ],
            "Resource": [
                "arn:aws:dynamodb:{{us-east-1:123456789012}}:table/{{MusicTable}}",
                "arn:aws:dynamodb:{{us-east-2:123456789012}}:table/{{MusicTable}}",
                "arn:aws:dynamodb:{{us-west-2:123456789012}}:table/{{MusicTable}}"
            ]
        },
        {
            "Effect": "Allow",
            "Action": "iam:CreateServiceLinkedRole",
            "Resource": "arn:aws:iam::*:role/aws-service-role/replication.dynamodb.amazonaws.com/AWSServiceRoleForDynamoDBReplication",
            "Condition": {
                "StringLike": {
                    "iam:AWSServiceName": "replication.dynamodb.amazonaws.com"
                }
            }
        }
    ]
}
```

The following code examples show how to create and manage DynamoDB global tables with Multi-Region Strong Consistency (MRSC).
- Create a table with Multi-Region Strong Consistency.
- Verify MRSC configuration and replica status.
- Test strong consistency across Regions with immediate reads.
- Perform conditional writes with MRSC guarantees.
- Clean up MRSC global table resources.

##### Bash

**AWS CLI with Bash script**
Create a table with Multi-Region Strong Consistency.

Adapted (not in the official docs): the same `wait_active` function as in the MREC script above was added; the replica and witness creation is followed by `wait_active` so that the reads and writes run only after every replica and the witness are `ACTIVE`, the witness status is read from `WitnessStatus` (the `GlobalTableWitnessDescription` field; `ReplicaStatus` does not exist there), and the fixed `sleep 30` before the delete was replaced by `wait_active`. Run the cleanup only at least 24 hours after the replicas were added, because the table used as the source of a new replica cannot be deleted before then. `set -e` was added at the top so that a failed create-table / update-table / delete-table (for example because a table with the same name already exists) stops the script before any later update, write or cleanup delete reaches an existing table, so save the commands as a script and run it with bash. `wait_active` takes the expected replica count, witness count and consistency mode (`STRONG` for MRSC, `-` to skip) and returns only when `describe-table` shows exactly that state, because `DescribeTable` is eventually consistent and can still return the stale pre-update `ACTIVE` snapshot.

```bash
set -e

# wait_active TABLE REGION PROFILE(or "") EXPECTED_REPLICAS EXPECTED_WITNESSES EXPECTED_MODE(STRONG or -)
# DescribeTable is eventually consistent, so a stale ACTIVE snapshot taken right after a
# create / update must not pass: the replica count, the witness count and (for MRSC) the
# consistency mode have to match the expected state as well.
wait_active() {
    for i in $(seq 1 90); do
        read -r st nrep brep nwit bwit mode <<< "$(aws dynamodb describe-table --table-name "$1" --region "$2" ${3:+--profile "$3"} \
            --query '[Table.TableStatus, length(Table.Replicas || `[]`), length(Table.Replicas[?ReplicaStatus!=`ACTIVE`] || `[]`), length(Table.GlobalTableWitnesses || `[]`), length(Table.GlobalTableWitnesses[?WitnessStatus!=`ACTIVE`] || `[]`), Table.MultiRegionConsistency]' \
            --output text)" || return 1
        if [ "$st" = "ACTIVE" ] && [ "$nrep" = "$4" ] && [ "$brep" = "0" ] && [ "$nwit" = "$5" ] && [ "$bwit" = "0" ] && { [ "$6" = "-" ] || [ "$mode" = "$6" ]; }; then
            return 0
        fi
        sleep 10
    done
    return 1
}

# Step 1: Create a new table in us-east-2 (primary region for MRSC)
# Note: Table must be empty when enabling MRSC
aws dynamodb create-table \
    --table-name MusicTable \
    --attribute-definitions \
        AttributeName=Artist,AttributeType=S \
        AttributeName=SongTitle,AttributeType=S \
    --key-schema \
        AttributeName=Artist,KeyType=HASH \
        AttributeName=SongTitle,KeyType=RANGE \
    --billing-mode PAY_PER_REQUEST \
    --region us-east-2

# Wait for table to become active
wait_active MusicTable us-east-2 "" 0 0 - || exit 1

# Step 2: Add replica and witness with Multi-Region Strong Consistency
# MRSC requires exactly three replicas in supported regions
aws dynamodb update-table \
    --table-name MusicTable \
    --replica-updates '[{"Create": {"RegionName": "us-east-1"}}]' \
    --global-table-witness-updates '[{"Create": {"RegionName": "us-west-2"}}]' \
    --multi-region-consistency STRONG \
    --region us-east-2

wait_active MusicTable us-east-2 "" 1 1 STRONG || exit 1
```
Adapted (not in the official docs): the witness status is read from `WitnessStatus`, the field of the `GlobalTableWitnessDescription` object, instead of `ReplicaStatus`.

```bash
# Verify the global table configuration and MRSC setting
aws dynamodb describe-table \
    --table-name MusicTable \
    --region us-east-2 \
    --query 'Table.{TableName:TableName,TableStatus:TableStatus,MultiRegionConsistency:MultiRegionConsistency,Replicas:Replicas[*],GlobalTableWitnesses:GlobalTableWitnesses[*].{Region:RegionName,Status:WitnessStatus}}'
```
Test strong consistency with immediate reads across Regions.

```bash
# Write an item to the primary region
aws dynamodb put-item \
    --table-name MusicTable \
    --item '{"Artist": {"S":"The Beatles"},"SongTitle": {"S":"Hey Jude"},"Album": {"S":"The Beatles 1967-1970"},"Year": {"N":"1968"}}' \
    --region us-east-2

# Read the item from replica region to verify strong consistency (cannot read or write to witness)
# No wait time needed - MRSC provides immediate consistency
echo "Reading from us-east-1 (immediate consistency):"
aws dynamodb get-item \
    --table-name MusicTable \
    --key '{"Artist": {"S":"The Beatles"},"SongTitle": {"S":"Hey Jude"}}' \
    --consistent-read \
    --region us-east-1
```
Perform conditional writes with MRSC guarantees.

```bash
# Perform a conditional update from a different region
# This demonstrates that conditions work consistently across all regions
aws dynamodb update-item \
    --table-name MusicTable \
    --key '{"Artist": {"S":"The Beatles"},"SongTitle": {"S":"Hey Jude"}}' \
    --update-expression "SET #rating = :rating" \
    --condition-expression "attribute_exists(Artist)" \
    --expression-attribute-names '{"#rating": "Rating"}' \
    --expression-attribute-values '{":rating": {"N":"5"}}' \
    --region us-east-1
```
Clean up MRSC global table resources.

Adapted (not in the official docs): the fixed `sleep 30` was replaced by `wait_active`; run the cleanup at least 24 hours after the replicas were added.

```bash
# Remove replica tables (must be done before deleting the primary table)
aws dynamodb update-table \
    --table-name MusicTable \
    --replica-updates '[{"Delete": {"RegionName": "us-east-1"}}]' \
    --global-table-witness-updates '[{"Delete": {"RegionName": "us-west-2"}}]' \
    --region us-east-2

wait_active MusicTable us-east-2 "" 0 0 - || exit 1

# Delete the primary table
aws dynamodb delete-table \
    --table-name MusicTable \
    --region us-east-2
```

If the table already exists and is `ACTIVE`, skip the create-table step. The table can contain data.

Adapted (not in the official docs): do not run the preceding script against an existing table, because its status waits, reads, writes and cleanup deletes all name `MusicTable`. Run only the following conversion and status check instead, with `TABLE_NAME` set to the existing table in US East (Ohio); if you stop the conversion, use the same name in place of `MusicTable` in the command of the next subsection.

```bash
TABLE_NAME="<your-existing-table>"

# Convert the existing table: add one replica and one witness with strong consistency
aws dynamodb update-table \
    --table-name "$TABLE_NAME" \
    --replica-updates '[{"Create": {"RegionName": "us-east-1"}}]' \
    --global-table-witness-updates '[{"Create": {"RegionName": "us-west-2"}}]' \
    --multi-region-consistency STRONG \
    --region us-east-2

# Check the status. Run this command again until the replica and the witness are ACTIVE
aws dynamodb describe-table \
    --table-name "$TABLE_NAME" \
    --region us-east-2 \
    --query 'Table.{TableName:TableName,TableStatus:TableStatus,MultiRegionConsistency:MultiRegionConsistency,Replicas:Replicas[*].{Region:RegionName,Status:ReplicaStatus},GlobalTableWitnesses:GlobalTableWitnesses[*].{Region:RegionName,Status:WitnessStatus}}'
```

The conversion is complete when `MultiRegionConsistency` is `STRONG`, and the one new replica (`us-east-1`) and the one witness (`us-west-2`) are `ACTIVE`. `TableStatus` being `ACTIVE` alone does not indicate completion, and preparing a table that contains data can take hours.

##### Stop an in-progress conversion

While the new replica is `CREATING`, you can stop conversion by deleting the new replica and witness in one `UpdateTable` request from the original table Region. DynamoDB preserves the original table and its data. After the new replica becomes `ACTIVE`, deleting it is not cancellation and deletes that replica table.

```bash
aws dynamodb update-table \
    --table-name MusicTable \
    --replica-updates '[{"Delete":{"RegionName":"us-east-1"}}]' \
    --global-table-witness-updates '[{"Delete":{"RegionName":"us-west-2"}}]' \
    --region us-east-2
```

## Notes

- Adapted (not in the official docs): the scripts run with `set -e`, and `wait_active` checks the expected replica / witness counts and consistency mode, to avoid acting on a stale `DescribeTable` snapshot or on a pre-existing table after a failed `create-table`.
- Adapted from the official docs: the MREC CLI create and delete sequences run `create-table` and `update-table` back to back in the source; a `wait_active` function and `wait_active` calls were added after each, which return only once the table status and every replica status are `ACTIVE`.
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables.tutorial.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables.tutorial.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The headings "using the AWS CLI or Java" are kept as in the source although the Java tabs are dropped.
- The commands that delete resources (`aws dynamodb delete-table`, and `update-table` with a `Delete` replica update) remove the resources they name, so run them only against the resources that this page creates for the walkthrough, and keep the `--table-name` / `--region` arguments as written. Deleting a table or a replica is an unrecoverable operation. The cleanup at the end of the scripts deletes `MusicTable`, the original table, so do not run it against an existing table that you converted.
- Caution: the commands of the source script run `update-table` requests back to back; https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateTable.html (referenced from this skill's api/dynamodb/operations-2.md) states that while a table is `UPDATING` you can't issue another `UpdateTable` request, so wait until the table (and each replica) is `ACTIVE` again (the `wait_active` function does this) before running the next `update-table` command.
- Adapted (not in the official docs): the MRSC CLI query read the witness status from `ReplicaStatus`; it now reads `WitnessStatus` (`GlobalTableWitnesses[*].WitnessStatus`), because `ReplicaStatus` is not a field of the witness description and the query would return null. The MRSC create and delete steps also wait with `wait_active` instead of reading the status once or using a fixed `sleep 30`. `wait_active` stops after about 15 minutes, while the source says of converting a table that contains data that "preparation can take hours", so it can stop the script before the conversion completes.
- Adapted from the official docs: the source says "If the table already exists and is `ACTIVE`, skip the create-table step in the preceding example. The table can contain data; use its table name in the `update-table` command." Changing only the `update-table` name leaves the other commands of the script on `MusicTable`, so this page gives a separate conversion and status check for an existing table. The completion condition follows the MRSC section of global-tables-mrsc.md (`ACTIVE` table status alone does not indicate completion).
- Source inconsistency: the cleanup of both scripts deletes the table that was used as the source of the new replicas, while this skill's globaltables-coreconcepts.md (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables-CoreConcepts.html, retrieved 2026-12-02) states that "You can't delete a table used to add a new global table replica until 24 hours have elapsed since the new replica was created." Run the cleanup 24 hours or more after the replicas were added.
- Source inconsistency: the MRSC script comment says "Table must be empty when enabling MRSC", while the text of the same page says "You can convert an existing single-Region table to MRSC even when it contains data." The comment is kept as in the source.
- The AWS CLI in general is covered by the aws-cli skill and the AWS SDKs by aws-sdk-js, aws-sdk-python and aws-sdk-rust; this skill covers DynamoDB only.

## Related

- [working-with-global-tables](./README.md)
- [globaltables](./globaltables.md)
- [v2globaltables-howitworks](./v2globaltables-howitworks.md)
- [global-tables-mrec](./global-tables-mrec.md)
- [global-tables-mrsc](./global-tables-mrsc.md)
- [globaltables-security](./globaltables-security.md)
- [globaltables-disassociate](./globaltables-disassociate.md)
