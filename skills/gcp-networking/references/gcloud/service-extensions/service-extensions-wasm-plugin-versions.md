---
source: https://docs.cloud.google.com/sdk/gcloud/reference/service-extensions/wasm-plugin-versions
---

# gcloud service-extensions wasm-plugin-versions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud service-extensions wasm-plugin-versions create

```text
NAME
    gcloud service-extensions wasm-plugin-versions create - create a
        WasmPluginVersion resource

SYNOPSIS
    gcloud service-extensions wasm-plugin-versions create
        (WASM_PLUGIN_VERSION : --location=LOCATION --wasm-plugin=WASM_PLUGIN)
        --image=IMAGE [--async] [--description=DESCRIPTION]
        [--labels=[KEY=VALUE,...]]
        [--plugin-config=PLUGIN_CONFIG | --plugin-config-file=PATH_TO_FILE
          | --plugin-config-uri=PLUGIN_CONFIG_URI] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new WasmPluginVersion resource.

EXAMPLES
    To create a WasmPluginVersion called my-plugin-version, run:

        $ gcloud service-extensions wasm-plugin-versions create \
            my-plugin-version --wasm-plugin=my-plugin \
            --image=...-docker.pkg.dev/my-project/repository/container:tag

POSITIONAL ARGUMENTS
     WasmPluginVersion resource - The ID of the WasmPluginVersion resource to
     create. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument wasm_plugin_version on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       WASM_PLUGIN_VERSION
          ID of the WasmPluginVersion or fully qualified identifier for the
          WasmPluginVersion.

          To set the wasm_plugin_version attribute:
          + provide the argument wasm_plugin_version on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location ID.

          To set the location attribute:
          + provide the argument wasm_plugin_version on the command line with
            a fully specified name;
          + provide the argument --location on the command line;
          + use global location.

       --wasm-plugin=WASM_PLUGIN
          The ID of the WasmPlugin.

          To set the wasm-plugin attribute:
          + provide the argument wasm_plugin_version on the command line with
            a fully specified name;
          + provide the argument --wasm-plugin on the command line.

REQUIRED FLAGS
     --image=IMAGE
        URI of the image containing the plugin's Wasm module, stored in the
        Artifact Registry.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        A human-readable description of the resource.

     --labels=[KEY=VALUE,...]
        List of KEY=VALUE labels to attach to this resource.

     Configuration for the plugin, provided at runtime by the on_configure
     function (Rust Proxy-Wasm SDK) or the onConfigure method (C++ Proxy-Wasm
     SDK).

     At most one of these can be specified:

       --plugin-config=PLUGIN_CONFIG
          Plugin configuration in the textual format.

       --plugin-config-file=PATH_TO_FILE
          Path to a file containing the plugin configuration. Use a full or
          relative path to a local file containing the value of
          plugin_config_file.

       --plugin-config-uri=PLUGIN_CONFIG_URI
          URI of the image containing the plugin's configuration, stored in the
          Artifact Registry.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha service-extensions wasm-plugin-versions create

        $ gcloud beta service-extensions wasm-plugin-versions create
```

### gcloud service-extensions wasm-plugin-versions delete

```text
NAME
    gcloud service-extensions wasm-plugin-versions delete - delete a
        WasmPluginVersion resource

SYNOPSIS
    gcloud service-extensions wasm-plugin-versions delete
        (WASM_PLUGIN_VERSION : --location=LOCATION --wasm-plugin=WASM_PLUGIN)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a WasmPluginVersion resource.

EXAMPLES
    To delete a WasmPluginVersion called 'my-plugin-version', run:

        $ gcloud service-extensions wasm-plugin-versions delete \
            my-plugin-version

POSITIONAL ARGUMENTS
     WasmPluginVersion resource - The WasmPluginVersion resource to delete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument wasm_plugin_version on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       WASM_PLUGIN_VERSION
          ID of the WasmPluginVersion or fully qualified identifier for the
          WasmPluginVersion.

          To set the wasm_plugin_version attribute:
          + provide the argument wasm_plugin_version on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location ID.

          To set the location attribute:
          + provide the argument wasm_plugin_version on the command line with
            a fully specified name;
          + provide the argument --location on the command line;
          + use global location.

       --wasm-plugin=WASM_PLUGIN
          The ID of the WasmPlugin.

          To set the wasm-plugin attribute:
          + provide the argument wasm_plugin_version on the command line with
            a fully specified name;
          + provide the argument --wasm-plugin on the command line.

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

API REFERENCE
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha service-extensions wasm-plugin-versions delete

        $ gcloud beta service-extensions wasm-plugin-versions delete
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud service-extensions wasm-plugin-versions delete WASM_PLUGIN_VERSION_ID \
    --wasm-plugin=WASM_PLUGIN_ID --project=PROJECT_ID
```

### gcloud service-extensions wasm-plugin-versions describe

