---
source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/buckets/anywhere-caches
---

# gcloud storage buckets anywhere-caches

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud storage buckets anywhere-caches create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage buckets anywhere-caches create - create Anywhere Cache
        instances for a bucket

SYNOPSIS
    gcloud storage buckets anywhere-caches create URL ZONE [ZONE ...]
        [--[no-]enable-ingest-on-write] [--ttl=TTL] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create Anywhere Cache instances. Only one cache instance per zone can be
    created for each bucket.

EXAMPLES
    The following command creates an anywhere cache instance for bucket in
    asia-south2-b zone:

        $ gcloud storage buckets anywhere-caches create gs://my-bucket \
            asia-south2-b \
            --project=PROJECT_ID

    The following command creates anywhere cache instances for bucket in
    asia-south2-b, and asia-east1-a zone:

        $ gcloud storage buckets anywhere-caches create gs://my-bucket \
            asia-south2-b asia-east1-a \
            --project=PROJECT_ID

    The following command creates an anywhere cache instance for bucket in
    asia-south2-b zone, with ttl for cache entry as 6 hours, and admission
    policy as ADMIT_ON_SECOND_MISS:

        $ gcloud storage buckets anywhere-caches create gs://my-bucket \
            asia-south2-b --ttl=6h --admission-policy='ADMIT_ON_SECOND_MISS' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     URL
        Specifies the URL of the bucket where the Anywhere Cache should be
        created.

     ZONE [ZONE ...]
        Specifies the name of the zonal locations where the Anywhere Cache
        should be created.

FLAGS
     --[no-]enable-ingest-on-write
        Enables the Ingest-on-Write feature on the bucket. Use
        --enable-ingest-on-write to enable and --no-enable-ingest-on-write to
        disable.

     --ttl=TTL
        Cache entry time-to-live. Default to 24h if not provided.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage buckets anywhere-caches create
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud storage buckets anywhere-caches create gs://my-bucket asia-south2-b \
    --ttl=24h \
    --project=PROJECT_ID
```

### gcloud storage buckets anywhere-caches describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage buckets anywhere-caches describe - returns details of
        Anywhere Cache instance of a bucket

SYNOPSIS
    gcloud storage buckets anywhere-caches describe ID [--raw]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describes a single Anywhere Cache instance if it exists.

EXAMPLES
    The following command describes the anywhere cache instance of bucket
    my-bucket having anywhere_cache_id my-cache-id:

        $ gcloud storage buckets anywhere-caches describe \
            my-bucket/my-cache-id \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ID
        Identifier for a Anywhere Cache instance. It is a combination of
        bucket_name/anywhere_cache_id, For example : test-bucket/my-cache-id.

FLAGS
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

        $ gcloud alpha storage buckets anywhere-caches describe
```

### gcloud storage buckets anywhere-caches disable

Adapted (not in the official docs): in this help text, the `disable` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage buckets anywhere-caches disable - disable Anywhere Cache
        instances

SYNOPSIS
    gcloud storage buckets anywhere-caches disable ID [ID ...]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Disables one or more Anywhere Cache instances.

    The cache instance will be set to DISABLED state. The existing entries can
    be read from the cache but new entries will not be written to the cache.
    The L4 SSD cache would not be deleted by the cache manager until the min
    TTL (1h) has been reached (cache instance is kept for at least 1h). Google
    Cloud Storage defines the min TTL which is applied to all cache instances.
    Cach disablement could be canceled by using anywhere-caches resume command
    before the instance is deleted.

EXAMPLES
    The following command disables the anywhere cache instance of bucket
    my-bucket having anywhere_cache_id my-cache-id:

        $ gcloud storage buckets anywhere-caches disable \
            my-bucket/my-cache-id \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ID [ID ...]
        Identifiers for a Anywhere Cache instance. They are combination of
        bucket_name/anywhere_cache_id. For example : test-bucket/my-cache-id.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage buckets anywhere-caches disable
```

### gcloud storage buckets anywhere-caches list

```text
NAME
    gcloud storage buckets anywhere-caches list - list all Anywhere Cache
        instances of a bucket

SYNOPSIS
    gcloud storage buckets anywhere-caches list URL [--raw]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all cache instances of this bucket.

EXAMPLES
    The following command lists all anywhere cache instances of bucket
    gs://my-bucket:

        $ gcloud storage buckets anywhere-caches list gs://my-bucket

