---
source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/posture-templates
---

# gcloud scc posture-templates

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud scc posture-templates describe

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc posture-templates describe - describe a Cloud Security Command
        Center posture template

SYNOPSIS
    gcloud scc posture-templates describe
        (POSTURE_TEMPLATE : --location=LOCATION --organization=ORGANIZATION)
        [--revision-id=REVISION_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Cloud Security Command Center (SCC) posture template.

    By default, the latest created revision of the posture template is
    described. Users must provide revision ID to describe a specific revision.

EXAMPLES
    Describe a posture template named
    organizations/123/locations/global/postureTemplates/secure_by_default (i.e.
    a posture in organization 123, location global, with id secure_by_default):

        $ gcloud scc posture-templates describe \
            organizations/123/locations/global/postureTemplates/secure_by_default

    Describe a specific revision v1.0.0 of posture template named
    organizations/123/locations/global/postureTemplates/secure_by_default:

        $ gcloud scc posture-templates describe \
            organizations/123/locations/global/postureTemplates/secure_by_default --revision-id=v1.0.0

POSITIONAL ARGUMENTS
     Posture template resource - Posture template to be described. For example
     organizations/<organizationID>/locations/<location>/postureTemplates/<postureTemplateID>.
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       POSTURE_TEMPLATE
          ID of the posture_template or fully qualified identifier for the
          posture_template.

          To set the posture_template attribute:
          + provide the argument posture_template on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          ID of the location where the resource exists (for example, global).

          To set the location attribute:
          + provide the argument posture_template on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          ID of the organization which is the parent of the resource.

          To set the organization attribute:
          + provide the argument posture_template on the command line with a
            fully specified name;
          + provide the argument --organization on the command line.

FLAGS
     --revision-id=REVISION_ID
        ID of the specific posture template revision to be described. If not
        specified, latest revision is described.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the securityposture/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/security-command-center

NOTES
    This variant is also available:

        $ gcloud alpha scc posture-templates describe
```

### gcloud scc posture-templates list

```text
NAME
    gcloud scc posture-templates list - list the details of the Cloud Security
        Command Center posture templates

SYNOPSIS
    gcloud scc posture-templates list
        ([PARENT] --location=LOCATION --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the details of the Cloud Security Command Center (SCC) posture
    templates for the specified organization.

EXAMPLES
    To list Cloud Security Command Center posture templates for organization
    123 and in the global location, run:

        $ gcloud scc posture-templates list \
            organizations/123/locations/global

        $ gcloud scc posture-templates list --organization=123 \
            --location=global

POSITIONAL ARGUMENTS
     Exactly one of these must be specified:

       [PARENT]
          Parent of Cloud Security Command Center posture templates. Formatted
          as organizations/<organizationID>/locations/<location>.

       Or at least one of these can be specified:

         Specify organization and location using flags.

         --location=LOCATION
            When data residency controls are enabled, this attribute specifies
            the location in which the resource is located and applicable.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --organization=ORGANIZATION
            The organization ID (e.g., 123) that contains the resource.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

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

API REFERENCE
    This command uses the securityposture/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/security-command-center

NOTES
    This variant is also available:

        $ gcloud alpha scc posture-templates list
```

### gcloud alpha scc posture-templates describe

```text
NAME
    gcloud alpha scc posture-templates describe - describe a Cloud Security
        Command Center posture template

SYNOPSIS
    gcloud alpha scc posture-templates describe
        (POSTURE_TEMPLATE : --location=LOCATION --organization=ORGANIZATION)
        [--revision-id=REVISION_ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc posture-templates list

```text
NAME
    gcloud alpha scc posture-templates list - list the details of the Cloud
        Security Command Center posture templates

SYNOPSIS
    gcloud alpha scc posture-templates list
        ([PARENT] --location=LOCATION --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud scc posture-templates describe` | `POSTURE_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the posture\_template or fully qualified identifier for the posture\_template. |
| `gcloud scc posture-templates describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location where the resource exists (for example, global). |
| `gcloud scc posture-templates describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | ID of the organization which is the parent of the resource. |
| `gcloud scc posture-templates describe` | `--revision-id=REVISION_ID` | FLAGS | ID of the specific posture template revision to be described. |
| `gcloud scc posture-templates list` | `[PARENT]` | POSITIONAL ARGUMENTS | Parent of Cloud Security Command Center posture templates. |
| `gcloud scc posture-templates list` | `--location=LOCATION` | POSITIONAL ARGUMENTS | When data residency controls are enabled, this attribute specifies the location in which the resource is located and applicable. |
| `gcloud scc posture-templates list` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization ID (e.g., 123) that contains the resource. |
| `gcloud scc posture-templates list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud scc posture-templates list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud scc posture-templates list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud scc posture-templates list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/posture-templates (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
