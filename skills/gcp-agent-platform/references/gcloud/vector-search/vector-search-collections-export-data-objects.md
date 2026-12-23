---
source: https://docs.cloud.google.com/sdk/gcloud/reference/vector-search/collections/export-data-objects
---

# gcloud vector-search collections export-data-objects

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud vector-search collections export-data-objects

Adapted (not in the official docs): in this help text, the `export-data-objects` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`COLLECTION_ID`), also in its description; the example names the Cloud Storage bucket with the placeholder `BUCKET_NAME` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vector-search collections export-data-objects - export data objects
        from a collection

SYNOPSIS
    gcloud vector-search collections export-data-objects
        (COLLECTION : --location=LOCATION)
        --gcs-destination-export-uri=GCS_DESTINATION_EXPORT_URI
        --gcs-destination-format=GCS_DESTINATION_FORMAT [--async]
        [--excluded-fields=[EXCLUDED_FIELDS,...]
          | --included-fields=[INCLUDED_FIELDS,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Export data objects from a collection to Google Cloud Storage.

EXAMPLES
    To export data objects from a collection COLLECTION_ID in project
    PROJECT_ID and location us-central1 to Google Cloud Storage bucket
    my-bucket, run:

        $ gcloud vector-search collections export-data-objects \
            COLLECTION_ID --location=us-central1 \
            --gcs-destination-export-uri=gs://BUCKET_NAME/export/ \
            --gcs-destination-format=jsonl --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Collection resource - The resource name of the Collection from which we
     want to export Data Objects. Format:
     projects/{project}/locations/{location}/collections/{collection}. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument collection on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       COLLECTION
          ID of the collection or fully qualified identifier for the
          collection.

          To set the collection attribute:
          + provide the argument collection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the collection resource.

          To set the location attribute:
          + provide the argument collection on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --gcs-destination-export-uri=GCS_DESTINATION_EXPORT_URI
        URI prefix of the Cloud Storage where to export Data Objects. The
        bucket is required to be in the same region as the collection.

     --gcs-destination-format=GCS_DESTINATION_FORMAT
        The format of the exported Data Objects. GCS_DESTINATION_FORMAT must be
        (only one value is supported):

         jsonl
            Exports Data Objects in JSONL format.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     Arguments for the selector.

     At most one of these can be specified:

       Wrapper for a repeated string. Wrapping in a message lets the
       surrounding oneof distinguish "field set to an empty list" (which is
       rejected as INVALID_ARGUMENT) from "field not set".

       --excluded-fields=[EXCLUDED_FIELDS,...]
          The list of top-level Data Object JSON field names. Allowed values
          are id, data, vectors, etag.

       Wrapper for a repeated string. Wrapping in a message lets the
       surrounding oneof distinguish "field set to an empty list" (which is
       rejected as INVALID_ARGUMENT) from "field not set".

       --included-fields=[INCLUDED_FIELDS,...]
          The list of top-level Data Object JSON field names. Allowed values
          are id, data, vectors, etag.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the vectorsearch/v1 API. The full documentation for this
    API can be found at:
    https://docs.cloud.google.com/vertex-ai/docs/vector-search-2/overview

NOTES
    This variant is also available:

        $ gcloud beta vector-search collections export-data-objects
```

### gcloud beta vector-search collections export-data-objects

```text
NAME
    gcloud beta vector-search collections export-data-objects - export data
        objects from a collection

SYNOPSIS
    gcloud beta vector-search collections export-data-objects
        (COLLECTION : --location=LOCATION)
        --gcs-destination-export-uri=GCS_DESTINATION_EXPORT_URI
        --gcs-destination-format=GCS_DESTINATION_FORMAT [--async]
        [--excluded-fields=[EXCLUDED_FIELDS,...]
          | --included-fields=[INCLUDED_FIELDS,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud vector-search collections export-data-objects` | `COLLECTION` | POSITIONAL ARGUMENTS | ID of the collection or fully qualified identifier for the collection. |
| `gcloud vector-search collections export-data-objects` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the collection resource. |
| `gcloud vector-search collections export-data-objects` | `--gcs-destination-export-uri=GCS_DESTINATION_EXPORT_URI` | REQUIRED FLAGS | URI prefix of the Cloud Storage where to export Data Objects. |
| `gcloud vector-search collections export-data-objects` | `--gcs-destination-format=GCS_DESTINATION_FORMAT` | REQUIRED FLAGS | The format of the exported Data Objects. |
| `gcloud vector-search collections export-data-objects` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vector-search collections export-data-objects` | `--excluded-fields=[EXCLUDED_FIELDS,...]` | OPTIONAL FLAGS | The list of top-level Data Object JSON field names. |
| `gcloud vector-search collections export-data-objects` | `--included-fields=[INCLUDED_FIELDS,...]` | OPTIONAL FLAGS | The list of top-level Data Object JSON field names. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `export-data-objects` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`COLLECTION_ID`), also in their descriptions.
- Corrected from the official docs: the `export-data-objects` example (`--gcs-destination-export-uri`) name Cloud Storage buckets with fixed names (`gs://my-bucket/export/`). Bucket names are global, so a copied command or file could read or write a same-named bucket that someone else owns; this page writes the placeholder `BUCKET_NAME` for the bucket and keeps the rest of the path (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/vector-search/collections/export-data-objects (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
