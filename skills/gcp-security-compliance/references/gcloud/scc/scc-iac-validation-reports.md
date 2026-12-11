---
source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/iac-validation-reports
---

# gcloud scc iac-validation-reports

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud scc iac-validation-reports create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc iac-validation-reports create - create a Cloud Security Command
        Center IaC Validation Report

SYNOPSIS
    gcloud scc iac-validation-reports create PARENT --tf-plan-file=PATH_TO_FILE
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Cloud Security Command Center (SCC) IaC Validation Report. First
    argument is the parent of the IaC defined in the plan file. It is followed
    by path of the terraform plan file in JSON format.

    LRO operation ID is returned as the response of the command.

EXAMPLES
    Create an Iac Validation report on parent
    organizations/123/locations/global:

        $ gcloud scc iac-validation-reports create \
           organizations/123/locations/global --tf-plan-file=planFile.json \
           --project=PROJECT_ID

POSITIONAL ARGUMENTS
     PARENT
        Name of the organization where IaC Validation Report is to be created.
        Format: organizations/<organizationID>/locations/<location>

REQUIRED FLAGS
     --tf-plan-file=PATH_TO_FILE
        Path to a JSON file containing the IaC plan to be validated. Use a full
        or relative path to a local file containing the value of tf_plan_file.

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
    This command uses the securityposture/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/security-command-center

NOTES
    This variant is also available:

        $ gcloud alpha scc iac-validation-reports create
```

### gcloud scc iac-validation-reports describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ORGANIZATION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc iac-validation-reports describe - describe a Cloud Security
        Command Center IaC Validation Report

SYNOPSIS
    gcloud scc iac-validation-reports describe
        (REPORT : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Cloud Security Command Center (SCC) IaC Validation Report. Takes
    the name of the report as an argument.

    Returns IAC Validation Report as response.

EXAMPLES
    Describe an IAC Validation report named
    organizations/123/locations/global/reports/abcef-gh :

        $ gcloud scc iac-validation-reports describe \
            organizations/123/locations/global/reports/abcef-gh \
            --project=PROJECT_ID

        or, run:

        $ gcloud scc iac-validation-reports describe abcef-gh \
            --organization=ORGANIZATION_ID --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Report resource - IAC Validation report to be described. For example
     organizations/123/locations/global/reports/abcef-gh. The arguments in this
     group can be used to specify the attributes of this resource.

     This must be specified.

       REPORT
          ID of the report or fully qualified identifier for the report.

          To set the report attribute:
          + provide the argument report on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          ID of the location where the resource exists (for example, global).

          To set the location attribute:
          + provide the argument report on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          ID of the organization which is the parent of the resource.

          To set the organization attribute:
          + provide the argument report on the command line with a fully
            specified name;
          + provide the argument --organization on the command line.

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

        $ gcloud alpha scc iac-validation-reports describe
```

### gcloud scc iac-validation-reports list

```text
NAME
    gcloud scc iac-validation-reports list - lists all the Cloud Security
        Command Center IaC validation reports for an organization

SYNOPSIS
    gcloud scc iac-validation-reports list
        ([PARENT] --location=LOCATION --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists all the Cloud Security Command Center (SCC) IaC validation reports
    for an organization.

EXAMPLES
    To list Cloud Security Command Center IaC validation reports for
    organization 123 in the global location, run:

        $ gcloud scc iac-validation-reports list \
            organizations/123/locations/global/reports

    Or using flags:

        $ gcloud scc iac-validation-reports list --organization=123 \
            --location=global

POSITIONAL ARGUMENTS
     Exactly one of these must be specified:

       [PARENT]
          Parent of the IaC validation reports or fully qualified identifier
          for the IaC validation reports.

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
    This command uses the securityposture/v1 API. For more information, see
    Security Command Center API.
    (https://cloud.google.com/security-command-center)

NOTES
    This variant is also available:

        $ gcloud alpha scc iac-validation-reports list
```

### gcloud alpha scc iac-validation-reports create

```text
NAME
    gcloud alpha scc iac-validation-reports create - create a Cloud Security
        Command Center IaC Validation Report

SYNOPSIS
    gcloud alpha scc iac-validation-reports create PARENT
        --tf-plan-file=PATH_TO_FILE [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc iac-validation-reports describe

```text
NAME
    gcloud alpha scc iac-validation-reports describe - describe a Cloud
        Security Command Center IaC Validation Report

SYNOPSIS
    gcloud alpha scc iac-validation-reports describe
        (REPORT : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha scc iac-validation-reports list

```text
NAME
    gcloud alpha scc iac-validation-reports list - lists all the Cloud Security
        Command Center IaC validation reports for an organization

SYNOPSIS
    gcloud alpha scc iac-validation-reports list
        ([PARENT] --location=LOCATION --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud scc iac-validation-reports create` | `PARENT` | POSITIONAL ARGUMENTS | Name of the organization where IaC Validation Report is to be created. |
| `gcloud scc iac-validation-reports create` | `--tf-plan-file=PATH_TO_FILE` | REQUIRED FLAGS | Path to a JSON file containing the IaC plan to be validated. |
| `gcloud scc iac-validation-reports create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud scc iac-validation-reports describe` | `REPORT` | POSITIONAL ARGUMENTS | ID of the report or fully qualified identifier for the report. |
| `gcloud scc iac-validation-reports describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location where the resource exists (for example, global). |
| `gcloud scc iac-validation-reports describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | ID of the organization which is the parent of the resource. |
| `gcloud scc iac-validation-reports list` | `[PARENT]` | POSITIONAL ARGUMENTS | Parent of the IaC validation reports or fully qualified identifier for the IaC validation reports. |
| `gcloud scc iac-validation-reports list` | `--location=LOCATION` | POSITIONAL ARGUMENTS | When data residency controls are enabled, this attribute specifies the location in which the resource is located and applicable. |
| `gcloud scc iac-validation-reports list` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization ID (e.g., 123) that contains the resource. |
| `gcloud scc iac-validation-reports list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud scc iac-validation-reports list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud scc iac-validation-reports list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud scc iac-validation-reports list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/iac-validation-reports (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
