---
source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/folders
---

# gcloud storage folders

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud storage folders create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the bucket with `BUCKET_NAME`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage folders create - create folders for hierarchical namespace
        bucket

SYNOPSIS
    gcloud storage folders create URL [URL ...]
        [--additional-headers=HEADER=VALUE] [--recursive]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create folders.

EXAMPLES
    The following command creates a folder called folder/ in a bucket named
    BUCKET_NAME:

        $ gcloud storage folders create gs://BUCKET_NAME/folder/ \
            --project=PROJECT_ID

    The following command creates all folders in the path A/B/C/D in a bucket
    named BUCKET_NAME:

        $ gcloud storage folders create \
            --recursive gs://BUCKET_NAME/folder/A/B/C/D \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     URL [URL ...]
        The URLs of the folders to create.

FLAGS
     --additional-headers=HEADER=VALUE
        Includes arbitrary headers in storage API calls. Accepts a comma
        separated list of key=value pairs, e.g. header1=value1,header2=value2.
        Overrides the default storage/additional_headers property value for
        this command invocation.

     --recursive
        Recursively create all folders in a given path if they do not alraedy
        exist.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage folders create
```

### gcloud storage folders delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the bucket with `BUCKET_NAME`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage folders delete - delete folders

SYNOPSIS
    gcloud storage folders delete URLS [URLS ...]
        [--additional-headers=HEADER=VALUE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete folders.

EXAMPLES
    The following command deletes a folder named folder in a hierarchical
    namesapce bucket called BUCKET_NAME:

        $ gcloud storage folders delete gs://BUCKET_NAME/folder/ \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     URLS [URLS ...]
        The URLs of the folders to delete.

FLAGS
     --additional-headers=HEADER=VALUE
        Includes arbitrary headers in storage API calls. Accepts a comma
        separated list of key=value pairs, e.g. header1=value1,header2=value2.
        Overrides the default storage/additional_headers property value for
        this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage folders delete
```

### gcloud storage folders describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the bucket with `BUCKET_NAME`, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage folders describe - describe hierarchical namesapace bucket
        folders

SYNOPSIS
    gcloud storage folders describe URL [--additional-headers=HEADER=VALUE]
        [--raw] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe hierarchical namespace bucket folders.

EXAMPLES
    The following command shows information about a folder named folder in an
    hierarchical namespace bucket called BUCKET_NAME:

        $ gcloud storage folders describe gs://BUCKET_NAME/folder/ \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     URL
        The URL of the folder to describe.

FLAGS
     --additional-headers=HEADER=VALUE
        Includes arbitrary headers in storage API calls. Accepts a comma
        separated list of key=value pairs, e.g. header1=value1,header2=value2.
        Overrides the default storage/additional_headers property value for
        this command invocation.

     --raw
        Shows metadata in the format returned by the API instead of
        standardizing it.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage folders describe
```

### gcloud storage folders list

```text
NAME
    gcloud storage folders list - list folders

SYNOPSIS
    gcloud storage folders list URL [URL ...]
        [--additional-headers=HEADER=VALUE] [--raw] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List folders.

EXAMPLES
    The following command lists all folders in a hierarchical namespace bucket:

        $ gcloud storage folders list gs://my-bucket/

    The following command lists all folders under a parent folder:

        $ gcloud storage folders list gs://my-bucket/parent-folder/

    You can use wildcards (https://cloud.google.com/storage/docs/wildcards) to
    match multiple paths (including multiple buckets). Bucket wildcards are
    expanded to match only buckets contained in your current project. The
    following command matches folders that are stored in buckets in your
    project that begin with my-b:

        $ gcloud storage folders list gs://my-b*/

    Following is another example where we are listing all folders that begin
    with ``B'' under a given bucket:

        $ gcloud storage folders list gs://my-bucket/B*

POSITIONAL ARGUMENTS
     URL [URL ...]
        The URLs of the resources to list.

FLAGS
     --additional-headers=HEADER=VALUE
        Includes arbitrary headers in storage API calls. Accepts a comma
        separated list of key=value pairs, e.g. header1=value1,header2=value2.
        Overrides the default storage/additional_headers property value for
        this command invocation.

     --raw
        Shows metadata in the format returned by the API instead of
        standardizing it.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage folders list
```

### gcloud alpha storage folders create

```text
NAME
    gcloud alpha storage folders create - create folders for hierarchical
        namespace bucket

SYNOPSIS
    gcloud alpha storage folders create URL [URL ...]
        [--additional-headers=HEADER=VALUE] [--recursive]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha storage folders delete

```text
NAME
    gcloud alpha storage folders delete - delete folders

SYNOPSIS
    gcloud alpha storage folders delete URLS [URLS ...]
        [--additional-headers=HEADER=VALUE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha storage folders describe

```text
NAME
    gcloud alpha storage folders describe - describe hierarchical namesapace
        bucket folders

SYNOPSIS
    gcloud alpha storage folders describe URL
        [--additional-headers=HEADER=VALUE] [--raw] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha storage folders list

```text
NAME
    gcloud alpha storage folders list - list folders

SYNOPSIS
    gcloud alpha storage folders list URL [URL ...]
        [--additional-headers=HEADER=VALUE] [--raw] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud storage folders create` | `URL [URL ...]` | POSITIONAL ARGUMENTS | The URLs of the folders to create. |
| `gcloud storage folders create` | `--additional-headers=HEADER=VALUE` | FLAGS | Includes arbitrary headers in storage API calls. |
| `gcloud storage folders create` | `--recursive` | FLAGS | Recursively create all folders in a given path if they do not alraedy exist. |
| `gcloud storage folders delete` | `URLS [URLS ...]` | POSITIONAL ARGUMENTS | The URLs of the folders to delete. |
| `gcloud storage folders delete` | `--additional-headers=HEADER=VALUE` | FLAGS | Includes arbitrary headers in storage API calls. |
| `gcloud storage folders describe` | `URL` | POSITIONAL ARGUMENTS | The URL of the folder to describe. |
| `gcloud storage folders describe` | `--additional-headers=HEADER=VALUE` | FLAGS | Includes arbitrary headers in storage API calls. |
| `gcloud storage folders describe` | `--raw` | FLAGS | Shows metadata in the format returned by the API instead of standardizing it. |
| `gcloud storage folders list` | `URL [URL ...]` | POSITIONAL ARGUMENTS | The URLs of the resources to list. |
| `gcloud storage folders list` | `--additional-headers=HEADER=VALUE` | FLAGS | Includes arbitrary headers in storage API calls. |
| `gcloud storage folders list` | `--raw` | FLAGS | Shows metadata in the format returned by the API instead of standardizing it. |
| `gcloud storage folders list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud storage folders list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud storage folders list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud storage folders list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud storage folders list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. `--project` does not limit which bucket a `gs://` URL refers to (bucket names are global, so the same name in another project is not excluded): check the bucket URL and the project that owns the bucket before you run a command that copies, deletes or changes objects or folders, and use your own bucket name for the `BUCKET_NAME` placeholder.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/folders (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
