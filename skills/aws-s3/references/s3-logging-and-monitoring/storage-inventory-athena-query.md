---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory-athena-query.html
---

# Querying Amazon S3 Inventory with Amazon Athena

## Signature / Usage

You can query Amazon S3 Inventory files with standard SQL queries by using Amazon Athena in all Regions where Athena is available. To check for AWS Region availability, see the [AWS Region Table](https://aws.amazon.com/about-aws/global-infrastructure/regional-product-services/).

Athena can query Amazon S3 Inventory files in [Apache optimized row columnar (ORC)](https://orc.apache.org/), [Apache Parquet](https://parquet.apache.org/), or comma-separated values (CSV) format. For best query speed and lower costs, use ORC-formatted or Parquet-formatted inventory files. ORC and Parquet are columnar file formats designed for [Apache Hadoop](http://hadoop.apache.org/). The columnar format lets the reader read, decompress, and process only the columns that are required for the current query. The ORC and Parquet formats for Amazon S3 Inventory are available in all AWS Regions.

**To use Athena to query Amazon S3 Inventory files**

1. Create an Athena table. For information about creating a table, see [Creating Tables in Amazon Athena](https://docs.aws.amazon.com/athena/latest/ug/creating-tables.html) in the *Amazon Athena User Guide*.

1. Create your query by using one of the following sample query templates, depending on whether you're querying an ORC-formatted, a Parquet-formatted, or a CSV-formatted inventory report.
   - When you're using Athena to query an ORC-formatted inventory report, use the following sample query as a template.

     The following sample query includes all the optional fields in an ORC-formatted inventory report.

     Adapted (not in the official docs): `object_lock_retain_until_date` is `timestamp` and `intelligent_tiering_reference_date` (`timestamp`) is added after `object_owner`, matching the `fileSchema` in storage-inventory-location.md.

     To use this sample query, do the following:
     - Replace `{{your_table_name}}` with the name of the Athena table that you created.
     - Remove any optional fields that you did not choose for your inventory so that the query corresponds to the fields chosen for your inventory.
     - Replace the following bucket name and inventory location (the configuration ID) as appropriate for your configuration.

       `s3://{{amzn-s3-demo-bucket}}/{{config-ID}}/hive/`
     - Replace the `{{2022-01-01-00-00}}` date under `projection.dt.range` with the first day of the time range within which you partition the data in Athena. For more information, see [Partitioning data in Athena](https://docs.aws.amazon.com/athena/latest/ug/partitions.html).

     ```sql
     CREATE EXTERNAL TABLE {{your_table_name}} (
              bucket string,
              key string,
              version_id string,
              is_latest boolean,
              is_delete_marker boolean,
              size bigint,
              last_modified_date timestamp,
              e_tag string,
              storage_class string,
              is_multipart_uploaded boolean,
              replication_status string,
              encryption_status string,
              object_lock_retain_until_date timestamp,
              object_lock_mode string,
              object_lock_legal_hold_status string,
              object_lock_event_hold_status string,
              object_lock_event_hold_duration int,
              object_lock_event_hold_duration_unit string,
              intelligent_tiering_access_tier string,
              bucket_key_status string,
              checksum_algorithm string,
              object_access_control_list string,
              object_owner string,
              intelligent_tiering_reference_date timestamp,
              lifecycle_expiration_date timestamp
     ) PARTITIONED BY (
             dt string
     )
     ROW FORMAT SERDE 'org.apache.hadoop.hive.ql.io.orc.OrcSerde'
       STORED AS INPUTFORMAT 'org.apache.hadoop.hive.ql.io.SymlinkTextInputFormat'
       OUTPUTFORMAT 'org.apache.hadoop.hive.ql.io.IgnoreKeyTextOutputFormat'
       LOCATION 's3://{{amzn-s3-demo-bucket}}/{{config-ID}}/hive/'
       TBLPROPERTIES (
         "projection.enabled" = "true",
         "projection.dt.type" = "date",
         "projection.dt.format" = "yyyy-MM-dd-HH-mm",
         "projection.dt.range" = "{{2022-01-01-00-00}},NOW",
         "projection.dt.interval" = "1",
         "projection.dt.interval.unit" = "HOURS"
       );
     ```
   - When you're using Athena to query a Parquet-formatted inventory report, use the sample query for an ORC-formatted report. However, use the following Parquet SerDe in place of the ORC SerDe in the `ROW FORMAT SERDE` statement.

     ```sql
     ROW FORMAT SERDE 'org.apache.hadoop.hive.ql.io.parquet.serde.ParquetHiveSerDe'
     ```
   - When you're using Athena to query a CSV-formatted inventory report, use the following sample query as a template.

     The following sample query includes all the optional fields in an CSV-formatted inventory report.

     Adapted (not in the official docs): `intelligent_tiering_reference_date` (`string`) is added after `object_owner` (CSV columns are positional, so a missing column shifts the later ones).

     To use this sample query, do the following:
     - Replace `{{your_table_name}}` with the name of the Athena table that you created.
     - Remove any optional fields that you did not choose for your inventory so that the query corresponds to the fields chosen for your inventory.
     - Replace the following bucket name and inventory location (the configuration ID) as appropriate for your configuration.

       `s3://{{amzn-s3-demo-bucket}}/{{config-ID}}/hive/`
     - Replace the `{{2022-01-01-00-00}}` date under `projection.dt.range` with the first day of the time range within which you partition the data in Athena. For more information, see [Partitioning data in Athena](https://docs.aws.amazon.com/athena/latest/ug/partitions.html).

     ```sql
     CREATE EXTERNAL TABLE {{your_table_name}} (
              bucket string,
              key string,
              version_id string,
              is_latest boolean,
              is_delete_marker boolean,
              size string,
              last_modified_date string,
              e_tag string,
              storage_class string,
              is_multipart_uploaded boolean,
              replication_status string,
              encryption_status string,
              object_lock_retain_until_date string,
              object_lock_mode string,
              object_lock_legal_hold_status string,
              object_lock_event_hold_status string,
              object_lock_event_hold_duration string,
              object_lock_event_hold_duration_unit string,
              intelligent_tiering_access_tier string,
              bucket_key_status string,
              checksum_algorithm string,
              object_access_control_list string,
              object_owner string,
              intelligent_tiering_reference_date string,
              lifecycle_expiration_date string
     ) PARTITIONED BY (
             dt string
     )
     ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'
       STORED AS INPUTFORMAT 'org.apache.hadoop.hive.ql.io.SymlinkTextInputFormat'
       OUTPUTFORMAT 'org.apache.hadoop.hive.ql.io.IgnoreKeyTextOutputFormat'
       LOCATION 's3://{{amzn-s3-demo-bucket}}/{{config-ID}}/hive/'
       TBLPROPERTIES (
         "projection.enabled" = "true",
         "projection.dt.type" = "date",
         "projection.dt.format" = "yyyy-MM-dd-HH-mm",
         "projection.dt.range" = "{{2022-01-01-00-00}},NOW",
         "projection.dt.interval" = "1",
         "projection.dt.interval.unit" = "HOURS"
       );
     ```

1. You can now run various queries on your inventory, as shown in the following examples. Replace each `{{user input placeholder}}` with your own information.

   Adapted (not in the official docs): the SQL comments use `--` (Athena does not accept `#`).

   ```sql
   -- Get a list of the latest inventory report dates available.
   SELECT DISTINCT dt FROM {{your_table_name}} ORDER BY 1 DESC limit 10;
             
   -- Get the encryption status for a provided report date.
   SELECT encryption_status, count(*) FROM {{your_table_name}} WHERE dt = '{{YYYY-MM-DD-HH-MM}}' GROUP BY encryption_status;
             
   -- Get the encryption status for inventory report dates in the provided range.
   SELECT dt, encryption_status, count(*) FROM {{your_table_name}} 
   WHERE dt > '{{YYYY-MM-DD-HH-MM}}' AND dt < '{{YYYY-MM-DD-HH-MM}}' GROUP BY dt, encryption_status;
   ```

   When you configure S3 Inventory to add the Object Access Control List (Object ACL) field to an inventory report, the report displays the value for the Object ACL field as a base64-encoded string. To get the decoded value in JSON for the Object ACL field, you can query this field by using Athena. See the following query examples. For more information about the Object ACL field, see [Working with the Object ACL field](https://docs.aws.amazon.com/AmazonS3/latest/userguide/objectacl.html).

   Adapted (not in the official docs): the SQL comments use `--` and the ACL queries decode the base64 value first (`from_utf8(from_base64(...))`).

   ```sql
   -- Get the S3 keys that have Object ACL grants with public access.
   WITH grants AS (
       SELECT key,
           CAST(
               json_extract(from_utf8(from_base64(object_access_control_list)), '$.grants') AS ARRAY(MAP(VARCHAR, VARCHAR))
           ) AS grants_array
       FROM {{your_table_name}}
   )
   SELECT key,
          grants_array,
          grant
   FROM grants, UNNEST(grants_array) AS t(grant)
   WHERE element_at(grant, 'uri') = 'http://acs.amazonaws.com/groups/global/AllUsers'
   ```

   Adapted (not in the official docs): the column is `object_owner`, and the non-owner check also matches Group grants, which have no `canonicalId`.

   ```sql
   -- Get the S3 keys that have Object ACL grantees in addition to the object owner.
   WITH grants AS 
       (SELECT key,
       from_utf8(from_base64(object_access_control_list)) AS object_access_control_list,
            object_owner,
            CAST(json_extract(from_utf8(from_base64(object_access_control_list)),
            '$.grants') AS ARRAY(MAP(VARCHAR, VARCHAR))) AS grants_array
       FROM {{your_table_name}})
   SELECT key,
          grant,
          object_owner
   FROM grants, UNNEST(grants_array) AS t(grant)
   WHERE cardinality(grants_array) > 1
     AND (element_at(grant, 'canonicalId') IS NULL OR element_at(grant, 'canonicalId') != object_owner);
   ```

   ```sql
   -- Get the S3 keys with READ permission that is granted in the Object ACL. 
   WITH grants AS (
       SELECT key,
           CAST(
               json_extract(from_utf8(from_base64(object_access_control_list)), '$.grants') AS ARRAY(MAP(VARCHAR, VARCHAR))
           ) AS grants_array
       FROM {{your_table_name}}
   )
   SELECT key,
          grants_array,
          grant
   FROM grants, UNNEST(grants_array) AS t(grant)
   WHERE element_at(grant, 'permission') = 'READ';
   ```

   ```sql
   -- Get the S3 keys that have Object ACL grants to a specific canonical user ID.
   WITH grants AS (
       SELECT key,
           CAST(
               json_extract(from_utf8(from_base64(object_access_control_list)), '$.grants') AS ARRAY(MAP(VARCHAR, VARCHAR))
           ) AS grants_array
       FROM {{your_table_name}}
   )
   SELECT key,
          grants_array,
          grant
   FROM grants, UNNEST(grants_array) AS t(grant)
   WHERE element_at(grant, 'canonicalId') = 'user-canonical-id';
   ```

   ```sql
   -- Get the number of grantees on the Object ACL.
   SELECT key,
          object_access_control_list,
          json_array_length(json_extract(from_utf8(from_base64(object_access_control_list)),'$.grants')) AS grants_count
   FROM {{your_table_name}};
   ```

For more information about using Athena, see the [Amazon Athena User Guide](https://docs.aws.amazon.com/athena/latest/ug/).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory-athena-query.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory-athena-query.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: `object_lock_retain_until_date` is `timestamp` in the ORC table (matching the `fileSchema` in storage-inventory-location.md; the Parquet query reuses this table definition); Athena SQL comments use `--` rather than `#`; `objectowner` is `object_owner`; the non-owner ACL query also matches grants with no `canonicalId` (Group grantees such as AllUsers); `intelligent_tiering_reference_date` is added to the all-optional-fields tables after `object_owner` (position inferred from the manifest `fileSchema`; remove it if not selected); the grantee-count query applies `from_utf8(from_base64(...))` before `json_extract`.
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.

## Related

- [README](./README.md)
- [Cataloging and analyzing your data with S3 Inventory](./storage-inventory.md)
- [Configuring Amazon S3 Inventory](./configure-inventory.md)
- [Locating your inventory list](./storage-inventory-location.md)
- [Setting up Amazon S3 Event Notifications for inventory completion](./storage-inventory-notification.md)
- [Converting empty version ID strings in Amazon S3 Inventory reports to null strings](./inventory-configure-bops.md)
- [Working with the Object ACL field](./objectacl.md)
