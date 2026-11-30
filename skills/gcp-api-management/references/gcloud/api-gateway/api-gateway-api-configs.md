---
source: https://docs.cloud.google.com/sdk/gcloud/reference/api-gateway/api-configs
---

# gcloud api-gateway api-configs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud api-gateway api-configs create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`API_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud api-gateway api-configs create - add a new config to an API

SYNOPSIS
    gcloud api-gateway api-configs create (API_CONFIG : --api=API)
        (--grpc-files=[FILE,...] | --openapi-spec=[FILE,...]) [--async]
        [--backend-auth-service-account=BACKEND_AUTH_SERVICE_ACCOUNT]
        [--display-name=DISPLAY_NAME] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add a new config to an API.

    NOTE: If the specified API does not exist it will be created.

EXAMPLES
    To create an API config for the API 'API_ID' with an OpenAPI spec, run:

        $ gcloud api-gateway api-configs create my-config --api=API_ID \
            --openapi-spec=path/to/openapi_spec.yaml \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Api config resource - Name for API Config which will be created. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument api_config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument api_config on the command line with a fully
        specified name;
      * Location for API and API Configs. Defaults to global.

     This must be specified.

       API_CONFIG
          ID of the api-config or fully qualified identifier for the
          api-config.

          To set the api-config attribute:
          + provide the argument api_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --api=API
          API ID.

          To set the api attribute:
          + provide the argument api_config on the command line with a fully
            specified name;
          + provide the argument --api on the command line.

REQUIRED FLAGS
     Configuration files for the API.

     Exactly one of these must be specified:

       --grpc-files=[FILE,...]
          Files describing the GRPC service. Google Service Configuration files
          in JSON or YAML formats as well as Proto descriptors should be
          listed.

       --openapi-spec=[FILE,...]
          The OpenAPI specifications containing service configuration
          information, and API specification for the gateway.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --backend-auth-service-account=BACKEND_AUTH_SERVICE_ACCOUNT
        Service account which will be used to sign tokens for backends with
        authentication configured.

     --display-name=DISPLAY_NAME
        Human readable name which can optionally be supplied.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha api-gateway api-configs create

        $ gcloud beta api-gateway api-configs create
```

### gcloud api-gateway api-configs delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`API_CONFIG_ID`, `API_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud api-gateway api-configs delete - deletes a config from an API

SYNOPSIS
    gcloud api-gateway api-configs delete (API_CONFIG : --api=API) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a config from an API.

EXAMPLES
    To delete an API Config 'API_CONFIG_ID' in 'API_ID', run:

        $ gcloud api-gateway api-configs delete API_CONFIG_ID --api=API_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Api config resource - Name for API Config which will be deleted. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument api_config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument api_config on the command line with a fully
        specified name;
      * Location for API and API Configs. Defaults to global.

     This must be specified.

       API_CONFIG
          ID of the api-config or fully qualified identifier for the
          api-config.

          To set the api-config attribute:
          + provide the argument api_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --api=API
          API ID.

          To set the api attribute:
          + provide the argument api_config on the command line with a fully
            specified name;
          + provide the argument --api on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha api-gateway api-configs delete

        $ gcloud beta api-gateway api-configs delete
```

### gcloud api-gateway api-configs describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`API_CONFIG_ID`, `API_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud api-gateway api-configs describe - show details about a specific API
        config

SYNOPSIS
    gcloud api-gateway api-configs describe (API_CONFIG : --api=API)
        [--view=VIEW; default="BASIC"] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about a specific API config.

EXAMPLES
    To show details about an API config, run:

        $ gcloud api-gateway api-configs describe API_CONFIG_ID --api=API_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Api config resource - Name for API Config which will be created. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument api_config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument api_config on the command line with a fully
        specified name;
      * Location for API and API Configs. Defaults to global.

     This must be specified.

       API_CONFIG
          ID of the api-config or fully qualified identifier for the
          api-config.

          To set the api-config attribute:
          + provide the argument api_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --api=API
          API ID.

          To set the api attribute:
          + provide the argument api_config on the command line with a fully
            specified name;
          + provide the argument --api on the command line.

