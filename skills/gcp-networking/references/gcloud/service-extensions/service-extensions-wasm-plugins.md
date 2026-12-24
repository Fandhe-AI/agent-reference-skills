---
source: https://docs.cloud.google.com/sdk/gcloud/reference/service-extensions/wasm-plugins
---

# gcloud service-extensions wasm-plugins

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud service-extensions wasm-plugins create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-extensions wasm-plugins create - create a WasmPlugin
        resource

SYNOPSIS
    gcloud service-extensions wasm-plugins create
        (WASM_PLUGIN : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--log-config=[LOG_CONFIG,...]]
        [--image=IMAGE
          --main-version=MAIN_VERSION --plugin-config=PLUGIN_CONFIG
          | --plugin-config-file=PATH_TO_FILE
          | --plugin-config-uri=PLUGIN_CONFIG_URI]
        [--kms-key-name=KMS_KEY_NAME : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new WasmPlugin resource.

EXAMPLES
    To create a WasmPlugin called my-plugin, together with a new version called
    v1, and set it as main, run:

        $ gcloud service-extensions wasm-plugins create my-plugin \
            --main-version=v1 \
            --image=...-docker.pkg.dev/my-project/repository/container:tag \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     WasmPlugin resource - The ID of the WasmPlugin resource to create. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument wasm_plugin on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       WASM_PLUGIN
          ID of the WasmPlugin or fully qualified identifier for the
          WasmPlugin.

          To set the wasm_plugin attribute:
          + provide the argument wasm_plugin on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location ID.

          To set the location attribute:
          + provide the argument wasm_plugin on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + use global location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        A human-readable description of the resource.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --log-config=[LOG_CONFIG,...]
        Logging options for the activity performed by this plugin. The
        following options can be set:
        * enable: whether to enable logging. If log-config flag is set,
          enable option is required.

        * sample-rate: configures the sampling rate of activity logs, where
          1.0 means all logged activity is reported and 0.0 means no activity
          is reported. The default value is 1.0, and the value of the field
          must be in range 0 to 1 (inclusive).

        * min-log-level: specifies the lowest level of the logs that should
          be exported to Cloud Logging. The default value is INFO.

        Example usage:
        --log-config=enable=True,sample-rate=0.5,min-log-level=INFO
        --log_config=enable=False

     --image=IMAGE
        URI of the container image containing the plugin's Wasm module, stored
        in the Artifact Registry.

     --main-version=MAIN_VERSION
        ID of the WasmPluginVersion resource that will be created for that
        WasmPlugin and that will be set as the current main version.

     Configuration for the plugin, provided at runtime by the on_configure
     function (Rust Proxy-Wasm SDK) or the onConfigure method (C++ Proxy-Wasm
     SDK).

     At most one of these can be specified:

       --plugin-config=PLUGIN_CONFIG
          Plugin runtime configuration in the textual format.

       --plugin-config-file=PATH_TO_FILE
          Path to a local file containing the plugin runtime configuration.

          Use a full or relative path to a local file containing the value of
          plugin_config_file.

       --plugin-config-uri=PLUGIN_CONFIG_URI
          URI of the container image containing the plugin's runtime
          configuration, stored in the Artifact Registry.

     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the WasmPlugin. The 'Network Actions Service Agent'
     service account must hold permission 'Cloud KMS CryptoKey
     Encrypter/Decrypter'. The arguments in this group can be used to specify
     the attributes of this resource.

     --kms-key-name=KMS_KEY_NAME
        ID of the key or fully qualified identifier for the key.

        To set the kms-key attribute:
        * provide the argument --kms-key-name on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --kms-keyring=KMS_KEYRING
        The KMS keyring of the key.

        To set the kms-keyring attribute:
        * provide the argument --kms-key-name on the command line with a
          fully specified name;
        * provide the argument --kms-keyring on the command line.

     --kms-location=KMS_LOCATION
        The Google Cloud location for the key.

        To set the kms-location attribute:
        * provide the argument --kms-key-name on the command line with a
          fully specified name;
        * provide the argument --kms-location on the command line.

     --kms-project=KMS_PROJECT
        The Google Cloud project for the key.

        To set the kms-project attribute:
        * provide the argument --kms-key-name on the command line with a
          fully specified name;
        * provide the argument --kms-project on the command line;
        * set the property core/project.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha service-extensions wasm-plugins create

        $ gcloud beta service-extensions wasm-plugins create
```

### gcloud service-extensions wasm-plugins delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`WASM_PLUGIN_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-extensions wasm-plugins delete - delete a WasmPlugin
        resource

SYNOPSIS
    gcloud service-extensions wasm-plugins delete
        (WASM_PLUGIN : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a WasmPlugin resource.

    Please note that all WasmPluginVersions associated with the WasmPlugin will
    also be deleted.

EXAMPLES
    To delete a WasmPlugin called WASM_PLUGIN_ID, run:

        $ gcloud service-extensions wasm-plugins delete WASM_PLUGIN_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     WasmPlugin resource - The WasmPlugin resource to delete. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument wasm_plugin on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       WASM_PLUGIN
          ID of the WasmPlugin or fully qualified identifier for the
          WasmPlugin.

          To set the wasm_plugin attribute:
          + provide the argument wasm_plugin on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location ID.

          To set the location attribute:
          + provide the argument wasm_plugin on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + use global location.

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

        $ gcloud alpha service-extensions wasm-plugins delete

        $ gcloud beta service-extensions wasm-plugins delete
```

### gcloud service-extensions wasm-plugins describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`WASM_PLUGIN_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-extensions wasm-plugins describe - show details about a
        WasmPlugin resource

SYNOPSIS
    gcloud service-extensions wasm-plugins describe
        (WASM_PLUGIN : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about a WasmPlugin resource.

EXAMPLES
    To show details about a WasmPlugin, run:

        $ gcloud service-extensions wasm-plugins describe WASM_PLUGIN_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     WasmPlugin resource - The WasmPlugin resource that you want to describe.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument wasm_plugin on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       WASM_PLUGIN
          ID of the WasmPlugin or fully qualified identifier for the
          WasmPlugin.

          To set the wasm_plugin attribute:
          + provide the argument wasm_plugin on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location ID.

          To set the location attribute:
          + provide the argument wasm_plugin on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + use global location.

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

        $ gcloud alpha service-extensions wasm-plugins describe

        $ gcloud beta service-extensions wasm-plugins describe
```

### gcloud service-extensions wasm-plugins list

```text
NAME
    gcloud service-extensions wasm-plugins list - list all WasmPlugin resources

SYNOPSIS
    gcloud service-extensions wasm-plugins list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List WasmPlugin resources.

EXAMPLES
    To list existing WasmPlugin resources, run:

        $ gcloud service-extensions wasm-plugins list

FLAGS
     Location resource - The parent location. This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * use global location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * use global location.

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

        $ gcloud alpha service-extensions wasm-plugins list

        $ gcloud beta service-extensions wasm-plugins list
```

### gcloud service-extensions wasm-plugins update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`WASM_PLUGIN_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud service-extensions wasm-plugins update - update a WasmPlugin
        resource

SYNOPSIS
    gcloud service-extensions wasm-plugins update
        (WASM_PLUGIN : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--log-config=[LOG_CONFIG,...]]
        [--image=IMAGE
          --main-version=MAIN_VERSION --plugin-config=PLUGIN_CONFIG
          | --plugin-config-file=PATH_TO_FILE
          | --plugin-config-uri=PLUGIN_CONFIG_URI]
        [--kms-key-name=KMS_KEY_NAME : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an existing WasmPlugin resource and optionally create a
    WasmPluginVersion resource and set it as the main (serving) one.

    If --image is not specified:
      o the method only updates the WasmPlugin resource without creating a
        WasmPluginVersion.
      o the --plugin-config*** flags are disallowed.
      o if --main-version is set, then the referenced WasmPluginVersion must
        already exist and it is set as the main (serving) one.

    If --image is specified:
      o the --main-version flag must also be specified.
      o the method updates the WasmPlugin resource and creates a new
        WasmPluginVersion with --main-version name and sets it as the main
        (serving) one.
      o the --plugin-config*** flags are allowed.
      o the --async flag is disallowed.

EXAMPLES
    To update a WasmPlugin called WASM_PLUGIN_ID, run:

        $ gcloud service-extensions wasm-plugins update WASM_PLUGIN_ID \
            --main-version=new-version --description="A new description." \
            --labels=label1=value1 \
            --project=PROJECT_ID

    To update a WasmPlugin called WASM_PLUGIN_ID and also create a new version
    called v1 and set it as main:

        $ gcloud service-extensions wasm-plugins update WASM_PLUGIN_ID \
            --main-version=v1 --description="A new description." \
            --labels=label1=value1 \
            --image=...-docker.pkg.dev/my-project/repository/container:tag \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     WasmPlugin resource - The ID of the WasmPlugin to update. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument wasm_plugin on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       WASM_PLUGIN
          ID of the WasmPlugin or fully qualified identifier for the
          WasmPlugin.

          To set the wasm_plugin attribute:
          + provide the argument wasm_plugin on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location ID.

          To set the location attribute:
          + provide the argument wasm_plugin on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + use global location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        A human-readable description of the resource.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --log-config=[LOG_CONFIG,...]
        Logging options for the activity performed by this plugin. The
        following options can be set:
        * enable: whether to enable logging. If log-config flag is set,
          enable option is required.

        * sample-rate: configures the sampling rate of activity logs, where
          1.0 means all logged activity is reported and 0.0 means no activity
          is reported. The default value is 1.0, and the value of the field
          must be in range 0 to 1 (inclusive).

        * min-log-level: specifies the lowest level of the logs that should
          be exported to Cloud Logging. The default value is INFO.

        Example usage:
        --log-config=enable=True,sample-rate=0.5,min-log-level=INFO
        --log_config=enable=False

     --image=IMAGE
        URI of the container image containing the plugin's Wasm module, stored
        in the Artifact Registry.

     --main-version=MAIN_VERSION
        The ID of the WasmPluginVersion that should be the currently serving
        one. The version referred to must be a child of this WasmPlugin.

        If the --image flag was also provided, the WasmPluginVersion will be
        created for that WasmPlugin and will be set as the current main
        version.

     Configuration for the plugin, provided at runtime by the on_configure
     function (Rust Proxy-Wasm SDK) or the onConfigure method (C++ Proxy-Wasm
     SDK).

     At most one of these can be specified:

       --plugin-config=PLUGIN_CONFIG
          Plugin runtime configuration in the textual format.

       --plugin-config-file=PATH_TO_FILE
          Path to a local file containing the plugin runtime configuration.

          Use a full or relative path to a local file containing the value of
          plugin_config_file.

       --plugin-config-uri=PLUGIN_CONFIG_URI
          URI of the container image containing the plugin's runtime
          configuration, stored in the Artifact Registry.

     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the WasmPlugin. The 'Network Actions Service Agent'
     service account must hold permission 'Cloud KMS CryptoKey
     Encrypter/Decrypter'. The arguments in this group can be used to specify
     the attributes of this resource.

     --kms-key-name=KMS_KEY_NAME
        ID of the key or fully qualified identifier for the key.

        To set the kms-key attribute:
        * provide the argument --kms-key-name on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --kms-keyring=KMS_KEYRING
        The KMS keyring of the key.

        To set the kms-keyring attribute:
        * provide the argument --kms-key-name on the command line with a
          fully specified name;
        * provide the argument --kms-keyring on the command line.

     --kms-location=KMS_LOCATION
        The Google Cloud location for the key.

        To set the kms-location attribute:
        * provide the argument --kms-key-name on the command line with a
          fully specified name;
        * provide the argument --kms-location on the command line.

     --kms-project=KMS_PROJECT
        The Google Cloud project for the key.

        To set the kms-project attribute:
        * provide the argument --kms-key-name on the command line with a
          fully specified name;
        * provide the argument --kms-project on the command line;
        * set the property core/project.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha service-extensions wasm-plugins update

        $ gcloud beta service-extensions wasm-plugins update
```

### gcloud beta service-extensions wasm-plugins create

```text
NAME
    gcloud beta service-extensions wasm-plugins create - create a WasmPlugin
        resource

SYNOPSIS
    gcloud beta service-extensions wasm-plugins create
        (WASM_PLUGIN : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--log-config=[LOG_CONFIG,...]]
        [--image=IMAGE
          --main-version=MAIN_VERSION --plugin-config=PLUGIN_CONFIG
          | --plugin-config-file=PATH_TO_FILE
          | --plugin-config-uri=PLUGIN_CONFIG_URI]
        [--kms-key-name=KMS_KEY_NAME : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-extensions wasm-plugins delete

```text
NAME
    gcloud beta service-extensions wasm-plugins delete - delete a WasmPlugin
        resource

SYNOPSIS
    gcloud beta service-extensions wasm-plugins delete
        (WASM_PLUGIN : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-extensions wasm-plugins describe

```text
NAME
    gcloud beta service-extensions wasm-plugins describe - show details about a
        WasmPlugin resource

SYNOPSIS
    gcloud beta service-extensions wasm-plugins describe
        (WASM_PLUGIN : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-extensions wasm-plugins list

```text
NAME
    gcloud beta service-extensions wasm-plugins list - list all WasmPlugin
        resources

SYNOPSIS
    gcloud beta service-extensions wasm-plugins list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta service-extensions wasm-plugins update

```text
NAME
    gcloud beta service-extensions wasm-plugins update - update a WasmPlugin
        resource

SYNOPSIS
    gcloud beta service-extensions wasm-plugins update
        (WASM_PLUGIN : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--log-config=[LOG_CONFIG,...]]
        [--image=IMAGE
          --main-version=MAIN_VERSION --plugin-config=PLUGIN_CONFIG
          | --plugin-config-file=PATH_TO_FILE
          | --plugin-config-uri=PLUGIN_CONFIG_URI]
        [--kms-key-name=KMS_KEY_NAME : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-extensions wasm-plugins create

```text
NAME
    gcloud alpha service-extensions wasm-plugins create - create a WasmPlugin
        resource

SYNOPSIS
    gcloud alpha service-extensions wasm-plugins create
        (WASM_PLUGIN : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--log-config=[LOG_CONFIG,...]]
        [--image=IMAGE
          --main-version=MAIN_VERSION --plugin-config=PLUGIN_CONFIG
          | --plugin-config-file=PATH_TO_FILE
          | --plugin-config-uri=PLUGIN_CONFIG_URI]
        [--kms-key-name=KMS_KEY_NAME : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-extensions wasm-plugins delete

```text
NAME
    gcloud alpha service-extensions wasm-plugins delete - delete a WasmPlugin
        resource

SYNOPSIS
    gcloud alpha service-extensions wasm-plugins delete
        (WASM_PLUGIN : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-extensions wasm-plugins describe

```text
NAME
    gcloud alpha service-extensions wasm-plugins describe - show details about
        a WasmPlugin resource

SYNOPSIS
    gcloud alpha service-extensions wasm-plugins describe
        (WASM_PLUGIN : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-extensions wasm-plugins list

```text
NAME
    gcloud alpha service-extensions wasm-plugins list - list all WasmPlugin
        resources

SYNOPSIS
    gcloud alpha service-extensions wasm-plugins list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-extensions wasm-plugins update

```text
NAME
    gcloud alpha service-extensions wasm-plugins update - update a WasmPlugin
        resource

SYNOPSIS
    gcloud alpha service-extensions wasm-plugins update
        (WASM_PLUGIN : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--log-config=[LOG_CONFIG,...]]
        [--image=IMAGE
          --main-version=MAIN_VERSION --plugin-config=PLUGIN_CONFIG
          | --plugin-config-file=PATH_TO_FILE
          | --plugin-config-uri=PLUGIN_CONFIG_URI]
        [--kms-key-name=KMS_KEY_NAME : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud service-extensions wasm-plugins create` | `WASM_PLUGIN` | POSITIONAL ARGUMENTS | ID of the WasmPlugin or fully qualified identifier for the WasmPlugin. |
| `gcloud service-extensions wasm-plugins create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location ID. |
| `gcloud service-extensions wasm-plugins create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud service-extensions wasm-plugins create` | `--description=DESCRIPTION` | FLAGS | A human-readable description of the resource. |
| `gcloud service-extensions wasm-plugins create` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud service-extensions wasm-plugins create` | `--log-config=[LOG_CONFIG,...]` | FLAGS | Logging options for the activity performed by this plugin. |
| `gcloud service-extensions wasm-plugins create` | `--image=IMAGE` | FLAGS | URI of the container image containing the plugin's Wasm module, stored in the Artifact Registry. |
| `gcloud service-extensions wasm-plugins create` | `--main-version=MAIN_VERSION` | FLAGS | ID of the WasmPluginVersion resource that will be created for that WasmPlugin and that will be set as the current main version. |
| `gcloud service-extensions wasm-plugins create` | `--plugin-config=PLUGIN_CONFIG` | FLAGS | Plugin runtime configuration in the textual format. |
| `gcloud service-extensions wasm-plugins create` | `--plugin-config-file=PATH_TO_FILE` | FLAGS | Path to a local file containing the plugin runtime configuration. |
| `gcloud service-extensions wasm-plugins create` | `--plugin-config-uri=PLUGIN_CONFIG_URI` | FLAGS | URI of the container image containing the plugin's runtime configuration, stored in the Artifact Registry. |
| `gcloud service-extensions wasm-plugins create` | `--kms-key-name=KMS_KEY_NAME` | FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud service-extensions wasm-plugins create` | `--kms-keyring=KMS_KEYRING` | FLAGS | The KMS keyring of the key. |
| `gcloud service-extensions wasm-plugins create` | `--kms-location=KMS_LOCATION` | FLAGS | The Google Cloud location for the key. |
| `gcloud service-extensions wasm-plugins create` | `--kms-project=KMS_PROJECT` | FLAGS | The Google Cloud project for the key. |
| `gcloud service-extensions wasm-plugins delete` | `WASM_PLUGIN` | POSITIONAL ARGUMENTS | ID of the WasmPlugin or fully qualified identifier for the WasmPlugin. |
| `gcloud service-extensions wasm-plugins delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location ID. |
| `gcloud service-extensions wasm-plugins delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud service-extensions wasm-plugins describe` | `WASM_PLUGIN` | POSITIONAL ARGUMENTS | ID of the WasmPlugin or fully qualified identifier for the WasmPlugin. |
| `gcloud service-extensions wasm-plugins describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location ID. |
| `gcloud service-extensions wasm-plugins list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud service-extensions wasm-plugins list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud service-extensions wasm-plugins list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud service-extensions wasm-plugins list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud service-extensions wasm-plugins list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud service-extensions wasm-plugins list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud service-extensions wasm-plugins update` | `WASM_PLUGIN` | POSITIONAL ARGUMENTS | ID of the WasmPlugin or fully qualified identifier for the WasmPlugin. |
| `gcloud service-extensions wasm-plugins update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location ID. |
| `gcloud service-extensions wasm-plugins update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud service-extensions wasm-plugins update` | `--description=DESCRIPTION` | FLAGS | A human-readable description of the resource. |
| `gcloud service-extensions wasm-plugins update` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud service-extensions wasm-plugins update` | `--log-config=[LOG_CONFIG,...]` | FLAGS | Logging options for the activity performed by this plugin. |
| `gcloud service-extensions wasm-plugins update` | `--image=IMAGE` | FLAGS | URI of the container image containing the plugin's Wasm module, stored in the Artifact Registry. |
| `gcloud service-extensions wasm-plugins update` | `--main-version=MAIN_VERSION` | FLAGS | The ID of the WasmPluginVersion that should be the currently serving one. |
| `gcloud service-extensions wasm-plugins update` | `--plugin-config=PLUGIN_CONFIG` | FLAGS | Plugin runtime configuration in the textual format. |
| `gcloud service-extensions wasm-plugins update` | `--plugin-config-file=PATH_TO_FILE` | FLAGS | Path to a local file containing the plugin runtime configuration. |
| `gcloud service-extensions wasm-plugins update` | `--plugin-config-uri=PLUGIN_CONFIG_URI` | FLAGS | URI of the container image containing the plugin's runtime configuration, stored in the Artifact Registry. |
| `gcloud service-extensions wasm-plugins update` | `--kms-key-name=KMS_KEY_NAME` | FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud service-extensions wasm-plugins update` | `--kms-keyring=KMS_KEYRING` | FLAGS | The KMS keyring of the key. |
| `gcloud service-extensions wasm-plugins update` | `--kms-location=KMS_LOCATION` | FLAGS | The Google Cloud location for the key. |
| `gcloud service-extensions wasm-plugins update` | `--kms-project=KMS_PROJECT` | FLAGS | The Google Cloud project for the key. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`WASM_PLUGIN_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs (the help text above is verbatim): the `--log-config` description of `create` and `update` gives "--log_config=enable=False" as example usage, but the flag is `--log-config` (gcloud 593.0.0: "unrecognized arguments: --log_config=enable=False (did you mean '--log-config'?)"); use `--log-config=enable=False`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/service-extensions/wasm-plugins (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
