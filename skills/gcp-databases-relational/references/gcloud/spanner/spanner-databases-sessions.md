---
source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/databases/sessions
---

# gcloud spanner databases sessions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud spanner databases sessions delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATABASE_ID`, `INSTANCE_ID`, `SESSION_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud spanner databases sessions delete - delete a Cloud Spanner session

SYNOPSIS
    gcloud spanner databases sessions delete
        (SESSION : --database=DATABASE --instance=INSTANCE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Cloud Spanner session.

EXAMPLES
    To delete a Cloud Spanner session, run:

        $ gcloud spanner databases sessions delete SESSION_ID \
            --instance=INSTANCE_ID --database=DATABASE_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Session resource - The Cloud Spanner session to delete. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument session on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SESSION
          ID of the session or fully qualified identifier for the session.

          To set the session attribute:
          + provide the argument session on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --database=DATABASE
          The Cloud Spanner database for the session.

          To set the database attribute:
          + provide the argument session on the command line with a fully
            specified name;
          + provide the argument --database on the command line.

       --instance=INSTANCE
          The Cloud Spanner instance for the session.

          To set the instance attribute:
          + provide the argument session on the command line with a fully
            specified name;
          + provide the argument --instance on the command line;
          + set the property spanner/instance.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha spanner databases sessions delete

        $ gcloud beta spanner databases sessions delete
```

### gcloud spanner databases sessions list

```text
NAME
    gcloud spanner databases sessions list - list the Cloud Spanner sessions
        contained within the given database

SYNOPSIS
    gcloud spanner databases sessions list
        (--database=DATABASE : --instance=INSTANCE)
        [--server-filter=SERVER_FILTER] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the Cloud Spanner sessions contained within the given database.

EXAMPLES
    To list the sessions for a given Cloud Spanner database, run:

        $ gcloud spanner databases sessions list --instance=my-instance-id \
            --database=my-database-id

REQUIRED FLAGS
     Database resource - The Cloud Spanner database in which to list sessions.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --database on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --database=DATABASE
          ID of the database or fully qualified identifier for the database.

          To set the database attribute:
          + provide the argument --database on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --instance=INSTANCE
          The Cloud Spanner instance for the database.

          To set the instance attribute:
          + provide the argument --database on the command line with a fully
            specified name;
          + provide the argument --instance on the command line;
          + set the property spanner/instance.

FLAGS
     --server-filter=SERVER_FILTER
        An expression for filtering the results of the request on the server.
        Filter rules are case insensitive. The fields eligible for filtering
        are: * labels.key where key is the name of a label.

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
    These variants are also available:

        $ gcloud alpha spanner databases sessions list

        $ gcloud beta spanner databases sessions list
```

### gcloud beta spanner databases sessions delete

```text
NAME
    gcloud beta spanner databases sessions delete - delete a Cloud Spanner
        session

SYNOPSIS
    gcloud beta spanner databases sessions delete
        (SESSION : --database=DATABASE --instance=INSTANCE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta spanner databases sessions list

```text
NAME
    gcloud beta spanner databases sessions list - list the Cloud Spanner
        sessions contained within the given database

SYNOPSIS
    gcloud beta spanner databases sessions list
        (--database=DATABASE : --instance=INSTANCE)
        [--server-filter=SERVER_FILTER] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha spanner databases sessions delete

```text
NAME
    gcloud alpha spanner databases sessions delete - delete a Cloud Spanner
        session

SYNOPSIS
    gcloud alpha spanner databases sessions delete
        (SESSION : --database=DATABASE --instance=INSTANCE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha spanner databases sessions list

```text
NAME
    gcloud alpha spanner databases sessions list - list the Cloud Spanner
        sessions contained within the given database

SYNOPSIS
    gcloud alpha spanner databases sessions list
        (--database=DATABASE : --instance=INSTANCE)
        [--server-filter=SERVER_FILTER] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud spanner databases sessions delete` | `SESSION` | POSITIONAL ARGUMENTS | ID of the session or fully qualified identifier for the session. |
| `gcloud spanner databases sessions delete` | `--database=DATABASE` | POSITIONAL ARGUMENTS | The Cloud Spanner database for the session. |
| `gcloud spanner databases sessions delete` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | The Cloud Spanner instance for the session. |
| `gcloud spanner databases sessions list` | `--database=DATABASE` | REQUIRED FLAGS | ID of the database or fully qualified identifier for the database. |
| `gcloud spanner databases sessions list` | `--instance=INSTANCE` | REQUIRED FLAGS | The Cloud Spanner instance for the database. |
| `gcloud spanner databases sessions list` | `--server-filter=SERVER_FILTER` | FLAGS | An expression for filtering the results of the request on the server. |
| `gcloud spanner databases sessions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud spanner databases sessions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud spanner databases sessions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud spanner databases sessions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud spanner databases sessions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DATABASE_ID`, `INSTANCE_ID`, `SESSION_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/databases/sessions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
