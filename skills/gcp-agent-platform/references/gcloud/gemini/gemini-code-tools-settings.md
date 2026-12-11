---
source: https://docs.cloud.google.com/sdk/gcloud/reference/gemini/code-tools-settings
---

# gcloud gemini code-tools-settings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud gemini code-tools-settings create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini code-tools-settings create - create codeToolsSettings

SYNOPSIS
    gcloud gemini code-tools-settings create
        (CODE_TOOLS_SETTING : --location=LOCATION)
        --enabled-tool=[accountConnector=ACCOUNTCONNECTOR],
          [config=CONFIG],[handle=HANDLE],[tool=TOOL],[uriOverride=URIOVERRIDE]
        [--labels=[LABELS,...]] [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a codeToolsSetting

EXAMPLES
    To create the codeToolsSetting, run:

        $ gcloud gemini code-tools-settings create \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CodeToolsSetting resource - Identifier. Name of the resource.
     Format:projects/{project}/locations/{location}/codeToolsSettings/{codeToolsSetting}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument code_tools_setting on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CODE_TOOLS_SETTING
          ID of the codeToolsSetting or fully qualified identifier for the
          codeToolsSetting.

          To set the code_tools_setting attribute:
          + provide the argument code_tools_setting on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the codeToolsSetting resource.

          To set the location attribute:
          + provide the argument code_tools_setting on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --enabled-tool=[accountConnector=ACCOUNTCONNECTOR],[config=CONFIG],[handle=HANDLE],[tool=TOOL],[uriOverride=URIOVERRIDE]
        Required, Represents the full set of enabled tools.

         accountConnector
            Link to the Dev Connect Account Connector that holds the user
            credentials.
            projects/{project}/locations/{location}/accountConnectors/{account_connector_id}.

         config
            Configuration parameters for the tool.

             key
                Key of the configuration item.

             value
                Value of the configuration item.

         handle
            Handle used to invoke the tool.

         tool
            Link to the Tool.

         uriOverride
            Overridden URI, if allowed by Tool.

        Shorthand Example:

            --enabled-tool=accountConnector=string,config=[{key=string,value=string}],handle=string,tool=string,uriOverride=string --enabled-tool=accountConnector=string,config=[{key=string,value=string}],handle=string,tool=string,uriOverride=string

        JSON Example:

            --enabled-tool='[{"accountConnector": "string", "config": [{"key": "string", "value": "string"}], "handle": "string", "tool": "string", "uriOverride": "string"}]'

        File Example:

            --enabled-tool=path_to_file.(yaml|json)

OPTIONAL FLAGS
     --labels=[LABELS,...]
        Labels as key value pairs.

         KEY
            Keys must start with a lowercase character and contain only hyphens
            (-), underscores (_), lowercase characters, and numbers.

         VALUE
            Values must contain only hyphens (-), underscores (_), lowercase
            characters, and numbers.

        Shorthand Example:

            --labels=string=string

        JSON Example:

            --labels='{"string": "string"}'

        File Example:

            --labels=path_to_file.(yaml|json)

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes since the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

### gcloud gemini code-tools-settings delete

Adapted (not in the official docs): in this help text, the `gcloud gemini code-tools-settings delete` example adds the arguments that the SYNOPSIS requires (`CODE_TOOLS_SETTING --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini code-tools-settings delete - delete codeToolsSettings

SYNOPSIS
    gcloud gemini code-tools-settings delete
        (CODE_TOOLS_SETTING : --location=LOCATION) [--force]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a codeToolsSetting

EXAMPLES
    To delete the codeToolsSetting, run:

        $ gcloud gemini code-tools-settings delete CODE_TOOLS_SETTING --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CodeToolsSetting resource - Name of the resource The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument code_tools_setting on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CODE_TOOLS_SETTING
          ID of the codeToolsSetting or fully qualified identifier for the
          codeToolsSetting.

          To set the code_tools_setting attribute:
          + provide the argument code_tools_setting on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the codeToolsSetting resource.

          To set the location attribute:
          + provide the argument code_tools_setting on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --force
        If set to true, any code tools settings from this publisher will also
        be deleted. (Otherwise, the request will only work if the publisher has
        no books.)

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes after the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

### gcloud gemini code-tools-settings describe

Adapted (not in the official docs): in this help text, the `gcloud gemini code-tools-settings describe` example adds the arguments that the SYNOPSIS requires (`CODE_TOOLS_SETTING --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini code-tools-settings describe - describe codeToolsSettings

SYNOPSIS
    gcloud gemini code-tools-settings describe
        (CODE_TOOLS_SETTING : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a codeToolsSetting

EXAMPLES
    To describe the codeToolsSetting, run:

        $ gcloud gemini code-tools-settings describe CODE_TOOLS_SETTING --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CodeToolsSetting resource - Name of the resource. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument code_tools_setting on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CODE_TOOLS_SETTING
          ID of the codeToolsSetting or fully qualified identifier for the
          codeToolsSetting.

          To set the code_tools_setting attribute:
          + provide the argument code_tools_setting on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the codeToolsSetting resource.

          To set the location attribute:
          + provide the argument code_tools_setting on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

### gcloud gemini code-tools-settings list

Adapted (not in the official docs): in this help text, the `gcloud gemini code-tools-settings list` example adds the arguments that the SYNOPSIS requires (`--location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini code-tools-settings list - list codeToolsSettings

SYNOPSIS
    gcloud gemini code-tools-settings list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List codeToolsSettings

EXAMPLES
    To list all codeToolsSettings, run:

        $ gcloud gemini code-tools-settings list --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     Location resource - Parent value for ListCodeToolsSettingsRequest This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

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
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

### gcloud gemini code-tools-settings setting-bindings create

Adapted (not in the official docs): in this help text, the `gcloud gemini code-tools-settings setting-bindings create` example adds the arguments that the SYNOPSIS requires (`SETTING_BINDING --code-tools-setting=CODE_TOOLS_SETTING --location=LOCATION --target=TARGET`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini code-tools-settings setting-bindings create - create
        settingBindings

SYNOPSIS
    gcloud gemini code-tools-settings setting-bindings create
        (SETTING_BINDING
          : --code-tools-setting=CODE_TOOLS_SETTING --location=LOCATION)
        --target=TARGET [--async] [--labels=[LABELS,...]] [--product=PRODUCT]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a settingBinding

EXAMPLES
    To create the settingBinding, run:

        $ gcloud gemini code-tools-settings setting-bindings create SETTING_BINDING --code-tools-setting=CODE_TOOLS_SETTING --location=LOCATION --target=TARGET --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SettingBinding resource - Identifier. Name of the resource.
     Format:projects/{project}/locations/{location}/{settingType}/{setting}/settingBindings/{setting_binding}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument setting_binding on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SETTING_BINDING
          ID of the settingBinding or fully qualified identifier for the
          settingBinding.

          To set the setting_binding attribute:
          + provide the argument setting_binding on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --code-tools-setting=CODE_TOOLS_SETTING
          The codeToolsSetting id of the settingBinding resource.

          To set the code-tools-setting attribute:
          + provide the argument setting_binding on the command line with a
            fully specified name;
          + provide the argument --code-tools-setting on the command line.

       --location=LOCATION
          The location id of the settingBinding resource.

          To set the location attribute:
          + provide the argument setting_binding on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --target=TARGET
        Target of the binding.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --labels=[LABELS,...]
        Labels as key value pairs.

         KEY
            Keys must start with a lowercase character and contain only hyphens
            (-), underscores (_), lowercase characters, and numbers.

         VALUE
            Values must contain only hyphens (-), underscores (_), lowercase
            characters, and numbers.

        Shorthand Example:

            --labels=string=string

        JSON Example:

            --labels='{"string": "string"}'

        File Example:

            --labels=path_to_file.(yaml|json)

     --product=PRODUCT
        Product type of the setting binding. PRODUCT must be one of:

         gemini-cloud-assist
            Gemini Cloud Assist.
         gemini-code-assist
            Gemini Code Assist.
         gemini-in-bigquery
            Gemini in BigQuery.
         gemini-in-looker
            Gemini in Looker.

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes since the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

### gcloud gemini code-tools-settings setting-bindings delete

Adapted (not in the official docs): in this help text, the `gcloud gemini code-tools-settings setting-bindings delete` example adds the arguments that the SYNOPSIS requires (`SETTING_BINDING --code-tools-setting=CODE_TOOLS_SETTING --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini code-tools-settings setting-bindings delete - delete
        settingBindings

SYNOPSIS
    gcloud gemini code-tools-settings setting-bindings delete
        (SETTING_BINDING
          : --code-tools-setting=CODE_TOOLS_SETTING --location=LOCATION)
        [--async] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a settingBinding

EXAMPLES
    To delete the settingBinding, run:

        $ gcloud gemini code-tools-settings setting-bindings delete SETTING_BINDING --code-tools-setting=CODE_TOOLS_SETTING --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SettingBinding resource - Name of the resource. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument setting_binding on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SETTING_BINDING
          ID of the settingBinding or fully qualified identifier for the
          settingBinding.

          To set the setting_binding attribute:
          + provide the argument setting_binding on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --code-tools-setting=CODE_TOOLS_SETTING
          The codeToolsSetting id of the settingBinding resource.

          To set the code-tools-setting attribute:
          + provide the argument setting_binding on the command line with a
            fully specified name;
          + provide the argument --code-tools-setting on the command line.

       --location=LOCATION
          The location id of the settingBinding resource.

          To set the location attribute:
          + provide the argument setting_binding on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes after the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

### gcloud gemini code-tools-settings setting-bindings describe

Adapted (not in the official docs): in this help text, the `gcloud gemini code-tools-settings setting-bindings describe` example adds the arguments that the SYNOPSIS requires (`SETTING_BINDING --code-tools-setting=CODE_TOOLS_SETTING --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini code-tools-settings setting-bindings describe - describe
        settingBindings

SYNOPSIS
    gcloud gemini code-tools-settings setting-bindings describe
        (SETTING_BINDING
          : --code-tools-setting=CODE_TOOLS_SETTING --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a settingBinding

EXAMPLES
    To describe the settingBinding, run:

        $ gcloud gemini code-tools-settings setting-bindings describe SETTING_BINDING --code-tools-setting=CODE_TOOLS_SETTING --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SettingBinding resource - Name of the resource. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument setting_binding on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SETTING_BINDING
          ID of the settingBinding or fully qualified identifier for the
          settingBinding.

          To set the setting_binding attribute:
          + provide the argument setting_binding on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --code-tools-setting=CODE_TOOLS_SETTING
          The codeToolsSetting id of the settingBinding resource.

          To set the code-tools-setting attribute:
          + provide the argument setting_binding on the command line with a
            fully specified name;
          + provide the argument --code-tools-setting on the command line.

       --location=LOCATION
          The location id of the settingBinding resource.

          To set the location attribute:
          + provide the argument setting_binding on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

### gcloud gemini code-tools-settings setting-bindings list

Adapted (not in the official docs): in this help text, the `gcloud gemini code-tools-settings setting-bindings list` example adds the arguments that the SYNOPSIS requires (`--code-tools-setting=CODE_TOOLS_SETTING --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini code-tools-settings setting-bindings list - list
        settingBindings

SYNOPSIS
    gcloud gemini code-tools-settings setting-bindings list
        (--code-tools-setting=CODE_TOOLS_SETTING : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List settingBindings

EXAMPLES
    To list all settingBindings, run:

        $ gcloud gemini code-tools-settings setting-bindings list --code-tools-setting=CODE_TOOLS_SETTING --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     CodeToolsSetting resource - Parent value for ListSettingBindingsRequest.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --code-tools-setting on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --code-tools-setting=CODE_TOOLS_SETTING
          ID of the codeToolsSetting or fully qualified identifier for the
          codeToolsSetting.

          To set the code-tools-setting attribute:
          + provide the argument --code-tools-setting on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location id of the codeToolsSetting resource.

          To set the location attribute:
          + provide the argument --code-tools-setting on the command line
            with a fully specified name;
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
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

### gcloud gemini code-tools-settings setting-bindings update

Adapted (not in the official docs): in this help text, the `gcloud gemini code-tools-settings setting-bindings update` example adds the arguments that the SYNOPSIS requires and a field to change (`SETTING_BINDING --code-tools-setting=CODE_TOOLS_SETTING --location=LOCATION --target=TARGET`) and the target project (`--project=PROJECT_ID`), and its description is changed to match those arguments; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini code-tools-settings setting-bindings update - update
        settingBindings

SYNOPSIS
    gcloud gemini code-tools-settings setting-bindings update
        (SETTING_BINDING
          : --code-tools-setting=CODE_TOOLS_SETTING --location=LOCATION)
        [--async] [--product=PRODUCT] [--request-id=REQUEST_ID]
        [--target=TARGET]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a settingBinding

EXAMPLES
    To update the target of the settingBinding, run:

        $ gcloud gemini code-tools-settings setting-bindings update SETTING_BINDING --code-tools-setting=CODE_TOOLS_SETTING --location=LOCATION --target=TARGET --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SettingBinding resource - Identifier. Name of the resource.
     Format:projects/{project}/locations/{location}/{settingType}/{setting}/settingBindings/{setting_binding}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument setting_binding on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SETTING_BINDING
          ID of the settingBinding or fully qualified identifier for the
          settingBinding.

          To set the setting_binding attribute:
          + provide the argument setting_binding on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --code-tools-setting=CODE_TOOLS_SETTING
          The codeToolsSetting id of the settingBinding resource.

          To set the code-tools-setting attribute:
          + provide the argument setting_binding on the command line with a
            fully specified name;
          + provide the argument --code-tools-setting on the command line.

       --location=LOCATION
          The location id of the settingBinding resource.

          To set the location attribute:
          + provide the argument setting_binding on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --product=PRODUCT
        Product type of the setting binding. PRODUCT must be one of:

         gemini-cloud-assist
            Gemini Cloud Assist.
         gemini-code-assist
            Gemini Code Assist.
         gemini-in-bigquery
            Gemini in BigQuery.
         gemini-in-looker
            Gemini in Looker.

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes since the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

     --target=TARGET
        Target of the binding.

     Update labels.

     At most one of these can be specified:

       --labels=[LABELS,...]
          Set labels to new value. Labels as key value pairs.

           KEY
              Keys must start with a lowercase character and contain only
              hyphens (-), underscores (_), lowercase characters, and numbers.

           VALUE
              Values must contain only hyphens (-), underscores (_), lowercase
              characters, and numbers.

          Shorthand Example:

              --labels=string=string

          JSON Example:

              --labels='{"string": "string"}'

          File Example:

              --labels=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-labels=[UPDATE_LABELS,...]
            Update labels value or add key value pair. Labels as key value
            pairs.

             KEY
                Keys must start with a lowercase character and contain only
                hyphens (-), underscores (_), lowercase characters, and
                numbers.

             VALUE
                Values must contain only hyphens (-), underscores (_),
                lowercase characters, and numbers.

            Shorthand Example:

                --update-labels=string=string

            JSON Example:

                --update-labels='{"string": "string"}'

            File Example:

                --update-labels=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-labels
              Clear labels value and set to empty map.

           --remove-labels=REMOVE_LABELS
              Remove existing value from map labels. Sets remove_labels value.

              Shorthand Example:

                  --remove-labels=string,string

              JSON Example:

                  --remove-labels=["string"]

              File Example:

                  --remove-labels=path_to_file.(yaml|json)

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

### gcloud gemini code-tools-settings update

Adapted (not in the official docs): in this help text, the `gcloud gemini code-tools-settings update` example adds the arguments that the SYNOPSIS requires (`CODE_TOOLS_SETTING --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the `update` example is removed (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini code-tools-settings update - update codeToolsSettings

SYNOPSIS
    gcloud gemini code-tools-settings update
        (CODE_TOOLS_SETTING : --location=LOCATION) [--request-id=REQUEST_ID]
        [--enabled-tool=[accountConnector=ACCOUNTCONNECTOR],
          [config=CONFIG],[handle=HANDLE],[tool=TOOL],[uriOverride=URIOVERRIDE]
          | --add-enabled-tool=[accountConnector=ACCOUNTCONNECTOR],
          [config=CONFIG],[handle=HANDLE],[tool=TOOL],[uriOverride=URIOVERRIDE]
          --clear-enabled-tool
          | --remove-enabled-tool=[accountConnector=ACCOUNTCONNECTOR],
          [config=CONFIG],
          [handle=HANDLE],[tool=TOOL],[uriOverride=URIOVERRIDE]]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a codeToolsSetting

POSITIONAL ARGUMENTS
     CodeToolsSetting resource - Identifier. Name of the resource.
     Format:projects/{project}/locations/{location}/codeToolsSettings/{codeToolsSetting}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument code_tools_setting on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CODE_TOOLS_SETTING
          ID of the codeToolsSetting or fully qualified identifier for the
          codeToolsSetting.

          To set the code_tools_setting attribute:
          + provide the argument code_tools_setting on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the codeToolsSetting resource.

          To set the location attribute:
          + provide the argument code_tools_setting on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes since the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

     Update enabled_tool.

     At most one of these can be specified:

       --enabled-tool=[accountConnector=ACCOUNTCONNECTOR],[config=CONFIG],[handle=HANDLE],[tool=TOOL],[uriOverride=URIOVERRIDE]
          Set enabled_tool to new value. Represents the full set of enabled
          tools.

           accountConnector
              Link to the Dev Connect Account Connector that holds the user
              credentials.
              projects/{project}/locations/{location}/accountConnectors/{account_connector_id}.

           config
              Configuration parameters for the tool.

               key
                  Key of the configuration item.

               value
                  Value of the configuration item.

           handle
              Handle used to invoke the tool.

           tool
              Link to the Tool.

           uriOverride
              Overridden URI, if allowed by Tool.

          Shorthand Example:

              --enabled-tool=accountConnector=string,config=[{key=string,value=string}],handle=string,tool=string,uriOverride=string --enabled-tool=accountConnector=string,config=[{key=string,value=string}],handle=string,tool=string,uriOverride=string

          JSON Example:

              --enabled-tool='[{"accountConnector": "string", "config": [{"key": "string", "value": "string"}], "handle": "string", "tool": "string", "uriOverride": "string"}]'

          File Example:

              --enabled-tool=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --add-enabled-tool=[accountConnector=ACCOUNTCONNECTOR],[config=CONFIG],[handle=HANDLE],[tool=TOOL],[uriOverride=URIOVERRIDE]
            Add new value to enabled_tool list. Represents the full set of
            enabled tools.

             accountConnector
                Link to the Dev Connect Account Connector that holds the user
                credentials.
                projects/{project}/locations/{location}/accountConnectors/{account_connector_id}.

             config
                Configuration parameters for the tool.

                 key
                    Key of the configuration item.

                 value
                    Value of the configuration item.

             handle
                Handle used to invoke the tool.

             tool
                Link to the Tool.

             uriOverride
                Overridden URI, if allowed by Tool.

            Shorthand Example:

                --add-enabled-tool=accountConnector=string,config=[{key=string,value=string}],handle=string,tool=string,uriOverride=string --add-enabled-tool=accountConnector=string,config=[{key=string,value=string}],handle=string,tool=string,uriOverride=string

            JSON Example:

                --add-enabled-tool='[{"accountConnector": "string", "config": [{"key": "string", "value": "string"}], "handle": "string", "tool": "string", "uriOverride": "string"}]'

            File Example:

                --add-enabled-tool=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-enabled-tool
              Clear enabled_tool value and set to empty list.

           --remove-enabled-tool=[accountConnector=ACCOUNTCONNECTOR],[config=CONFIG],[handle=HANDLE],[tool=TOOL],[uriOverride=URIOVERRIDE]
              Remove existing value from enabled_tool list. Represents the full
              set of enabled tools.

               accountConnector
                  Link to the Dev Connect Account Connector that holds the user
                  credentials.
                  projects/{project}/locations/{location}/accountConnectors/{account_connector_id}.

               config
                  Configuration parameters for the tool.

                   key
                      Key of the configuration item.

                   value
                      Value of the configuration item.

               handle
                  Handle used to invoke the tool.

               tool
                  Link to the Tool.

               uriOverride
                  Overridden URI, if allowed by Tool.

              Shorthand Example:

                  --remove-enabled-tool=accountConnector=string,config=[{key=string,value=string}],handle=string,tool=string,uriOverride=string --remove-enabled-tool=accountConnector=string,config=[{key=string,value=string}],handle=string,tool=string,uriOverride=string

              JSON Example:

                  --remove-enabled-tool='[{"accountConnector": "string", "config": [{"key": "string", "value": "string"}], "handle": "string", "tool": "string", "uriOverride": "string"}]'

              File Example:

                  --remove-enabled-tool=path_to_file.(yaml|json)

     Update labels.

     At most one of these can be specified:

       --labels=[LABELS,...]
          Set labels to new value. Labels as key value pairs.

           KEY
              Keys must start with a lowercase character and contain only
              hyphens (-), underscores (_), lowercase characters, and numbers.

           VALUE
              Values must contain only hyphens (-), underscores (_), lowercase
              characters, and numbers.

          Shorthand Example:

              --labels=string=string

          JSON Example:

              --labels='{"string": "string"}'

          File Example:

              --labels=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-labels=[UPDATE_LABELS,...]
            Update labels value or add key value pair. Labels as key value
            pairs.

             KEY
                Keys must start with a lowercase character and contain only
                hyphens (-), underscores (_), lowercase characters, and
                numbers.

             VALUE
                Values must contain only hyphens (-), underscores (_),
                lowercase characters, and numbers.

            Shorthand Example:

                --update-labels=string=string

            JSON Example:

                --update-labels='{"string": "string"}'

            File Example:

                --update-labels=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-labels
              Clear labels value and set to empty map.

           --remove-labels=REMOVE_LABELS
              Remove existing value from map labels. Sets remove_labels value.

              Shorthand Example:

                  --remove-labels=string,string

              JSON Example:

                  --remove-labels=["string"]

              File Example:

                  --remove-labels=path_to_file.(yaml|json)

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud gemini code-tools-settings create` | `CODE_TOOLS_SETTING` | POSITIONAL ARGUMENTS | ID of the codeToolsSetting or fully qualified identifier for the codeToolsSetting. |
| `gcloud gemini code-tools-settings create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the codeToolsSetting resource. |
| `gcloud gemini code-tools-settings create` | `--enabled-tool=[accountConnector=ACCOUNTCONNECTOR],[config=CONFIG],[handle=HANDLE],[tool=TOOL],[uriOverride=URIOVERRIDE]` | REQUIRED FLAGS | Required, Represents the full set of enabled tools. |
| `gcloud gemini code-tools-settings create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Labels as key value pairs. |
| `gcloud gemini code-tools-settings create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional request ID to identify requests. |
| `gcloud gemini code-tools-settings delete` | `CODE_TOOLS_SETTING` | POSITIONAL ARGUMENTS | ID of the codeToolsSetting or fully qualified identifier for the codeToolsSetting. |
| `gcloud gemini code-tools-settings delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the codeToolsSetting resource. |
| `gcloud gemini code-tools-settings delete` | `--force` | FLAGS | If set to true, any code tools settings from this publisher will also be deleted. |
| `gcloud gemini code-tools-settings delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud gemini code-tools-settings describe` | `CODE_TOOLS_SETTING` | POSITIONAL ARGUMENTS | ID of the codeToolsSetting or fully qualified identifier for the codeToolsSetting. |
| `gcloud gemini code-tools-settings describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the codeToolsSetting resource. |
| `gcloud gemini code-tools-settings list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud gemini code-tools-settings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud gemini code-tools-settings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud gemini code-tools-settings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud gemini code-tools-settings list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud gemini code-tools-settings list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud gemini code-tools-settings setting-bindings create` | `SETTING_BINDING` | POSITIONAL ARGUMENTS | ID of the settingBinding or fully qualified identifier for the settingBinding. |
| `gcloud gemini code-tools-settings setting-bindings create` | `--code-tools-setting=CODE_TOOLS_SETTING` | POSITIONAL ARGUMENTS | The codeToolsSetting id of the settingBinding resource. |
| `gcloud gemini code-tools-settings setting-bindings create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the settingBinding resource. |
| `gcloud gemini code-tools-settings setting-bindings create` | `--target=TARGET` | REQUIRED FLAGS | Target of the binding. |
| `gcloud gemini code-tools-settings setting-bindings create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud gemini code-tools-settings setting-bindings create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Labels as key value pairs. |
| `gcloud gemini code-tools-settings setting-bindings create` | `--product=PRODUCT` | OPTIONAL FLAGS | Product type of the setting binding. |
| `gcloud gemini code-tools-settings setting-bindings create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional request ID to identify requests. |
| `gcloud gemini code-tools-settings setting-bindings delete` | `SETTING_BINDING` | POSITIONAL ARGUMENTS | ID of the settingBinding or fully qualified identifier for the settingBinding. |
| `gcloud gemini code-tools-settings setting-bindings delete` | `--code-tools-setting=CODE_TOOLS_SETTING` | POSITIONAL ARGUMENTS | The codeToolsSetting id of the settingBinding resource. |
| `gcloud gemini code-tools-settings setting-bindings delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the settingBinding resource. |
| `gcloud gemini code-tools-settings setting-bindings delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud gemini code-tools-settings setting-bindings delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud gemini code-tools-settings setting-bindings describe` | `SETTING_BINDING` | POSITIONAL ARGUMENTS | ID of the settingBinding or fully qualified identifier for the settingBinding. |
| `gcloud gemini code-tools-settings setting-bindings describe` | `--code-tools-setting=CODE_TOOLS_SETTING` | POSITIONAL ARGUMENTS | The codeToolsSetting id of the settingBinding resource. |
| `gcloud gemini code-tools-settings setting-bindings describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the settingBinding resource. |
| `gcloud gemini code-tools-settings setting-bindings list` | `--code-tools-setting=CODE_TOOLS_SETTING` | REQUIRED FLAGS | ID of the codeToolsSetting or fully qualified identifier for the codeToolsSetting. |
| `gcloud gemini code-tools-settings setting-bindings list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the codeToolsSetting resource. |
| `gcloud gemini code-tools-settings setting-bindings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud gemini code-tools-settings setting-bindings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud gemini code-tools-settings setting-bindings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud gemini code-tools-settings setting-bindings list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud gemini code-tools-settings setting-bindings list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud gemini code-tools-settings setting-bindings update` | `SETTING_BINDING` | POSITIONAL ARGUMENTS | ID of the settingBinding or fully qualified identifier for the settingBinding. |
| `gcloud gemini code-tools-settings setting-bindings update` | `--code-tools-setting=CODE_TOOLS_SETTING` | POSITIONAL ARGUMENTS | The codeToolsSetting id of the settingBinding resource. |
| `gcloud gemini code-tools-settings setting-bindings update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the settingBinding resource. |
| `gcloud gemini code-tools-settings setting-bindings update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud gemini code-tools-settings setting-bindings update` | `--product=PRODUCT` | FLAGS | Product type of the setting binding. |
| `gcloud gemini code-tools-settings setting-bindings update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud gemini code-tools-settings setting-bindings update` | `--target=TARGET` | FLAGS | Target of the binding. |
| `gcloud gemini code-tools-settings setting-bindings update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud gemini code-tools-settings setting-bindings update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud gemini code-tools-settings setting-bindings update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud gemini code-tools-settings setting-bindings update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |
| `gcloud gemini code-tools-settings update` | `CODE_TOOLS_SETTING` | POSITIONAL ARGUMENTS | ID of the codeToolsSetting or fully qualified identifier for the codeToolsSetting. |
| `gcloud gemini code-tools-settings update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the codeToolsSetting resource. |
| `gcloud gemini code-tools-settings update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud gemini code-tools-settings update` | `--enabled-tool=[accountConnector=ACCOUNTCONNECTOR],[config=CONFIG],[handle=HANDLE],[tool=TOOL],[uriOverride=URIOVERRIDE]` | FLAGS | Set enabled\_tool to new value. |
| `gcloud gemini code-tools-settings update` | `--add-enabled-tool=[accountConnector=ACCOUNTCONNECTOR],[config=CONFIG],[handle=HANDLE],[tool=TOOL],[uriOverride=URIOVERRIDE]` | FLAGS | Add new value to enabled\_tool list. |
| `gcloud gemini code-tools-settings update` | `--clear-enabled-tool` | FLAGS | Clear enabled\_tool value and set to empty list. |
| `gcloud gemini code-tools-settings update` | `--remove-enabled-tool=[accountConnector=ACCOUNTCONNECTOR],[config=CONFIG],[handle=HANDLE],[tool=TOOL],[uriOverride=URIOVERRIDE]` | FLAGS | Remove existing value from enabled\_tool list. |
| `gcloud gemini code-tools-settings update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud gemini code-tools-settings update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud gemini code-tools-settings update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud gemini code-tools-settings update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples that give only the command): the examples of `gcloud gemini code-tools-settings delete` (added: `CODE_TOOLS_SETTING --location=LOCATION`); `gcloud gemini code-tools-settings describe` (added: `CODE_TOOLS_SETTING --location=LOCATION`); `gcloud gemini code-tools-settings list` (added: `--location=LOCATION`); `gcloud gemini code-tools-settings setting-bindings create` (added: `SETTING_BINDING --code-tools-setting=CODE_TOOLS_SETTING --location=LOCATION --target=TARGET`); `gcloud gemini code-tools-settings setting-bindings delete` (added: `SETTING_BINDING --code-tools-setting=CODE_TOOLS_SETTING --location=LOCATION`); `gcloud gemini code-tools-settings setting-bindings describe` (added: `SETTING_BINDING --code-tools-setting=CODE_TOOLS_SETTING --location=LOCATION`); `gcloud gemini code-tools-settings setting-bindings list` (added: `--code-tools-setting=CODE_TOOLS_SETTING --location=LOCATION`); `gcloud gemini code-tools-settings setting-bindings update` (added: `SETTING_BINDING --code-tools-setting=CODE_TOOLS_SETTING --location=LOCATION --target=TARGET`); `gcloud gemini code-tools-settings update` (added: `CODE_TOOLS_SETTING --location=LOCATION`) in `gcloud help` give only the command, without the arguments that the SYNOPSIS requires; the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (update example): the `gcloud gemini code-tools-settings setting-bindings update` example names no field to change; the example here adds `--target=TARGET`, the first update flag in the SYNOPSIS that takes a single value, and its description says which field it changes. Use the update flags on this page for other fields.
- Corrected from the official docs (example description): the description of the `gcloud gemini code-tools-settings setting-bindings update` example in `gcloud help` ("To update the settingBinding, run:") does not match the arguments that the example now passes; this page writes "To update the target of the settingBinding, run:" (Adapted).
- Incomplete example: the `gcloud gemini code-tools-settings update` example names no field to change, and its SYNOPSIS has no update flag that takes a single value to use as a placeholder; add the update flags for the fields to change (see the flags on this page).
- Removed from the official examples: the `gcloud gemini code-tools-settings update` example in `gcloud help` names no field to change, and its SYNOPSIS has no update flag that takes a single value to use as a placeholder; see the update flags on this page.
- Incomplete example: the `gcloud gemini code-tools-settings create` example gives only the command, without the arguments that the SYNOPSIS requires (`(CODE_TOOLS_SETTING : --location=LOCATION) --enabled-tool=[accountConnector=ACCOUNTCONNECTOR],[config=CONFIG],[handle=HANDLE],[tool=TOOL],[uriOverride=URIOVERRIDE]`); gcloud 593.0.0 rejects it ("argument (CODE_TOOLS_SETTING : --location=LOCATION) --enabled-tool: Must be specified."). Complete it from the SYNOPSIS and flags on this page.
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/gemini/code-tools-settings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
