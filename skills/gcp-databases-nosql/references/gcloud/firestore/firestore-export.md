---
source: https://docs.cloud.google.com/sdk/gcloud/reference/firestore/export
---

# gcloud firestore export

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud firestore export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud firestore export - export Cloud Firestore documents to Google Cloud
        Storage

SYNOPSIS
    gcloud firestore export OUTPUT_URI_PREFIX [--async]
        [--collection-ids=[COLLECTION_GROUP_IDS,...]]
        [--database=DATABASE; default="(default)"]
        [--namespace-ids=[NAMESPACE_IDS,...]] [--snapshot-time=SNAPSHOT_TIME]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    export Cloud Firestore documents to Google Cloud Storage.

EXAMPLES
    To export all collection groups to mybucket in objects prefixed with
    my/path, run:

        $ gcloud firestore export gs://mybucket/my/path \
            --project=PROJECT_ID

    To export a specific set of collections groups asynchronously, run:

        $ gcloud firestore export gs://mybucket/my/path \
            --collection-ids='specific collection group1','specific
         collection group2' --async \
            --project=PROJECT_ID

    To export all collection groups from certain namespace, run:

        $ gcloud firestore export gs://mybucket/my/path \
            --namespace-ids='specific namespace id' \
            --project=PROJECT_ID

    To export from a snapshot at '2023-05-26T10:20:00.00Z', run:

        $ gcloud firestore export gs://mybucket/my/path \
            --snapshot-time='2023-05-26T10:20:00.00Z' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OUTPUT_URI_PREFIX
        Location where the export files will be stored. Must be a valid Google
        Cloud Storage bucket with an optional path prefix.

        For example:

            $ gcloud firestore export gs://mybucket/my/path

        Will place the export in the mybucket bucket in objects prefixed with
        my/path.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --collection-ids=[COLLECTION_GROUP_IDS,...]
        List specifying which collection groups will be included in the
        operation. When omitted, all collection groups are included.

        For example, to operate on only the customers and orders collections
        groups:

            $ gcloud firestore export --collection-ids='customers','orders'

     --database=DATABASE; default="(default)"
        The database to operate on. The default value is (default).

        For example, to operate on database foo:

            $ gcloud firestore export --database='foo'

     --namespace-ids=[NAMESPACE_IDS,...]
        List specifying which namespaces will be included in the operation.
        When omitted, all namespaces are included.

        This is only supported for Datastore Mode databases.

        For example, to operate on only the customers and orders namespaces:

            $ gcloud firestore export --namespaces-ids='customers','orders'

     --snapshot-time=SNAPSHOT_TIME
        The version of the database to export.

        The timestamp must be in the past, rounded to the minute and not older
        than earliestVersionTime. If specified, then the exported documents
        will represent a consistent view of the database at the provided time.
        Otherwise, there are no guarantees about the consistency of the
        exported documents.

        For example, to operate on snapshot time 2023-05-26T10:20:00.00Z:

            $ gcloud firestore export --snapshot-time='2023-05-26T10:20:00.00Z'

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha firestore export

        $ gcloud beta firestore export
```

Adapted (not in the official docs): runnable form of the example(s) above: the commands are rewritten so that they run as described (see Notes) and the corrections listed in Notes are applied.

```bash
gcloud firestore export gs://mybucket/my/path \
    --namespace-ids='customers','orders' \
    --project=PROJECT_ID
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud firestore export gs://mybucket/my/path \
    --collection-ids='specific collection group1','specific collection group2' \
    --async \
    --project=PROJECT_ID
```

### gcloud beta firestore export

```text
NAME
    gcloud beta firestore export - export Cloud Firestore documents to Google
        Cloud Storage

SYNOPSIS
    gcloud beta firestore export OUTPUT_URI_PREFIX [--async]
        [--collection-ids=[COLLECTION_GROUP_IDS,...]]
        [--database=DATABASE; default="(default)"]
        [--namespace-ids=[NAMESPACE_IDS,...]] [--snapshot-time=SNAPSHOT_TIME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha firestore export

```text
NAME
    gcloud alpha firestore export - export Cloud Firestore documents to Google
        Cloud Storage

SYNOPSIS
    gcloud alpha firestore export OUTPUT_URI_PREFIX [--async]
        [--collection-ids=[COLLECTION_GROUP_IDS,...]]
        [--database=DATABASE; default="(default)"]
        [--namespace-ids=[NAMESPACE_IDS,...]] [--snapshot-time=SNAPSHOT_TIME]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud firestore export` | `OUTPUT_URI_PREFIX` | POSITIONAL ARGUMENTS | Location where the export files will be stored. |
| `gcloud firestore export` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud firestore export` | `--collection-ids=[COLLECTION_GROUP_IDS,...]` | FLAGS | List specifying which collection groups will be included in the operation. |
| `gcloud firestore export` | `--database=DATABASE` | FLAGS | The database to operate on. Default: "(default)". |
| `gcloud firestore export` | `--namespace-ids=[NAMESPACE_IDS,...]` | FLAGS | List specifying which namespaces will be included in the operation. |
| `gcloud firestore export` | `--snapshot-time=SNAPSHOT_TIME` | FLAGS | The version of the database to export. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `--namespace-ids` flag description gives the example `gcloud firestore export --namespaces-ids='customers','orders'`, but the flag is `--namespace-ids` (as in the SYNOPSIS and FLAGS); gcloud 593.0.0 rejects `--namespaces-ids` as an unrecognized argument. The runnable form uses `--namespace-ids` and adds the required `OUTPUT_URI_PREFIX` (`gs://mybucket/my/path`, as in the EXAMPLES section).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/firestore/export (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
