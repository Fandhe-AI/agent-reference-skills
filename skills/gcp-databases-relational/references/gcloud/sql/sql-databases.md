---
source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/databases
---

# gcloud sql databases

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud sql databases create

```text
NAME
    gcloud sql databases create - creates a database for a Cloud SQL instance

SYNOPSIS
    gcloud sql databases create DATABASE --instance=INSTANCE, -i INSTANCE
        [--async] [--charset=CHARSET] [--collation=COLLATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a database for a Cloud SQL instance.

POSITIONAL ARGUMENTS
     DATABASE
        Cloud SQL database name.

REQUIRED FLAGS
     --instance=INSTANCE, -i INSTANCE
        Cloud SQL instance ID.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --charset=CHARSET
        Cloud SQL database charset setting, which specifies the set of symbols
        and encodings used to store the data in your database. Each database
        version may support a different set of charsets.

     --collation=COLLATION
        Cloud SQL database collation setting, which specifies the set of rules
        for comparing characters in a character set. Each database version may
        support a different set of collations. For PostgreSQL database
        versions, this may only be set to the collation of the template
        database.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql databases create

        $ gcloud beta sql databases create
```

### gcloud sql databases delete

```text
NAME
    gcloud sql databases delete - deletes a Cloud SQL database

SYNOPSIS
    gcloud sql databases delete DATABASE --instance=INSTANCE, -i INSTANCE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    For MySQL, also deletes all files in the database directory.

POSITIONAL ARGUMENTS
     DATABASE
        Cloud SQL database name.

REQUIRED FLAGS
     --instance=INSTANCE, -i INSTANCE
        Cloud SQL instance ID.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql databases delete

        $ gcloud beta sql databases delete
```

### gcloud sql databases describe

```text
NAME
    gcloud sql databases describe - displays configuration and metadata about a
        Cloud SQL database

SYNOPSIS
    gcloud sql databases describe DATABASE --instance=INSTANCE, -i INSTANCE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Information such as database name, charset, and collation will be
    displayed.

POSITIONAL ARGUMENTS
     DATABASE
        Cloud SQL database name.

REQUIRED FLAGS
     --instance=INSTANCE, -i INSTANCE
        Cloud SQL instance ID.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql databases describe

        $ gcloud beta sql databases describe
```

### gcloud sql databases list

```text
NAME
    gcloud sql databases list - lists databases for a Cloud SQL instance

SYNOPSIS
    gcloud sql databases list --instance=INSTANCE, -i INSTANCE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists databases for a Cloud SQL instance.

REQUIRED FLAGS
     --instance=INSTANCE, -i INSTANCE
        Cloud SQL instance ID.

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

        $ gcloud alpha sql databases list

        $ gcloud beta sql databases list
```

### gcloud sql databases patch

```text
NAME
    gcloud sql databases patch - patches the settings of a Cloud SQL database

SYNOPSIS
    gcloud sql databases patch DATABASE --instance=INSTANCE, -i INSTANCE
        [--charset=CHARSET] [--collation=COLLATION] [--diff]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Patches the settings of a Cloud SQL database.

POSITIONAL ARGUMENTS
     DATABASE
        Cloud SQL database name.

REQUIRED FLAGS
     --instance=INSTANCE, -i INSTANCE
        Cloud SQL instance ID.

OPTIONAL FLAGS
     --charset=CHARSET
        Cloud SQL database charset setting, which specifies the set of symbols
        and encodings used to store the data in your database. Each database
        version may support a different set of charsets.

     --collation=COLLATION
        Cloud SQL database collation setting, which specifies the set of rules
        for comparing characters in a character set. Each database version may
        support a different set of collations. This flag can't be used with
        PostgreSQL instances.

     --diff
        Show what changed as a result of the patch.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql databases patch

        $ gcloud beta sql databases patch
```

### gcloud beta sql databases create

```text
NAME
    gcloud beta sql databases create - creates a database for a Cloud SQL
        instance

SYNOPSIS
    gcloud beta sql databases create DATABASE --instance=INSTANCE, -i INSTANCE
        [--async] [--charset=CHARSET] [--collation=COLLATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta sql databases delete

```text
NAME
    gcloud beta sql databases delete - deletes a Cloud SQL database

SYNOPSIS
    gcloud beta sql databases delete DATABASE --instance=INSTANCE, -i INSTANCE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta sql databases describe

```text
NAME
    gcloud beta sql databases describe - displays configuration and metadata
        about a Cloud SQL database

SYNOPSIS
    gcloud beta sql databases describe DATABASE --instance=INSTANCE, -i
        INSTANCE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta sql databases list

```text
NAME
    gcloud beta sql databases list - lists databases for a Cloud SQL instance

SYNOPSIS
    gcloud beta sql databases list --instance=INSTANCE, -i INSTANCE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta sql databases patch

