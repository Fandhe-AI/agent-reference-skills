---
source: https://docs.cloud.google.com/sdk/gcloud/reference/assured/workloads/violations
---

# gcloud assured workloads violations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud assured workloads violations acknowledge

Adapted (not in the official docs): in this help text, the `acknowledge` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud assured workloads violations acknowledge - acknowledge an existing
        Assured Workloads compliance violation

SYNOPSIS
    gcloud assured workloads violations acknowledge
        (VIOLATION : --location=LOCATION
          --organization=ORGANIZATION --workload=WORKLOAD) --comment=COMMENT
        [--acknowledge-type=ACKNOWLEDGE_TYPE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Acknowledge an existing Assured Workloads compliance violation.

EXAMPLES
    To acknowledge an Assured Workloads Violation in the us-central1 region,
    belonging to an organization with ID 123, with workload ID 456, with
    violation ID 789 and comment as test ack, run:

        $ gcloud assured workloads violations acknowledge \
             organizations/123/locations/us-central1/workloads/456/violations/789 --comment="test ack" \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Violation resource - The Assured Workloads violation resource to
     acknowledge. The arguments in this group can be used to specify the
     attributes of this resource.

     This must be specified.

       VIOLATION
          ID of the violation or fully qualified identifier for the violation.

          To set the violation attribute:
          + provide the argument violation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the violation.

          To set the location attribute:
          + provide the argument violation on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The parent organization for the violation.

          To set the organization attribute:
          + provide the argument violation on the command line with a fully
            specified name;
          + provide the argument --organization on the command line.

       --workload=WORKLOAD
          The workload for the violation.

          To set the workload attribute:
          + provide the argument violation on the command line with a fully
            specified name;
          + provide the argument --workload on the command line.

REQUIRED FLAGS
     --comment=COMMENT
        Business justification used added to acknowledge a violation.

OPTIONAL FLAGS
     --acknowledge-type=ACKNOWLEDGE_TYPE
        the acknowledge type for specified violation, which is one of:
        SINGLE_VIOLATION - to acknowledge specified violation,
        EXISTING_CHILD_RESOURCE_VIOLATIONS - to acknowledge specified org
        policy violation and all associated child resource violations.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha assured workloads violations acknowledge

        $ gcloud beta assured workloads violations acknowledge
```

### gcloud assured workloads violations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud assured workloads violations describe - describe an Assured
        Workloads compliance violation

SYNOPSIS
    gcloud assured workloads violations describe
        (VIOLATION : --location=LOCATION
          --organization=ORGANIZATION --workload=WORKLOAD)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Obtain details about a given compliance violation.

EXAMPLES
    To describe an Assured Workloads Violation in the us-central1 region,
    belonging to an organization with ID 123, with workload ID 456, with
    violation ID 789, run:

        $ gcloud assured workloads violations describe \
            organizations/123/locations/us-central1/workloads/456/violations/789 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Violation resource - The Assured Workloads violation resource to describe.
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       VIOLATION
          ID of the violation or fully qualified identifier for the violation.

          To set the violation attribute:
          + provide the argument violation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the violation.

          To set the location attribute:
          + provide the argument violation on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The parent organization for the violation.

          To set the organization attribute:
          + provide the argument violation on the command line with a fully
            specified name;
          + provide the argument --organization on the command line.

       --workload=WORKLOAD
          The workload for the violation.

          To set the workload attribute:
          + provide the argument violation on the command line with a fully
            specified name;
          + provide the argument --workload on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha assured workloads violations describe

        $ gcloud beta assured workloads violations describe
```

### gcloud assured workloads violations list

```text
NAME
    gcloud assured workloads violations list - list all Assured Workloads
        violations that belong to a assured workloads environment

SYNOPSIS
    gcloud assured workloads violations list --location=LOCATION
        --organization=ORGANIZATION --workload=WORKLOAD [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Violations that belong to the given Assured Workloads environment.

EXAMPLES
    The following example command lists all violations with these properties:

      o belonging to an organization with ID 123
      o belonging to the assured workload with ID w123
      o located in the us-central1 region
      o returning no more than 30 results
      o requesting 10 results at a time from the backend

        $ gcloud assured workloads violations list --organization=123 \
            --location=us-central1 --workload=w123 --limit=30 --page-size=10

REQUIRED FLAGS
     --location=LOCATION
        The location of the Assured Workloads environments. For a current list
        of supported LOCATION values, see Assured Workloads locations
        (https://cloud.google.com/assured-workloads/docs/locations).

     --organization=ORGANIZATION
        The parent organization of the Assured Workloads environments, provided
        as an organization ID.

     --workload=WORKLOAD
        The parent workload of the Assured Workloads violations, provided as
        workload ID.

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

        $ gcloud alpha assured workloads violations list

        $ gcloud beta assured workloads violations list
```

### gcloud beta assured workloads violations acknowledge

```text
NAME
    gcloud beta assured workloads violations acknowledge - acknowledge an
        existing Assured Workloads compliance violation

SYNOPSIS
    gcloud beta assured workloads violations acknowledge
        (VIOLATION : --location=LOCATION
          --organization=ORGANIZATION --workload=WORKLOAD) --comment=COMMENT
        [--acknowledge-type=ACKNOWLEDGE_TYPE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta assured workloads violations describe

```text
NAME
    gcloud beta assured workloads violations describe - describe an Assured
        Workloads compliance violation

SYNOPSIS
    gcloud beta assured workloads violations describe
        (VIOLATION : --location=LOCATION
          --organization=ORGANIZATION --workload=WORKLOAD)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta assured workloads violations list

```text
NAME
    gcloud beta assured workloads violations list - list all Assured Workloads
        violations that belong to a assured workloads environment

SYNOPSIS
    gcloud beta assured workloads violations list --location=LOCATION
        --organization=ORGANIZATION --workload=WORKLOAD [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha assured workloads violations acknowledge

```text
NAME
    gcloud alpha assured workloads violations acknowledge - acknowledge an
        existing Assured Workloads compliance violation

SYNOPSIS
    gcloud alpha assured workloads violations acknowledge
        (VIOLATION : --location=LOCATION
          --organization=ORGANIZATION --workload=WORKLOAD) --comment=COMMENT
        [--acknowledge-type=ACKNOWLEDGE_TYPE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha assured workloads violations describe

```text
NAME
    gcloud alpha assured workloads violations describe - describe an Assured
        Workloads compliance violation

SYNOPSIS
    gcloud alpha assured workloads violations describe
        (VIOLATION : --location=LOCATION
          --organization=ORGANIZATION --workload=WORKLOAD)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha assured workloads violations list

```text
NAME
    gcloud alpha assured workloads violations list - list all Assured Workloads
        violations that belong to a assured workloads environment

SYNOPSIS
    gcloud alpha assured workloads violations list --location=LOCATION
        --organization=ORGANIZATION --workload=WORKLOAD [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud assured workloads violations acknowledge` | `VIOLATION` | POSITIONAL ARGUMENTS | ID of the violation or fully qualified identifier for the violation. |
| `gcloud assured workloads violations acknowledge` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the violation. |
| `gcloud assured workloads violations acknowledge` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The parent organization for the violation. |
| `gcloud assured workloads violations acknowledge` | `--workload=WORKLOAD` | POSITIONAL ARGUMENTS | The workload for the violation. |
| `gcloud assured workloads violations acknowledge` | `--comment=COMMENT` | REQUIRED FLAGS | Business justification used added to acknowledge a violation. |
| `gcloud assured workloads violations acknowledge` | `--acknowledge-type=ACKNOWLEDGE_TYPE` | OPTIONAL FLAGS | the acknowledge type for specified violation, which is one of: SINGLE\_VIOLATION - to acknowledge specified violation, EXISTING\_CHILD\_RESOURCE\_VIOLATIONS - to acknowledge specified org policy violation and all associated child resource violations. |
| `gcloud assured workloads violations describe` | `VIOLATION` | POSITIONAL ARGUMENTS | ID of the violation or fully qualified identifier for the violation. |
| `gcloud assured workloads violations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the violation. |
| `gcloud assured workloads violations describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The parent organization for the violation. |
| `gcloud assured workloads violations describe` | `--workload=WORKLOAD` | POSITIONAL ARGUMENTS | The workload for the violation. |
| `gcloud assured workloads violations list` | `--location=LOCATION` | REQUIRED FLAGS | The location of the Assured Workloads environments. |
| `gcloud assured workloads violations list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The parent organization of the Assured Workloads environments, provided as an organization ID. |
| `gcloud assured workloads violations list` | `--workload=WORKLOAD` | REQUIRED FLAGS | The parent workload of the Assured Workloads violations, provided as workload ID. |
| `gcloud assured workloads violations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud assured workloads violations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud assured workloads violations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud assured workloads violations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud assured workloads violations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `acknowledge` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/assured/workloads/violations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
