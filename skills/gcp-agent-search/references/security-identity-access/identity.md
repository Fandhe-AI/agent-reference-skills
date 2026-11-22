---
source: https://docs.cloud.google.com/gemini/enterprise/docs/identity
---

# Gemini Enterprise data source access control (ACLs) for Cloud Storage and BigQuery

How to enforce data source access control (ACLs) in Gemini Enterprise (formerly Agentspace) for search apps built on Cloud Storage or BigQuery data. Google uses your identity provider to identify the end user and decide whether they may see each returned document. Turning on access control is a one-time procedure; the steps depend on the data type (structured or unstructured).

## Signature / Usage

### ACL metadata for Cloud Storage (unstructured data)

Include ACL information in the metadata with the `acl_info` field. For structured data from Cloud Storage, the source's example has the same `id`, `jsonData` and `acl_info` fields without `content`.

```json
{
   "id": "<your-id>",
   "jsonData": "<JSON string>",
   "content": {
     "mimeType": "<application/pdf or text/html>",
     "uri": "gs://<your-gcs-bucket>/directory/filename.pdf"
   },
   "acl_info": {
     "readers": [
       {
         "principals": [
           { "group_id": "group_1" },
           { "user_id": "user_1" }
         ]
       }
     ]
   }
 }
```

### Predefined BigQuery schema (unstructured data)

Use this schema exactly (don't use a custom schema) and include the ACL metadata as a column in your BigQuery table.

```json
[
  {
    "name": "id",
    "mode": "REQUIRED",
    "type": "STRING",
    "fields": []
  },
  {
    "name": "jsonData",
    "mode": "NULLABLE",
    "type": "STRING",
    "fields": []
  },
  {
    "name": "content",
    "type": "RECORD",
    "mode": "NULLABLE",
    "fields": [
      {
        "name": "mimeType",
        "type": "STRING",
        "mode": "NULLABLE"
      },
      {
        "name": "uri",
        "type": "STRING",
        "mode": "NULLABLE"
      }
    ]
  },
  {
    "name": "acl_info",
    "type": "RECORD",
    "mode": "NULLABLE",
    "fields": [
      {
        "name": "readers",
        "type": "RECORD",
        "mode": "REPEATED",
        "fields": [
          {
            "name": "principals",
            "type": "RECORD",
            "mode": "REPEATED",
            "fields": [
              {
                "name": "user_id",
                "type": "STRING",
                "mode": "NULLABLE"
              },
              {
                "name": "group_id",
                "type": "STRING",
                "mode": "NULLABLE"
              }
            ]
          }
        ]
      }
    ]
  }
]
```

### Predefined BigQuery schema (structured data)

For structured data from BigQuery, use this schema instead (don't use a custom schema); unlike the unstructured schema above, it has no `content` record.

```json
[
  {
    "name": "id",
    "mode": "REQUIRED",
    "type": "STRING",
    "fields": []
  },
  {
    "name": "jsonData",
    "mode": "NULLABLE",
    "type": "STRING",
    "fields": []
  },
  {
    "name": "acl_info",
    "type": "RECORD",
    "mode": "NULLABLE",
    "fields": [
      {
        "name": "readers",
        "type": "RECORD",
        "mode": "REPEATED",
        "fields": [
          {
            "name": "principals",
            "type": "RECORD",
            "mode": "REPEATED",
            "fields": [
              {
                "name": "user_id",
                "type": "STRING",
                "mode": "NULLABLE"
              },
              {
                "name": "group_id",
                "type": "STRING",
                "mode": "NULLABLE"
              }
            ]
          }
        ]
      }
    ]
  }
]
```

## Notes

- Enable access control at data store creation (the source refers to "Create a first-party data store"): in the console, select **This data store contains access control information**; with the API, include the field `"aclEnabled": true` (a JSON boolean) in the JSON payload. This applies to all four data types.
- Cloud Storage (unstructured or structured data): upload the metadata with ACL information from the same bucket as the data, and if using the API, set `GcsSource.dataSchema` to `document` when importing.
- BigQuery (unstructured or structured data): specify the predefined schema (don't use a custom schema) and include the ACL metadata as a column in the BigQuery table; if using the API, set `BigQuerySource.dataSchema` to `document` when importing. For structured BigQuery data in the console, choose **BigQuery table with metadata**, the BigQuery option that the official BigQuery connector page names for a Google-specified schema ("If using metadata, you must define a Google-specified schema during import.", see `references/gemini-enterprise-connectors-data-stores/connect-bigquery.md` in this skill); see Notes for this source's own wording.
- The Agent Search page on the same topic is [data-source-access-control.md](./data-source-access-control.md); it states that an identity provider must be configured and that access control must be selected during data store creation (it can't be turned on or off for an existing data store).
- The source also shows Console steps and the structured Cloud Storage block (omitted).
- Corrected from the official docs: the source says to include `"aclEnabled": "true"` (a string) in the JSON payload; `DataStore.aclEnabled` is `"type": "boolean"` in the `discoveryengine` `v1` Discovery document, so the page writes `"aclEnabled": true`.
- Source inconsistency: for structured BigQuery data the source says "select **JSONL for structured data with metadata**" when specifying the kind of data you're uploading, while the official BigQuery connector page lists the BigQuery options as "**BigQuery table with your own schema** or **BigQuery table with metadata**"; check which option the console offers.
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/connectors/connect-bigquery (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1 (revision 20261106; retrieved 2026-11-14)
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/identity (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [configure-identity-provider.md](./configure-identity-provider.md)
- [data-source-access-control.md](./data-source-access-control.md)