FLAGS
     --view=VIEW; default="BASIC"
        The API Configuration view to return. If 'FULL' is specified, the
        base64 encoded API Configuration's source file conent will be included
        in the response. VIEW must be one of: BASIC, FULL.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha api-gateway api-configs describe

        $ gcloud beta api-gateway api-configs describe
```

### gcloud api-gateway api-configs list

```text
NAME
    gcloud api-gateway api-configs list - list configs for an API

SYNOPSIS
    gcloud api-gateway api-configs list [--api=API] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List configs for an API.

EXAMPLES
    To list all API configs, run:

        $ gcloud api-gateway api-configs list

FLAGS
     Api resource - Name for API which api configs will be listed from. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --api on the command line with a fully specified
        name;
      * Defaults to wildcard for all APIs with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --api on the command line with a fully specified
        name;
      * Defaults to wildcard for all APIs with a fully specified name;
      * Location for API and API Configs. Defaults to global.

     --api=API
        ID of the api or fully qualified identifier for the api.

        To set the api attribute:
        * provide the argument --api on the command line;
        * Defaults to wildcard for all APIs.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha api-gateway api-configs list

        $ gcloud beta api-gateway api-configs list
```

### gcloud api-gateway api-configs update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`API_CONFIG_ID --api=API --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`API_CONFIG_ID`, `API_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud api-gateway api-configs update - update an API Gateway API config

SYNOPSIS
    gcloud api-gateway api-configs update (API_CONFIG : --api=API) [--async]
        [--display-name=DISPLAY_NAME] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an API Gateway API config.

    NOTE: Only the name and labels may be updated on an API config.

EXAMPLES
    To update the display name of an API config, run:

        $ gcloud api-gateway api-configs update API_CONFIG_ID --api=API_ID \
            --display-name="New Display Name" \
            --project=PROJECT_ID

    NOTE: Only the display name and labels attributes are mutable on an API
    config.

POSITIONAL ARGUMENTS
     Api config resource - Name for API Config which will be updated. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument api_config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument api_config on the command line with a fully
        specified name;
      * Location for API and API Configs. Defaults to global.

     This must be specified.

       API_CONFIG
          ID of the api-config or fully qualified identifier for the
          api-config.

          To set the api-config attribute:
          + provide the argument api_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --api=API
          API ID.

          To set the api attribute:
          + provide the argument api_config on the command line with a fully
            specified name;
          + provide the argument --api on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --display-name=DISPLAY_NAME
        Human readable name which can optionally be supplied.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud api-gateway api-configs update API_CONFIG_ID --api=API --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud api-gateway api-configs update API_CONFIG_ID --api=API --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha api-gateway api-configs update

        $ gcloud beta api-gateway api-configs update
```

### gcloud beta api-gateway api-configs create

```text
NAME
    gcloud beta api-gateway api-configs create - add a new config to an API

SYNOPSIS
    gcloud beta api-gateway api-configs create (API_CONFIG : --api=API)
        (--grpc-files=[FILE,...] | --openapi-spec=[FILE,...]) [--async]
        [--backend-auth-service-account=BACKEND_AUTH_SERVICE_ACCOUNT]
        [--display-name=DISPLAY_NAME] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta api-gateway api-configs delete

```text
NAME
    gcloud beta api-gateway api-configs delete - deletes a config from an API

SYNOPSIS
    gcloud beta api-gateway api-configs delete (API_CONFIG : --api=API)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta api-gateway api-configs describe

```text
NAME
    gcloud beta api-gateway api-configs describe - show details about a
        specific API config

SYNOPSIS
    gcloud beta api-gateway api-configs describe (API_CONFIG : --api=API)
        [--view=VIEW; default="BASIC"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta api-gateway api-configs list

```text
NAME
    gcloud beta api-gateway api-configs list - list configs for an API

SYNOPSIS
    gcloud beta api-gateway api-configs list [--api=API] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta api-gateway api-configs update

```text
NAME
    gcloud beta api-gateway api-configs update - update an API Gateway API
        config

SYNOPSIS
    gcloud beta api-gateway api-configs update (API_CONFIG : --api=API)
        [--async] [--display-name=DISPLAY_NAME]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway api-configs create

```text
NAME
    gcloud alpha api-gateway api-configs create - add a new config to an API

