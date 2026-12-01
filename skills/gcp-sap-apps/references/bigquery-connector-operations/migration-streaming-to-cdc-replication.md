---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/migration
---

# Migrate from streaming data replication to CDC replication through Pub/Sub

Steps to move an existing BigQuery Connector for SAP replication configuration from streaming data replication to CDC replication through Pub/Sub, so the BigQuery table reflects changes from the source SAP table without duplicates.

## Signature / Usage

> Caution: this migration is irreversible. Once you migrate your replication settings to CDC replication you cannot go back to streaming data replication.

### Before you begin

Learn the Pub/Sub service and terminology (https://docs.cloud.google.com/pubsub/docs/pubsub-basics), then complete:

- Update the BigQuery Connector for SAP to **version 2.9 or later** (update steps are in the transport and updates page of this category).
- Enable the Pub/Sub API, BigQuery API and IAM Service Account Credentials API (https://docs.cloud.google.com/apis/docs/getting-started#enabling_apis).
- Set up authentication: in addition to the existing BigQuery roles, grant the Pub/Sub Editor role to the service account used for authorization, so it has Pub/Sub Editor, BigQuery Data Editor and BigQuery Job User (https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access#grant-single-role).
- Assign roles to the Pub/Sub service agent (`service-PROJECT_NUMBER@gcp-sa-pubsub.iam.gserviceaccount.com`): BigQuery Data Editor, Pub/Sub Publisher and Pub/Sub Subscriber, so that the new BigQuery subscription can write to BigQuery and forward undeliverable messages to the dead-letter topic (steps in the access-token authentication page of the bigquery-connector-authentication category; https://docs.cloud.google.com/pubsub/docs/create-bigquery-subscription#assign_bigquery_service_account).
- Create a dead-letter topic: it receives messages a BigQuery subscription fails to write to the target table, after all retries.

### Migration steps

1. Stop the SAP LT Replication Server replication configuration: in the SAP GUI, enter `LTRC` and stop the configuration to migrate. Intermittent data changes are still captured in the logging table after you stop it.
2. Prepare the deduplicated CDC table in BigQuery (it becomes the external table for your SAP data). Create it from the existing staging table structure (names must be qualified with dataset names, for example `PROJECT.DATASET.TABLE`); this creates a CDC table without primary keys:

```sql
CREATE TABLE CDC_TABLE LIKE STAGING_TABLE
```

   Add primary keys (`PRIMARY_KEYS` is a comma-separated list, retrievable from the source SAP table):

Adapted (not in the official docs): the source writes the keyword as `NOT INFORCED`; it is corrected to `NOT ENFORCED`, the keyword in the GoogleSQL `ALTER TABLE ADD PRIMARY KEY` statement.

```sql
ALTER TABLE CDC_TABLE ADD PRIMARY KEY(PRIMARY_KEYS) NOT ENFORCED
```

   Deduplicate (`COLUMN_NAMES` is a comma-separated list of column names from the SAP source system):

Adapted (not in the official docs): the source filters `is_deleted = false` in `WHERE`, which runs before `QUALIFY`, so a key whose latest record is a deletion gets an older record back; here the latest record per key is selected first and deleted keys are dropped afterwards, as in the record-count query of the replication validation page.

```sql
INSERT INTO CDC_TABLE (COLUMN_NAMES )
SELECT COLUMN_NAMES FROM (
  SELECT *, ROW_NUMBER() OVER( PARTITION BY PRIMARY_KEYS ORDER BY recordstamp DESC ) AS row_num
  FROM STAGING_TABLE )
WHERE row_num = 1 AND is_deleted = false
```

   Alternatively use the **Copy** option in BigQuery Studio to copy the staging table structure.
3. Initiate migration in the connector: in the SAP GUI enter the transaction preceded by `/n`:

```text
/n/GOOG/SLT_SETTINGS
```

   Select **BigQuery** in **Google Cloud Partner**, **Mass Transfers** in **Settings Table**, enter the mass transfer ID of the configuration to migrate in **Mass Transfer Key**, click **Execute**, then on **BigQuery Settings Maintenance - Mass Transfers** click **Migrate** and confirm with **Yes**.
4. Configure the replication settings: run `/GOOG/SLT_SETTINGS` again with **Google Cloud Partner** = **BigQuery CDC via Pub/Sub**, **Settings Table** = **Mass Transfers** and the migrated mass transfer ID; verify the migrated configuration is displayed and set the table attributes in the table below.
5. Activate the SAP LT Replication Server replication configuration in `LTRC`. Activation creates all necessary Pub/Sub resources and starts replication; the CDC table reflects all new and unprocessed changes.
6. Check replication in BigQuery: verify the CDC table values match your source SAP table (validation steps in the CDC configuration guide, https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-storage-write-api#validate-rep-bq).

## Options / Props

### Table attributes for the migrated configuration

| Field | Description |
|---|---|
| External Table Name | Name of the CDC table created in the preceding "Prepare the deduplicated CDC table" step |
| Repl CPS | Select to enable CDC replication to BigQuery through Pub/Sub |
| Pub/Sub Schema | Name for the Pub/Sub schema; the connector creates it or updates an existing Avro schema to match the SAP table definition |
| Pub/Sub Topic | Topic where messages are published; created automatically |
| Pub/Sub Subscription | BigQuery subscription that consumes the topic and writes to BigQuery; created automatically and linked to the topic |
| Dead Letter Queue | Name of the Pub/Sub dead-letter topic |
| Act. CDC | Activates CDC. The system validates the BigQuery table has primary keys and creates them from the SAP table definition if missing; incompatible changes such as a primary key deleted from the SAP source are flagged |
| Cache Val | Cache Validation for initial-load performance (see the performance page); for replication mode, do not select it |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/migration (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source's `ALTER TABLE` statement reads `NOT INFORCED`; the keyword is `NOT ENFORCED` (confirmed in the gcp-bigquery skill, `googlesql-syntax/data-definition-language-3.md`, "`ALTER TABLE ADD PRIMARY KEY` statement").
- The twin shows the `/GOOG/SLT_SETTINGS` entry twice (steps 3 and 4); it is given once here.
- Stopping and activating the `LTRC` configuration, and the irreversible migration, affect a production SAP replication; try the procedure in a non-production system first.
- Troubleshooting: https://docs.cloud.google.com/sap/docs/bq-connector/latest/troubleshooting. Support: collect diagnostic information and contact Cloud Customer Care (https://docs.cloud.google.com/sap/docs/getting-support).
- Boundary: BigQuery tables, primary keys and Studio are covered by the gcp-bigquery skill; Pub/Sub schemas, topics, subscriptions and dead-letter topics by gcp-messaging-workflows; IAM roles (`roles/pubsub.editor`, `roles/bigquery.dataEditor`, `roles/bigquery.jobUser`) by the skills that own those services (gcp-messaging-workflows, gcp-bigquery); granting roles in general by gcp-foundation.
- The source also shows BigQuery console click-paths; omitted.
- Corrected from the official docs: the deduplication query applies `is_deleted = false` in `WHERE` before `QUALIFY ROW_NUMBER() ... = 1`, which can bring back a deleted key's older record; the query above selects the latest record first. The source also allows `*` for `COLUMN_NAMES`, but the same value is used as the `INSERT` column list, where `*` is not valid; list the columns explicitly.
- Added (not in the migration source): the Pub/Sub service agent roles are a prerequisite of CDC replication through Pub/Sub in the connector's authentication guides (for example https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-access-token); the migration page lists only the service account roles.

## Related

- [operations-transport-and-updates.md](./operations-transport-and-updates.md)
- [operations-performance-tuning.md](./operations-performance-tuning.md)
- Config (category `bigquery-connector-config`): https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-storage-write-api
- Authentication (category `bigquery-connector-authentication`): https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication
