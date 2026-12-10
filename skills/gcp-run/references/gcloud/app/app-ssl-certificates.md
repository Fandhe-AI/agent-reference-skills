---
source: https://docs.cloud.google.com/sdk/gcloud/reference/app/ssl-certificates
---

# gcloud app ssl-certificates

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud app ssl-certificates create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app ssl-certificates create - uploads a new SSL certificate

SYNOPSIS
    gcloud app ssl-certificates create --certificate=LOCAL_FILE_PATH
        --display-name=DISPLAY_NAME --private-key=LOCAL_FILE_PATH
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    The user must be the verified owner of the certificate domain(s). Use the
    gcloud domains command group to manage domain ownership and verification.

EXAMPLES
    To add a new SSL certificate to App Engine, run:

        $ gcloud app ssl-certificates create --display-name='example cert' \
          --certificate='/home/user/me/my_cert.cer' \
          --private-key='/home/user/me/my_key.pfx' \
          --project=PROJECT_ID

REQUIRED FLAGS
     --certificate=LOCAL_FILE_PATH
        The file path for the new certificate to upload. Must be in PEM x.509
        format including the header and footer.

     --display-name=DISPLAY_NAME
        A display name for this certificate.

     --private-key=LOCAL_FILE_PATH
        The file path to a local RSA private key file. The private key must be
        PEM encoded with header and footer and must be 2048 bits or fewer.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha app ssl-certificates create

        $ gcloud beta app ssl-certificates create
```

### gcloud app ssl-certificates delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CERTIFICATE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app ssl-certificates delete - deletes an SSL certificate

SYNOPSIS
    gcloud app ssl-certificates delete ID [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes an SSL certificate.

EXAMPLES
    To delete an App Engine SSL certificate, run:

        $ gcloud app ssl-certificates delete CERTIFICATE_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ID
        The id of the certificate. This identifier is printed upon creation of
        a new certificate. Run gcloud app ssl-certificates list to view
        existing certificates.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha app ssl-certificates delete

        $ gcloud beta app ssl-certificates delete
```

### gcloud app ssl-certificates describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CERTIFICATE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app ssl-certificates describe - describes a specified SSL
        certificate

