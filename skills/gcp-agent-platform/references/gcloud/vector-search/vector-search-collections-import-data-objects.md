---
source: https://docs.cloud.google.com/sdk/gcloud/reference/vector-search/collections/import-data-objects
---

# gcloud vector-search collections import-data-objects

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud vector-search collections import-data-objects

Adapted (not in the official docs): in this help text, the `import-data-objects` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`COLLECTION_ID`), also in its description; the example names the Cloud Storage bucket with the placeholder `BUCKET_NAME` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vector-search collections import-data-objects - import data objects
        into a collection

SYNOPSIS
    gcloud vector-search collections import-data-objects
        (COLLECTION : --location=LOCATION)
        --gcs-import-contents-uri=GCS_IMPORT_CONTENTS_URI
        --gcs-import-error-uri=GCS_IMPORT_ERROR_URI [--async]
        [--gcs-import-output-uri=GCS_IMPORT_OUTPUT_URI] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Import data objects into a collection from Google Cloud Storage.

EXAMPLES
    To import data objects into a collection COLLECTION_ID in project
    PROJECT_ID and location us-central1 from Google Cloud Storage bucket
    my-bucket, run:

        $ gcloud vector-search collections import-data-objects \
            COLLECTION_ID --location=us-central1 \
            --gcs-import-contents-uri=gs://BUCKET_NAME/contents/ \
            --gcs-import-error-uri=gs://BUCKET_NAME/errors/ \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Collection resource - The resource name of the Collection to import
     DataObjects into. Format:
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
     --gcs-import-contents-uri=GCS_IMPORT_CONTENTS_URI
        URI prefix of the Cloud Storage DataObjects to import.

     --gcs-import-error-uri=GCS_IMPORT_ERROR_URI
        URI prefix of the Cloud Storage location to write any errors
        encountered during the import.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --gcs-import-output-uri=GCS_IMPORT_OUTPUT_URI
        URI prefix of the Cloud Storage location to write DataObject IDs and
        etags of DataObjects that were successfully imported. The service will
        write the successfully imported DataObjects to sharded files under this
        prefix. If this field is empty, no output will be written.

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

        $ gcloud beta vector-search collections import-data-objects
```

### gcloud beta vector-search collections import-data-objects

```text
NAME
    gcloud beta vector-search collections import-data-objects - import data
        objects into a collection

SYNOPSIS
    gcloud beta vector-search collections import-data-objects
        (COLLECTION : --location=LOCATION)
        --gcs-import-contents-uri=GCS_IMPORT_CONTENTS_URI
        --gcs-import-error-uri=GCS_IMPORT_ERROR_URI [--async]
        [--gcs-import-output-uri=GCS_IMPORT_OUTPUT_URI] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud vector-search collections import-data-objects` | `COLLECTION` | POSITIONAL ARGUMENTS | ID of the collection or fully qualified identifier for the collection. |
| `gcloud vector-search collections import-data-objects` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the collection resource. |
| `gcloud vector-search collections import-data-objects` | `--gcs-import-contents-uri=GCS_IMPORT_CONTENTS_URI` | REQUIRED FLAGS | URI prefix of the Cloud Storage DataObjects to import. |
| `gcloud vector-search collections import-data-objects` | `--gcs-import-error-uri=GCS_IMPORT_ERROR_URI` | REQUIRED FLAGS | URI prefix of the Cloud Storage location to write any errors encountered during the import. |
| `gcloud vector-search collections import-data-objects` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vector-search collections import-data-objects` | `--gcs-import-output-uri=GCS_IMPORT_OUTPUT_URI` | OPTIONAL FLAGS | URI prefix of the Cloud Storage location to write DataObject IDs and etags of DataObjects that were successfully imported. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `import-data-objects` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`COLLECTION_ID`), also in their descriptions.
- Corrected from the official docs: the `import-data-objects` example (`--gcs-import-contents-uri` and `--gcs-import-error-uri`) name Cloud Storage buckets with fixed names (`gs://my-bucket/contents/`, `gs://my-bucket/errors/`). Bucket names are global, so a copied command or file could read or write a same-named bucket that someone else owns; this page writes the placeholder `BUCKET_NAME` for the bucket and keeps the rest of the path (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/vector-search/collections/import-data-objects (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