```text
NAME
    gcloud beta sql databases patch - patches the settings of a Cloud SQL
        database

SYNOPSIS
    gcloud beta sql databases patch DATABASE --instance=INSTANCE, -i INSTANCE
        [--charset=CHARSET] [--collation=COLLATION] [--diff]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql databases config export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder, and adds `--instance=INSTANCE`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha sql databases config export - export the configuration for a
        Sqladmin database

SYNOPSIS
    gcloud alpha sql databases config export
        ([DATABASE : --instance=INSTANCE] --all) [--path=PATH; default="-"]
        [--resource-format=RESOURCE_FORMAT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a database, run:

        $ gcloud alpha sql databases config export my-database \
            --project=PROJECT_ID \
            --instance=INSTANCE

    To export the configuration for a database to a file, run:

        $ gcloud alpha sql databases config export my-database \
            --path=/path/to/dir/ \
            --project=PROJECT_ID \
            --instance=INSTANCE

    To export the configuration for a database in Terraform HCL format, run:

        $ gcloud alpha sql databases config export my-database \
            --resource-format=terraform \
            --project=PROJECT_ID \
            --instance=INSTANCE

    To export the configurations for all databases within a project, run:

        $ gcloud alpha sql databases config export --all \
            --project=PROJECT_ID
```

### gcloud alpha sql databases create

```text
NAME
    gcloud alpha sql databases create - creates a database for a Cloud SQL
        instance

SYNOPSIS
    gcloud alpha sql databases create DATABASE --instance=INSTANCE, -i INSTANCE
        [--async] [--charset=CHARSET] [--collation=COLLATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql databases delete

```text
NAME
    gcloud alpha sql databases delete - deletes a Cloud SQL database

SYNOPSIS
    gcloud alpha sql databases delete DATABASE --instance=INSTANCE, -i INSTANCE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql databases describe

```text
NAME
    gcloud alpha sql databases describe - displays configuration and metadata
        about a Cloud SQL database

SYNOPSIS
    gcloud alpha sql databases describe DATABASE --instance=INSTANCE, -i
        INSTANCE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql databases list

```text
NAME
    gcloud alpha sql databases list - lists databases for a Cloud SQL instance

SYNOPSIS
    gcloud alpha sql databases list --instance=INSTANCE, -i INSTANCE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql databases patch

```text
NAME
    gcloud alpha sql databases patch - patches the settings of a Cloud SQL
        database

SYNOPSIS
    gcloud alpha sql databases patch DATABASE --instance=INSTANCE, -i INSTANCE
        [--charset=CHARSET] [--collation=COLLATION] [--diff]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud sql databases create` | `DATABASE` | POSITIONAL ARGUMENTS | Cloud SQL database name. |
| `gcloud sql databases create` | `--instance=INSTANCE, -i INSTANCE` | REQUIRED FLAGS | Cloud SQL instance ID. |
| `gcloud sql databases create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud sql databases create` | `--charset=CHARSET` | OPTIONAL FLAGS | Cloud SQL database charset setting, which specifies the set of symbols and encodings used to store the data in your database. |
| `gcloud sql databases create` | `--collation=COLLATION` | OPTIONAL FLAGS | Cloud SQL database collation setting, which specifies the set of rules for comparing characters in a character set. |
| `gcloud sql databases delete` | `DATABASE` | POSITIONAL ARGUMENTS | Cloud SQL database name. |
| `gcloud sql databases delete` | `--instance=INSTANCE, -i INSTANCE` | REQUIRED FLAGS | Cloud SQL instance ID. |
| `gcloud sql databases describe` | `DATABASE` | POSITIONAL ARGUMENTS | Cloud SQL database name. |
| `gcloud sql databases describe` | `--instance=INSTANCE, -i INSTANCE` | REQUIRED FLAGS | Cloud SQL instance ID. |
| `gcloud sql databases list` | `--instance=INSTANCE, -i INSTANCE` | REQUIRED FLAGS | Cloud SQL instance ID. |
| `gcloud sql databases list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud sql databases list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud sql databases list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud sql databases list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud sql databases list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud sql databases patch` | `DATABASE` | POSITIONAL ARGUMENTS | Cloud SQL database name. |
| `gcloud sql databases patch` | `--instance=INSTANCE, -i INSTANCE` | REQUIRED FLAGS | Cloud SQL instance ID. |
| `gcloud sql databases patch` | `--charset=CHARSET` | OPTIONAL FLAGS | Cloud SQL database charset setting, which specifies the set of symbols and encodings used to store the data in your database. |
| `gcloud sql databases patch` | `--collation=COLLATION` | OPTIONAL FLAGS | Cloud SQL database collation setting, which specifies the set of rules for comparing characters in a character set. |
| `gcloud sql databases patch` | `--diff` | OPTIONAL FLAGS | Show what changed as a result of the patch. |
| `gcloud alpha sql databases config export` | `DATABASE` | POSITIONAL ARGUMENTS | ID of the database or fully qualified identifier for the database. |
| `gcloud alpha sql databases config export` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | The instance name. |
| `gcloud alpha sql databases config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha sql databases config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha sql databases config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--instance` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--instance=INSTANCE`.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/databases (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