SYNOPSIS
    gcloud app ssl-certificates describe ID [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describes a specified SSL certificate.

EXAMPLES
    To describe an App Engine SSL certificate, run:

        $ gcloud app ssl-certificates describe CERTIFICATE_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ID
        The id of the certificate. This identifier is printed upon creation of
        a new certificate. Run gcloud app ssl-certificates list to view
        existing certificates.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha app ssl-certificates describe

        $ gcloud beta app ssl-certificates describe
```

### gcloud app ssl-certificates list

```text
NAME
    gcloud app ssl-certificates list - lists the SSL certificates

SYNOPSIS
    gcloud app ssl-certificates list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists the SSL certificates.

EXAMPLES
    To list all App Engine SSL certificates, run:

        $ gcloud app ssl-certificates list

    This will return certificates mapped to domain-mappings for the current app
    as well as all certificates that apply to domains which the current user
    owns.

    To view your owned domains, run gcloud domains list-user-verified.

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

        $ gcloud alpha app ssl-certificates list

        $ gcloud beta app ssl-certificates list
```

### gcloud app ssl-certificates update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CERTIFICATE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app ssl-certificates update - updates an SSL certificate

SYNOPSIS
    gcloud app ssl-certificates update ID [--certificate=LOCAL_FILE_PATH]
        [--display-name=DISPLAY_NAME] [--private-key=LOCAL_FILE_PATH]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates an SSL certificate.

EXAMPLES
    To update an App Engine SSL certificate, run:

        $ gcloud app ssl-certificates update CERTIFICATE_ID \
          --display-name='updated name' \
          --certificate='/home/user/me/new_cert.cer' \
          --private-key='/home/user/me/new_key.pfx' \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ID
        The id of the certificate. This identifier is printed upon creation of
        a new certificate. Run gcloud app ssl-certificates list to view
        existing certificates.

FLAGS
     --certificate=LOCAL_FILE_PATH
        The file path for the new certificate to upload. Must be in PEM x.509
        format including the header and footer.

     --display-name=DISPLAY_NAME
        A display name for this certificate.

     --private-key=LOCAL_FILE_PATH
        The file path to a local RSA private key file. The private key must be
        PEM encoded with header and footer and must be 2048 bits or fewer.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha app ssl-certificates update

        $ gcloud beta app ssl-certificates update
```

### gcloud beta app ssl-certificates create

```text
NAME
    gcloud beta app ssl-certificates create - uploads a new SSL certificate

SYNOPSIS
    gcloud beta app ssl-certificates create --certificate=LOCAL_FILE_PATH
        --display-name=DISPLAY_NAME --private-key=LOCAL_FILE_PATH
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app ssl-certificates delete

```text
NAME
    gcloud beta app ssl-certificates delete - deletes an SSL certificate

SYNOPSIS
    gcloud beta app ssl-certificates delete ID [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app ssl-certificates describe

```text
NAME
    gcloud beta app ssl-certificates describe - describes a specified SSL
        certificate

SYNOPSIS
    gcloud beta app ssl-certificates describe ID [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app ssl-certificates list

```text
NAME
    gcloud beta app ssl-certificates list -

SYNOPSIS
    gcloud beta app ssl-certificates list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta app ssl-certificates update

```text
NAME
    gcloud beta app ssl-certificates update - updates an SSL certificate

SYNOPSIS
    gcloud beta app ssl-certificates update ID [--certificate=LOCAL_FILE_PATH]
        [--display-name=DISPLAY_NAME] [--private-key=LOCAL_FILE_PATH]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha app ssl-certificates create

```text
NAME
    gcloud alpha app ssl-certificates create - uploads a new SSL certificate

SYNOPSIS
    gcloud alpha app ssl-certificates create --certificate=LOCAL_FILE_PATH
        --display-name=DISPLAY_NAME --private-key=LOCAL_FILE_PATH
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha app ssl-certificates delete

```text
NAME
    gcloud alpha app ssl-certificates delete - deletes an SSL certificate

SYNOPSIS
    gcloud alpha app ssl-certificates delete ID [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha app ssl-certificates describe

```text
NAME
    gcloud alpha app ssl-certificates describe - describes a specified SSL
        certificate

SYNOPSIS
    gcloud alpha app ssl-certificates describe ID [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha app ssl-certificates list

```text
NAME
    gcloud alpha app ssl-certificates list -

SYNOPSIS
    gcloud alpha app ssl-certificates list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha app ssl-certificates update

```text
NAME
    gcloud alpha app ssl-certificates update - updates an SSL certificate

SYNOPSIS
    gcloud alpha app ssl-certificates update ID [--certificate=LOCAL_FILE_PATH]
        [--display-name=DISPLAY_NAME] [--private-key=LOCAL_FILE_PATH]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud app ssl-certificates create` | `--certificate=LOCAL_FILE_PATH` | REQUIRED FLAGS | The file path for the new certificate to upload. |
| `gcloud app ssl-certificates create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | A display name for this certificate. |
| `gcloud app ssl-certificates create` | `--private-key=LOCAL_FILE_PATH` | REQUIRED FLAGS | The file path to a local RSA private key file. |
| `gcloud app ssl-certificates delete` | `ID` | POSITIONAL ARGUMENTS | The id of the certificate. |
| `gcloud app ssl-certificates describe` | `ID` | POSITIONAL ARGUMENTS | The id of the certificate. |
| `gcloud app ssl-certificates list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud app ssl-certificates list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud app ssl-certificates list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud app ssl-certificates list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud app ssl-certificates list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud app ssl-certificates update` | `ID` | POSITIONAL ARGUMENTS | The id of the certificate. |
| `gcloud app ssl-certificates update` | `--certificate=LOCAL_FILE_PATH` | FLAGS | The file path for the new certificate to upload. |
| `gcloud app ssl-certificates update` | `--display-name=DISPLAY_NAME` | FLAGS | A display name for this certificate. |
| `gcloud app ssl-certificates update` | `--private-key=LOCAL_FILE_PATH` | FLAGS | The file path to a local RSA private key file. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`CERTIFICATE_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/app/ssl-certificates (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
