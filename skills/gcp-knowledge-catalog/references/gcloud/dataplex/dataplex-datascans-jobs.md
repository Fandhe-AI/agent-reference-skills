---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/datascans/jobs
---

# gcloud dataplex datascans jobs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataplex datascans jobs describe

```text
NAME
    gcloud dataplex datascans jobs describe - describe a Dataplex datascan job

SYNOPSIS
    gcloud dataplex datascans jobs describe
        (JOB : --datascan=DATASCAN --location=LOCATION) [--view=VIEW]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Dataplex datascan job.

    Displays all details of a Dataplex job given a valid job ID.

EXAMPLES
    To describe a Dataplex job test-job running a datascan test-datascan in
    location us-central1, run:

        $ gcloud dataplex datascans jobs describe test-job \
            --location=us-central1 --datascan=test-datascan

    To describe the details of Dataplex job test-job running a datascan
    test-datascan in location us-central1, run:

        $ gcloud dataplex datascans jobs describe test-job \
            --location=us-central1 --datascan=test-datascan --view=FULL

POSITIONAL ARGUMENTS
     Job resource - Arguments and flags that define the Dataplex Job running a
     particular Datascan you want to retrieve. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument job on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       JOB
          ID of the job or fully qualified identifier for the job.

          To set the job attribute:
          + provide the argument job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --datascan=DATASCAN
          Datascan ID of the Dataplex datascan resource.

          To set the datascan attribute:
          + provide the argument job on the command line with a fully
            specified name;
          + provide the argument --datascan on the command line.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument job on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

FLAGS
     --view=VIEW
        Displays spec and result data based on the argument value. The default
        view is 'basic'. VIEW must be one of:

         basic
            Does not include spec and result data in response.

         full
            Includes spec and result data in response.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex datascans jobs describe
```

### gcloud dataplex datascans jobs list

```text
NAME
    gcloud dataplex datascans jobs list - list job runs of a Dataplex datascan
        resource

SYNOPSIS
    gcloud dataplex datascans jobs list
        (--datascan=DATASCAN : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Jobs runs of a Datascan under a specific project, location and task.

EXAMPLES
    To list all the Dataplex job runs for a datascan test-datascan in location
    us-central1, run:

        gcloud dataplex datascans jobs list --location=us-central1 --datascan=test-datascan

REQUIRED FLAGS
     Datascan resource - Arguments and flags that define the Dataplex Datascan
     to list the Jobs running the Datascan. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --datascan on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --datascan=DATASCAN
          ID of the datascan or fully qualified identifier for the datascan.

          To set the datascan attribute:
          + provide the argument --datascan on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument --datascan on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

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
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex datascans jobs list
```

### gcloud alpha dataplex datascans jobs describe

```text
NAME
    gcloud alpha dataplex datascans jobs describe - describe a Dataplex
        datascan job

SYNOPSIS
    gcloud alpha dataplex datascans jobs describe
        (JOB : --datascan=DATASCAN --location=LOCATION) [--view=VIEW]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex datascans jobs list

```text
NAME
    gcloud alpha dataplex datascans jobs list - list job runs of a Dataplex
        datascan resource

SYNOPSIS
    gcloud alpha dataplex datascans jobs list
        (--datascan=DATASCAN : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataplex datascans jobs describe` | `JOB` | POSITIONAL ARGUMENTS | ID of the job or fully qualified identifier for the job. |
| `gcloud dataplex datascans jobs describe` | `--datascan=DATASCAN` | POSITIONAL ARGUMENTS | Datascan ID of the Dataplex datascan resource. |
| `gcloud dataplex datascans jobs describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex datascans jobs describe` | `--view=VIEW` | FLAGS | Displays spec and result data based on the argument value. |
| `gcloud dataplex datascans jobs list` | `--datascan=DATASCAN` | REQUIRED FLAGS | ID of the datascan or fully qualified identifier for the datascan. |
| `gcloud dataplex datascans jobs list` | `--location=LOCATION` | REQUIRED FLAGS | Location of the Dataplex resource. |
| `gcloud dataplex datascans jobs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud dataplex datascans jobs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud dataplex datascans jobs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud dataplex datascans jobs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud dataplex datascans jobs list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/datascans/jobs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
