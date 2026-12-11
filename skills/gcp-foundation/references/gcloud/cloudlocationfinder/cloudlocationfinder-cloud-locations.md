---
source: https://docs.cloud.google.com/sdk/gcloud/reference/cloudlocationfinder/cloud-locations
---

# gcloud cloudlocationfinder cloud-locations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud cloudlocationfinder cloud-locations describe

Adapted (not in the official docs): in this help text, the `describe` example adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud cloudlocationfinder cloud-locations describe - describe a Cloud
        Location

SYNOPSIS
    gcloud cloudlocationfinder cloud-locations describe
        (CLOUD_LOCATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Cloud Location

EXAMPLES
    To describe the Cloud Location with name "gcp-us-central1", run:

        $ gcloud cloudlocationfinder cloud-locations describe gcp-us-central1 \
            --location=LOCATION

POSITIONAL ARGUMENTS
     CloudLocation resource - Name of the resource. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument cloud_location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CLOUD_LOCATION
          ID of the cloudLocation or fully qualified identifier for the
          cloudLocation.

          To set the cloud_location attribute:
          + provide the argument cloud_location on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the cloudLocation resource.

          To set the location attribute:
          + provide the argument cloud_location on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudlocationfinder/v1 API. The full documentation
    for this API can be found at: https://cloud.google.com/location-finder/docs

NOTES
    This variant is also available:

        $ gcloud alpha cloudlocationfinder cloud-locations describe
```

### gcloud cloudlocationfinder cloud-locations list

```text
NAME
    gcloud cloudlocationfinder cloud-locations list - list cloudLocations

SYNOPSIS
    gcloud cloudlocationfinder cloud-locations list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for listing Cloudlocations.

EXAMPLES
    To list CloudLocations, run:

        $ gcloud cloudlocationfinder cloud-locations list

FLAGS
     Location resource - The resource location. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * location is always global with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * location is always global.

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
    This variant is also available:

        $ gcloud alpha cloudlocationfinder cloud-locations list
```

### gcloud cloudlocationfinder cloud-locations search

```text
NAME
    gcloud cloudlocationfinder cloud-locations search - search cloudLocations

SYNOPSIS
    gcloud cloudlocationfinder cloud-locations search
        --source-cloud-location=SOURCE_CLOUD_LOCATION [--limit=LIMIT]
        [--location=LOCATION] [--page-size=PAGE_SIZE] [--query=QUERY]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Search Cloudlocations.

EXAMPLES
    To search CloudLocations, run:

        $ gcloud cloudlocationfinder cloud-locations search \
          --source-cloud-location=aws-us-east-1 \
          --query=display_name="us-east4"

REQUIRED FLAGS
     Source cloud location resource - The source Cloud location. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --source-cloud-location on the command line with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --source-cloud-location on the command line with
        a fully specified name;
      * provide the argument --location on the command line;
      * location is always global.

     This must be specified.

       --source-cloud-location=SOURCE_CLOUD_LOCATION
          ID of the source_cloud_location or fully qualified identifier for the
          source_cloud_location.

          To set the cloud_location attribute:
          + provide the argument --source-cloud-location on the command line.

OPTIONAL FLAGS
     --limit=LIMIT
        Maximum number of resources to return.

     Location resource - The resource location. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * location is always global with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * location is always global.

     --page-size=PAGE_SIZE
        Maximum number of resources per page.

     --query=QUERY
        Query to use for searching Cloudlocations.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha cloudlocationfinder cloud-locations search
```

### gcloud alpha cloudlocationfinder cloud-locations describe

```text
NAME
    gcloud alpha cloudlocationfinder cloud-locations describe - describe
        cloudLocations

SYNOPSIS
    gcloud alpha cloudlocationfinder cloud-locations describe
        (CLOUD_LOCATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha cloudlocationfinder cloud-locations list

```text
NAME
    gcloud alpha cloudlocationfinder cloud-locations list - list cloudLocations

SYNOPSIS
    gcloud alpha cloudlocationfinder cloud-locations list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha cloudlocationfinder cloud-locations search

```text
NAME
    gcloud alpha cloudlocationfinder cloud-locations search - search
        cloudLocations

SYNOPSIS
    gcloud alpha cloudlocationfinder cloud-locations search
        --source-cloud-location=SOURCE_CLOUD_LOCATION [--limit=LIMIT]
        [--location=LOCATION] [--page-size=PAGE_SIZE] [--query=QUERY]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud cloudlocationfinder cloud-locations describe` | `CLOUD_LOCATION` | POSITIONAL ARGUMENTS | ID of the cloudLocation or fully qualified identifier for the cloudLocation. |
| `gcloud cloudlocationfinder cloud-locations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the cloudLocation resource. |
| `gcloud cloudlocationfinder cloud-locations list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud cloudlocationfinder cloud-locations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud cloudlocationfinder cloud-locations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud cloudlocationfinder cloud-locations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud cloudlocationfinder cloud-locations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud cloudlocationfinder cloud-locations search` | `--source-cloud-location=SOURCE_CLOUD_LOCATION` | REQUIRED FLAGS | ID of the source\_cloud\_location or fully qualified identifier for the source\_cloud\_location. |
| `gcloud cloudlocationfinder cloud-locations search` | `--limit=LIMIT` | OPTIONAL FLAGS | Maximum number of resources to return. |
| `gcloud cloudlocationfinder cloud-locations search` | `--location=LOCATION` | OPTIONAL FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud cloudlocationfinder cloud-locations search` | `--page-size=PAGE_SIZE` | OPTIONAL FLAGS | Maximum number of resources per page. |
| `gcloud cloudlocationfinder cloud-locations search` | `--query=QUERY` | OPTIONAL FLAGS | Query to use for searching Cloudlocations. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--location`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--location=LOCATION` and leave the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/cloudlocationfinder/cloud-locations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