```text
NAME
    gcloud service-extensions wasm-plugin-versions describe - show details
        about a WasmPluginVersion resource

SYNOPSIS
    gcloud service-extensions wasm-plugin-versions describe
        (WASM_PLUGIN_VERSION : --location=LOCATION --wasm-plugin=WASM_PLUGIN)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about a WasmPluginVersion resource.

EXAMPLES
    To show details about a WasmPluginVersion, run:

        $ gcloud service-extensions wasm-plugin-versions describe \
            my-plugin-version

POSITIONAL ARGUMENTS
     WasmPluginVersion resource - The WasmPluginVersion resource that you want
     to describe. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument wasm_plugin_version on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       WASM_PLUGIN_VERSION
          ID of the WasmPluginVersion or fully qualified identifier for the
          WasmPluginVersion.

          To set the wasm_plugin_version attribute:
          + provide the argument wasm_plugin_version on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location ID.

          To set the location attribute:
          + provide the argument wasm_plugin_version on the command line with
            a fully specified name;
          + provide the argument --location on the command line;
          + use global location.

       --wasm-plugin=WASM_PLUGIN
          The ID of the WasmPlugin.

          To set the wasm-plugin attribute:
          + provide the argument wasm_plugin_version on the command line with
            a fully specified name;
          + provide the argument --wasm-plugin on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha service-extensions wasm-plugin-versions describe

        $ gcloud beta service-extensions wasm-plugin-versions describe
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud service-extensions wasm-plugin-versions describe WASM_PLUGIN_VERSION_ID \
    --wasm-plugin=WASM_PLUGIN_ID --project=PROJECT_ID
```

### gcloud service-extensions wasm-plugin-versions list

```text
NAME
    gcloud service-extensions wasm-plugin-versions list - list all
        WasmPluginVersion resources for a WasmPlugin

SYNOPSIS
    gcloud service-extensions wasm-plugin-versions list
        (--wasm-plugin=WASM_PLUGIN : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List WasmPluginVersion resources.

EXAMPLES
    To list existing WasmPluginVersion resources, run:

        $ gcloud service-extensions wasm-plugin-versions list \
            --wasm-plugin=WASM_PLUGIN

REQUIRED FLAGS
     WasmPlugin resource - The parent WasmPlugin. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --wasm-plugin on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --wasm-plugin=WASM_PLUGIN
          ID of the WasmPlugin or fully qualified identifier for the
          WasmPlugin.

          To set the wasm-plugin attribute:
          + provide the argument --wasm-plugin on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location ID.

          To set the location attribute:
          + provide the argument --wasm-plugin on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + use global location.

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
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha service-extensions wasm-plugin-versions list

        $ gcloud beta service-extensions wasm-plugin-versions list
```

### gcloud beta service-extensions wasm-plugin-versions create

```text
NAME
    gcloud beta service-extensions wasm-plugin-versions create - create a
        WasmPluginVersion resource

SYNOPSIS
    gcloud beta service-extensions wasm-plugin-versions create
        (WASM_PLUGIN_VERSION : --location=LOCATION --wasm-plugin=WASM_PLUGIN)
        --image=IMAGE [--async] [--description=DESCRIPTION]
        [--labels=[KEY=VALUE,...]]
        [--plugin-config=PLUGIN_CONFIG | --plugin-config-file=PATH_TO_FILE
          | --plugin-config-uri=PLUGIN_CONFIG_URI] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-extensions wasm-plugin-versions delete

```text
NAME
    gcloud beta service-extensions wasm-plugin-versions delete - delete a
        WasmPluginVersion resource

SYNOPSIS
    gcloud beta service-extensions wasm-plugin-versions delete
        (WASM_PLUGIN_VERSION : --location=LOCATION --wasm-plugin=WASM_PLUGIN)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-extensions wasm-plugin-versions describe

```text
NAME
    gcloud beta service-extensions wasm-plugin-versions describe - show details
        about a WasmPluginVersion resource

SYNOPSIS
    gcloud beta service-extensions wasm-plugin-versions describe
        (WASM_PLUGIN_VERSION : --location=LOCATION --wasm-plugin=WASM_PLUGIN)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-extensions wasm-plugin-versions list

```text
NAME
    gcloud beta service-extensions wasm-plugin-versions list - list all
        WasmPluginVersion resources for a WasmPlugin

