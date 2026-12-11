---
source: https://docs.cloud.google.com/sdk/gcloud/reference/edge-cloud/services
---

# gcloud edge-cloud services

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud edge-cloud services describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cloud services describe - describe a Google Cloud Platform
        service enabled on a Google Distributed Cloud zone

SYNOPSIS
    gcloud edge-cloud services describe (ZONAL_SERVICE : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Google Cloud Platform service enabled on a Google Distributed
    Cloud zone.

EXAMPLES
    To describe a service with id service-id in project PROJECT_ID and
    location us-central1, run:

        $ gcloud edge-cloud services describe service-id \
            --location=us-central1 --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Zonal Service resource - Service ID to describe which is enabled on a
     Google Distributed Cloud zone. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument zonal_service on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ZONAL_SERVICE
          ID of the Zonal Service or fully qualified identifier for the Zonal
          Service.

          To set the zonal_service attribute:
          + provide the argument zonal_service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument zonal_service on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the edgecontainer/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/edge-cloud

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud services describe
```

### gcloud edge-cloud services enable

Adapted (not in the official docs): in this help text, the `enable` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cloud services enable - enables a Google Cloud Platform service
        on a Google Distributed Cloud zone

SYNOPSIS
    gcloud edge-cloud services enable SERVICE_NAME --location=LOCATION
        --zone=ZONE [--async] [--id=ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Enables a Google Cloud Platform service on a Google Distributed Cloud zone.

EXAMPLES
    To enable sample-service service in location us-central1 in sample-project
    project and sample-zone zone, run:

        $ gcloud edge-cloud services enable sample-service \
            --location=us-central1 --project=PROJECT_ID \
            --zone=sample-zone

POSITIONAL ARGUMENTS
     SERVICE_NAME
        Google Cloud Platform service name.

REQUIRED FLAGS
     Location resource - Google Cloud Platform region This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

     --zone=ZONE
        Google Distributed Cloud zone.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --id=ID
        Service ID.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the edgecontainer/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/edge-cloud

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud services enable
```

### gcloud edge-cloud services list

```text
NAME
    gcloud edge-cloud services list - list Google Cloud Platform services
        enabled on a Google Distributed Cloud zone

SYNOPSIS
    gcloud edge-cloud services list --location=LOCATION [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Google Cloud Platform services enabled on a Google Distributed Cloud
    zone.

EXAMPLES
    To list Google Cloud Platform services enabled on a Google Distributed
    Cloud zone, run:

        $ gcloud edge-cloud services list --location=us-central1 \
            --project=sample-project

REQUIRED FLAGS
     Location resource - Google Cloud Platform region This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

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
    This command uses the edgecontainer/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/edge-cloud

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud services list
```

### gcloud alpha edge-cloud services describe

```text
NAME
    gcloud alpha edge-cloud services describe - describe a Google Cloud
        Platform service enabled on a Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha edge-cloud services describe
        (ZONAL_SERVICE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud services disable

Adapted (not in the official docs): in this help text, the `disable` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha edge-cloud services disable - disables a Google Cloud Platform
        service on a Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha edge-cloud services disable
        (ZONAL_SERVICE : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To disable sample-service service in location us-central1 in sample-project
    project, run:

        $ gcloud alpha edge-cloud services disable sample-service \
            --location=us-central1 --project=PROJECT_ID
```

### gcloud alpha edge-cloud services enable

```text
NAME
    gcloud alpha edge-cloud services enable - enables a Google Cloud Platform
        service on a Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha edge-cloud services enable SERVICE_NAME --location=LOCATION
        --zone=ZONE [--async] [--id=ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud services list

```text
NAME
    gcloud alpha edge-cloud services list - list Google Cloud Platform services
        enabled on a Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha edge-cloud services list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud edge-cloud services describe` | `ZONAL_SERVICE` | POSITIONAL ARGUMENTS | ID of the Zonal Service or fully qualified identifier for the Zonal Service. |
| `gcloud edge-cloud services describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud edge-cloud services enable` | `SERVICE_NAME` | POSITIONAL ARGUMENTS | Google Cloud Platform service name. |
| `gcloud edge-cloud services enable` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud edge-cloud services enable` | `--zone=ZONE` | REQUIRED FLAGS | Google Distributed Cloud zone. |
| `gcloud edge-cloud services enable` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud edge-cloud services enable` | `--id=ID` | OPTIONAL FLAGS | Service ID. |
| `gcloud edge-cloud services list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud edge-cloud services list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud edge-cloud services list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud edge-cloud services list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud edge-cloud services list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud edge-cloud services list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha edge-cloud services disable` | `ZONAL_SERVICE` | POSITIONAL ARGUMENTS | ID of the Zonal Service or fully qualified identifier for the Zonal Service. |
| `gcloud alpha edge-cloud services disable` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud alpha edge-cloud services disable` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `disable` / `enable` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/edge-cloud/services (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
