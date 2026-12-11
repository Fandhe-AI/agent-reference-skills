---
source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/restore-template-executions
---

# gcloud backup-dr restore-template-executions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud backup-dr restore-template-executions describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESTORE_TEMPLATE_EXECUTION_ID`, `RESTORE_TEMPLATE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr restore-template-executions describe - show details of the
        restore template execution

SYNOPSIS
    gcloud backup-dr restore-template-executions describe
        (RESTORE_TEMPLATE_EXECUTION
          : --location=LOCATION --restore-template=RESTORE_TEMPLATE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show all configuration data associated with the specified restore template
    execution.

EXAMPLES
    To view details for restore template execution RESTORE_TEMPLATE_EXECUTION_ID under restore
    template RESTORE_TEMPLATE_ID in location us-central1, run:

        $ gcloud backup-dr restore-template-executions describe RESTORE_TEMPLATE_EXECUTION_ID \
            --restore-template=RESTORE_TEMPLATE_ID --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Restore template execution resource - Name of the restore template
     execution to describe. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument restore_template_execution on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RESTORE_TEMPLATE_EXECUTION
          ID of the restore_template_execution or fully qualified identifier
          for the restore_template_execution.

          To set the restore_template_execution attribute:
          + provide the argument restore_template_execution on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location ID of the resource.

          To set the location attribute:
          + provide the argument restore_template_execution on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

       --restore-template=RESTORE_TEMPLATE
          The ID of the Restore Template.

          To set the restore-template attribute:
          + provide the argument restore_template_execution on the command
            line with a fully specified name;
          + provide the argument --restore-template on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the backupdr/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/backup-disaster-recovery

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr restore-template-executions describe

        $ gcloud beta backup-dr restore-template-executions describe
```

### gcloud backup-dr restore-template-executions list

```text
NAME
    gcloud backup-dr restore-template-executions list - list Cloud Backup and
        DR restore template executions

SYNOPSIS
    gcloud backup-dr restore-template-executions list
        [--location=LOCATION --restore-template=RESTORE_TEMPLATE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List restore template executions under a specified restore template.

EXAMPLES
    To list restore template executions for restore template my-template in
    location us-central1, run:

        $ gcloud backup-dr restore-template-executions list \
            --restore-template=my-template --location=us-central1

FLAGS
     Restore template resource - Restore template to list executions from. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --restore-template on the command line with a
        fully specified name;
      * default is all restore templates with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        Location ID of the resource.

        To set the location attribute:
        * provide the argument --restore-template on the command line with a
          fully specified name;
        * default is all restore templates with a fully specified name;
        * provide the argument --location on the command line;
        * default is all locations .

     --restore-template=RESTORE_TEMPLATE
        ID of the restore_template or fully qualified identifier for the
        restore_template.

        To set the restore-template attribute:
        * provide the argument --restore-template on the command line;
        * default is all restore templates .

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
    This command uses the backupdr/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/backup-disaster-recovery

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr restore-template-executions list

        $ gcloud beta backup-dr restore-template-executions list
```

### gcloud backup-dr restore-template-executions trigger-restore-cleanup

Adapted (not in the official docs): in this help text, the `trigger-restore-cleanup` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESTORE_TEMPLATE_EXECUTION_ID`, `RESTORE_TEMPLATE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr restore-template-executions trigger-restore-cleanup -
        trigger restore cleanup for a restore template execution

SYNOPSIS
    gcloud backup-dr restore-template-executions trigger-restore-cleanup
        (RESTORE_TEMPLATE_EXECUTION
          : --location=LOCATION --restore-template=RESTORE_TEMPLATE) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Trigger restore cleanup for a restore template execution.

EXAMPLES
    To trigger restore cleanup for execution RESTORE_TEMPLATE_EXECUTION_ID under template RESTORE_TEMPLATE_ID
    in location us-central1, run:

        $ gcloud backup-dr restore-template-executions \
            trigger-restore-cleanup RESTORE_TEMPLATE_EXECUTION_ID --restore-template=RESTORE_TEMPLATE_ID \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Restore Template Execution resource - to trigger restore cleanup for The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument restore_template_execution on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RESTORE_TEMPLATE_EXECUTION
          ID of the Restore Template Execution or fully qualified identifier
          for the Restore Template Execution.

          To set the name attribute:
          + provide the argument restore_template_execution on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Restore Template Execution.

          To set the location attribute:
          + provide the argument restore_template_execution on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

       --restore-template=RESTORE_TEMPLATE
          The ID of the Restore Template.

          To set the restore-template attribute:
          + provide the argument restore_template_execution on the command
            line with a fully specified name;
          + provide the argument --restore-template on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

BRIEF
    Trigger restore cleanup for a restore template execution.

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr restore-template-executions \
            trigger-restore-cleanup

        $ gcloud beta backup-dr restore-template-executions \
            trigger-restore-cleanup
```

### gcloud beta backup-dr restore-template-executions describe

```text
NAME
    gcloud beta backup-dr restore-template-executions describe - show details
        of the restore template execution

SYNOPSIS
    gcloud beta backup-dr restore-template-executions describe
        (RESTORE_TEMPLATE_EXECUTION
          : --location=LOCATION --restore-template=RESTORE_TEMPLATE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr restore-template-executions list

```text
NAME
    gcloud beta backup-dr restore-template-executions list - list Cloud Backup
        and DR restore template executions

SYNOPSIS
    gcloud beta backup-dr restore-template-executions list
        [--location=LOCATION --restore-template=RESTORE_TEMPLATE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr restore-template-executions trigger-restore-cleanup

```text
NAME
    gcloud beta backup-dr restore-template-executions trigger-restore-cleanup -
        trigger restore cleanup for a restore template execution

SYNOPSIS
    gcloud beta backup-dr restore-template-executions trigger-restore-cleanup
        (RESTORE_TEMPLATE_EXECUTION
          : --location=LOCATION --restore-template=RESTORE_TEMPLATE) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr restore-template-executions describe

```text
NAME
    gcloud alpha backup-dr restore-template-executions describe - show details
        of the restore template execution

SYNOPSIS
    gcloud alpha backup-dr restore-template-executions describe
        (RESTORE_TEMPLATE_EXECUTION
          : --location=LOCATION --restore-template=RESTORE_TEMPLATE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr restore-template-executions list

```text
NAME
    gcloud alpha backup-dr restore-template-executions list - list Cloud Backup
        and DR restore template executions

SYNOPSIS
    gcloud alpha backup-dr restore-template-executions list
        [--location=LOCATION --restore-template=RESTORE_TEMPLATE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr restore-template-executions trigger-restore-cleanup

```text
NAME
    gcloud alpha backup-dr restore-template-executions trigger-restore-cleanup
        - trigger restore cleanup for a restore template execution

SYNOPSIS
    gcloud alpha backup-dr restore-template-executions trigger-restore-cleanup
        (RESTORE_TEMPLATE_EXECUTION
          : --location=LOCATION --restore-template=RESTORE_TEMPLATE) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud backup-dr restore-template-executions describe` | `RESTORE_TEMPLATE_EXECUTION` | POSITIONAL ARGUMENTS | ID of the restore\_template\_execution or fully qualified identifier for the restore\_template\_execution. |
| `gcloud backup-dr restore-template-executions describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID of the resource. |
| `gcloud backup-dr restore-template-executions describe` | `--restore-template=RESTORE_TEMPLATE` | POSITIONAL ARGUMENTS | The ID of the Restore Template. |
| `gcloud backup-dr restore-template-executions list` | `--location=LOCATION` | FLAGS | Location ID of the resource. |
| `gcloud backup-dr restore-template-executions list` | `--restore-template=RESTORE_TEMPLATE` | FLAGS | ID of the restore\_template or fully qualified identifier for the restore\_template. |
| `gcloud backup-dr restore-template-executions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud backup-dr restore-template-executions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud backup-dr restore-template-executions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud backup-dr restore-template-executions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud backup-dr restore-template-executions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud backup-dr restore-template-executions trigger-restore-cleanup` | `RESTORE_TEMPLATE_EXECUTION` | POSITIONAL ARGUMENTS | ID of the Restore Template Execution or fully qualified identifier for the Restore Template Execution. |
| `gcloud backup-dr restore-template-executions trigger-restore-cleanup` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Restore Template Execution. |
| `gcloud backup-dr restore-template-executions trigger-restore-cleanup` | `--restore-template=RESTORE_TEMPLATE` | POSITIONAL ARGUMENTS | The ID of the Restore Template. |
| `gcloud backup-dr restore-template-executions trigger-restore-cleanup` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `trigger-restore-cleanup` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`RESTORE_TEMPLATE_EXECUTION_ID`, `RESTORE_TEMPLATE_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/restore-template-executions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
