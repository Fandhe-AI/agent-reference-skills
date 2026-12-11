---
source: https://docs.cloud.google.com/sdk/gcloud/reference/firestore/fields
---

# gcloud firestore fields

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud firestore fields ttls list

```text
NAME
    gcloud firestore fields ttls list - list all fields used as a Time To Live
        expiration setting

SYNOPSIS
    gcloud firestore fields ttls list
        [--collection-group=COLLECTION_GROUP --database=DATABASE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List fields that give an expiration timestamp for documents in a collection
    group or kind.

EXAMPLES
    The following command lists all TTL fields for the whole database:

        $ gcloud firestore fields ttls list

FLAGS
     Collection group resource - Collection group of the ttl.

     This can be omitted to include fields across all collection groups
     (kinds). The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --collection-group on the command line with a
        fully specified name;
      * provide the argument [--collection-group] on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --collection-group=COLLECTION_GROUP
        ID of the collection group or fully qualified identifier for the
        collection group.

        To set the collection-group attribute:
        * provide the argument --collection-group on the command line;
        * provide the argument [--collection-group] on the command line.

     --database=DATABASE
        Database of the collection group.

        To set the database attribute:
        * provide the argument --collection-group on the command line with a
          fully specified name;
        * provide the argument [--collection-group] on the command line with
          a fully specified name;
        * provide the argument --database on the command line;
        * the default value of argument [--database] is (default).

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

API REFERENCE
    This command uses the firestore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/firestore

NOTES
    These variants are also available:

        $ gcloud alpha firestore fields ttls list

        $ gcloud beta firestore fields ttls list
```

### gcloud firestore fields ttls update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder, and adds `--database=DATABASE`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud firestore fields ttls update - update the TTL configuration of the
        given field

SYNOPSIS
    gcloud firestore fields ttls update
        (FIELD : --collection-group=COLLECTION_GROUP --database=DATABASE)
        (--disable-ttl
          | [--enable-ttl : --expiration-offset=EXPIRATION_OFFSET]) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the TTL configuration of the given field.

    This enables or disables using a field as the TTL field for its collection
    group or kind. Note that only one field can be the TTL field for a
    collection group.

EXAMPLES
    The following command sets the expiry field of the Events collection group
    (kind) to be the TTL field:

        $ gcloud firestore fields ttls update expiry \
            --collection-group=Events --enable-ttl \
            --project=PROJECT_ID \
            --database=DATABASE

    The following command disables the expiry field so it is no longer the TTL
    for the Events collection group (kind):

        $ gcloud firestore fields ttls update expiry \
            --collection-group=Events --disable-ttl \
            --project=PROJECT_ID \
            --database=DATABASE

    The following command sets the expiry field of the Events collection group
    (kind) to be the TTL field, with an expiration offset of one week:

        $ gcloud firestore fields ttls update expiry \
            --collection-group=Events --enable-ttl --expiration-offset=7d \
            --project=PROJECT_ID \
            --database=DATABASE

POSITIONAL ARGUMENTS
     Field resource - Field to update. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument field on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       FIELD
          ID of the field or fully qualified identifier for the field.

          To set the field attribute:
          + provide the argument field on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --collection-group=COLLECTION_GROUP
          Collection group of the field.

          To set the collection-group attribute:
          + provide the argument field on the command line with a fully
            specified name;
          + provide the argument --collection-group on the command line.

       --database=DATABASE
          Database of the field.

          To set the database attribute:
          + provide the argument field on the command line with a fully
            specified name;
          + provide the argument --database on the command line;
          + the default value of argument [--database] is (default).

REQUIRED FLAGS
     Exactly one of these must be specified:

       --disable-ttl
          Set to make this field no longer the TTL for its collection group.

       Or at least one of these can be specified:

         --enable-ttl
            Set to enable this field as the TTL for its collection group.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --expiration-offset=EXPIRATION_OFFSET
            The offset, relative to the timestamp value from the TTL-enabled
            field, used to determine the document's expiration time. If unset,
            defaults to 0.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the firestore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/firestore

NOTES
    These variants are also available:

        $ gcloud alpha firestore fields ttls update

        $ gcloud beta firestore fields ttls update
```

### gcloud beta firestore fields ttls list

```text
NAME
    gcloud beta firestore fields ttls list - list all fields used as a Time To
        Live expiration setting

SYNOPSIS
    gcloud beta firestore fields ttls list
        [--collection-group=COLLECTION_GROUP --database=DATABASE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta firestore fields ttls update

```text
NAME
    gcloud beta firestore fields ttls update - update the TTL configuration of
        the given field

SYNOPSIS
    gcloud beta firestore fields ttls update
        (FIELD : --collection-group=COLLECTION_GROUP --database=DATABASE)
        (--disable-ttl
          | [--enable-ttl : --expiration-offset=EXPIRATION_OFFSET]) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha firestore fields ttls list

```text
NAME
    gcloud alpha firestore fields ttls list - list all fields used as a Time To
        Live expiration setting

SYNOPSIS
    gcloud alpha firestore fields ttls list
        [--collection-group=COLLECTION_GROUP --database=DATABASE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha firestore fields ttls update

```text
NAME
    gcloud alpha firestore fields ttls update - update the TTL configuration of
        the given field

SYNOPSIS
    gcloud alpha firestore fields ttls update
        (FIELD : --collection-group=COLLECTION_GROUP --database=DATABASE)
        (--disable-ttl
          | [--enable-ttl : --expiration-offset=EXPIRATION_OFFSET]) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud firestore fields ttls list` | `--collection-group=COLLECTION_GROUP` | FLAGS | ID of the collection group or fully qualified identifier for the collection group. |
| `gcloud firestore fields ttls list` | `--database=DATABASE` | FLAGS | Database of the collection group. |
| `gcloud firestore fields ttls list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud firestore fields ttls list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud firestore fields ttls list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud firestore fields ttls list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud firestore fields ttls list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud firestore fields ttls update` | `FIELD` | POSITIONAL ARGUMENTS | ID of the field or fully qualified identifier for the field. |
| `gcloud firestore fields ttls update` | `--collection-group=COLLECTION_GROUP` | POSITIONAL ARGUMENTS | Collection group of the field. |
| `gcloud firestore fields ttls update` | `--database=DATABASE` | POSITIONAL ARGUMENTS | Database of the field. |
| `gcloud firestore fields ttls update` | `--disable-ttl` | REQUIRED FLAGS | Set to make this field no longer the TTL for its collection group. |
| `gcloud firestore fields ttls update` | `--enable-ttl` | REQUIRED FLAGS | Set to enable this field as the TTL for its collection group. |
| `gcloud firestore fields ttls update` | `--expiration-offset=EXPIRATION_OFFSET` | REQUIRED FLAGS | The offset, relative to the timestamp value from the TTL-enabled field, used to determine the document's expiration time. |
| `gcloud firestore fields ttls update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--database` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--database=DATABASE`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/firestore/fields (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
