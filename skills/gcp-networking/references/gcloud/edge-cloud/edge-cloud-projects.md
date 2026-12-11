---
source: https://docs.cloud.google.com/sdk/gcloud/reference/edge-cloud/projects
---

# gcloud edge-cloud projects

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud edge-cloud projects describe

```text
NAME
    gcloud edge-cloud projects describe - describe a Google Cloud Platform
        project enabled on Google Distributed Cloud zone

SYNOPSIS
    gcloud edge-cloud projects describe
        (ZONAL_PROJECT
          : --location=LOCATION --organization=ORGANIZATION --zone=ZONE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Google Cloud Platform project enabled on Google Distributed
    Cloud Connected zone.

EXAMPLES
    To describe a Google Cloud Platform project sample-project in Google
    Distributed Cloud zone sample-zone in organization sample-org and location
    us-central1, run:

        $ gcloud edge-cloud projects describe sample-project \
            --location=us-central1 --zone=sample-zone \
            --organization=sample-org

POSITIONAL ARGUMENTS
     Zonal Project resource - Google Cloud Platform project enabled on Google
     Distributed Cloud Connected zone. The arguments in this group can be used
     to specify the attributes of this resource.

     This must be specified.

       ZONAL_PROJECT
          ID of the Zonal Project or fully qualified identifier for the Zonal
          Project.

          To set the zonal_project attribute:
          + provide the argument zonal_project on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument zonal_project on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The organization name.

          To set the organization attribute:
          + provide the argument zonal_project on the command line with a
            fully specified name;
          + provide the argument --organization on the command line.

       --zone=ZONE
          The name of the Google Distributed Cloud Edge zone.

          To set the zone attribute:
          + provide the argument zonal_project on the command line with a
            fully specified name;
          + provide the argument --zone on the command line.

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

        $ gcloud alpha edge-cloud projects describe
```

### gcloud edge-cloud projects enable

```text
NAME
    gcloud edge-cloud projects enable - enables a Google Cloud Platform project
        on Google Distributed Cloud zone

SYNOPSIS
    gcloud edge-cloud projects enable ZONAL_PROJECT [--async]
        [--location=LOCATION] [--organization=ORGANIZATION] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Enables a Google Cloud Platform project on Google Distributed Cloud zone.

EXAMPLES
    To enable a Google Cloud Platform project called sample-project in Google
    Distributed Cloud zone sample-zone in organization sample-org and location
    us-central1, run:

        $ gcloud edge-cloud projects enable sample-project \
            --location=us-central1 --zone=sample-zone \
            --organization=sample-org

POSITIONAL ARGUMENTS
     Zonal Project resource - Google Cloud Platform project This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the organization attribute:
      * provide the argument zonal_project on the command line with a fully
        specified name;
      * provide the argument --organization on the command line.

     To set the location attribute:
      * provide the argument zonal_project on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     To set the zone attribute:
      * provide the argument zonal_project on the command line with a fully
        specified name;
      * provide the argument --zone on the command line.

     This must be specified.

       ZONAL_PROJECT
          ID of the Zonal Project or fully qualified identifier for the Zonal
          Project.

          To set the zonal_project attribute:
          + provide the argument zonal_project on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --location=LOCATION
        For resources [location, zonal_project, zone], provides fallback value
        for resource location attribute. When the resource's full URI path is
        not provided, location will fallback to this flag value.

     --organization=ORGANIZATION
        For resources [location, organization, zonal_project, zone], provides
        fallback value for resource organization attribute. When the resource's
        full URI path is not provided, organization will fallback to this flag
        value.

     --zone=ZONE
        For resources [zonal_project, zone], provides fallback value for
        resource zone attribute. When the resource's full URI path is not
        provided, zone will fallback to this flag value.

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

        $ gcloud alpha edge-cloud projects enable
```

### gcloud edge-cloud projects list

