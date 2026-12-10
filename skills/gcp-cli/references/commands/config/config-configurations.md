---
source: https://docs.cloud.google.com/sdk/gcloud/reference/config/configurations
---

# gcloud config configurations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud config configurations activate

Adapted (not in the official docs): in this help text, the `activate` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONFIGURATION_NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud config configurations activate - activates an existing named
        configuration

SYNOPSIS
    gcloud config configurations activate CONFIGURATION_NAME
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Activates an existing named configuration.

    See gcloud topic configurations for an overview of named configurations.

EXAMPLES
    To activate an existing configuration named CONFIGURATION_NAME_ID, run:

        $ gcloud config configurations activate CONFIGURATION_NAME_ID \
            --project=PROJECT_ID

    To list all properties in the activated configuration, run:

        $ gcloud config list --all \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CONFIGURATION_NAME
        Name of the configuration to activate

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha config configurations activate

        $ gcloud beta config configurations activate
```

### gcloud config configurations create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud config configurations create - creates a new named configuration

SYNOPSIS
    gcloud config configurations create CONFIGURATION_NAME [--no-activate]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a new named configuration.

    Except for special cases (NONE), configuration names start with a lower
    case letter and contain only lower case letters a-z, digits 0-9, and
    hyphens '-'.

    See gcloud topic configurations for an overview of named configurations.

EXAMPLES
    To create a new named configuration, run:

        $ gcloud config configurations create my-config \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CONFIGURATION_NAME
        Name of the configuration to create

FLAGS
     --activate
        If true, activate this configuration upon create. Enabled by default,
        use --no-activate to disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha config configurations create

        $ gcloud beta config configurations create
```

### gcloud config configurations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONFIGURATION_NAMES_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud config configurations delete - deletes a named configuration

SYNOPSIS
    gcloud config configurations delete CONFIGURATION_NAMES
        [CONFIGURATION_NAMES ...] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a named configuration. You cannot delete a configuration that is
    active, even when overridden with the --configuration flag. To delete the
    current active configuration, first gcloud config configurations activate
    another one.

    See gcloud topic configurations for an overview of named configurations.

EXAMPLES
    To delete an existing configuration named CONFIGURATION_NAMES_ID, run:

        $ gcloud config configurations delete CONFIGURATION_NAMES_ID \
            --project=PROJECT_ID

    To delete more than one configuration, run:

        $ gcloud config configurations delete CONFIGURATION_NAMES_ID my-config2 \
            --project=PROJECT_ID

    To list existing configurations, run:

        $ gcloud config configurations list \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CONFIGURATION_NAMES [CONFIGURATION_NAMES ...]
        Name of the configuration to delete. Cannot be currently active
        configuration.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha config configurations delete

        $ gcloud beta config configurations delete
```

### gcloud config configurations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONFIGURATION_NAME_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud config configurations describe - describes a named configuration by
        listing its properties

SYNOPSIS
    gcloud config configurations describe CONFIGURATION_NAME [--all]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describes a named configuration by listing its properties.

    See gcloud topic configurations for an overview of named configurations.

EXAMPLES
    To describe an existing configuration named CONFIGURATION_NAME_ID, run:

        $ gcloud config configurations describe CONFIGURATION_NAME_ID \
            --project=PROJECT_ID

    This is similar to:

        $ gcloud config configurations activate my-config \
            --project=PROJECT_ID

        $ gcloud config list \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CONFIGURATION_NAME
        Name of the configuration to describe

FLAGS
     --all
        Include unset properties in output.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha config configurations describe

        $ gcloud beta config configurations describe
```

### gcloud config configurations list

```text
NAME
    gcloud config configurations list - lists existing named configurations

SYNOPSIS
    gcloud config configurations list [--filter=EXPRESSION] [--limit=LIMIT]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists existing named configurations.

    Run $ gcloud topic configurations for an overview of named configurations.

EXAMPLES
    To list all available configurations, run:

        $ gcloud config configurations list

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

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha config configurations list

        $ gcloud beta config configurations list
```

### gcloud config configurations rename

Adapted (not in the official docs): in this help text, the `rename` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONFIGURATION_NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud config configurations rename - renames a named configuration

SYNOPSIS
    gcloud config configurations rename CONFIGURATION_NAME --new-name=NEW_NAME
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Renames a named configuration.

    See gcloud topic configurations for an overview of named configurations.