POSITIONAL ARGUMENTS
     URL
        Specifies the URL of the bucket for which anywhere cache instances
        should be listed.

FLAGS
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

        $ gcloud alpha storage buckets anywhere-caches list
```

### gcloud storage buckets anywhere-caches resume

Adapted (not in the official docs): in this help text, the `resume` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage buckets anywhere-caches resume - resume Anywhere Cache
        instances

SYNOPSIS
    gcloud storage buckets anywhere-caches resume ID [ID ...]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Resume operation could be used to revert the Paused and Disabled state.
    Once a paused/disabled cache is resumed, the cache will be set to
    RUNNING/CREATING state: 1. RUNNING if the cache is active. 2. CREATING if
    the cache is pending creation.

EXAMPLES
    The following command resume the anywhere cache instance of bucket
    my-bucket having anywhere_cache_id my-cache-id:

        $ gcloud storage buckets anywhere-caches resume my-bucket/my-cache-id \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ID [ID ...]
        Identifiers for a Anywhere Cache instance. They are combination of
        bucket_name/anywhere_cache_id. For example : test-bucket/my-cache-id.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage buckets anywhere-caches resume
```

### gcloud storage buckets anywhere-caches update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage buckets anywhere-caches update - update Anywhere Cache
        instances

SYNOPSIS
    gcloud storage buckets anywhere-caches update ID [ID ...]
        [--[no-]enable-ingest-on-write] [--ttl=TTL] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update one or more Anywhere Cache instances. A cache instance can be
    updated if its state is created or pending creation.

EXAMPLES
    The following command updates cache entry's ttl, and admisson policy of
    anywhere cache instance in bucket my-bucket having anywhere_cache_id
    my-cache-id:

        $ gcloud storage buckets anywhere-caches update \
            my-bucket/my-cache-id --ttl=6h \
            --admission-policy='ADMIT_ON_SECOND_MISS' \
            --project=PROJECT_ID

    The following command updates cache entry's ttl of anywhere cache instances
    in bucket bucket-1 and bucket-2 having anywhere_cache_id my-cache-id-1, and
    my-cache-id-2 respectively:

        $ gcloud storage buckets anywhere-caches update \
            bucket-1/my-cache-id-1 bucket-2/my-cache-id-2 --ttl=6h \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ID [ID ...]
        Identifiers for a Anywhere Cache Instance.They are combination of
        bucket_name/anywhere_cache_id. For example : test-bucket/my-cache-id.

FLAGS
     --[no-]enable-ingest-on-write
        Enables the Ingest-on-Write feature on the bucket. Use
        --enable-ingest-on-write to enable and --no-enable-ingest-on-write to
        disable.

     --ttl=TTL
        Cache entry time-to-live. Default to 24h if not provided.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage buckets anywhere-caches update
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud storage buckets anywhere-caches update my-bucket/my-cache-id \
    --ttl=24h \
    --project=PROJECT_ID

gcloud storage buckets anywhere-caches update bucket-1/my-cache-id-1 bucket-2/my-cache-id-2 \
    --ttl=24h \
    --project=PROJECT_ID
```

### gcloud alpha storage buckets anywhere-caches create

```text
NAME
    gcloud alpha storage buckets anywhere-caches create - create Anywhere Cache
        instances for a bucket