SYNOPSIS
    gcloud alpha api-gateway api-configs create (API_CONFIG : --api=API)
        (--grpc-files=[FILE,...] | --openapi-spec=[FILE,...]) [--async]
        [--backend-auth-service-account=BACKEND_AUTH_SERVICE_ACCOUNT]
        [--display-name=DISPLAY_NAME] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway api-configs delete

```text
NAME
    gcloud alpha api-gateway api-configs delete - deletes a config from an API

SYNOPSIS
    gcloud alpha api-gateway api-configs delete (API_CONFIG : --api=API)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway api-configs describe

```text
NAME
    gcloud alpha api-gateway api-configs describe - show details about a
        specific API config

SYNOPSIS
    gcloud alpha api-gateway api-configs describe (API_CONFIG : --api=API)
        [--view=VIEW; default="BASIC"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway api-configs list

```text
NAME
    gcloud alpha api-gateway api-configs list - list configs for an API

SYNOPSIS
    gcloud alpha api-gateway api-configs list [--api=API] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway api-configs update

```text
NAME
    gcloud alpha api-gateway api-configs update - update an API Gateway API
        config

SYNOPSIS
    gcloud alpha api-gateway api-configs update (API_CONFIG : --api=API)
        [--async] [--display-name=DISPLAY_NAME]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud api-gateway api-configs create` | `API_CONFIG` | POSITIONAL ARGUMENTS | ID of the api-config or fully qualified identifier for the api-config. |
| `gcloud api-gateway api-configs create` | `--api=API` | POSITIONAL ARGUMENTS | API ID. |
| `gcloud api-gateway api-configs create` | `--grpc-files=[FILE,...]` | REQUIRED FLAGS | Files describing the GRPC service. |
| `gcloud api-gateway api-configs create` | `--openapi-spec=[FILE,...]` | REQUIRED FLAGS | The OpenAPI specifications containing service configuration information, and API specification for the gateway. |
| `gcloud api-gateway api-configs create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud api-gateway api-configs create` | `--backend-auth-service-account=BACKEND_AUTH_SERVICE_ACCOUNT` | OPTIONAL FLAGS | Service account which will be used to sign tokens for backends with authentication configured. |
| `gcloud api-gateway api-configs create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Human readable name which can optionally be supplied. |
| `gcloud api-gateway api-configs create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud api-gateway api-configs delete` | `API_CONFIG` | POSITIONAL ARGUMENTS | ID of the api-config or fully qualified identifier for the api-config. |
| `gcloud api-gateway api-configs delete` | `--api=API` | POSITIONAL ARGUMENTS | API ID. |
| `gcloud api-gateway api-configs delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud api-gateway api-configs describe` | `API_CONFIG` | POSITIONAL ARGUMENTS | ID of the api-config or fully qualified identifier for the api-config. |
| `gcloud api-gateway api-configs describe` | `--api=API` | POSITIONAL ARGUMENTS | API ID. |
| `gcloud api-gateway api-configs describe` | `--view=VIEW` | FLAGS | The API Configuration view to return. Default: "BASIC". |
| `gcloud api-gateway api-configs list` | `--api=API` | FLAGS | ID of the api or fully qualified identifier for the api. |
| `gcloud api-gateway api-configs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud api-gateway api-configs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud api-gateway api-configs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud api-gateway api-configs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud api-gateway api-configs update` | `API_CONFIG` | POSITIONAL ARGUMENTS | ID of the api-config or fully qualified identifier for the api-config. |
| `gcloud api-gateway api-configs update` | `--api=API` | POSITIONAL ARGUMENTS | API ID. |
| `gcloud api-gateway api-configs update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud api-gateway api-configs update` | `--display-name=DISPLAY_NAME` | FLAGS | Human readable name which can optionally be supplied. |
| `gcloud api-gateway api-configs update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud api-gateway api-configs update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud api-gateway api-configs update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`API_CONFIG_ID`, `API_ID`), also in their descriptions.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud api-gateway api-configs update` (added: `API_CONFIG_ID --api=API --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/api-gateway/api-configs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
