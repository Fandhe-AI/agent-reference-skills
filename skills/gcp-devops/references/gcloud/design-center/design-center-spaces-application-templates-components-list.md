---
source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/application-templates/components/list
---

# gcloud design-center spaces application-templates components list

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud design-center spaces application-templates components list

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud design-center spaces application-templates components list - list
        components

SYNOPSIS
    gcloud design-center spaces application-templates components list
        (--application-template=APPLICATION_TEMPLATE
          : --location=LOCATION --space=SPACE) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List components in an application template.

EXAMPLES
    To list all components in application template my-app-template, space
    my-space, project my-project and location us-central1, run:

        $ gcloud design-center spaces application-templates components \
            list --application-template=my-app-template --space=my-space \
            --project=my-project --location=us-central1

    Or run:

        $ gcloud design-center spaces application-templates components \
            list \
            --application-template=projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template

    To filter and list components that contain a my-component prefix in the
    display name in application template my-app-template, space my-space,
    project my-project and location us-central1, run:

        $ gcloud design-center spaces application-templates components \
            list --application-template=my-app-template --space=my-space \
            --project=my-project --location=us-central1 \
            --filter="displayName:my-component*"

    To list up to 10 components in application template my-app-template, space
    my-space, project my-project and location us-central1, run:

        $ gcloud design-center spaces application-templates components \
            list --application-template=my-app-template --space=my-space \
            --project=my-project --location=us-central1 --limit=10

    To list components sorted by display name in application template
    my-app-template, space my-space, project my-project and location
    us-central1, run:

        $ gcloud design-center spaces application-templates components \
            list --application-template=my-app-template --space=my-space \
            --project=my-project --location=us-central1 \
            --sort-by=displayName

REQUIRED FLAGS
     ApplicationTemplate resource - The parent resource from which the list of
     components is requested. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --application-template on the command line with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --application-template=APPLICATION_TEMPLATE
          ID of the applicationTemplate or fully qualified identifier for the
          applicationTemplate.

          To set the application-template attribute:
          + provide the argument --application-template on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location id of the applicationTemplate resource.

          To set the location attribute:
          + provide the argument --application-template on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

       --space=SPACE
          The space id of the applicationTemplate resource.

          To set the space attribute:
          + provide the argument --application-template on the command line
            with a fully specified name;
          + provide the argument --space on the command line.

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
    This command uses the designcenter/v1 API. The full documentation for this
    API can be found at: http://cloud.google.com/application-design-center/docs

NOTES
    This variant is also available:

        $ gcloud alpha design-center spaces application-templates \
            components list
```

### gcloud alpha design-center spaces application-templates components list

```text
NAME
    gcloud alpha design-center spaces application-templates components list -
        list components

SYNOPSIS
    gcloud alpha design-center spaces application-templates components list
        (--application-template=APPLICATION_TEMPLATE
          : --location=LOCATION --space=SPACE) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud design-center spaces application-templates components list` | `--application-template=APPLICATION_TEMPLATE` | REQUIRED FLAGS | ID of the applicationTemplate or fully qualified identifier for the applicationTemplate. |
| `gcloud design-center spaces application-templates components list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the applicationTemplate resource. |
| `gcloud design-center spaces application-templates components list` | `--space=SPACE` | REQUIRED FLAGS | The space id of the applicationTemplate resource. |
| `gcloud design-center spaces application-templates components list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud design-center spaces application-templates components list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud design-center spaces application-templates components list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud design-center spaces application-templates components list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud design-center spaces application-templates components list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/application-templates/components/list (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