SYNOPSIS
    gcloud alpha storage buckets anywhere-caches create URL ZONE [ZONE ...]
        [--ttl=TTL]
        [[--[no-]enable-ingest-on-write
          : --ingest-on-write-prefixes=PREFIX,[PREFIX,...]
          | --ingest-on-write-prefixes-file=FILE]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha storage buckets anywhere-caches describe

```text
NAME
    gcloud alpha storage buckets anywhere-caches describe - returns details of
        Anywhere Cache instance of a bucket

SYNOPSIS
    gcloud alpha storage buckets anywhere-caches describe ID [--raw]
        [--show-ingest-on-write-prefixes] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha storage buckets anywhere-caches disable

```text
NAME
    gcloud alpha storage buckets anywhere-caches disable - disable Anywhere
        Cache instances

SYNOPSIS
    gcloud alpha storage buckets anywhere-caches disable ID [ID ...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha storage buckets anywhere-caches list

```text
NAME
    gcloud alpha storage buckets anywhere-caches list - list all Anywhere Cache
        instances of a bucket

SYNOPSIS
    gcloud alpha storage buckets anywhere-caches list URL [--raw]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha storage buckets anywhere-caches resume

```text
NAME
    gcloud alpha storage buckets anywhere-caches resume - resume Anywhere Cache
        instances

SYNOPSIS
    gcloud alpha storage buckets anywhere-caches resume ID [ID ...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha storage buckets anywhere-caches update

```text
NAME
    gcloud alpha storage buckets anywhere-caches update - update Anywhere Cache
        instances

SYNOPSIS
    gcloud alpha storage buckets anywhere-caches update ID [ID ...] [--ttl=TTL]
        [[--[no-]enable-ingest-on-write
          : --add-ingest-on-write-prefixes=PREFIX,[PREFIX,...]
          --remove-ingest-on-write-prefixes=PREFIX,[PREFIX,...]
          | --clear-ingest-on-write-prefixes
          | --ingest-on-write-prefixes=PREFIX,[PREFIX,...]
          | --ingest-on-write-prefixes-file=FILE]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud storage buckets anywhere-caches create` | `URL` | POSITIONAL ARGUMENTS | Specifies the URL of the bucket where the Anywhere Cache should be created. |
| `gcloud storage buckets anywhere-caches create` | `ZONE [ZONE ...]` | POSITIONAL ARGUMENTS | Specifies the name of the zonal locations where the Anywhere Cache should be created. |
| `gcloud storage buckets anywhere-caches create` | `--[no-]enable-ingest-on-write` | FLAGS | Enables the Ingest-on-Write feature on the bucket. |
| `gcloud storage buckets anywhere-caches create` | `--ttl=TTL` | FLAGS | Cache entry time-to-live. |
| `gcloud storage buckets anywhere-caches describe` | `ID` | POSITIONAL ARGUMENTS | Identifier for a Anywhere Cache instance. |
| `gcloud storage buckets anywhere-caches describe` | `--raw` | FLAGS | Shows metadata in the format returned by the API instead of standardizing it. |
| `gcloud storage buckets anywhere-caches disable` | `ID [ID ...]` | POSITIONAL ARGUMENTS | Identifiers for a Anywhere Cache instance. |
| `gcloud storage buckets anywhere-caches list` | `URL` | POSITIONAL ARGUMENTS | Specifies the URL of the bucket for which anywhere cache instances should be listed. |
| `gcloud storage buckets anywhere-caches list` | `--raw` | FLAGS | Shows metadata in the format returned by the API instead of standardizing it. |
| `gcloud storage buckets anywhere-caches list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud storage buckets anywhere-caches list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud storage buckets anywhere-caches list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud storage buckets anywhere-caches list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud storage buckets anywhere-caches list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud storage buckets anywhere-caches resume` | `ID [ID ...]` | POSITIONAL ARGUMENTS | Identifiers for a Anywhere Cache instance. |
| `gcloud storage buckets anywhere-caches update` | `ID [ID ...]` | POSITIONAL ARGUMENTS | Identifiers for a Anywhere Cache Instance.They are combination of bucket\_name/anywhere\_cache\_id. |
| `gcloud storage buckets anywhere-caches update` | `--[no-]enable-ingest-on-write` | FLAGS | Enables the Ingest-on-Write feature on the bucket. |
| `gcloud storage buckets anywhere-caches update` | `--ttl=TTL` | FLAGS | Cache entry time-to-live. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `disable` / `resume` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a resource you did not intend; the examples here use `--project=PROJECT_ID`, which sets the project that the command runs against (quota and billing) but does not limit which existing bucket a `gs://BUCKET` URL refers to, because bucket names are global across projects. Replace it and the bucket names in the example with your values, and confirm the bucket name and the project that owns it (for example with `gcloud storage buckets describe gs://BUCKET`) before the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the examples pass `--admission-policy='ADMIT_ON_SECOND_MISS'`; the flag is hidden (absent from the SYNOPSIS) and gcloud 593.0.0 warns that the `ADMIT_ON_SECOND_MISS` choice is deprecated and mapped to `ADMIT_ON_FIRST_MISS`, so the runnable form omits it.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the help examples use `--ttl=6h`, but the Anywhere Cache page (https://docs.cloud.google.com/storage/docs/anywhere-cache) says the TTL can be set between 24 hours and 7 days, so the runnable form uses `--ttl=24h`, the documented minimum and default.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/buckets/anywhere-caches (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
