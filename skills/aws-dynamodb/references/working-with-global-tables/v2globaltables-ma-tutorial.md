---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_MA.tutorial.html
---

# Tutorials: Creating multi-account global tables

## Signature / Usage

This section provides step-by-step instructions for creating DynamoDB global tables that span across multiple AWS accounts.

For instructions on keeping a replica as a regional table when you no longer need replication, see [Disassociating a global table replica](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables-disassociate.html). Each account must disassociate its own replica from that replica's Region. The deletion commands in the cleanup example delete the tables and their data.

### Create a multi-account global table using the DynamoDB console

Follow these steps to create a multi-account global table using the AWS Management Console. The following example creates a global table with replica tables in the United States.

1. Sign in to the AWS Management Console and open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/) for the first account (say {{111122223333}}).

1. For this example, choose **US East (Ohio)** from the Region selector in the navigation bar.

1. In the navigation pane on the left side of the console, choose **Tables**.

1. Choose **Create Table**.

1. On the **Create table** page:

   1. For **Table name**, enter **MusicTable**.

   1. For **Partition key**, enter **Artist**.

   1. For **Sort key**, enter **SongTitle**.

   1. Keep the other default settings and choose **Create table**.

1. Add the following resource policy to the table

*JSON*

   ```json
   {
   "Version":"2012-10-17",
   "Statement": [
       {
           "Sid": "DynamoDBActionsNeededForSteadyStateReplication",
           "Effect": "Allow",
           "Action": [
               "dynamodb:ReadDataForReplication",
               "dynamodb:WriteDataForReplication",
               "dynamodb:ReplicateSettings"
           ],
           "Resource": "arn:aws:dynamodb:us-east-2:{{111122223333}}:table/MusicTable",
           "Principal": {"Service": ["replication.dynamodb.amazonaws.com"]},
           "Condition": {
               "StringEquals": {
                   "aws:SourceAccount": ["{{444455556666}}","{{111122223333}}"],
                   "aws:SourceArn": [
                       "arn:aws:dynamodb:us-east-1:{{444455556666}}:table/MusicTable",
                       "arn:aws:dynamodb:us-east-2:{{111122223333}}:table/MusicTable"
                   ]
               }
           }
       },
       {
           "Sid": "AllowTrustedAccountsToJoinThisGlobalTable",
           "Effect": "Allow",
           "Action": [
               "dynamodb:AssociateTableReplica"
           ],
           "Resource": "arn:aws:dynamodb:us-east-2:{{111122223333}}:table/MusicTable",
           "Principal": {"AWS": ["{{444455556666}}"]}
       }
   ]
   }
   ```

1. This new table serves as the first replica table in a new global table. It is the prototype for other replica tables that you add later.

1. Wait for the table to become **Active**. For the newly created table, from the **Global tables** tab, navigate to **Settings Replication** and choose **Enable**.

1. Logout of this account ({{111122223333}} here).

1. Sign in to the AWS Management Console and open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/) for the second account (say {{444455556666}}).

1. For this example, choose **US East (N. Virginia)** from the Region selector in the navigation bar.

1. The console ensures that a table with the same name doesn't exist in the selected Region. If a table with the same name does exist, you must delete the existing table before you can create a new replica table in that Region.

1. In the drop down near **Create Table**, choose **Create from another account**

1. On the **Create table from another account** page:

   1. Add **arn:aws:dynamodb:us-east-2:{{111122223333}}:table/MusicTable** as the table arn for the source table.

   1. In the **Replica Table ARNs**, add the ARN of the source table again **arn:aws:dynamodb:us-east-2:{{111122223333}}:table/MusicTable**. If there are multiple replicas already existing as part of a Multi Account Global Table, you must add every existing replica to the ReplicaTableARN.

   1. In the **Resource-based policy** section, add the following resource policy for the table in this account ({{444455556666}}). Multi-account global table replication is bi-directional, so each replica table must grant the DynamoDB replication service and the other participating account the permissions required to replicate. This mirrors the policy you added in the first account, with the account references reversed:

      ```json
      {
          "Version": "2012-10-17",
          "Statement": [
              {
                  "Sid": "DynamoDBActionsNeededForSteadyStateReplication",
                  "Effect": "Allow",
                  "Action": [
                      "dynamodb:ReadDataForReplication",
                      "dynamodb:WriteDataForReplication",
                      "dynamodb:ReplicateSettings"
                  ],
                  "Resource": "arn:aws:dynamodb:us-east-1:444455556666:table/MusicTable",
                  "Principal": {"Service": ["replication.dynamodb.amazonaws.com"]},
                  "Condition": {
                      "StringEquals": {
                          "aws:SourceAccount": ["444455556666","111122223333"],
                          "aws:SourceArn": [
                              "arn:aws:dynamodb:us-east-1:444455556666:table/MusicTable",
                              "arn:aws:dynamodb:us-east-2:111122223333:table/MusicTable"
                          ]
                      }
                  }
              }
          ]
      }
      ```

   1. Keep the other default settings and choose **Submit**.

