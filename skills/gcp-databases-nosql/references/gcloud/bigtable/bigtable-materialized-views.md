---
source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/materialized-views
---

# gcloud bigtable materialized-views

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud bigtable materialized-views create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`); the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable materialized-views create - create a new Bigtable
        materialized view

SYNOPSIS
    gcloud bigtable materialized-views create
        (MATERIALIZED_VIEW : --instance=INSTANCE) --query=QUERY [--async]
        [--deletion-protection=DELETION_PROTECTION] [--ignore-warnings]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Bigtable materialized view.

EXAMPLES
    To create a materialized view, run:

        $ gcloud bigtable materialized-views create \
            my-materialized-view-id --instance=INSTANCE_ID \
            --query="SELECT my-column-family FROM my-table" \
            --deletion-protection=false \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Materialized view resource - The materialized view to create. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument materialized_view on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MATERIALIZED_VIEW
          ID of the materialized view or fully qualified identifier for the
          materialized view.

          To set the name attribute:
          + provide the argument materialized_view on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          Bigtable instance for the materialized view.

          To set the instance attribute:
          + provide the argument materialized_view on the command line with a
            fully specified name;
          + provide the argument --instance on the command line.

REQUIRED FLAGS
     --query=QUERY
        The query of the view.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --deletion-protection=DELETION_PROTECTION
        Whether the view is protected from deletion.

     --ignore-warnings
        Ignore warnings when creating the materialized view.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha bigtable materialized-views create

        $ gcloud beta bigtable materialized-views create
```

### gcloud bigtable materialized-views delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `MATERIALIZED_VIEW_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable materialized-views delete - delete a Bigtable materialized
        view

SYNOPSIS
    gcloud bigtable materialized-views delete
        (MATERIALIZED_VIEW : --instance=INSTANCE) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Bigtable materialized view.

EXAMPLES
    To delete a materialized view, run:

        $ gcloud bigtable materialized-views delete \
            MATERIALIZED_VIEW_ID --instance=INSTANCE_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Materialized view resource - The materialized view to delete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument materialized_view on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MATERIALIZED_VIEW
          ID of the materialized view or fully qualified identifier for the
          materialized view.

          To set the name attribute:
          + provide the argument materialized_view on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          Bigtable instance for the materialized view.

          To set the instance attribute:
          + provide the argument materialized_view on the command line with a
            fully specified name;
          + provide the argument --instance on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha bigtable materialized-views delete

        $ gcloud beta bigtable materialized-views delete
```

### gcloud bigtable materialized-views describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `MATERIALIZED_VIEW_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable materialized-views describe - describe an existing Bigtable
        materialized view

SYNOPSIS
    gcloud bigtable materialized-views describe
        (MATERIALIZED_VIEW : --instance=INSTANCE)
        [--view=VIEW; default="schema"] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an existing Bigtable materialized view.

EXAMPLES
    To get back information related to a view's schema (for example,
    description), run:

        $ gcloud bigtable materialized-views describe \
            MATERIALIZED_VIEW_ID --instance=INSTANCE_ID --view=schema \
            --project=PROJECT_ID

    or (because schema is the default view) simply:

        $ gcloud bigtable materialized-views describe \
            MATERIALIZED_VIEW_ID --instance=INSTANCE_ID \
            --project=PROJECT_ID

    To get back information related to the view's replication state, run:

        $ gcloud bigtable materialized-views describe \
            MATERIALIZED_VIEW_ID --instance=INSTANCE_ID \
            --view=replication \
            --project=PROJECT_ID

    To get back all information for the view, run:

        $ gcloud bigtable materialized-views describe \
            MATERIALIZED_VIEW_ID --instance=INSTANCE_ID --view=full \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Materialized view resource - The materialized view to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument materialized_view on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MATERIALIZED_VIEW
          ID of the materialized view or fully qualified identifier for the
          materialized view.

          To set the name attribute:
          + provide the argument materialized_view on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          Bigtable instance for the materialized view.

          To set the instance attribute:
          + provide the argument materialized_view on the command line with a
            fully specified name;
          + provide the argument --instance on the command line.

