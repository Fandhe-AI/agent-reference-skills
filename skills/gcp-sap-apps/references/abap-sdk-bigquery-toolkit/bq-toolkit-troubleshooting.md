---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-toolkit-for-sap-troubleshooting
---

# Troubleshooting the BigQuery Toolkit for SAP

Common error messages of the BigQuery Toolkit for SAP (on-premises or any cloud edition v1.16) with their causes and resolutions, for SAP administrators and developers. For ABAP SDK for Google Cloud issues in general see the troubleshooting guide of the on-premises or any cloud edition.

## Signature / Usage

Several resolutions start by looking up the client key of the failed mass transfer. In SAP GUI enter the `/GOOG/BQTR_SETTINGS` transaction preceded by `/n`:

```text
/n/GOOG/BQTR_SETTINGS
```

Then, for the mass transfer ID that failed in transaction `LTRC` (or the mass transfer key you received the error for), note the **Google Cloud Key Name**; open the table `/GOOG/CLIENT_KEY` with `SM30` for the **Service Account Name**, and the table `/GOOG/SERVIC_MAP` for the RFC destination names, which you check with `SM59`.

### Resolution procedures

- 403 `bigquery.tables.created denied on dataset`: note the **Google Cloud Key Name**, then in `SM30` > `/GOOG/CLIENT_KEY` note the **Service Account Name**; in the Google Cloud console open the IAM **Service accounts** page, select that service account and ensure it has the IAM roles the toolkit requires (**BigQuery Data Editor** and **BigQuery Job User**, see the configuration page); rerun your replication.
- 404 `Not Found` (path prefix): in `SM30` open `/GOOG/SERVIC_MAP` for the key name, note the RFC destination names, and in `SM59` make sure the **Path Prefix** is `/bigquery/v2/` for the RFC destination that connects to BigQuery and `/v1/` for the RFC destination that connects to IAM; rerun.
- 404 `Table PROJECT_ID:DATASET_NAME.TABLE_NAME not found` (Target Host): in `/GOOG/BQTR_SETTINGS` enter the mass transfer key and execute to note the **Google Cloud Key Name**; open `/GOOG/CLIENT_KEY` (display) and search `/GOOG/SERVIC_MAP` for the RFC destination names; in `SM59` note the **Target Host** of the RFC destinations for BigQuery and IAM; in the Google Cloud console open Network services **Cloud DNS**, click the private zone that contains the DNS records for the Private Service Connect endpoints created so the toolkit can connect privately to the BigQuery and IAM APIs, and ensure there is a DNS record with a matching **DNS name** for each target host; rerun.
- 404 `Requested entity was not found`: in `SM30` open `/GOOG/CLIENT_KEY` and make sure the **Service Account Name** is the email address of the service account created for the toolkit; rerun.

## Options / Props

### Error messages

