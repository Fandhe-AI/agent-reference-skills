---
source: https://docs.cloud.google.com/sdk/gcloud/reference/filestore/operations
---

# gcloud filestore operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud filestore operations cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder, and adds `--zone=ZONE`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud filestore operations cancel - cancel a Filestore operation

SYNOPSIS
    gcloud filestore operations cancel (OPERATION : --zone=ZONE)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Cancels a Filestore operation. The server makes a best effort to cancel the
    operation, but success is not guaranteed. Clients can use the filestore
    operations describe command to check whether the cancellation succeeded or
    not.

EXAMPLES
    To cancel a Filestore operation named ``NAME" in the ``us-central1-c" zone,
    run:

        $ gcloud filestore operations cancel NAME --zone=us-central1-c \
            --project=PROJECT_ID

    To cancel a Filestore operation named ``NAME" in the ``us-central1" region,
    run:

        $ gcloud filestore operations cancel NAME --location=us-central1 \
            --project=PROJECT_ID \
            --zone=ZONE

POSITIONAL ARGUMENTS
     Operation resource - The operation to cancel. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          The zone of the operation.

          To set the zone attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --zone on the command line;
          + provide the argument region on the command line;
          + provide the argument location on the command line;
          + set the property filestore/zone;
          + set the property filestore/region;
          + set the property filestore/location.

FLAGS
     --location=LOCATION
        Location of the Cloud Filestore instance/operation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha filestore operations cancel

        $ gcloud beta filestore operations cancel
```

### gcloud filestore operations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, and adds `--zone=ZONE`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud filestore operations describe - describe a Filestore operation

SYNOPSIS
    gcloud filestore operations describe (OPERATION : --zone=ZONE)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Filestore operation.

EXAMPLES
    The following command shows the details for the Filestore operation named
    NAME in us-central1-c.

        $ gcloud filestore operations describe NAME --location=us-central1-c \
            --project=PROJECT_ID \
            --zone=ZONE

POSITIONAL ARGUMENTS
     Operation resource - The operation to describe. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --zone=ZONE
          The zone of the operation.

          To set the zone attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --zone on the command line;
          + provide the argument region on the command line;
          + provide the argument location on the command line;
          + set the property filestore/zone;
          + set the property filestore/region;
          + set the property filestore/location.

FLAGS
     --location=LOCATION
        Location of the Cloud Filestore instance/operation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha filestore operations describe

        $ gcloud beta filestore operations describe
```

### gcloud filestore operations list

```text
NAME
    gcloud filestore operations list - list all Filestore operations

SYNOPSIS
    gcloud filestore operations list [--location=LOCATION] [--zone=ZONE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Filestore operations.

EXAMPLES
    The following command lists a maximum of five Filestore operations sorted
    alphabetically by name in descending order:

        $ gcloud filestore operations list --limit=5 --sort-by=~name

FLAGS
     --location=LOCATION
        Location of the Cloud Filestore instance/operation.

     Zone resource - The location in which to list operations. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --zone on the command line with a fully
        specified name;
      * uses all locations by default. with a fully specified name;
      * provide the argument region on the command line with a fully
        specified name;
      * provide the argument location on the command line with a fully
        specified name;
      * set the property filestore/zone with a fully specified name;
      * set the property filestore/region with a fully specified name;
      * set the property filestore/location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --zone=ZONE
        ID of the zone or fully qualified identifier for the zone.

        To set the zone attribute:
        * provide the argument --zone on the command line;
        * uses all locations by default.;
        * provide the argument region on the command line;
        * provide the argument location on the command line;
        * set the property filestore/zone;
        * set the property filestore/region;
        * set the property filestore/location.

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

        $ gcloud alpha filestore operations list

        $ gcloud beta filestore operations list
```

### gcloud beta filestore operations cancel

```text
NAME
    gcloud beta filestore operations cancel - cancel a Filestore operation

SYNOPSIS
    gcloud beta filestore operations cancel (OPERATION : --zone=ZONE)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta filestore operations describe

```text
NAME
    gcloud beta filestore operations describe - describe a Filestore operation

SYNOPSIS
    gcloud beta filestore operations describe (OPERATION : --zone=ZONE)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta filestore operations list

```text
NAME
    gcloud beta filestore operations list - list all Filestore operations

SYNOPSIS
    gcloud beta filestore operations list [--location=LOCATION] [--zone=ZONE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha filestore operations cancel

```text
NAME
    gcloud alpha filestore operations cancel - cancel a Filestore operation

SYNOPSIS
    gcloud alpha filestore operations cancel (OPERATION : --zone=ZONE)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha filestore operations describe

```text
NAME
    gcloud alpha filestore operations describe - describe a Filestore operation

SYNOPSIS
    gcloud alpha filestore operations describe (OPERATION : --zone=ZONE)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha filestore operations list

```text
NAME
    gcloud alpha filestore operations list - list all Filestore operations

SYNOPSIS
    gcloud alpha filestore operations list [--location=LOCATION] [--zone=ZONE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud filestore operations cancel` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud filestore operations cancel` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The zone of the operation. |
| `gcloud filestore operations cancel` | `--location=LOCATION` | FLAGS | Location of the Cloud Filestore instance/operation. |
| `gcloud filestore operations describe` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud filestore operations describe` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The zone of the operation. |
| `gcloud filestore operations describe` | `--location=LOCATION` | FLAGS | Location of the Cloud Filestore instance/operation. |
| `gcloud filestore operations list` | `--location=LOCATION` | FLAGS | Location of the Cloud Filestore instance/operation. |
| `gcloud filestore operations list` | `--zone=ZONE` | FLAGS | ID of the zone or fully qualified identifier for the zone. |
| `gcloud filestore operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud filestore operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud filestore operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud filestore operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud filestore operations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--zone` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--zone=ZONE`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--zone` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--zone=ZONE`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/filestore/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
