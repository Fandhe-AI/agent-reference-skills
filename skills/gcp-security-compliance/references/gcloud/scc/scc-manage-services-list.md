---
source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/manage/services/list
---

# gcloud scc manage services list

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud scc manage services list

Adapted (not in the official docs): in this help text, the `gcloud scc manage services list` example adds the arguments that the SYNOPSIS requires (`--folder=FOLDER_ID`), using the first alternative of each required choice (`--folder=FOLDER_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc manage services list - list the details of Security Command
        Center services

SYNOPSIS
    gcloud scc manage services list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the details of Security Command Center services for the specified
    folder, project or organization. Services along with their corresponding
    module information is returned as the response.

EXAMPLES
    To list the Security Center services for organization 123, run:

        $ gcloud scc manage services list --organization=organizations/123

    To list Security Center services for folder 456, run:

        $ gcloud scc manage services list --folder=folders/456

    To list Security Center services for project 789, run:

        $ gcloud scc manage services list --folder=FOLDER_ID --project=projects/789

    You can also specify the parent more generally:

        $ gcloud scc manage services list --parent=organizations/123

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder associated with the Security Center service.

       --organization=ORGANIZATION_ID
          Organization associated with the Security Center service.

       --parent=PARENT
          Parent associated with the Security Center service. Can be one of
          organizations/<id>, projects/<id or name>, folders/<id>

       --project=PROJECT_ID_OR_NUMBER
          Project associated with the Security Center service.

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
    This variant is also available:

        $ gcloud alpha scc manage services list
```

### gcloud alpha scc manage services list

```text
NAME
    gcloud alpha scc manage services list - list the details of Security
        Command Center services

SYNOPSIS
    gcloud alpha scc manage services list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud scc manage services list` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder associated with the Security Center service. |
| `gcloud scc manage services list` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization associated with the Security Center service. |
| `gcloud scc manage services list` | `--parent=PARENT` | REQUIRED FLAGS | Parent associated with the Security Center service. |
| `gcloud scc manage services list` | `--project=PROJECT_ID_OR_NUMBER` | REQUIRED FLAGS | Project associated with the Security Center service. |
| `gcloud scc manage services list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud scc manage services list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud scc manage services list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud scc manage services list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples that give only the command): the example of `gcloud scc manage services list` (added: `--folder=FOLDER_ID`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders. Replace them with your values.
- Adapted from the official docs (required choice): the SYNOPSIS of `gcloud scc manage services list` requires one of 4 alternatives; the example uses the first one listed (`--folder=FOLDER_ID`). The other alternatives and their flags are in the SYNOPSIS and the flags on this page.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/manage/services/list (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
