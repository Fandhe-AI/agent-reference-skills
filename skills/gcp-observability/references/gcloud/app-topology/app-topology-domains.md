---
source: https://docs.cloud.google.com/sdk/gcloud/reference/app-topology/domains
---

# gcloud app-topology domains

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud app-topology domains describe

Adapted (not in the official docs): in this help text, the `describe` example adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app-topology domains describe - describe an App Topology domain

SYNOPSIS
    gcloud app-topology domains describe (DOMAIN : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieves and displays the configuration details and status of an App
    Topology domain.

EXAMPLES
    To describe a domain named SRE in default global location:

        $ gcloud app-topology domains describe SRE \
            --location=LOCATION

    To describe a domain in an explicit location:

        $ gcloud app-topology domains describe SRE --location=global

POSITIONAL ARGUMENTS
     Domain resource - The domain to describe. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument DOMAIN on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DOMAIN
          ID of the domain or fully qualified identifier for the domain.

          To set the domain attribute:
          + provide the argument DOMAIN on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location for the domain. Defaults to "global".

          To set the location attribute:
          + provide the argument DOMAIN on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + App Topology currently supports global location by default.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha app-topology domains describe

        $ gcloud beta app-topology domains describe
```

### gcloud app-topology domains list

```text
NAME
    gcloud app-topology domains list - list App Topology domains

SYNOPSIS
    gcloud app-topology domains list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists all topology domains registered in the specified location (defaults
    to 'global').

EXAMPLES
    To list all App Topology domains in the default global location:

        $ gcloud app-topology domains list

    To list all App Topology domains in a specific location:

        $ gcloud app-topology domains list --location=global

    To list all App Topology domains with their full resource URIs:

        $ gcloud app-topology domains list --uri

FLAGS
     Location resource - The location to list domains for. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * App Topology currently supports global location by default with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * App Topology currently supports global location by default.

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

        $ gcloud alpha app-topology domains list

        $ gcloud beta app-topology domains list
```

### gcloud app-topology domains schema describe

Adapted (not in the official docs): in this help text, the `describe` example adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app-topology domains schema describe - describe the schema for an
        App Topology domain

SYNOPSIS
    gcloud app-topology domains schema describe (DOMAIN : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Displays the node types, edge types, and supported property schemas
    available within the specified topology domain.

EXAMPLES
    To describe the schema for the SRE domain in the default global location:

        $ gcloud app-topology domains schema describe SRE \
            --location=LOCATION

    To describe the schema for a domain in an explicit location:

        $ gcloud app-topology domains schema describe SRE --location=global

POSITIONAL ARGUMENTS
     Domain resource - The domain whose schema to describe. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument DOMAIN on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DOMAIN
          ID of the domain or fully qualified identifier for the domain.

          To set the domain attribute:
          + provide the argument DOMAIN on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location for the domain. Defaults to "global".

          To set the location attribute:
          + provide the argument DOMAIN on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + App Topology currently supports global location by default.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha app-topology domains schema describe

        $ gcloud beta app-topology domains schema describe
```

### gcloud beta app-topology domains describe

```text
NAME
    gcloud beta app-topology domains describe - describe an App Topology domain

SYNOPSIS
    gcloud beta app-topology domains describe (DOMAIN : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app-topology domains list

```text
NAME
    gcloud beta app-topology domains list - list App Topology domains

SYNOPSIS
    gcloud beta app-topology domains list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app-topology domains schema describe

```text
NAME
    gcloud beta app-topology domains schema describe - describe the schema for
        an App Topology domain

SYNOPSIS
    gcloud beta app-topology domains schema describe
        (DOMAIN : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha app-topology domains describe

```text
NAME
    gcloud alpha app-topology domains describe - describe an App Topology
        domain

SYNOPSIS
    gcloud alpha app-topology domains describe (DOMAIN : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha app-topology domains list

```text
NAME
    gcloud alpha app-topology domains list - list App Topology domains

SYNOPSIS
    gcloud alpha app-topology domains list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha app-topology domains schema describe

```text
NAME
    gcloud alpha app-topology domains schema describe - describe the schema for
        an App Topology domain

SYNOPSIS
    gcloud alpha app-topology domains schema describe
        (DOMAIN : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud app-topology domains describe` | `DOMAIN` | POSITIONAL ARGUMENTS | ID of the domain or fully qualified identifier for the domain. |
| `gcloud app-topology domains describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location for the domain. |
| `gcloud app-topology domains list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud app-topology domains list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud app-topology domains list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud app-topology domains list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud app-topology domains list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud app-topology domains list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud app-topology domains schema describe` | `DOMAIN` | POSITIONAL ARGUMENTS | ID of the domain or fully qualified identifier for the domain. |
| `gcloud app-topology domains schema describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location for the domain. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--location`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--location=LOCATION` and leave the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/app-topology/domains (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