FLAGS
     --view=VIEW; default="schema"
        Specifies what type of information to return about the view. VIEW must
        be one of: full, replication, schema.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha bigtable materialized-views describe

        $ gcloud beta bigtable materialized-views describe
```

### gcloud bigtable materialized-views list

```text
NAME
    gcloud bigtable materialized-views list - list existing Bigtable
        materialized views

SYNOPSIS
    gcloud bigtable materialized-views list --instance=INSTANCE
        [--view=VIEW; default="schema"] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List existing Bigtable materialized views.

EXAMPLES
    To list all materialized views for an instance, run:

        $ gcloud bigtable materialized-views list --instance=my-instance-id

    You may also specify what information to return by supplying the --view
    flag, such as:

        $ gcloud bigtable materialized-views list \
            --instance=my-instance-id --view=schema

    Currently, only the schema view is supported for this command. This is the
    default view, and it returns information about the schemas of your
    materialized views.

REQUIRED FLAGS
     Instance resource - The instance to list materialized views for. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --instance=INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument --instance on the command line.

FLAGS
     --view=VIEW; default="schema"
        Specifies what type of information to return about the view. VIEW must
        be one of: full, replication, schema.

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

        $ gcloud alpha bigtable materialized-views list

        $ gcloud beta bigtable materialized-views list
```

### gcloud bigtable materialized-views update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `MATERIALIZED_VIEW_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable materialized-views update - update a Bigtable materialized
        view