EXAMPLES
    To rename an existing configuration named CONFIGURATION_NAME_ID, run:

        $ gcloud config configurations rename CONFIGURATION_NAME_ID --new-name=new-config \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CONFIGURATION_NAME
        Name of the configuration to rename

REQUIRED FLAGS
     --new-name=NEW_NAME
        Specifies the new name of the configuration.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha config configurations rename

        $ gcloud beta config configurations rename
```

### gcloud beta config configurations activate

```text
NAME
    gcloud beta config configurations activate - activates an existing named
        configuration

SYNOPSIS
    gcloud beta config configurations activate CONFIGURATION_NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta config configurations create

```text
NAME
    gcloud beta config configurations create - creates a new named
        configuration

SYNOPSIS
    gcloud beta config configurations create CONFIGURATION_NAME [--no-activate]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta config configurations delete

```text
NAME
    gcloud beta config configurations delete - deletes a named configuration

SYNOPSIS
    gcloud beta config configurations delete CONFIGURATION_NAMES
        [CONFIGURATION_NAMES ...] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta config configurations describe

```text
NAME
    gcloud beta config configurations describe - describes a named
        configuration by listing its properties

SYNOPSIS
    gcloud beta config configurations describe CONFIGURATION_NAME [--all]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta config configurations list

```text
NAME
    gcloud beta config configurations list - lists existing named
        configurations

SYNOPSIS
    gcloud beta config configurations list [--filter=EXPRESSION]
        [--limit=LIMIT] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta config configurations rename

```text
NAME
    gcloud beta config configurations rename - renames a named configuration

SYNOPSIS
    gcloud beta config configurations rename CONFIGURATION_NAME
        --new-name=NEW_NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha config configurations activate

```text
NAME
    gcloud alpha config configurations activate - activates an existing named
        configuration

SYNOPSIS
    gcloud alpha config configurations activate CONFIGURATION_NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha config configurations create

```text
NAME
    gcloud alpha config configurations create - creates a new named
        configuration

SYNOPSIS
    gcloud alpha config configurations create CONFIGURATION_NAME
        [--no-activate] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha config configurations delete

```text
NAME
    gcloud alpha config configurations delete - deletes a named configuration

SYNOPSIS
    gcloud alpha config configurations delete CONFIGURATION_NAMES
        [CONFIGURATION_NAMES ...] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha config configurations describe

```text
NAME
    gcloud alpha config configurations describe - describes a named
        configuration by listing its properties

SYNOPSIS
    gcloud alpha config configurations describe CONFIGURATION_NAME [--all]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha config configurations list

```text
NAME
    gcloud alpha config configurations list - lists existing named
        configurations

SYNOPSIS
    gcloud alpha config configurations list [--filter=EXPRESSION]
        [--limit=LIMIT] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha config configurations rename

```text
NAME
    gcloud alpha config configurations rename - renames a named configuration

SYNOPSIS
    gcloud alpha config configurations rename CONFIGURATION_NAME
        --new-name=NEW_NAME [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud config configurations activate` | `CONFIGURATION_NAME` | POSITIONAL ARGUMENTS | Name of the configuration to activate |
| `gcloud config configurations create` | `CONFIGURATION_NAME` | POSITIONAL ARGUMENTS | Name of the configuration to create |
| `gcloud config configurations create` | `--activate` | FLAGS | If true, activate this configuration upon create. |
| `gcloud config configurations delete` | `CONFIGURATION_NAMES [CONFIGURATION_NAMES ...]` | POSITIONAL ARGUMENTS | Name of the configuration to delete. |
| `gcloud config configurations describe` | `CONFIGURATION_NAME` | POSITIONAL ARGUMENTS | Name of the configuration to describe |
| `gcloud config configurations describe` | `--all` | FLAGS | Include unset properties in output. |
| `gcloud config configurations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud config configurations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud config configurations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud config configurations rename` | `CONFIGURATION_NAME` | POSITIONAL ARGUMENTS | Name of the configuration to rename |
| `gcloud config configurations rename` | `--new-name=NEW_NAME` | REQUIRED FLAGS | Specifies the new name of the configuration. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `activate` / `create` / `delete` / `rename` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CONFIGURATION_NAMES_ID`, `CONFIGURATION_NAME_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/config/configurations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
