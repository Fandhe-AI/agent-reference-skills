---
source: https://docs.cloud.google.com/sdk/gcloud/reference/app/domain-mappings
---

# gcloud app domain-mappings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud app domain-mappings create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app domain-mappings create - creates a domain mapping

SYNOPSIS
    gcloud app domain-mappings create DOMAIN [--certificate-id=CERTIFICATE_ID]
        [--certificate-management=CERTIFICATE_MANAGEMENT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a domain mapping.

EXAMPLES
    To create a new App Engine domain mapping with an automatically managed
    certificate, run:

        $ gcloud app domain-mappings create 'example.com' \
            --project=PROJECT_ID

    Note: managed certificates do not support wildcard domain mappings.

    To create a domain with a manual certificate, run:

        $ gcloud app domain-mappings create '*.example.com' \
          --certificate-management=manual --certificate-id=1234 \
          --project=PROJECT_ID

    To create a domain with no associated certificate, run:

        $ gcloud app domain-mappings create '*.example.com' \
          --certificate-management=manual \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DOMAIN
        A valid domain which may begin with a wildcard, such as: example.com or
        *.example.com

FLAGS
     --certificate-id=CERTIFICATE_ID
        A certificate id to use for this domain. May not be used on a domain
        mapping with automatically managed certificates. Use the gcloud app
        ssl-certificates list to see available certificates for this app.

     --certificate-management=CERTIFICATE_MANAGEMENT
        Type of certificate management. 'automatic' will provision an SSL
        certificate automatically while 'manual' requires the user to provide a
        certificate id to provision. CERTIFICATE_MANAGEMENT must be one of:
        automatic, manual.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha app domain-mappings create

        $ gcloud beta app domain-mappings create
```

### gcloud app domain-mappings delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app domain-mappings delete - deletes a specified domain mapping

SYNOPSIS
    gcloud app domain-mappings delete DOMAIN [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a specified domain mapping.

EXAMPLES
    To delete an App Engine domain mapping, run:

        $ gcloud app domain-mappings delete '*.example.com' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DOMAIN
        A valid domain which may begin with a wildcard, such as: example.com or
        *.example.com

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha app domain-mappings delete

        $ gcloud beta app domain-mappings delete
```

### gcloud app domain-mappings describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app domain-mappings describe - describes a specified domain mapping

SYNOPSIS
    gcloud app domain-mappings describe DOMAIN [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describes a specified domain mapping.

EXAMPLES
    To describe an App Engine domain mapping, run:

        $ gcloud app domain-mappings describe '*.example.com' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DOMAIN
        A valid domain which may begin with a wildcard, such as: example.com or
        *.example.com

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha app domain-mappings describe

        $ gcloud beta app domain-mappings describe
```

### gcloud app domain-mappings list

```text
NAME
    gcloud app domain-mappings list - lists domain mappings

SYNOPSIS
    gcloud app domain-mappings list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists domain mappings.

EXAMPLES
    To list all App Engine domain mappings, run:

        $ gcloud app domain-mappings list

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

        $ gcloud alpha app domain-mappings list

        $ gcloud beta app domain-mappings list
```

### gcloud app domain-mappings update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app domain-mappings update - updates a domain mapping

SYNOPSIS
    gcloud app domain-mappings update DOMAIN
        [--certificate-management=CERTIFICATE_MANAGEMENT]
        [--certificate-id=CERTIFICATE_ID | --no-certificate-id]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates a domain mapping.

EXAMPLES
    To update an App Engine domain mapping, run:

        $ gcloud app domain-mappings update '*.example.com' \
          --certificate-id=1234 \
          --project=PROJECT_ID

    To remove a certificate from a domain:

        $ gcloud app domain-mappings update '*.example.com' \
          --no-certificate-id \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DOMAIN
        A valid domain which may begin with a wildcard, such as: example.com or
        *.example.com

FLAGS
     --certificate-management=CERTIFICATE_MANAGEMENT
        Type of certificate management. 'automatic' will provision an SSL
        certificate automatically while 'manual' requires the user to provide a
        certificate id to provision. CERTIFICATE_MANAGEMENT must be one of:
        automatic, manual.

     At most one of these can be specified:

       --certificate-id=CERTIFICATE_ID
          A certificate id to use for this domain. May not be used on a domain
          mapping with automatically managed certificates. Use the gcloud app
          ssl-certificates list to see available certificates for this app.

       --no-certificate-id
          Do not associate any certificate with this domain.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha app domain-mappings update

        $ gcloud beta app domain-mappings update
```

### gcloud beta app domain-mappings create

```text
NAME
    gcloud beta app domain-mappings create - creates a domain mapping

SYNOPSIS
    gcloud beta app domain-mappings create DOMAIN
        [--certificate-id=CERTIFICATE_ID]
        [--certificate-management=CERTIFICATE_MANAGEMENT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app domain-mappings delete

```text
NAME
    gcloud beta app domain-mappings delete - deletes a specified domain mapping

SYNOPSIS
    gcloud beta app domain-mappings delete DOMAIN [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app domain-mappings describe

```text
NAME
    gcloud beta app domain-mappings describe - describes a specified domain
        mapping

SYNOPSIS
    gcloud beta app domain-mappings describe DOMAIN [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app domain-mappings list

```text
NAME
    gcloud beta app domain-mappings list - lists domain mappings

SYNOPSIS
    gcloud beta app domain-mappings list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app domain-mappings update

```text
NAME
    gcloud beta app domain-mappings update - updates a domain mapping

SYNOPSIS
    gcloud beta app domain-mappings update DOMAIN
        [--certificate-management=CERTIFICATE_MANAGEMENT]
        [--certificate-id=CERTIFICATE_ID | --no-certificate-id]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha app domain-mappings create

```text
NAME
    gcloud alpha app domain-mappings create - creates a domain mapping

SYNOPSIS
    gcloud alpha app domain-mappings create DOMAIN
        [--certificate-id=CERTIFICATE_ID]
        [--certificate-management=CERTIFICATE_MANAGEMENT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha app domain-mappings delete

```text
NAME
    gcloud alpha app domain-mappings delete - deletes a specified domain
        mapping

SYNOPSIS
    gcloud alpha app domain-mappings delete DOMAIN [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha app domain-mappings describe

```text
NAME
    gcloud alpha app domain-mappings describe - describes a specified domain
        mapping

SYNOPSIS
    gcloud alpha app domain-mappings describe DOMAIN [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha app domain-mappings list

```text
NAME
    gcloud alpha app domain-mappings list - lists domain mappings

SYNOPSIS
    gcloud alpha app domain-mappings list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha app domain-mappings update

```text
NAME
    gcloud alpha app domain-mappings update - updates a domain mapping

SYNOPSIS
    gcloud alpha app domain-mappings update DOMAIN
        [--certificate-management=CERTIFICATE_MANAGEMENT]
        [--certificate-id=CERTIFICATE_ID | --no-certificate-id]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud app domain-mappings create` | `DOMAIN` | POSITIONAL ARGUMENTS | A valid domain which may begin with a wildcard, such as: example.com or \*.example.com |
| `gcloud app domain-mappings create` | `--certificate-id=CERTIFICATE_ID` | FLAGS | A certificate id to use for this domain. |
| `gcloud app domain-mappings create` | `--certificate-management=CERTIFICATE_MANAGEMENT` | FLAGS | Type of certificate management. |
| `gcloud app domain-mappings delete` | `DOMAIN` | POSITIONAL ARGUMENTS | A valid domain which may begin with a wildcard, such as: example.com or \*.example.com |
| `gcloud app domain-mappings describe` | `DOMAIN` | POSITIONAL ARGUMENTS | A valid domain which may begin with a wildcard, such as: example.com or \*.example.com |
| `gcloud app domain-mappings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud app domain-mappings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud app domain-mappings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud app domain-mappings list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud app domain-mappings list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud app domain-mappings update` | `DOMAIN` | POSITIONAL ARGUMENTS | A valid domain which may begin with a wildcard, such as: example.com or \*.example.com |
| `gcloud app domain-mappings update` | `--certificate-management=CERTIFICATE_MANAGEMENT` | FLAGS | Type of certificate management. |
| `gcloud app domain-mappings update` | `--certificate-id=CERTIFICATE_ID` | FLAGS | A certificate id to use for this domain. |
| `gcloud app domain-mappings update` | `--no-certificate-id` | FLAGS | Do not associate any certificate with this domain. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/app/domain-mappings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
