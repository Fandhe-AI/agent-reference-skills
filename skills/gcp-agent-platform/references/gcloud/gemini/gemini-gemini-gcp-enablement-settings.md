---
source: https://docs.cloud.google.com/sdk/gcloud/reference/gemini/gemini-gcp-enablement-settings
---

# gcloud gemini gemini-gcp-enablement-settings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud gemini gemini-gcp-enablement-settings create

Adapted (not in the official docs): in this help text, the `gcloud gemini gemini-gcp-enablement-settings create` example adds the arguments that the SYNOPSIS requires (`GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini gemini-gcp-enablement-settings create - create
        geminiGcpEnablementSettings

SYNOPSIS
    gcloud gemini gemini-gcp-enablement-settings create
        (GEMINI_GCP_ENABLEMENT_SETTING : --location=LOCATION)
        [--custom-instructions=CUSTOM_INSTRUCTIONS] [--disable-web-grounding]
        [--enable-customer-data-sharing]
        [--gemini-enterprise-project=GEMINI_ENTERPRISE_PROJECT]
        [--labels=[LABELS,...]] [--mutations-enabled]
        [--proactive-agents-enabled] [--release-channel=RELEASE_CHANNEL]
        [--request-id=REQUEST_ID] [--web-grounding-type=WEB_GROUNDING_TYPE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a geminiGcpEnablementSetting

EXAMPLES
    To create the geminiGcpEnablementSetting, run:

        $ gcloud gemini gemini-gcp-enablement-settings create GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     GeminiGcpEnablementSetting resource - Identifier. Name of the resource.
     Format:projects/{project}/locations/{location}/geminiGcpEnablementSettings/{geminiGcpEnablementSetting}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument gemini_gcp_enablement_setting on the command
        line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GEMINI_GCP_ENABLEMENT_SETTING
          ID of the geminiGcpEnablementSetting or fully qualified identifier
          for the geminiGcpEnablementSetting.

          To set the gemini_gcp_enablement_setting attribute:
          + provide the argument gemini_gcp_enablement_setting on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the geminiGcpEnablementSetting resource.

          To set the location attribute:
          + provide the argument gemini_gcp_enablement_setting on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --custom-instructions=CUSTOM_INSTRUCTIONS
        Contains custom instructions to be applied to the GCA agent.

     --disable-web-grounding
        Whether web grounding should be disabled. DEPRECATED: Use
        web_grounding_type instead.

     --enable-customer-data-sharing
        Not implemented.

     --gemini-enterprise-project=GEMINI_ENTERPRISE_PROJECT
        The Gemini enterprise project for this setting. Format:
        projects/{project} The {project} segment can be the project ID or
        project number.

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

     --mutations-enabled
        Indicates whether resource mutations are enabled. If not set, resource
        mutations are disabled.

     --proactive-agents-enabled
        Indicates whether proactive agents are enabled. If not set, proactive
        agents are disabled.

     --release-channel=RELEASE_CHANNEL
        Specifies the release channel for Gemini features. The release channel
        determines which set of features are available to the user.
        RELEASE_CHANNEL must be one of:

         experimental
            Experimental release channel.
         stable
            Stable channel.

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

     --web-grounding-type=WEB_GROUNDING_TYPE
        Web grounding type. WEB_GROUNDING_TYPE must be one of:

         grounding-with-google-search
            Grounding with Google Search.
         web-grounding-for-enterprise
            Grounding with Google Search for Enterprise.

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

### gcloud gemini gemini-gcp-enablement-settings delete

Adapted (not in the official docs): in this help text, the `gcloud gemini gemini-gcp-enablement-settings delete` example adds the arguments that the SYNOPSIS requires (`GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini gemini-gcp-enablement-settings delete - delete
        geminiGcpEnablementSettings

SYNOPSIS
    gcloud gemini gemini-gcp-enablement-settings delete
        (GEMINI_GCP_ENABLEMENT_SETTING : --location=LOCATION)
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a geminiGcpEnablementSetting

EXAMPLES
    To delete the geminiGcpEnablementSetting, run:

        $ gcloud gemini gemini-gcp-enablement-settings delete GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     GeminiGcpEnablementSetting resource - Name of the resource The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument gemini_gcp_enablement_setting on the command
        line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GEMINI_GCP_ENABLEMENT_SETTING
          ID of the geminiGcpEnablementSetting or fully qualified identifier
          for the geminiGcpEnablementSetting.

          To set the gemini_gcp_enablement_setting attribute:
          + provide the argument gemini_gcp_enablement_setting on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the geminiGcpEnablementSetting resource.

          To set the location attribute:
          + provide the argument gemini_gcp_enablement_setting on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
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

### gcloud gemini gemini-gcp-enablement-settings describe

Adapted (not in the official docs): in this help text, the `gcloud gemini gemini-gcp-enablement-settings describe` example adds the arguments that the SYNOPSIS requires (`GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini gemini-gcp-enablement-settings describe - describe
        geminiGcpEnablementSettings

SYNOPSIS
    gcloud gemini gemini-gcp-enablement-settings describe
        (GEMINI_GCP_ENABLEMENT_SETTING : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a geminiGcpEnablementSetting

EXAMPLES
    To describe the geminiGcpEnablementSetting, run:

        $ gcloud gemini gemini-gcp-enablement-settings describe GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     GeminiGcpEnablementSetting resource - Name of the resource. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument gemini_gcp_enablement_setting on the command
        line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GEMINI_GCP_ENABLEMENT_SETTING
          ID of the geminiGcpEnablementSetting or fully qualified identifier
          for the geminiGcpEnablementSetting.

          To set the gemini_gcp_enablement_setting attribute:
          + provide the argument gemini_gcp_enablement_setting on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the geminiGcpEnablementSetting resource.

          To set the location attribute:
          + provide the argument gemini_gcp_enablement_setting on the command
            line with a fully specified name;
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

### gcloud gemini gemini-gcp-enablement-settings list

Adapted (not in the official docs): in this help text, the `gcloud gemini gemini-gcp-enablement-settings list` example adds the arguments that the SYNOPSIS requires (`--location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini gemini-gcp-enablement-settings list - list
        geminiGcpEnablementSettings

SYNOPSIS
    gcloud gemini gemini-gcp-enablement-settings list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List geminiGcpEnablementSettings

EXAMPLES
    To list all geminiGcpEnablementSettings, run:

        $ gcloud gemini gemini-gcp-enablement-settings list --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     Location resource - Parent value for
     ListGeminiGcpEnablementSettingsRequest This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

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

### gcloud gemini gemini-gcp-enablement-settings setting-bindings create

Adapted (not in the official docs): in this help text, the `gcloud gemini gemini-gcp-enablement-settings setting-bindings create` example adds the arguments that the SYNOPSIS requires (`SETTING_BINDING --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION --target=TARGET`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini gemini-gcp-enablement-settings setting-bindings create -
        create settingBindings

SYNOPSIS
    gcloud gemini gemini-gcp-enablement-settings setting-bindings create
        (SETTING_BINDING
          : --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING
          --location=LOCATION) --target=TARGET [--async]
        [--labels=[LABELS,...]] [--product=PRODUCT] [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a settingBinding

EXAMPLES
    To create the settingBinding, run:

        $ gcloud gemini gemini-gcp-enablement-settings setting-bindings create SETTING_BINDING --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION --target=TARGET --project=PROJECT_ID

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

       --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING
          The geminiGcpEnablementSetting id of the settingBinding resource.

          To set the gemini-gcp-enablement-setting attribute:
          + provide the argument setting_binding on the command line with a
            fully specified name;
          + provide the argument --gemini-gcp-enablement-setting on the
            command line.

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

### gcloud gemini gemini-gcp-enablement-settings setting-bindings delete

Adapted (not in the official docs): in this help text, the `gcloud gemini gemini-gcp-enablement-settings setting-bindings delete` example adds the arguments that the SYNOPSIS requires (`SETTING_BINDING --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini gemini-gcp-enablement-settings setting-bindings delete -
        delete settingBindings

SYNOPSIS
    gcloud gemini gemini-gcp-enablement-settings setting-bindings delete
        (SETTING_BINDING
          : --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING
          --location=LOCATION) [--async] [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a settingBinding

EXAMPLES
    To delete the settingBinding, run:

        $ gcloud gemini gemini-gcp-enablement-settings setting-bindings delete SETTING_BINDING --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION --project=PROJECT_ID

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

       --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING
          The geminiGcpEnablementSetting id of the settingBinding resource.

          To set the gemini-gcp-enablement-setting attribute:
          + provide the argument setting_binding on the command line with a
            fully specified name;
          + provide the argument --gemini-gcp-enablement-setting on the
            command line.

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

### gcloud gemini gemini-gcp-enablement-settings setting-bindings describe

Adapted (not in the official docs): in this help text, the `gcloud gemini gemini-gcp-enablement-settings setting-bindings describe` example adds the arguments that the SYNOPSIS requires (`SETTING_BINDING --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini gemini-gcp-enablement-settings setting-bindings describe -
        describe settingBindings

SYNOPSIS
    gcloud gemini gemini-gcp-enablement-settings setting-bindings describe
        (SETTING_BINDING
          : --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING
          --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a settingBinding

EXAMPLES
    To describe the settingBinding, run:

        $ gcloud gemini gemini-gcp-enablement-settings setting-bindings describe SETTING_BINDING --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION --project=PROJECT_ID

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

       --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING
          The geminiGcpEnablementSetting id of the settingBinding resource.

          To set the gemini-gcp-enablement-setting attribute:
          + provide the argument setting_binding on the command line with a
            fully specified name;
          + provide the argument --gemini-gcp-enablement-setting on the
            command line.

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

### gcloud gemini gemini-gcp-enablement-settings setting-bindings list

Adapted (not in the official docs): in this help text, the `gcloud gemini gemini-gcp-enablement-settings setting-bindings list` example adds the arguments that the SYNOPSIS requires (`--gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini gemini-gcp-enablement-settings setting-bindings list - list
        settingBindings

SYNOPSIS
    gcloud gemini gemini-gcp-enablement-settings setting-bindings list
        (--gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING
          : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List settingBindings

EXAMPLES
    To list all settingBindings, run:

        $ gcloud gemini gemini-gcp-enablement-settings setting-bindings list --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     GeminiGcpEnablementSetting resource - Parent value for
     ListSettingBindingsRequest. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --gemini-gcp-enablement-setting on the command
        line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING
          ID of the geminiGcpEnablementSetting or fully qualified identifier
          for the geminiGcpEnablementSetting.

          To set the gemini-gcp-enablement-setting attribute:
          + provide the argument --gemini-gcp-enablement-setting on the
            command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location id of the geminiGcpEnablementSetting resource.

          To set the location attribute:
          + provide the argument --gemini-gcp-enablement-setting on the
            command line with a fully specified name;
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

### gcloud gemini gemini-gcp-enablement-settings setting-bindings update

Adapted (not in the official docs): in this help text, the `gcloud gemini gemini-gcp-enablement-settings setting-bindings update` example adds the arguments that the SYNOPSIS requires and a field to change (`SETTING_BINDING --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION --target=TARGET`) and the target project (`--project=PROJECT_ID`), and its description is changed to match those arguments; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini gemini-gcp-enablement-settings setting-bindings update -
        update settingBindings

SYNOPSIS
    gcloud gemini gemini-gcp-enablement-settings setting-bindings update
        (SETTING_BINDING
          : --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING
          --location=LOCATION) [--async] [--product=PRODUCT]
        [--request-id=REQUEST_ID] [--target=TARGET]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a settingBinding

EXAMPLES
    To update the target of the settingBinding, run:

        $ gcloud gemini gemini-gcp-enablement-settings setting-bindings update SETTING_BINDING --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION --target=TARGET --project=PROJECT_ID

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

       --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING
          The geminiGcpEnablementSetting id of the settingBinding resource.

          To set the gemini-gcp-enablement-setting attribute:
          + provide the argument setting_binding on the command line with a
            fully specified name;
          + provide the argument --gemini-gcp-enablement-setting on the
            command line.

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

### gcloud gemini gemini-gcp-enablement-settings update

Adapted (not in the official docs): in this help text, the `gcloud gemini gemini-gcp-enablement-settings update` example adds the arguments that the SYNOPSIS requires and a field to change (`GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION --custom-instructions=CUSTOM_INSTRUCTIONS`) and the target project (`--project=PROJECT_ID`), and its description is changed to match those arguments; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini gemini-gcp-enablement-settings update - update
        geminiGcpEnablementSettings

SYNOPSIS
    gcloud gemini gemini-gcp-enablement-settings update
        (GEMINI_GCP_ENABLEMENT_SETTING : --location=LOCATION)
        [--custom-instructions=CUSTOM_INSTRUCTIONS]
        [--[no-]disable-web-grounding] [--[no-]enable-customer-data-sharing]
        [--gemini-enterprise-project=GEMINI_ENTERPRISE_PROJECT]
        [--[no-]mutations-enabled] [--[no-]proactive-agents-enabled]
        [--release-channel=RELEASE_CHANNEL] [--request-id=REQUEST_ID]
        [--web-grounding-type=WEB_GROUNDING_TYPE]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a geminiGcpEnablementSetting

EXAMPLES
    To update the custom instructions of the geminiGcpEnablementSetting, run:

        $ gcloud gemini gemini-gcp-enablement-settings update GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION --custom-instructions=CUSTOM_INSTRUCTIONS --project=PROJECT_ID

POSITIONAL ARGUMENTS
     GeminiGcpEnablementSetting resource - Identifier. Name of the resource.
     Format:projects/{project}/locations/{location}/geminiGcpEnablementSettings/{geminiGcpEnablementSetting}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument gemini_gcp_enablement_setting on the command
        line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GEMINI_GCP_ENABLEMENT_SETTING
          ID of the geminiGcpEnablementSetting or fully qualified identifier
          for the geminiGcpEnablementSetting.

          To set the gemini_gcp_enablement_setting attribute:
          + provide the argument gemini_gcp_enablement_setting on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the geminiGcpEnablementSetting resource.

          To set the location attribute:
          + provide the argument gemini_gcp_enablement_setting on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --custom-instructions=CUSTOM_INSTRUCTIONS
        Contains custom instructions to be applied to the GCA agent.

     --[no-]disable-web-grounding
        Whether web grounding should be disabled. DEPRECATED: Use
        web_grounding_type instead. Use --disable-web-grounding to enable and
        --no-disable-web-grounding to disable.

     --[no-]enable-customer-data-sharing
        Not implemented. Use --enable-customer-data-sharing to enable and
        --no-enable-customer-data-sharing to disable.

     --gemini-enterprise-project=GEMINI_ENTERPRISE_PROJECT
        The Gemini enterprise project for this setting. Format:
        projects/{project} The {project} segment can be the project ID or
        project number.

     --[no-]mutations-enabled
        Indicates whether resource mutations are enabled. If not set, resource
        mutations are disabled. Use --mutations-enabled to enable and
        --no-mutations-enabled to disable.

     --[no-]proactive-agents-enabled
        Indicates whether proactive agents are enabled. If not set, proactive
        agents are disabled. Use --proactive-agents-enabled to enable and
        --no-proactive-agents-enabled to disable.

     --release-channel=RELEASE_CHANNEL
        Specifies the release channel for Gemini features. The release channel
        determines which set of features are available to the user.
        RELEASE_CHANNEL must be one of:

         experimental
            Experimental release channel.
         stable
            Stable channel.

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

     --web-grounding-type=WEB_GROUNDING_TYPE
        Web grounding type. WEB_GROUNDING_TYPE must be one of:

         grounding-with-google-search
            Grounding with Google Search.
         web-grounding-for-enterprise
            Grounding with Google Search for Enterprise.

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
| `gcloud gemini gemini-gcp-enablement-settings create` | `GEMINI_GCP_ENABLEMENT_SETTING` | POSITIONAL ARGUMENTS | ID of the geminiGcpEnablementSetting or fully qualified identifier for the geminiGcpEnablementSetting. |
| `gcloud gemini gemini-gcp-enablement-settings create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the geminiGcpEnablementSetting resource. |
| `gcloud gemini gemini-gcp-enablement-settings create` | `--custom-instructions=CUSTOM_INSTRUCTIONS` | FLAGS | Contains custom instructions to be applied to the GCA agent. |
| `gcloud gemini gemini-gcp-enablement-settings create` | `--disable-web-grounding` | FLAGS | Whether web grounding should be disabled. (Deprecated in the help: "DEPRECATED: Use web\_grounding\_type instead."; web\_grounding\_type is the --web-grounding-type flag; see the Deprecated line in Notes.) |
| `gcloud gemini gemini-gcp-enablement-settings create` | `--enable-customer-data-sharing` | FLAGS | Not implemented. |
| `gcloud gemini gemini-gcp-enablement-settings create` | `--gemini-enterprise-project=GEMINI_ENTERPRISE_PROJECT` | FLAGS | The Gemini enterprise project for this setting. |
| `gcloud gemini gemini-gcp-enablement-settings create` | `--labels=[LABELS,...]` | FLAGS | Labels as key value pairs. |
| `gcloud gemini gemini-gcp-enablement-settings create` | `--mutations-enabled` | FLAGS | Indicates whether resource mutations are enabled. |
| `gcloud gemini gemini-gcp-enablement-settings create` | `--proactive-agents-enabled` | FLAGS | Indicates whether proactive agents are enabled. |
| `gcloud gemini gemini-gcp-enablement-settings create` | `--release-channel=RELEASE_CHANNEL` | FLAGS | Specifies the release channel for Gemini features. |
| `gcloud gemini gemini-gcp-enablement-settings create` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud gemini gemini-gcp-enablement-settings create` | `--web-grounding-type=WEB_GROUNDING_TYPE` | FLAGS | Web grounding type. |
| `gcloud gemini gemini-gcp-enablement-settings delete` | `GEMINI_GCP_ENABLEMENT_SETTING` | POSITIONAL ARGUMENTS | ID of the geminiGcpEnablementSetting or fully qualified identifier for the geminiGcpEnablementSetting. |
| `gcloud gemini gemini-gcp-enablement-settings delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the geminiGcpEnablementSetting resource. |
| `gcloud gemini gemini-gcp-enablement-settings delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud gemini gemini-gcp-enablement-settings describe` | `GEMINI_GCP_ENABLEMENT_SETTING` | POSITIONAL ARGUMENTS | ID of the geminiGcpEnablementSetting or fully qualified identifier for the geminiGcpEnablementSetting. |
| `gcloud gemini gemini-gcp-enablement-settings describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the geminiGcpEnablementSetting resource. |
| `gcloud gemini gemini-gcp-enablement-settings list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud gemini gemini-gcp-enablement-settings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud gemini gemini-gcp-enablement-settings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud gemini gemini-gcp-enablement-settings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud gemini gemini-gcp-enablement-settings list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud gemini gemini-gcp-enablement-settings list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings create` | `SETTING_BINDING` | POSITIONAL ARGUMENTS | ID of the settingBinding or fully qualified identifier for the settingBinding. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings create` | `--gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING` | POSITIONAL ARGUMENTS | The geminiGcpEnablementSetting id of the settingBinding resource. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the settingBinding resource. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings create` | `--target=TARGET` | REQUIRED FLAGS | Target of the binding. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Labels as key value pairs. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings create` | `--product=PRODUCT` | OPTIONAL FLAGS | Product type of the setting binding. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional request ID to identify requests. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings delete` | `SETTING_BINDING` | POSITIONAL ARGUMENTS | ID of the settingBinding or fully qualified identifier for the settingBinding. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings delete` | `--gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING` | POSITIONAL ARGUMENTS | The geminiGcpEnablementSetting id of the settingBinding resource. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the settingBinding resource. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings describe` | `SETTING_BINDING` | POSITIONAL ARGUMENTS | ID of the settingBinding or fully qualified identifier for the settingBinding. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings describe` | `--gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING` | POSITIONAL ARGUMENTS | The geminiGcpEnablementSetting id of the settingBinding resource. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the settingBinding resource. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings list` | `--gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING` | REQUIRED FLAGS | ID of the geminiGcpEnablementSetting or fully qualified identifier for the geminiGcpEnablementSetting. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the geminiGcpEnablementSetting resource. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings update` | `SETTING_BINDING` | POSITIONAL ARGUMENTS | ID of the settingBinding or fully qualified identifier for the settingBinding. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings update` | `--gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING` | POSITIONAL ARGUMENTS | The geminiGcpEnablementSetting id of the settingBinding resource. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the settingBinding resource. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings update` | `--product=PRODUCT` | FLAGS | Product type of the setting binding. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings update` | `--target=TARGET` | FLAGS | Target of the binding. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud gemini gemini-gcp-enablement-settings setting-bindings update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |
| `gcloud gemini gemini-gcp-enablement-settings update` | `GEMINI_GCP_ENABLEMENT_SETTING` | POSITIONAL ARGUMENTS | ID of the geminiGcpEnablementSetting or fully qualified identifier for the geminiGcpEnablementSetting. |
| `gcloud gemini gemini-gcp-enablement-settings update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the geminiGcpEnablementSetting resource. |
| `gcloud gemini gemini-gcp-enablement-settings update` | `--custom-instructions=CUSTOM_INSTRUCTIONS` | FLAGS | Contains custom instructions to be applied to the GCA agent. |
| `gcloud gemini gemini-gcp-enablement-settings update` | `--[no-]disable-web-grounding` | FLAGS | Whether web grounding should be disabled. (Deprecated in the help: "DEPRECATED: Use web\_grounding\_type instead."; web\_grounding\_type is the --web-grounding-type flag; see the Deprecated line in Notes.) |
| `gcloud gemini gemini-gcp-enablement-settings update` | `--[no-]enable-customer-data-sharing` | FLAGS | Not implemented. |
| `gcloud gemini gemini-gcp-enablement-settings update` | `--gemini-enterprise-project=GEMINI_ENTERPRISE_PROJECT` | FLAGS | The Gemini enterprise project for this setting. |
| `gcloud gemini gemini-gcp-enablement-settings update` | `--[no-]mutations-enabled` | FLAGS | Indicates whether resource mutations are enabled. |
| `gcloud gemini gemini-gcp-enablement-settings update` | `--[no-]proactive-agents-enabled` | FLAGS | Indicates whether proactive agents are enabled. |
| `gcloud gemini gemini-gcp-enablement-settings update` | `--release-channel=RELEASE_CHANNEL` | FLAGS | Specifies the release channel for Gemini features. |
| `gcloud gemini gemini-gcp-enablement-settings update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud gemini gemini-gcp-enablement-settings update` | `--web-grounding-type=WEB_GROUNDING_TYPE` | FLAGS | Web grounding type. |
| `gcloud gemini gemini-gcp-enablement-settings update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud gemini gemini-gcp-enablement-settings update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud gemini gemini-gcp-enablement-settings update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud gemini gemini-gcp-enablement-settings update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples that give only the command): the examples of `gcloud gemini gemini-gcp-enablement-settings create` (added: `GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION`); `gcloud gemini gemini-gcp-enablement-settings delete` (added: `GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION`); `gcloud gemini gemini-gcp-enablement-settings describe` (added: `GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION`); `gcloud gemini gemini-gcp-enablement-settings list` (added: `--location=LOCATION`); `gcloud gemini gemini-gcp-enablement-settings setting-bindings create` (added: `SETTING_BINDING --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION --target=TARGET`); `gcloud gemini gemini-gcp-enablement-settings setting-bindings delete` (added: `SETTING_BINDING --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION`); `gcloud gemini gemini-gcp-enablement-settings setting-bindings describe` (added: `SETTING_BINDING --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION`); `gcloud gemini gemini-gcp-enablement-settings setting-bindings list` (added: `--gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION`); `gcloud gemini gemini-gcp-enablement-settings setting-bindings update` (added: `SETTING_BINDING --gemini-gcp-enablement-setting=GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION --target=TARGET`); `gcloud gemini gemini-gcp-enablement-settings update` (added: `GEMINI_GCP_ENABLEMENT_SETTING --location=LOCATION --custom-instructions=CUSTOM_INSTRUCTIONS`) in `gcloud help` give only the command, without the arguments that the SYNOPSIS requires; the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (update example): the `gcloud gemini gemini-gcp-enablement-settings setting-bindings update` example names no field to change; the example here adds `--target=TARGET`, the first update flag in the SYNOPSIS that takes a single value, and its description says which field it changes. Use the update flags on this page for other fields.
- Corrected from the official docs (example description): the description of the `gcloud gemini gemini-gcp-enablement-settings setting-bindings update` example in `gcloud help` ("To update the settingBinding, run:") does not match the arguments that the example now passes; this page writes "To update the target of the settingBinding, run:" (Adapted).
- Corrected from the official docs (update example): the `gcloud gemini gemini-gcp-enablement-settings update` example names no field to change; the example here adds `--custom-instructions=CUSTOM_INSTRUCTIONS`, the first update flag in the SYNOPSIS that takes a single value, and its description says which field it changes. Use the update flags on this page for other fields.
- Corrected from the official docs (example description): the description of the `gcloud gemini gemini-gcp-enablement-settings update` example in `gcloud help` ("To update the geminiGcpEnablementSetting, run:") does not match the arguments that the example now passes; this page writes "To update the custom instructions of the geminiGcpEnablementSetting, run:" (Adapted).
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud gemini gemini-gcp-enablement-settings create --disable-web-grounding`: "DEPRECATED: Use web_grounding_type instead."; `gcloud gemini gemini-gcp-enablement-settings update --disable-web-grounding`: "DEPRECATED: Use web_grounding_type instead.".
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/gemini/gemini-gcp-enablement-settings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