1. The **Global tables** tab for the Music table (and for any other replica tables) shows that the table has been replicated in multiple Regions.

1. To test replication:

   1. You can use any of the regions where a replica exists for this table

   1. Choose **Explore table items**.

   1. Choose **Create item**.

   1. Enter **item\_1** for **Artist** and **Song Value 1** for **SongTitle**.

   1. Choose **Create item**.

   1. Verify replication by switching to the other regions:

   1. Verify that the Music table contains the item you created.

### Create a multi-account global table using the AWS CLI

The following examples show how to create a multi-account global table using the AWS CLI. These examples demonstrate the complete workflow for setting up cross-account replication.

#### CLI

Use the following AWS CLI commands to create a multi-account global table with cross-account replication.

Adapted (not in the official docs): a `wait_active` function (polls `describe-table` until the table and every replica are `ACTIVE`, and stops the script on failure or after about 15 minutes) and `wait_active` / `wait table-not-exists` calls were added after each create and delete so the next step runs only once the asynchronous operation has finished; the cleanup must run at least 24 hours after the replica was added; each command carries `--profile`, with `account-111122223333` and `account-444455556666` standing for named AWS CLI profiles with credentials for the first and the second account (replace them with your own profiles); the source does not switch credentials between the two accounts. `set -e` was added at the top so that a failed create-table / update-table / delete-table (for example because a table with the same name already exists) stops the script before any later update, write or cleanup delete reaches an existing table, so save the commands as a script and run it with bash. `wait_active` takes the expected replica count, witness count and consistency mode (`STRONG` for MRSC, `-` to skip) and returns only when `describe-table` shows exactly that state, because `DescribeTable` is eventually consistent and can still return the stale pre-update `ACTIVE` snapshot.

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

# STEP 1: Setting resource policy for the table in account 111122223333

cat > /tmp/source-resource-policy.json << 'EOF'
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "DynamoDBActionsNeededForSteadyStateReplication",
            "Effect": "Allow",
            "Action": [
                "dynamodb:ReadDataForReplication",
                "dynamodb:WriteDataForReplication",
                "dynamodb:ReplicateSettings"
            ],
            "Resource": "arn:aws:dynamodb:us-east-2:111122223333:table/MusicTable",
            "Principal": {"Service": ["replication.dynamodb.amazonaws.com"]},
            "Condition": {
                "StringEquals": {
                    "aws:SourceAccount": ["444455556666","111122223333"],
                    "aws:SourceArn": [
                        "arn:aws:dynamodb:us-east-1:444455556666:table/MusicTable",
                        "arn:aws:dynamodb:us-east-2:111122223333:table/MusicTable"
                    ]
                }
            }
        },
        {
            "Sid": "AllowTrustedAccountsToJoinThisGlobalTable",
            "Effect": "Allow",
            "Action": [
                "dynamodb:AssociateTableReplica"
            ],
            "Resource": "arn:aws:dynamodb:us-east-2:111122223333:table/MusicTable",
            "Principal": {"AWS": ["444455556666"]}
        }
    ]
}
EOF

# Step 2: Create a new table (MusicTable) in US East (Ohio), 
#   with DynamoDB Streams enabled (NEW_AND_OLD_IMAGES),
#   and Settings Replication ENABLED on the account 111122223333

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
    --global-table-settings-replication-mode ENABLED \
    --resource-policy file:///tmp/source-resource-policy.json \
    --region us-east-2 \
    --profile account-111122223333

wait_active MusicTable us-east-2 account-111122223333 0 0 - || exit 1

# Step 3: Creating replica table in account 444455556666

# Resource policy for account 444455556666
cat > /tmp/dest-resource-policy.json << 'EOF'
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "DynamoDBActionsNeededForSteadyStateReplication",
            "Effect": "Allow",
            "Action": [
                "dynamodb:ReadDataForReplication",
                "dynamodb:WriteDataForReplication",
                "dynamodb:ReplicateSettings"
            ],
            "Resource": "arn:aws:dynamodb:us-east-1:444455556666:table/MusicTable",
            "Principal": {"Service": ["replication.dynamodb.amazonaws.com"]},
            "Condition": {
                "StringEquals": {
                    "aws:SourceAccount": ["444455556666","111122223333"],
                    "aws:SourceArn": [
                        "arn:aws:dynamodb:us-east-1:444455556666:table/MusicTable",
                        "arn:aws:dynamodb:us-east-2:111122223333:table/MusicTable"
                    ]
                }
            }
        }
    ]
}
EOF

