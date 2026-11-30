---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/addons
---

# gcloud apihub addons

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apihub addons describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ADDON_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub addons describe - describe an Addon

SYNOPSIS
    gcloud apihub addons describe (ADDON : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an addon

EXAMPLES
    To describe an addon with the ID ADDON_ID, run:

        $ gcloud apihub addons describe ADDON_ID --project=PROJECT_ID \
            --location=us-central1

POSITIONAL ARGUMENTS
     Addon resource - The name of the addon to get. Format:
     projects/{project}/locations/{location}/addons/{addon}. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument addon on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ADDON
          ID of the addon or fully qualified identifier for the addon.

          To set the addon attribute:
          + provide the argument addon on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the addon resource.

          To set the location attribute:
          + provide the argument addon on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub addons describe
```

### gcloud apihub addons list

```text
NAME
    gcloud apihub addons list - list Addons

SYNOPSIS
    gcloud apihub addons list --location=LOCATION [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List addons

EXAMPLES
    To list all addons in project my-project and location us-central1, run:

        $ gcloud apihub addons list --project=my-project \
            --location=us-central1

REQUIRED FLAGS
     Location resource - The parent resource where this addon will be created.
     Format: projects/{project}/locations/{location}. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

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
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub addons list
```

### gcloud apihub addons manage-config

Adapted (not in the official docs): in this help text, the `manage-config` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID_1`, `INSTANCE_ID_2`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub addons manage-config - manage the Config of an Addon

SYNOPSIS
    gcloud apihub addons manage-config (ADDON : --location=LOCATION) [--async]
        [--[no-]all-data-addon-config-enabled
          | --gateway-plugin-addon-config-configs=[apigeeEdgeConfig=APIGEEEDGECONFIG],
          [apigeeOpdkConfig=APIGEEOPDKCONFIG],
          [apigeeXHybridConfig=APIGEEXHYBRIDCONFIG],
          [pluginInstance=PLUGININSTANCE]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Manage the config of an addon

EXAMPLES
    To manage the config of an addon with the ID system-advanced-api-security,
    run:

        $ gcloud apihub addons manage-config system-advanced-api-security \
            --gateway-plugin-addon-config-configs="pluginInstance=projects/PROJECT_ID/locations/us-central1/plugins/system-apigee-x-and-hybrid/instances/INSTANCE_ID_1,apigeeXHybridConfig={environmentFilter={allEnvironments=true}}" \
            --gateway-plugin-addon-config-configs="pluginInstance=projects/PROJECT_ID/locations/us-central1/plugins/system-edge-public-cloud/instances/INSTANCE_ID_2,apigeeEdgeConfig={environmentFilter={environments=['env1']}}" --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     Addon resource - The name of the addon for which the config is to be
     managed. Format: projects/{project}/locations/{location}/addons/{addon}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument addon on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ADDON
          ID of the addon or fully qualified identifier for the addon.

          To set the addon attribute:
          + provide the argument addon on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the addon resource.

          To set the location attribute:
          + provide the argument addon on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     Arguments for the config.

     At most one of these can be specified:

       Configuration for addons which act on all data in the API hub. This is
       used to specify if the addon is enabled for all data in the API hub.

       --[no-]all-data-addon-config-enabled
          If true, the addon is enabled for all data in the API hub. Use
          --all-data-addon-config-enabled to enable and
          --no-all-data-addon-config-enabled to disable.

       Configuration for gateway plugin addons. This is used to specify the
       list of gateway plugin configs for which the addon is enabled.

       --gateway-plugin-addon-config-configs=[apigeeEdgeConfig=APIGEEEDGECONFIG],[apigeeOpdkConfig=APIGEEOPDKCONFIG],[apigeeXHybridConfig=APIGEEXHYBRIDCONFIG],[pluginInstance=PLUGININSTANCE]
          Required, The list of gateway plugin configs for which the addon is
          enabled. Each gateway plugin config should have a unique plugin
          instance.

           apigeeEdgeConfig
              Configuration for Apigee Edge gateways.

               environmentFilter
                  The filter to apply on the resources managed by the gateway
                  plugin instance. If provided this filter applies environment
                  specific filtering.

                   allEnvironments
                      Indicates if this filter should match all environments or
                      only a subset of environments. If set to true, all
                      environments are matched.

                   environments
                      If provided, only environments in this list are matched.
                      This field is ignored if all_environments is true.

           apigeeOpdkConfig
              Configuration for Apigee OPDK gateways.

               environmentFilter
                  The filter to apply on the resources managed by the gateway
                  plugin instance. If provided this filter applies environment
                  specific filtering.

                   allEnvironments
                      Indicates if this filter should match all environments or
                      only a subset of environments. If set to true, all
                      environments are matched.

                   environments
                      If provided, only environments in this list are matched.
                      This field is ignored if all_environments is true.

           apigeeXHybridConfig
              Configuration for Apigee X and Apigee Hybrid gateways.

               environmentFilter
                  The filter to apply on the resources managed by the gateway
                  plugin instance. If provided this filter applies environment
                  specific filtering.

                   allEnvironments
                      Indicates if this filter should match all environments or
                      only a subset of environments. If set to true, all
                      environments are matched.

                   environments
                      If provided, only environments in this list are matched.
                      This field is ignored if all_environments is true.

           pluginInstance
              The name of the gateway plugin instance for which the config is
              to be specified. Format:
              projects/{project}/locations/{location}/plugins/{plugin}/pluginInstances/{plugin_instance}.

          Shorthand Example:

              --gateway-plugin-addon-config-configs=apigeeEdgeConfig={environmentFilter={allEnvironments=boolean,environments=[string]}},apigeeOpdkConfig={environmentFilter={allEnvironments=boolean,environments=[string]}},apigeeXHybridConfig={environmentFilter={allEnvironments=boolean,environments=[string]}},pluginInstance=string --gateway-plugin-addon-config-configs=apigeeEdgeConfig={environmentFilter={allEnvironments=boolean,environments=[string]}},apigeeOpdkConfig={environmentFilter={allEnvironments=boolean,environments=[string]}},apigeeXHybridConfig={environmentFilter={allEnvironments=boolean,environments=[string]}},pluginInstance=string

          JSON Example:

              --gateway-plugin-addon-config-configs='[{"apigeeEdgeConfig": {"environmentFilter": {"allEnvironments": boolean, "environments": ["string"]}}, "apigeeOpdkConfig": {"environmentFilter": {"allEnvironments": boolean, "environments": ["string"]}}, "apigeeXHybridConfig": {"environmentFilter": {"allEnvironments": boolean, "environments": ["string"]}}, "pluginInstance": "string"}]'

          File Example:

              --gateway-plugin-addon-config-configs=path_to_file.(yaml|json)

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub addons manage-config
```

### gcloud alpha apihub addons describe

```text
NAME
    gcloud alpha apihub addons describe - describe an Addon

SYNOPSIS
    gcloud alpha apihub addons describe (ADDON : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub addons list

```text
NAME
    gcloud alpha apihub addons list - list Addons

SYNOPSIS
    gcloud alpha apihub addons list --location=LOCATION [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub addons manage-config

```text
NAME
    gcloud alpha apihub addons manage-config - manage the Config of an Addon

SYNOPSIS
    gcloud alpha apihub addons manage-config (ADDON : --location=LOCATION)
        [--async]
        [--[no-]all-data-addon-config-enabled
          | --gateway-plugin-addon-config-configs=[apigeeEdgeConfig=APIGEEEDGECONFIG],
          [apigeeOpdkConfig=APIGEEOPDKCONFIG],
          [apigeeXHybridConfig=APIGEEXHYBRIDCONFIG],
          [pluginInstance=PLUGININSTANCE]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apihub addons describe` | `ADDON` | POSITIONAL ARGUMENTS | ID of the addon or fully qualified identifier for the addon. |
| `gcloud apihub addons describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the addon resource. |
| `gcloud apihub addons list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud apihub addons list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud apihub addons list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud apihub addons list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud apihub addons list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud apihub addons list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud apihub addons manage-config` | `ADDON` | POSITIONAL ARGUMENTS | ID of the addon or fully qualified identifier for the addon. |
| `gcloud apihub addons manage-config` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the addon resource. |
| `gcloud apihub addons manage-config` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud apihub addons manage-config` | `--[no-]all-data-addon-config-enabled` | FLAGS | If true, the addon is enabled for all data in the API hub. |
| `gcloud apihub addons manage-config` | `--gateway-plugin-addon-config-configs=[apigeeEdgeConfig=APIGEEEDGECONFIG],[apigeeOpdkConfig=APIGEEOPDKCONFIG],[apigeeXHybridConfig=APIGEEXHYBRIDCONFIG],[pluginInstance=PLUGININSTANCE]` | FLAGS | Required, The list of gateway plugin configs for which the addon is enabled. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `manage-config` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID_1`, `INSTANCE_ID_2`), also in their descriptions.
- Corrected from the official docs (the help text above is verbatim): the description of the `pluginInstance` key of `--gateway-plugin-addon-config-configs` gives the format `projects/{project}/locations/{location}/plugins/{plugin}/pluginInstances/{plugin_instance}` (the Discovery description of `GatewayPluginConfig.pluginInstance` has the same text), but plugin instances are named `projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}`: the path pattern of the plugin instance methods in the Discovery document (`apihub.projects.locations.plugins.instances.get` and the others) is `^projects/[^/]+/locations/[^/]+/plugins/[^/]+/instances/[^/]+$`, the resource pattern of `PluginInstance` in google/cloud/apihub/v1/plugin_service.proto at googleapis commit `97f6460` is `projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}`, and the proto comment of `GatewayPluginConfig.plugin_instance` in google/cloud/apihub/v1/addon_service.proto at googleapis commit `0b7370eb7343b2d55212f420624b832955c09594` (retrieved 2026-11-30) gives the same `.../plugins/{plugin}/instances/{instance}` format. The `manage-config` example on this page uses `instances`, as in `gcloud help`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/addons (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
