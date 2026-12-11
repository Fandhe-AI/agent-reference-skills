---
source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/databases/splits
---

# gcloud spanner databases splits

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud spanner databases splits add

Adapted (not in the official docs): in this help text, the `add` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATABASE_ID`, `INSTANCE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud spanner databases splits add - add split points to a Spanner
        database

SYNOPSIS
    gcloud spanner databases splits add (DATABASE : --instance=INSTANCE)
        --splits-file=SPLITS_FILE [--initiator=INITIATOR]
        [--split-expiration-date=SPLIT_EXPIRATION_DATE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add split points to a Spanner database.

EXAMPLES
    To add split points to the given Spanner database, run:

        $ gcloud spanner databases splits add DATABASE_ID \
            --instance=INSTANCE_ID --splits-file=path/to/splits.txt \
            --initiator=my-initiator-string \
            --split-expiration-date=2024-08-15T15:55:10Z \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Database resource - The Cloud Spanner database on which to add split
     points. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument database on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATABASE
          ID of the database or fully qualified identifier for the database.

          To set the database attribute:
          + provide the argument database on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          The Cloud Spanner instance for the database.

          To set the instance attribute:
          + provide the argument database on the command line with a fully
            specified name;
          + provide the argument --instance on the command line;
          + set the property spanner/instance.

REQUIRED FLAGS
     --splits-file=SPLITS_FILE
        The path of a file containing split points to add to the database.
        Separate split points in the file with a new line. The file format is
        <ObjectType>[space]<ObjectName>[space]<Split Value>, where the
        ObjectType is one of TABLE or INDEX and the Split Value is the split
        point key. For index, the split point key is the index key with or
        without a full table key prefix.

OPTIONAL FLAGS
     --initiator=INITIATOR
        The tag to identify the initiator of the split points.

     --split-expiration-date=SPLIT_EXPIRATION_DATE
        The date when the split points become system managed and becomes
        eligible for merging. The default is 10 days from the date of creation.
        The maximum is 30 days from the date of creation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha spanner databases splits add

        $ gcloud beta spanner databases splits add
```

### gcloud spanner databases splits list

```text
NAME
    gcloud spanner databases splits list - list split points that are added by
        a user to a Spanner database

SYNOPSIS
    gcloud spanner databases splits list (DATABASE : --instance=INSTANCE)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List split points that are added by a user to a Spanner database.

EXAMPLES
    To list the user added split points of the given Spanner database, run:

        $ gcloud spanner databases splits list my-database-id \
            --instance=my-instance-id

POSITIONAL ARGUMENTS
     Database resource - The Cloud Spanner database on which to list split
     points. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument database on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATABASE
          ID of the database or fully qualified identifier for the database.

          To set the database attribute:
          + provide the argument database on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          The Cloud Spanner instance for the database.

          To set the instance attribute:
          + provide the argument database on the command line with a fully
            specified name;
          + provide the argument --instance on the command line;
          + set the property spanner/instance.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha spanner databases splits list

        $ gcloud beta spanner databases splits list
```

### gcloud beta spanner databases splits add

```text
NAME
    gcloud beta spanner databases splits add - add split points to a Spanner
        database

SYNOPSIS
    gcloud beta spanner databases splits add (DATABASE : --instance=INSTANCE)
        --splits-file=SPLITS_FILE [--initiator=INITIATOR]
        [--split-expiration-date=SPLIT_EXPIRATION_DATE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta spanner databases splits list

```text
NAME
    gcloud beta spanner databases splits list - list split points that are
        added by a user to a Spanner database

SYNOPSIS
    gcloud beta spanner databases splits list (DATABASE : --instance=INSTANCE)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha spanner databases splits add

```text
NAME
    gcloud alpha spanner databases splits add - add split points to a Spanner
        database

SYNOPSIS
    gcloud alpha spanner databases splits add (DATABASE : --instance=INSTANCE)
        --splits-file=SPLITS_FILE [--initiator=INITIATOR]
        [--split-expiration-date=SPLIT_EXPIRATION_DATE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha spanner databases splits list

```text
NAME
    gcloud alpha spanner databases splits list - list split points that are
        added by a user to a Spanner database

SYNOPSIS
    gcloud alpha spanner databases splits list (DATABASE : --instance=INSTANCE)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud spanner databases splits add` | `DATABASE` | POSITIONAL ARGUMENTS | ID of the database or fully qualified identifier for the database. |
| `gcloud spanner databases splits add` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | The Cloud Spanner instance for the database. |
| `gcloud spanner databases splits add` | `--splits-file=SPLITS_FILE` | REQUIRED FLAGS | The path of a file containing split points to add to the database. |
| `gcloud spanner databases splits add` | `--initiator=INITIATOR` | OPTIONAL FLAGS | The tag to identify the initiator of the split points. |
| `gcloud spanner databases splits add` | `--split-expiration-date=SPLIT_EXPIRATION_DATE` | OPTIONAL FLAGS | The date when the split points become system managed and becomes eligible for merging. |
| `gcloud spanner databases splits list` | `DATABASE` | POSITIONAL ARGUMENTS | ID of the database or fully qualified identifier for the database. |
| `gcloud spanner databases splits list` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | The Cloud Spanner instance for the database. |
| `gcloud spanner databases splits list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud spanner databases splits list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud spanner databases splits list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud spanner databases splits list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DATABASE_ID`, `INSTANCE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/databases/splits (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
