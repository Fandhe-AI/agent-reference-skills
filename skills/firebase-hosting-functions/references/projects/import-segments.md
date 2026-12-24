---
source: https://firebase.google.com/docs/projects/import-segments
---

# Import segments

Import groups of app installations that you identified outside Firebase through BigQuery, and target them with Remote Config, Cloud Messaging, or In-App Messaging.

## Signature / Usage

1. In the Firebase console, open **Settings** > **Integrations**, find the **BigQuery** card, and link BigQuery if necessary.
2. Turn on the **Imported Segments** toggle. Firebase creates the dataset `firebase_imported_segments` with two empty tables, and shares it with a Firebase service account in the domain `@gcp-sa-firebasesegmentation.iam.gserviceaccount.com`.
3. Load your data into the tables.

Schema of `SegmentMemberships`:

```json
[
  {
    "name": "instance_id",
    "type": "STRING"
  },
  {
    "name": "segment_labels",
    "type": "STRING",
    "mode": "REPEATED"
  },
  {
    "name": "update_time",
    "type": "TIMESTAMP"
  }
]
```

Schema of `SegmentMetadata`:

```json
[
  {
    "name": "segment_label",
    "type": "STRING"
  },
  {
    "name": "display_name",
    "type": "STRING"
  }
]
```

Load newline-delimited JSON files into the existing tables:

Adapted (not in the official docs): the `bq load` command from the Google Cloud page [Load JSON data](https://docs.cloud.google.com/bigquery/docs/loading-data-cloud-storage-json) with the tables of this page. The tables already have a schema, so the command does not pass one.

```bash
bq load \
    --source_format=NEWLINE_DELIMITED_JSON \
    PROJECT_ID:firebase_imported_segments.SegmentMetadata \
    ./metadata.json
bq load \
    --source_format=NEWLINE_DELIMITED_JSON \
    PROJECT_ID:firebase_imported_segments.SegmentMemberships \
    ./memberships.json
```

A line of `memberships.json` is `{"instance_id": "INSTALLATION_ID", "segment_labels": ["incomplete-checkout"], "update_time": "2026-12-23T00:00:00Z"}`, and a line of `metadata.json` is `{"segment_label": "incomplete-checkout", "display_name": "Incomplete checkout"}`.

## Options / Props

| Column | Description |
| --- | --- |
| `SegmentMemberships.instance_id` | [Firebase installation ID](./manage-installations.md) of the app installation |
| `SegmentMemberships.segment_labels` | Labels of the segments (plural). Each needs a row in `SegmentMetadata` |
| `SegmentMemberships.update_time` | Not used by Firebase; helps you to delete old memberships |
| `SegmentMetadata.segment_label` | Label of one segment (singular) |
| `SegmentMetadata.display_name` | Name of the segment in the Firebase console |

## Notes

- Firebase reads the dataset at least every 12 hours and keeps a copy. Rows that you delete from BigQuery are also deleted from Firebase storage.
- After the import, select **Imported segment(s)** as a targeting attribute in the console.
- For more than a few installations, set up [BigQuery billing](https://cloud.google.com/bigquery/pricing). You pay for storage and loading, not for the reads by Firebase.
- Turning the integration off **deletes the copy of the segments in Firebase** and stops the import, which can change what users of targeted campaigns and Remote Config conditions get. The data in BigQuery stays, and so do its costs.
- The official page calls the toggle **Imported Segments** in the setup steps and **Custom segments** in the deactivation steps.
- Source: https://firebase.google.com/docs/projects/import-segments (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Manage Firebase installations](./manage-installations.md)
- [Export to BigQuery](./bigquery-export.md)