| Message | Cause | Resolution |
| --- | --- | --- |
| `/GOOG/BQTR: Mass Transfer Key is required. Use Tcode /GOOG/BQTR_SETTINGS to maintain` | The mass transfer key is not provided in `IV_MASS_TR_KEY` when calling `/GOOG/CL_BQTR_DATA_LOAD` | Pass a mass transfer key that is saved in `/GOOG/BQTR_SETTINGS` |
| `/GOOG/BQTR: Data Source is required. Pass a dictionary object` | The data source is not provided in `IV_DATA_SOURCE` | Pass the name of the dictionary object such as CDS view or table as the data source |
| `/GOOG/BQTR: Mass Transfer Key MASS_TRANSFER_KEY not found. Use Tcode /GOOG/BQTR_SETTINGS to maintain` | The mass transfer key passed to `/GOOG/CL_BQTR_DATA_LOAD` is not maintained in the BigQuery Data Transfer module | Maintain a mass transfer key with `/GOOG/BQTR_SETTINGS` |
| `/GOOG/BQTR: DATA_SOURCE does not exist in data dictionary` | The data source passed to `/GOOG/CL_BQTR_DATA_LOAD` is not a valid data dictionary object | Pass a data source that exists in the data dictionary; only tables, dictionary views, and CDS views are supported |
| `/GOOG/BQTR: Nested Tables are not supported` | The dictionary object passed to `/GOOG/CL_BQTR_DATA_LOAD` is not a flat structure | Use a dictionary object that has a flat structure |
| `/GOOG/BQTR: Error creating target table definition` | The toolkit is unable to create the target table definition for the given data source | Validate that the input source is a valid dictionary object with one or more fields |
| `/GOOG/BQTR: 400 - Table creation failed in BQ. Could not pull the table metadata from BQ` | The module is unable to get the table definition from BigQuery, possibly because of a temporary server overload in BigQuery | Restart the BigQuery data load operation |
| `/GOOG/BQTR: 400 - Scope must be provided` | In the client key configuration, **Google Cloud Scope** is empty | Specify the corresponding scope in **Google Cloud Scope**, for example `https://www.googleapis.com/auth/cloud-platform` |
| `/GOOG/BQTR: 400 - Schema mismatch for table TABLE_NAME. Please delete the table from BigQuery and try again.` | One of these changes was entered for an existing BigQuery table: deletion of a field, renaming of a field, change in the data type of a field, change in the partition type of a table; they cannot be applied to an existing table | Delete the existing table and reload the records into a new table |
| `/GOOG/BQTR/: DESCRIPTION_OF_INVALID_DATA error occurred in FIELD_NAME in record RECORD_KEYS` | BigQuery reports invalid data when inserting records: data incompatible with the BigQuery data type (a string in a `DATE`, `INTEGER` or `BOOLEAN` field; an invalid date `00/00/0000` in a `DATE` field), or an incorrect target data type in the field mappings in `/GOOG/BQTR_SETTINGS`; one message per record with invalid data | Analyze `DESCRIPTION_OF_INVALID_DATA`; `RECORD_KEYS` holds the contents of the first five fields of the record (all fields if five or fewer). Correct the data in the source table, or set an appropriate data type in `/GOOG/BQTR_SETTINGS` |
| `/GOOG/BQTR: 403 - Access Denied: Dataset PROJECT_ID:DATASET_NAME: Permission bigquery.tables.created denied on dataset` | For an SAP workload on Google Cloud, the service account in `/GOOG/CLIENT_KEY` lacks the permissions to access the BigQuery API | See the procedure above |
| `403 - Exceeded rate limits: too many table update operations for this table.` | Usually multiple replication mass transfer IDs for the same table whose table definitions differ (field types, descriptions), causing race conditions for table definition changes and exceeding the BigQuery rate limit | Make field names, types, descriptions and partitioning settings exactly the same across all mass transfer IDs replicating into the target table |
| `/GOOG/BQTR: 404 - Not Found` | In the RFC destinations ABAP SDK for Google Cloud uses, the path prefix is not correct | See the procedure above |
| `/GOOG/BQTR: 404 - Table PROJECT_ID:DATASET_NAME.TABLE_NAME not found` | In the RFC destinations, the **Target Host** value does not match any DNS name in Cloud DNS | See the procedure above |
| `/GOOG/BQTR: 404 - Not Found Requested entity was not found` | For a workload on Google Cloud, the service account in `/GOOG/CLIENT_KEY` is not valid | See the procedure above |
| `/GOOG/BQTR: 413 - Request Entity Too Large` | The byte size of a chunk exceeded the maximum byte size for HTTP requests that BigQuery accepts | Reduce the chunk size in `/GOOG/BQTR_SETTINGS` or enable dynamic chunk size |
| `/GOOG/BQTR: 404 - Not found: Dataset DATASET_NAME` | When validating Google Cloud security or loading data: the dataset was not created yet, the dataset name in the mass transfer configuration is wrong, or the replication configuration needs to be activated | Confirm the dataset exists in BigQuery; check that the dataset name in the mass transfer configuration is the same as in BigQuery |
| `/GOOG/BQTR : Unable to interpret VALUE as a BOOLEAN` | A source field is mapped to the BigQuery type `BOOLEAN` but its data does not resolve to a boolean | In `/GOOG/BQTR_SETTINGS` change the data type the field is mapped to, or remove the mapping and accept the default |
| `/GOOG/BQTR: Failed to convert field SAP_FIELD_NAME value to field BIGQUERY_FIELD_NAME: ERROR_DETAILS` | The source field contains an invalid value, or it is mapped to a BigQuery data type that is not valid for its data | In `/GOOG/BQTR_SETTINGS` change the mapped data type or remove the mapping and accept the default |
| `/GOOG/BQTR: DESCRIPTION_OF_ISSUE error occurred in chunk ranging START_INDEX_OF_FAILED_CHUNK - END_INDEX_OF_FAILED_CHUNK` | Causes include `Invalid JSON Payload`, `Quota Exceeded`, `Request Entity Too Large`, `HTTP Communication Failure`; shown when the `BREAK` flag is not set in `/GOOG/BQTR_SETTINGS`, in which case the toolkit continues with the next chunk | For `Quota Exceeded`, `Request Entity Too Large` or `HTTP Communication Failure` follow the 413 steps; or stop the load, delete the target table from BigQuery and restart a fresh load; set the `BREAK` flag to stop and terminate the replication job on a chunk with an error (recommended in production) |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-toolkit-for-sap-troubleshooting (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Edition: on-premises or any cloud edition v1.16 only; not available in the SAP BTP edition (the SAP BTP URL redirects to https://docs.cloud.google.com/sap/docs/abap-sdk/btp/feature-not-available).
- The source writes the 403 permission as `bigquery.tables.created`; kept verbatim. The source writes the rate limits link as https://docs.cloud.google.com/bigquery/quotas and points to https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas for troubleshooting quota and limit errors.
- Deleting a target table or reloading records (schema mismatch, failed chunks) changes data in BigQuery; run these steps in a non-production system first.
- The `/n/GOOG/BQTR_SETTINGS` block in the source is an indented code block (list item); the indentation was removed. The source also shows Google Cloud console steps (Service accounts, Cloud DNS); they are condensed in the procedures above.
- The RFC destinations are created in the ABAP SDK for Google Cloud installation: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config#create_rfc_destinations (other category of this skill). Cloud DNS and Private Service Connect are covered by the gcp-networking skill; service account IAM by the gcp-foundation skill.
- On-premises or any cloud edition 1.16 and later: dialog and background users who call Google Cloud APIs need authorization object `S_RFC_ADM` with `ACTVT = 03` (display) on each configured RFC destination.
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (RFC destination authorization, v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).
- General ABAP SDK troubleshooting: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/troubleshooting. Community: https://discuss.google.dev/tags/c/google-cloud/14/abap-sdk. For help collect all available diagnostic information (https://docs.cloud.google.com/sap/docs/abap-sdk/latest/getting-support-diag-info) and contact Cloud Customer Care (https://docs.cloud.google.com/sap/docs/getting-support).

## Related

- [bq-toolkit-overview.md](./bq-toolkit-overview.md)
- [bq-toolkit-configuration.md](./bq-toolkit-configuration.md)
- [bq-toolkit-replication.md](./bq-toolkit-replication.md)
- [bq-toolkit-error-handling-exits-settings.md](./bq-toolkit-error-handling-exits-settings.md)