SYNOPSIS
    gcloud bigtable materialized-views update
        (MATERIALIZED_VIEW : --instance=INSTANCE)
        --deletion-protection=DELETION_PROTECTION [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Bigtable materialized view.

EXAMPLES
    To update a materialized view, run:

        $ gcloud bigtable materialized-views update \
            MATERIALIZED_VIEW_ID --instance=INSTANCE_ID \
            --deletion-protection=true \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Materialized view resource - The materialized view to update. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument materialized_view on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MATERIALIZED_VIEW
          ID of the materialized view or fully qualified identifier for the
          materialized view.

          To set the name attribute:
          + provide the argument materialized_view on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          Bigtable instance for the materialized view.

          To set the instance attribute:
          + provide the argument materialized_view on the command line with a
            fully specified name;
          + provide the argument --instance on the command line.

REQUIRED FLAGS
     --deletion-protection=DELETION_PROTECTION
        Whether the view is protected from deletion.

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

NOTES
    These variants are also available:

        $ gcloud alpha bigtable materialized-views update

        $ gcloud beta bigtable materialized-views update
```

### gcloud beta bigtable materialized-views create

```text
NAME
    gcloud beta bigtable materialized-views create - create a new Bigtable
        materialized view

SYNOPSIS
    gcloud beta bigtable materialized-views create
        (MATERIALIZED_VIEW : --instance=INSTANCE) --query=QUERY [--async]
        [--deletion-protection=DELETION_PROTECTION] [--ignore-warnings]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta bigtable materialized-views delete

```text
NAME
    gcloud beta bigtable materialized-views delete - delete a Bigtable
        materialized view

SYNOPSIS
    gcloud beta bigtable materialized-views delete
        (MATERIALIZED_VIEW : --instance=INSTANCE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta bigtable materialized-views describe

```text
NAME
    gcloud beta bigtable materialized-views describe - describe an existing
        Bigtable materialized view

SYNOPSIS
    gcloud beta bigtable materialized-views describe
        (MATERIALIZED_VIEW : --instance=INSTANCE)
        [--view=VIEW; default="schema"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta bigtable materialized-views list

```text
NAME
    gcloud beta bigtable materialized-views list - list existing Bigtable
        materialized views

SYNOPSIS
    gcloud beta bigtable materialized-views list --instance=INSTANCE
        [--view=VIEW; default="schema"] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta bigtable materialized-views update

```text
NAME
    gcloud beta bigtable materialized-views update - update a Bigtable
        materialized view

SYNOPSIS
    gcloud beta bigtable materialized-views update
        (MATERIALIZED_VIEW : --instance=INSTANCE)
        --deletion-protection=DELETION_PROTECTION [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable materialized-views create

```text
NAME
    gcloud alpha bigtable materialized-views create - create a new Bigtable
        materialized view

SYNOPSIS
    gcloud alpha bigtable materialized-views create
        (MATERIALIZED_VIEW : --instance=INSTANCE) --query=QUERY [--async]
        [--deletion-protection=DELETION_PROTECTION] [--ignore-warnings]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable materialized-views delete

```text
NAME
    gcloud alpha bigtable materialized-views delete - delete a Bigtable
        materialized view

SYNOPSIS
    gcloud alpha bigtable materialized-views delete
        (MATERIALIZED_VIEW : --instance=INSTANCE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable materialized-views describe

```text
NAME
    gcloud alpha bigtable materialized-views describe - describe an existing
        Bigtable materialized view

SYNOPSIS
    gcloud alpha bigtable materialized-views describe
        (MATERIALIZED_VIEW : --instance=INSTANCE)
        [--view=VIEW; default="schema"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable materialized-views list

```text
NAME
    gcloud alpha bigtable materialized-views list - list existing Bigtable
        materialized views

SYNOPSIS
    gcloud alpha bigtable materialized-views list --instance=INSTANCE
        [--view=VIEW; default="schema"] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable materialized-views update

```text
NAME
    gcloud alpha bigtable materialized-views update - update a Bigtable
        materialized view

SYNOPSIS
    gcloud alpha bigtable materialized-views update
        (MATERIALIZED_VIEW : --instance=INSTANCE)
        --deletion-protection=DELETION_PROTECTION [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud bigtable materialized-views create` | `MATERIALIZED_VIEW` | POSITIONAL ARGUMENTS | ID of the materialized view or fully qualified identifier for the materialized view. |
| `gcloud bigtable materialized-views create` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Bigtable instance for the materialized view. |
| `gcloud bigtable materialized-views create` | `--query=QUERY` | REQUIRED FLAGS | The query of the view. |
| `gcloud bigtable materialized-views create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud bigtable materialized-views create` | `--deletion-protection=DELETION_PROTECTION` | OPTIONAL FLAGS | Whether the view is protected from deletion. |
| `gcloud bigtable materialized-views create` | `--ignore-warnings` | OPTIONAL FLAGS | Ignore warnings when creating the materialized view. |
| `gcloud bigtable materialized-views delete` | `MATERIALIZED_VIEW` | POSITIONAL ARGUMENTS | ID of the materialized view or fully qualified identifier for the materialized view. |
| `gcloud bigtable materialized-views delete` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Bigtable instance for the materialized view. |
| `gcloud bigtable materialized-views describe` | `MATERIALIZED_VIEW` | POSITIONAL ARGUMENTS | ID of the materialized view or fully qualified identifier for the materialized view. |
| `gcloud bigtable materialized-views describe` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Bigtable instance for the materialized view. |
| `gcloud bigtable materialized-views describe` | `--view=VIEW` | FLAGS | Specifies what type of information to return about the view. Default: "schema". |
| `gcloud bigtable materialized-views list` | `--instance=INSTANCE` | REQUIRED FLAGS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud bigtable materialized-views list` | `--view=VIEW` | FLAGS | Specifies what type of information to return about the view. Default: "schema". |
| `gcloud bigtable materialized-views list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud bigtable materialized-views list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud bigtable materialized-views list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud bigtable materialized-views list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud bigtable materialized-views list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud bigtable materialized-views update` | `MATERIALIZED_VIEW` | POSITIONAL ARGUMENTS | ID of the materialized view or fully qualified identifier for the materialized view. |
| `gcloud bigtable materialized-views update` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Bigtable instance for the materialized view. |
| `gcloud bigtable materialized-views update` | `--deletion-protection=DELETION_PROTECTION` | REQUIRED FLAGS | Whether the view is protected from deletion. |
| `gcloud bigtable materialized-views update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`, `MATERIALIZED_VIEW_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the help puts the `gcloud bigtable materialized-views create` example on the same line as the sentence before it ("... run:        $ gcloud bigtable materialized-views create ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/materialized-views (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