# Execute the replica table creation
aws dynamodb create-table \
    --table-name MusicTable \
    --global-table-source-arn "arn:aws:dynamodb:us-east-2:111122223333:table/MusicTable" \
    --resource-policy file:///tmp/dest-resource-policy.json \
    --global-table-settings-replication-mode ENABLED \
    --region us-east-1 \
    --profile account-444455556666

wait_active MusicTable us-east-1 account-444455556666 1 0 - || exit 1
wait_active MusicTable us-east-2 account-111122223333 1 0 - || exit 1

# Step 4: View the list of replicas created using describe-table
aws dynamodb describe-table \
    --table-name MusicTable \
    --region us-east-2 \
    --query 'Table.{TableName:TableName,TableStatus:TableStatus,MultiRegionConsistency:MultiRegionConsistency,Replicas:Replicas[*].{Region:RegionName,Status:ReplicaStatus}}' \
    --profile account-111122223333

# Step 5: To verify that replication is working, add a new item to the Music table in US East (Ohio)
aws dynamodb put-item \
    --table-name MusicTable \
    --item '{"Artist": {"S":"item_1"},"SongTitle": {"S":"Song Value 1"}}' \
    --region us-east-2 \
    --profile account-111122223333

# Step 6: Wait for a few seconds, and then check to see whether the item has been 
# successfully replicated to US East (N. Virginia) and Europe (Ireland)
aws dynamodb get-item \
    --table-name MusicTable \
    --key '{"Artist": {"S":"item_1"},"SongTitle": {"S":"Song Value 1"}}' \
    --region us-east-1 \
    --profile account-444455556666

aws dynamodb get-item \
    --table-name MusicTable \
    --key '{"Artist": {"S":"item_1"},"SongTitle": {"S":"Song Value 1"}}' \
    --region us-east-2 \
    --profile account-111122223333

# Step 7: Delete the replica table in US East (N. Virginia) Region
aws dynamodb delete-table \
    --table-name MusicTable \
    --region us-east-1 \
    --profile account-444455556666

aws dynamodb wait table-not-exists --table-name MusicTable --region us-east-1 --profile account-444455556666 || exit 1
wait_active MusicTable us-east-2 account-111122223333 0 0 - || exit 1

# Clean up: Delete the primary table
aws dynamodb delete-table \
    --table-name MusicTable \
    --region us-east-2 \
    --profile account-111122223333
```

## Notes

- Adapted from the official docs: the multi-account CLI steps run in two different accounts, but the source gives no credential switch; `--profile account-111122223333` / `--profile account-444455556666` were added per command (steps 1 to 3 create in the account that owns the target table; the replica table creation, its `get-item` and its `delete-table` use the second account).
- Source inconsistency: the cleanup deletes the table that was used as the source of the new replica right after the replica is added, while this skill's globaltables-coreconcepts.md and v2globaltables-howitworks.md (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables-CoreConcepts.html, retrieved 2026-12-02) state that "You can't delete a table used to add a new global table replica until 24 hours have elapsed since the new replica was created." Run the cleanup 24 hours or more after the replica was added.
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_MA.tutorial.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_MA.tutorial.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- The commands that delete resources (`aws dynamodb delete-table`, and `update-table` with a `Delete` replica update) remove the resources they name, so run them only against the resources that this page creates for the walkthrough, and keep the `--table-name` / `--region` arguments as written. Deleting a table or a replica is an unrecoverable operation.
- Caution: the CLI example replaces the policy fields with the placeholders `{{111122223333}}` / `{{444455556666}}` or with the fictitious account IDs of the source; use your own account IDs and keep the `aws:SourceAccount` / `aws:SourceArn` conditions so that only the replicas of this table can use the replication permissions.
- The AWS CLI in general is covered by the aws-cli skill and the AWS SDKs by aws-sdk-js, aws-sdk-python and aws-sdk-rust; this skill covers DynamoDB only.
- IAM policy syntax and the AWS KMS key policy model in general are covered by the aws-iam skill; this skill covers DynamoDB only.

## Related

- [working-with-global-tables](./README.md)
- [globaltables](./globaltables.md)
- [v2globaltables-ma-howitworks](./v2globaltables-ma-howitworks.md)
- [globaltables-ma-security](./globaltables-ma-security.md)
- [globaltables-disassociate](./globaltables-disassociate.md)