SYNOPSIS
    gcloud beta service-extensions wasm-plugin-versions list
        (--wasm-plugin=WASM_PLUGIN : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-extensions wasm-plugin-versions create

```text
NAME
    gcloud alpha service-extensions wasm-plugin-versions create - create a
        WasmPluginVersion resource

SYNOPSIS
    gcloud alpha service-extensions wasm-plugin-versions create
        (WASM_PLUGIN_VERSION : --location=LOCATION --wasm-plugin=WASM_PLUGIN)
        --image=IMAGE [--async] [--description=DESCRIPTION]
        [--labels=[KEY=VALUE,...]]
        [--plugin-config=PLUGIN_CONFIG | --plugin-config-file=PATH_TO_FILE
          | --plugin-config-uri=PLUGIN_CONFIG_URI] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-extensions wasm-plugin-versions delete

```text
NAME
    gcloud alpha service-extensions wasm-plugin-versions delete - delete a
        WasmPluginVersion resource

SYNOPSIS
    gcloud alpha service-extensions wasm-plugin-versions delete
        (WASM_PLUGIN_VERSION : --location=LOCATION --wasm-plugin=WASM_PLUGIN)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-extensions wasm-plugin-versions describe

```text
NAME
    gcloud alpha service-extensions wasm-plugin-versions describe - show
        details about a WasmPluginVersion resource

SYNOPSIS
    gcloud alpha service-extensions wasm-plugin-versions describe
        (WASM_PLUGIN_VERSION : --location=LOCATION --wasm-plugin=WASM_PLUGIN)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-extensions wasm-plugin-versions list

```text
NAME
    gcloud alpha service-extensions wasm-plugin-versions list - list all
        WasmPluginVersion resources for a WasmPlugin

SYNOPSIS
    gcloud alpha service-extensions wasm-plugin-versions list
        (--wasm-plugin=WASM_PLUGIN : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud service-extensions wasm-plugin-versions create` | `WASM_PLUGIN_VERSION` | POSITIONAL ARGUMENTS | ID of the WasmPluginVersion or fully qualified identifier for the WasmPluginVersion. |
| `gcloud service-extensions wasm-plugin-versions create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location ID. |
| `gcloud service-extensions wasm-plugin-versions create` | `--wasm-plugin=WASM_PLUGIN` | POSITIONAL ARGUMENTS | The ID of the WasmPlugin. |
| `gcloud service-extensions wasm-plugin-versions create` | `--image=IMAGE` | REQUIRED FLAGS | URI of the image containing the plugin's Wasm module, stored in the Artifact Registry. |
| `gcloud service-extensions wasm-plugin-versions create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud service-extensions wasm-plugin-versions create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A human-readable description of the resource. |
| `gcloud service-extensions wasm-plugin-versions create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of KEY=VALUE labels to attach to this resource. |
| `gcloud service-extensions wasm-plugin-versions create` | `--plugin-config=PLUGIN_CONFIG` | OPTIONAL FLAGS | Plugin configuration in the textual format. |
| `gcloud service-extensions wasm-plugin-versions create` | `--plugin-config-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a file containing the plugin configuration. |
| `gcloud service-extensions wasm-plugin-versions create` | `--plugin-config-uri=PLUGIN_CONFIG_URI` | OPTIONAL FLAGS | URI of the image containing the plugin's configuration, stored in the Artifact Registry. |
| `gcloud service-extensions wasm-plugin-versions delete` | `WASM_PLUGIN_VERSION` | POSITIONAL ARGUMENTS | ID of the WasmPluginVersion or fully qualified identifier for the WasmPluginVersion. |
| `gcloud service-extensions wasm-plugin-versions delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location ID. |
| `gcloud service-extensions wasm-plugin-versions delete` | `--wasm-plugin=WASM_PLUGIN` | POSITIONAL ARGUMENTS | The ID of the WasmPlugin. |
| `gcloud service-extensions wasm-plugin-versions delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud service-extensions wasm-plugin-versions describe` | `WASM_PLUGIN_VERSION` | POSITIONAL ARGUMENTS | ID of the WasmPluginVersion or fully qualified identifier for the WasmPluginVersion. |
| `gcloud service-extensions wasm-plugin-versions describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location ID. |
| `gcloud service-extensions wasm-plugin-versions describe` | `--wasm-plugin=WASM_PLUGIN` | POSITIONAL ARGUMENTS | The ID of the WasmPlugin. |
| `gcloud service-extensions wasm-plugin-versions list` | `--wasm-plugin=WASM_PLUGIN` | REQUIRED FLAGS | ID of the WasmPlugin or fully qualified identifier for the WasmPlugin. |
| `gcloud service-extensions wasm-plugin-versions list` | `--location=LOCATION` | REQUIRED FLAGS | The location ID. |
| `gcloud service-extensions wasm-plugin-versions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud service-extensions wasm-plugin-versions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud service-extensions wasm-plugin-versions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud service-extensions wasm-plugin-versions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud service-extensions wasm-plugin-versions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`WASM_PLUGIN_ID`, `WASM_PLUGIN_VERSION_ID`), also in their descriptions; replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above is verbatim): the `delete` and `describe` example omits `--wasm-plugin`, which the SYNOPSIS requires for the resource (no property sets it); gcloud 593.0.0 fails with "Failed to find attribute [wasm-plugin]" without it, so the runnable form adds `--wasm-plugin=WASM_PLUGIN_ID` (replace it with the plugin that holds the version) and `--project=PROJECT_ID` (the location falls back to `global`: "use global location").
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/service-extensions/wasm-plugin-versions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