```text
NAME
    gcloud edge-cloud projects list - list the Google Cloud Platform projects
        enabled on Google Distributed Cloud zone

SYNOPSIS
    gcloud edge-cloud projects list
        (--zone=ZONE : --location=LOCATION --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the Google Cloud Platform projects enabled on Google Distributed Cloud
    zone.

EXAMPLES
    To list Google Cloud Platform projects enabled on Google Distributed Cloud
    zone sample-zone in organization sample-org and location us-central1, run:

        $ gcloud edge-cloud projects list --location=us-central1 \
            --zone=sample-zone --organization=sample-org

REQUIRED FLAGS
     Zone resource - Google Distributed Cloud zone The arguments in this group
     can be used to specify the attributes of this resource.

     This must be specified.

       --zone=ZONE
          ID of the zone or fully qualified identifier for the zone.

          To set the zone attribute:
          + provide the argument --zone on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument --zone on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The organization name.

          To set the organization attribute:
          + provide the argument --zone on the command line with a fully
            specified name;
          + provide the argument --organization on the command line.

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

        $ gcloud alpha edge-cloud projects list
```

### gcloud alpha edge-cloud projects describe

```text
NAME
    gcloud alpha edge-cloud projects describe - describe a Google Cloud
        Platform project enabled on Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha edge-cloud projects describe
        (ZONAL_PROJECT
          : --location=LOCATION --organization=ORGANIZATION --zone=ZONE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud projects disable

```text
NAME
    gcloud alpha edge-cloud projects disable - disables a Google Cloud Platform
        project on Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha edge-cloud projects disable ZONAL_PROJECT [--async]
        [--location=LOCATION] [--organization=ORGANIZATION] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To disable a Google Cloud Platform project called sample-project in Google
    Distributed Cloud zone sample-zone in organization sample-org and location
    us-central1, run:

        $ gcloud alpha edge-cloud projects disable sample-project \
            --location=us-central1 --zone=sample-zone \
            --organization=sample-org
```

### gcloud alpha edge-cloud projects enable

```text
NAME
    gcloud alpha edge-cloud projects enable - enables a Google Cloud Platform
        project on Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha edge-cloud projects enable ZONAL_PROJECT [--async]
        [--location=LOCATION] [--organization=ORGANIZATION] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud projects list

```text
NAME
    gcloud alpha edge-cloud projects list - list the Google Cloud Platform
        projects enabled on Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha edge-cloud projects list
        (--zone=ZONE : --location=LOCATION --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud edge-cloud projects describe` | `ZONAL_PROJECT` | POSITIONAL ARGUMENTS | ID of the Zonal Project or fully qualified identifier for the Zonal Project. |
| `gcloud edge-cloud projects describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud edge-cloud projects describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization name. |
| `gcloud edge-cloud projects describe` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Distributed Cloud Edge zone. |
| `gcloud edge-cloud projects enable` | `ZONAL_PROJECT` | POSITIONAL ARGUMENTS | ID of the Zonal Project or fully qualified identifier for the Zonal Project. |
| `gcloud edge-cloud projects enable` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud edge-cloud projects enable` | `--location=LOCATION` | FLAGS | For resources \[location, zonal\_project, zone\], provides fallback value for resource location attribute. |
| `gcloud edge-cloud projects enable` | `--organization=ORGANIZATION` | FLAGS | For resources \[location, organization, zonal\_project, zone\], provides fallback value for resource organization attribute. |
| `gcloud edge-cloud projects enable` | `--zone=ZONE` | FLAGS | For resources \[zonal\_project, zone\], provides fallback value for resource zone attribute. |
| `gcloud edge-cloud projects list` | `--zone=ZONE` | REQUIRED FLAGS | ID of the zone or fully qualified identifier for the zone. |
| `gcloud edge-cloud projects list` | `--location=LOCATION` | REQUIRED FLAGS | The location name. |
| `gcloud edge-cloud projects list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The organization name. |
| `gcloud edge-cloud projects list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud edge-cloud projects list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud edge-cloud projects list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud edge-cloud projects list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud edge-cloud projects list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha edge-cloud projects disable` | `ZONAL_PROJECT` | POSITIONAL ARGUMENTS | ID of the Zonal Project or fully qualified identifier for the Zonal Project. |
| `gcloud alpha edge-cloud projects disable` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha edge-cloud projects disable` | `--location=LOCATION` | FLAGS | For resources \[location, zonal\_project, zone\], provides fallback value for resource location attribute. |
| `gcloud alpha edge-cloud projects disable` | `--organization=ORGANIZATION` | FLAGS | For resources \[location, organization, zonal\_project, zone\], provides fallback value for resource organization attribute. |
| `gcloud alpha edge-cloud projects disable` | `--zone=ZONE` | FLAGS | For resources \[zonal\_project, zone\], provides fallback value for resource zone attribute. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/edge-cloud/projects (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
