---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apigee/developers
---

# gcloud apigee developers

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apigee developers describe

```text
NAME
    gcloud apigee developers describe - describe an Apigee developer

SYNOPSIS
    gcloud apigee developers describe (DEVELOPER : --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an Apigee developer.

    gcloud apigee developers describe retrieves the developer's details,
    including the developer's name, email address, apps, and other information.

EXAMPLES
    To describe a developer for the active Cloud Platform project whose email
    address is larry@example.com, run:

        $ gcloud apigee developers describe larry@example.com

    To describe that developer in the Apigee organization my-org, formatted as
    a JSON object, run:

        $ gcloud apigee developers describe larry@example.com \
          --organization=my-org --format=json

POSITIONAL ARGUMENTS
     Developer resource - Email address of the developer to be described. To
     get a list of available developers, run gcloud apigee developers list. The
     arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       DEVELOPER
          ID of the developer or fully qualified identifier for the developer.

          To set the developer attribute:
          + provide the argument DEVELOPER on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --organization=ORGANIZATION
          Apigee organization containing the developer. If unspecified, the
          Cloud Platform project's associated organization will be used.

          To set the organization attribute:
          + provide the argument DEVELOPER on the command line with a fully
            specified name;
          + provide the argument --organization on the command line;
          + set the property [project] or provide the argument [--project] on
            the command line, using a Cloud Platform project with an associated
            Apigee organization.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha apigee developers describe

        $ gcloud beta apigee developers describe
```

### gcloud apigee developers list

```text
NAME
    gcloud apigee developers list - list Apigee developers by email address

SYNOPSIS
    gcloud apigee developers list [--organization=ORGANIZATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Apigee developers by email address.

EXAMPLES
    To list all developers for the active Cloud Platform project, run:

        $ gcloud apigee developers list

    To list all developers in an Apigee organization called my-org, formatted
    as JSON objects, run:

        $ gcloud apigee developers list --organization=my-org --format=json

FLAGS
     Organization resource - Apigee organization whose developers should be
     listed. If unspecified, the Cloud Platform project's associated
     organization will be used. This represents a Cloud resource.

     --organization=ORGANIZATION
        ID of the organization or fully qualified identifier for the
        organization.

        To set the organization attribute:
        * provide the argument --organization on the command line;
        * set the property [project] or provide the argument [--project] on
          the command line, using a Cloud Platform project with an associated
          Apigee organization.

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

        $ gcloud alpha apigee developers list

        $ gcloud beta apigee developers list
```

### gcloud beta apigee developers describe

```text
NAME
    gcloud beta apigee developers describe - describe an Apigee developer

SYNOPSIS
    gcloud beta apigee developers describe
        (DEVELOPER : --organization=ORGANIZATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta apigee developers list

```text
NAME
    gcloud beta apigee developers list - list Apigee developers by email
        address

SYNOPSIS
    gcloud beta apigee developers list [--organization=ORGANIZATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee developers describe

```text
NAME
    gcloud alpha apigee developers describe - describe an Apigee developer

SYNOPSIS
    gcloud alpha apigee developers describe
        (DEVELOPER : --organization=ORGANIZATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee developers list

```text
NAME
    gcloud alpha apigee developers list - list Apigee developers by email
        address

SYNOPSIS
    gcloud alpha apigee developers list [--organization=ORGANIZATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apigee developers describe` | `DEVELOPER` | POSITIONAL ARGUMENTS | ID of the developer or fully qualified identifier for the developer. |
| `gcloud apigee developers describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Apigee organization containing the developer. |
| `gcloud apigee developers list` | `--organization=ORGANIZATION` | FLAGS | ID of the organization or fully qualified identifier for the organization. |
| `gcloud apigee developers list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud apigee developers list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud apigee developers list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud apigee developers list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud apigee developers list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apigee/developers (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
