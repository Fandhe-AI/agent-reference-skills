---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/plugins/instances
---

# gcloud apihub plugins instances (part 1/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apihub plugins instances create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PLUGIN_ID`), also in its description; the `create` example passes the plugin instance ID as the positional argument and adds the required `--actions` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub plugins instances create - create a Plugin Instance

SYNOPSIS
    gcloud apihub plugins instances create
        (INSTANCE : --location=LOCATION --plugin=PLUGIN)
        --actions=[actionId=ACTIONID],[curationConfig=CURATIONCONFIG],
          [scheduleCronExpression=SCHEDULECRONEXPRESSION],
          [scheduleTimeZone=SCHEDULETIMEZONE],[serviceAccount=SERVICEACCOUNT]
        --display-name=DISPLAY_NAME
        [--additional-config=[ADDITIONAL_CONFIG,...]] [--async]
        [--source-environments-config=[SOURCE_ENVIRONMENTS_CONFIG,...]]
        [--source-project-id=SOURCE_PROJECT_ID]
        [--auth-config-type=AUTH_CONFIG_TYPE
          : --api-key-config-http-element-location=API_KEY_CONFIG_HTTP_ELEMENT_LOCATION --api-key-config-name=API_KEY_CONFIG_NAME --api-key-config-secret-version=API_KEY_CONFIG_SECRET_VERSION | --oauth2-client-credentials-config-id=OAUTH2_CLIENT_CREDENTIALS_CONFIG_ID --oauth2-client-credentials-config-secret-version=OAUTH2_CLIENT_CREDENTIALS_CONFIG_SECRET_VERSION | --user-password-config-secret-version=USER_PASSWORD_CONFIG_SECRET_VERSION --user-password-config-username=USER_PASSWORD_CONFIG_USERNAME]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a plugin instance

    Note: The positional argument for Plugin Instance ID is currently not
    supported. Please use the --plugin-instance flag to specify the Plugin
    Instance ID.

EXAMPLES
    To create a plugin instance with the ID my-instance for plugin PLUGIN_ID,
    run:

        $ gcloud apihub plugins instances create \
            my-instance --plugin=PLUGIN_ID \
            --display-name="My Instance" --actions=actionId=ACTION_ID \
            --project=PROJECT_ID \
            --location=us-central1

POSITIONAL ARGUMENTS
     Instance resource - Identifier. The unique name of the plugin instance
     resource. Format:
     projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the instance resource.

          To set the location attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --plugin=PLUGIN
          The plugin id of the instance resource.

          To set the plugin attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --plugin on the command line.

REQUIRED FLAGS
     --actions=[actionId=ACTIONID],[curationConfig=CURATIONCONFIG],[scheduleCronExpression=SCHEDULECRONEXPRESSION],[scheduleTimeZone=SCHEDULETIMEZONE],[serviceAccount=SERVICEACCOUNT]
        Required, The action status for the plugin instance.

         actionId
            This should map to one of the [action
            id][google.cloud.apihub.v1.PluginActionConfig.id] specified in
            [actions_config][google.cloud.apihub.v1.Plugin.actions_config] in
            the plugin.

         curationConfig
            This configuration should be provided if the plugin action is
            publishing data to API hub curate layer.

             curationType
                The curation type for this plugin instance.

             customCuration
                Custom curation information for this plugin instance.

                 curation
                    The unique name of the curation resource. This will be the
                    name of the curation resource in the format:
                    projects/{project}/locations/{location}/curations/{curation}.

         scheduleCronExpression
            The schedule for this plugin instance action. This can only be set
            if the plugin supports API_HUB_SCHEDULE_TRIGGER mode for this
            action.

         scheduleTimeZone
            The time zone for the schedule cron expression. If not provided,
            UTC will be used.

         serviceAccount
            The service account used to publish data. Note, the service account
            will only be accepted for non-Google Cloud plugins like OPDK.

        Shorthand Example:

            --actions=actionId=string,curationConfig={curationType=string,customCuration={curation=string}},scheduleCronExpression=string,scheduleTimeZone=string,serviceAccount=string --actions=actionId=string,curationConfig={curationType=string,customCuration={curation=string}},scheduleCronExpression=string,scheduleTimeZone=string,serviceAccount=string

        JSON Example:

            --actions='[{"actionId": "string", "curationConfig": {"curationType": "string", "customCuration": {"curation": "string"}}, "scheduleCronExpression": "string", "scheduleTimeZone": "string", "serviceAccount": "string"}]'

        File Example:

            --actions=path_to_file.(yaml|json)

     --display-name=DISPLAY_NAME
        The display name for this plugin instance. Max length is 255
        characters.

OPTIONAL FLAGS
     --additional-config=[ADDITIONAL_CONFIG,...]
        The additional information for this plugin instance corresponding to
        the additional config template of the plugin. This information will be
        sent to plugin hosting service on each call to plugin hosted service.
        The key will be the config_variable_template.display_name to uniquely
        identify the config variable.

         KEY
            Sets KEY value.

         VALUE
            Sets VALUE value.

             boolValue
                The config variable value in case of config variable of type
                boolean.

             enumValue
                The config variable value in case of config variable of type
                enum.

                 description
                    Description of the option.

                 displayName
                    Display name of the option.

                 id
                    Id of the option.

             intValue
                The config variable value in case of config variable of type
                integer.

             multiIntValues
                The config variable value in case of config variable of type
                multi integer.

                 values
                    The config variable value of data type multi int.

             multiSelectValues
                The config variable value in case of config variable of type
                multi select.

                 values
                    The config variable value of data type multi select.

                     description
                        Description of the option.

                     displayName
                        Display name of the option.

                     id
                        Id of the option.

             multiStringValues
                The config variable value in case of config variable of type
                multi string.

                 values
                    The config variable value of data type multi string.

             secretValue
                The config variable value in case of config variable of type
                secret.

                 secretVersion
                    The resource name of the secret version in the format,
                    format as: projects/*/secrets/*/versions/*.

             stringValue
                The config variable value in case of config variable of type
                string.

        Shorthand Example:

            --additional-config=string={boolValue=boolean,enumValue={description=string,displayName=string,id=string},intValue=int,multiIntValues={values=[int]},multiSelectValues={values=[{description=string,displayName=string,id=string}]},multiStringValues={values=[string]},secretValue={secretVersion=string},stringValue=string}

        JSON Example:

            --additional-config='{"string": {"boolValue": boolean, "enumValue": {"description": "string", "displayName": "string", "id": "string"}, "intValue": int, "multiIntValues": {"values": [int]}, "multiSelectValues": {"values": [{"description": "string", "displayName": "string", "id": "string"}]}, "multiStringValues": {"values": ["string"]}, "secretValue": {"secretVersion": "string"}, "stringValue": "string"}}'

        File Example:

            --additional-config=path_to_file.(yaml|json)

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --source-environments-config=[SOURCE_ENVIRONMENTS_CONFIG,...]
        The source environment's config present in the gateway instance linked
        to the plugin instance. The key is the source_environment name from the
        SourceEnvironment message.

         KEY
            Sets KEY value.

         VALUE
            Sets VALUE value.

             createTime
                The time at which the environment was created at the source.

             sourceEnvironment
                The name of the environment at the source. This should map to
                [Deployment][google.cloud.apihub.v1.SourceEnvironment.source_environment].

             sourceEnvironmentUri
                The location where additional information about source
                environments can be found. The location should be relative path
                of the environment manifest with respect to a plugin instance.

             updateTime
                The time at which the environment was last updated at the
                source.

        Shorthand Example:

            --source-environments-config=string={createTime=string,sourceEnvironment=string,sourceEnvironmentUri=string,updateTime=string}

        JSON Example:

            --source-environments-config='{"string": {"createTime": "string", "sourceEnvironment": "string", "sourceEnvironmentUri": "string", "updateTime": "string"}}'

        File Example:

            --source-environments-config=path_to_file.(yaml|json)

     --source-project-id=SOURCE_PROJECT_ID
        The source project id of the plugin instance. This will be the id of
        runtime project in case of Google Cloud based plugins and org id in
        case of non-Google Cloud based plugins. This field will be a required
        field for Google provided on-ramp plugins.

     AuthConfig represents the authentication information.

     --auth-config-type=AUTH_CONFIG_TYPE
        The authentication type. AUTH_CONFIG_TYPE must be one of:

         api-key
            API Key authentication.
         google-service-account
            Google service account authentication.
         no-auth
            No authentication.
         oauth2-client-credentials
            Oauth 2.0 client credentials grant authentication.
         user-password
            Username and password authentication.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     Arguments for the config.

     At most one of these can be specified:

       Config for authentication with API key.

       --api-key-config-http-element-location=API_KEY_CONFIG_HTTP_ELEMENT_LOCATION
          The location of the API key. The default value is QUERY.
          API_KEY_CONFIG_HTTP_ELEMENT_LOCATION must be one of:

           body
              Element is in the HTTP request body.
           cookie
              Element is in the HTTP request cookie.
           header
              Element is in the HTTP request header.
           path
              Element is in the HTTP request path.
           query
              Element is in the HTTP request query.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --api-key-config-name=API_KEY_CONFIG_NAME
          The parameter name of the API key. E.g. If the API request is
          "https://example.com/act?api_key=<API KEY>", "api_key" would be the
          parameter name.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Secret provides a reference to entries in Secret Manager.

       This must be specified.

         --api-key-config-secret-version=API_KEY_CONFIG_SECRET_VERSION
            The resource name of the secret version in the format, format as:
            projects/*/secrets/*/versions/*.

       Parameters to support Oauth 2.0 client credentials grant authentication.
       See https://tools.ietf.org/html/rfc6749#section-1.3.4 for more details.

       --oauth2-client-credentials-config-id=OAUTH2_CLIENT_CREDENTIALS_CONFIG_ID
          The client identifier.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Secret provides a reference to entries in Secret Manager.

       This must be specified.

         --oauth2-client-credentials-config-secret-version=OAUTH2_CLIENT_CREDENTIALS_CONFIG_SECRET_VERSION
            The resource name of the secret version in the format, format as:
            projects/*/secrets/*/versions/*.

       Parameters to support Username and Password Authentication.

       Secret provides a reference to entries in Secret Manager.

       This must be specified.

         --user-password-config-secret-version=USER_PASSWORD_CONFIG_SECRET_VERSION
            The resource name of the secret version in the format, format as:
            projects/*/secrets/*/versions/*.

       --user-password-config-username=USER_PASSWORD_CONFIG_USERNAME
          Username.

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

        $ gcloud alpha apihub plugins instances create
```

### gcloud apihub plugins instances delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `PLUGIN_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub plugins instances delete - delete a Plugin Instance

SYNOPSIS
    gcloud apihub plugins instances delete
        (INSTANCE : --location=LOCATION --plugin=PLUGIN) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a plugin instance

EXAMPLES
    To delete a plugin instance with the ID INSTANCE_ID for plugin PLUGIN_ID,
    run:

        $ gcloud apihub plugins instances delete INSTANCE_ID \
            --plugin=PLUGIN_ID --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     Instance resource - The name of the plugin instance to delete. Format:
     projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the instance resource.

          To set the location attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --plugin=PLUGIN
          The plugin id of the instance resource.

          To set the plugin attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --plugin on the command line.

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
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub plugins instances delete
```

### gcloud apihub plugins instances describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `PLUGIN_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub plugins instances describe - describe a Plugin Instance

SYNOPSIS
    gcloud apihub plugins instances describe
        (INSTANCE : --location=LOCATION --plugin=PLUGIN) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a plugin instance

EXAMPLES
    To describe a plugin instance with the ID INSTANCE_ID for plugin PLUGIN_ID,
    run:

        $ gcloud apihub plugins instances describe INSTANCE_ID \
            --plugin=PLUGIN_ID --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     Instance resource - The name of the plugin instance to retrieve. Format:
     projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the instance resource.

          To set the location attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --plugin=PLUGIN
          The plugin id of the instance resource.

          To set the plugin attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --plugin on the command line.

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

        $ gcloud alpha apihub plugins instances describe
```

### gcloud apihub plugins instances list

```text
NAME
    gcloud apihub plugins instances list - list Plugin Instances

SYNOPSIS
    gcloud apihub plugins instances list
        (--plugin=PLUGIN : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List plugin instances

EXAMPLES
    To list all plugin instances for plugin my-plugin, run:

        $ gcloud apihub plugins instances list --plugin=my-plugin \
            --project=my-project --location=us-central1

REQUIRED FLAGS
     Plugin resource - The parent resource where this plugin will be created.
     Format: projects/{project}/locations/{location}/plugins/{plugin}. To list
     plugin instances for multiple plugins, use the - character instead of the
     plugin ID. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --plugin on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --plugin=PLUGIN
          ID of the plugin or fully qualified identifier for the plugin.

          To set the plugin attribute:
          + provide the argument --plugin on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location id of the plugin resource.

          To set the location attribute:
          + provide the argument --plugin on the command line with a fully
            specified name;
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

        $ gcloud alpha apihub plugins instances list
```

### gcloud apihub plugins instances manage-source-data

Adapted (not in the official docs): in this help text, the `gcloud apihub plugins instances manage-source-data` example adds the arguments that the SYNOPSIS requires (`INSTANCE --location=LOCATION --plugin=PLUGIN --action=upload --data=DATA --data-type=environment-manifest --relative-path=RELATIVE_PATH`), with values that the flag descriptions list for the flags that take one of a list of values (`--action=upload`, `--data-type=environment-manifest`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub plugins instances manage-source-data - manage pluginInstances

SYNOPSIS
    gcloud apihub plugins instances manage-source-data
        (INSTANCE : --location=LOCATION --plugin=PLUGIN) --action=ACTION
        --data=DATA --data-type=DATA_TYPE --relative-path=RELATIVE_PATH
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    manage pluginInstances

EXAMPLES
    To manage all pluginInstances, run:

        $ gcloud apihub plugins instances manage-source-data INSTANCE --location=LOCATION --plugin=PLUGIN --action=upload --data=DATA --data-type=environment-manifest --relative-path=RELATIVE_PATH --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - The name of the plugin instance for which data needs
     to be managed. Format:
     projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the instance resource.

          To set the location attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --plugin=PLUGIN
          The plugin id of the instance resource.

          To set the plugin attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --plugin on the command line.

REQUIRED FLAGS
     --action=ACTION
        Action to be performed. ACTION must be one of:

         delete
            Delete data.
         upload
            Upload or upsert data.

     --data=DATA
        Data to be managed.

     --data-type=DATA_TYPE
        Type of data to be managed. DATA_TYPE must be one of:

         environment-manifest
            Environment manifest.
         proxy-bundle
            Proxy bundle.
         proxy-deployment-manifest
            Proxy deployment manifest.
         shared-flow-bundle
            Shared flow bundle.

     --relative-path=RELATIVE_PATH
        Relative path of data being managed for a given plugin instance.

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

        $ gcloud alpha apihub plugins instances manage-source-data
```

### gcloud apihub plugins instances update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `PLUGIN_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub plugins instances update - update a Plugin Instance

SYNOPSIS
    gcloud apihub plugins instances update
        (INSTANCE : --location=LOCATION --plugin=PLUGIN)
        [--display-name=DISPLAY_NAME] [--source-project-id=SOURCE_PROJECT_ID]
        [--actions=[actionId=ACTIONID],[curationConfig=CURATIONCONFIG],
          [scheduleCronExpression=SCHEDULECRONEXPRESSION],
          [scheduleTimeZone=SCHEDULETIMEZONE],[serviceAccount=SERVICEACCOUNT]
          | --add-actions=[actionId=ACTIONID],[curationConfig=CURATIONCONFIG],
          [scheduleCronExpression=SCHEDULECRONEXPRESSION],
          [scheduleTimeZone=SCHEDULETIMEZONE],[serviceAccount=SERVICEACCOUNT]
          --clear-actions
          | --remove-actions=[actionId=ACTIONID],
          [curationConfig=CURATIONCONFIG],
          [scheduleCronExpression=SCHEDULECRONEXPRESSION],
          [scheduleTimeZone=SCHEDULETIMEZONE],[serviceAccount=SERVICEACCOUNT]]
        [--additional-config=[ADDITIONAL_CONFIG,...]
          | --update-additional-config=[UPDATE_ADDITIONAL_CONFIG,...]
          --clear-additional-config
          | --remove-additional-config=REMOVE_ADDITIONAL_CONFIG]
        [--auth-config-type=AUTH_CONFIG_TYPE --clear-auth-config
          --api-key-config-http-element-location=API_KEY_CONFIG_HTTP_ELEMENT_LOCATION --api-key-config-name=API_KEY_CONFIG_NAME --api-key-config-secret-version=API_KEY_CONFIG_SECRET_VERSION | --oauth2-client-credentials-config-id=OAUTH2_CLIENT_CREDENTIALS_CONFIG_ID --oauth2-client-credentials-config-secret-version=OAUTH2_CLIENT_CREDENTIALS_CONFIG_SECRET_VERSION | --user-password-config-secret-version=USER_PASSWORD_CONFIG_SECRET_VERSION --user-password-config-username=USER_PASSWORD_CONFIG_USERNAME]
        [--source-environments-config=[SOURCE_ENVIRONMENTS_CONFIG,...]
          | --update-source-environments-config=[UPDATE_SOURCE_ENVIRONMENTS_CONFIG,
          ...] --clear-source-environments-config
          | --remove-source-environments-config=REMOVE_SOURCE_ENVIRONMENTS_CONFIG]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a plugin instance

EXAMPLES
    To update the display name of a plugin instance with the ID INSTANCE_ID,
    run:

        $ gcloud apihub plugins instances update INSTANCE_ID \
            --plugin=PLUGIN_ID --display-name="New Instance Name" \
            --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     Instance resource - Identifier. The unique name of the plugin instance
     resource. Format:
     projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the instance resource.

          To set the location attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --plugin=PLUGIN
          The plugin id of the instance resource.

          To set the plugin attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --plugin on the command line.

FLAGS
     --display-name=DISPLAY_NAME
        The display name for this plugin instance. Max length is 255
        characters.

     --source-project-id=SOURCE_PROJECT_ID
        The source project id of the plugin instance. This will be the id of
        runtime project in case of Google Cloud based plugins and org id in
        case of non-Google Cloud based plugins. This field will be a required
        field for Google provided on-ramp plugins.

     Update actions.

     At most one of these can be specified:

       --actions=[actionId=ACTIONID],[curationConfig=CURATIONCONFIG],[scheduleCronExpression=SCHEDULECRONEXPRESSION],[scheduleTimeZone=SCHEDULETIMEZONE],[serviceAccount=SERVICEACCOUNT]
          Set actions to new value. The action status for the plugin instance.

           actionId
              This should map to one of the [action
              id][google.cloud.apihub.v1.PluginActionConfig.id] specified in
              [actions_config][google.cloud.apihub.v1.Plugin.actions_config] in
              the plugin.

           curationConfig
              This configuration should be provided if the plugin action is
              publishing data to API hub curate layer.

               curationType
                  The curation type for this plugin instance.

               customCuration
                  Custom curation information for this plugin instance.

                   curation
                      The unique name of the curation resource. This will be
                      the name of the curation resource in the format:
                      projects/{project}/locations/{location}/curations/{curation}.

           scheduleCronExpression
              The schedule for this plugin instance action. This can only be
              set if the plugin supports API_HUB_SCHEDULE_TRIGGER mode for this
              action.

           scheduleTimeZone
              The time zone for the schedule cron expression. If not provided,
              UTC will be used.

           serviceAccount
              The service account used to publish data. Note, the service
              account will only be accepted for non-Google Cloud plugins like
              OPDK.

          Shorthand Example:

              --actions=actionId=string,curationConfig={curationType=string,customCuration={curation=string}},scheduleCronExpression=string,scheduleTimeZone=string,serviceAccount=string --actions=actionId=string,curationConfig={curationType=string,customCuration={curation=string}},scheduleCronExpression=string,scheduleTimeZone=string,serviceAccount=string

          JSON Example:

              --actions='[{"actionId": "string", "curationConfig": {"curationType": "string", "customCuration": {"curation": "string"}}, "scheduleCronExpression": "string", "scheduleTimeZone": "string", "serviceAccount": "string"}]'

          File Example:

              --actions=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --add-actions=[actionId=ACTIONID],[curationConfig=CURATIONCONFIG],[scheduleCronExpression=SCHEDULECRONEXPRESSION],[scheduleTimeZone=SCHEDULETIMEZONE],[serviceAccount=SERVICEACCOUNT]
            Add new value to actions list. The action status for the plugin
            instance.

             actionId
                This should map to one of the [action
                id][google.cloud.apihub.v1.PluginActionConfig.id] specified in
                [actions_config][google.cloud.apihub.v1.Plugin.actions_config]
                in the plugin.

             curationConfig
                This configuration should be provided if the plugin action is
                publishing data to API hub curate layer.

                 curationType
                    The curation type for this plugin instance.

                 customCuration
                    Custom curation information for this plugin instance.

                     curation
                        The unique name of the curation resource. This will be
                        the name of the curation resource in the format:
                        projects/{project}/locations/{location}/curations/{curation}.

             scheduleCronExpression
                The schedule for this plugin instance action. This can only be
                set if the plugin supports API_HUB_SCHEDULE_TRIGGER mode for
                this action.

             scheduleTimeZone
                The time zone for the schedule cron expression. If not
                provided, UTC will be used.

             serviceAccount
                The service account used to publish data. Note, the service
                account will only be accepted for non-Google Cloud plugins like
                OPDK.

            Shorthand Example:

                --add-actions=actionId=string,curationConfig={curationType=string,customCuration={curation=string}},scheduleCronExpression=string,scheduleTimeZone=string,serviceAccount=string --add-actions=actionId=string,curationConfig={curationType=string,customCuration={curation=string}},scheduleCronExpression=string,scheduleTimeZone=string,serviceAccount=string

            JSON Example:

                --add-actions='[{"actionId": "string", "curationConfig": {"curationType": "string", "customCuration": {"curation": "string"}}, "scheduleCronExpression": "string", "scheduleTimeZone": "string", "serviceAccount": "string"}]'

            File Example:

                --add-actions=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-actions
              Clear actions value and set to empty list.

           --remove-actions=[actionId=ACTIONID],[curationConfig=CURATIONCONFIG],[scheduleCronExpression=SCHEDULECRONEXPRESSION],[scheduleTimeZone=SCHEDULETIMEZONE],[serviceAccount=SERVICEACCOUNT]
              Remove existing value from actions list. The action status for
              the plugin instance.

               actionId
                  This should map to one of the [action
                  id][google.cloud.apihub.v1.PluginActionConfig.id] specified
                  in
                  [actions_config][google.cloud.apihub.v1.Plugin.actions_config]
                  in the plugin.

               curationConfig
                  This configuration should be provided if the plugin action is
                  publishing data to API hub curate layer.

                   curationType
                      The curation type for this plugin instance.

                   customCuration
                      Custom curation information for this plugin instance.

                       curation
                          The unique name of the curation resource. This will
                          be the name of the curation resource in the format:
                          projects/{project}/locations/{location}/curations/{curation}.

               scheduleCronExpression
                  The schedule for this plugin instance action. This can only
                  be set if the plugin supports API_HUB_SCHEDULE_TRIGGER mode
                  for this action.

               scheduleTimeZone
                  The time zone for the schedule cron expression. If not
                  provided, UTC will be used.

               serviceAccount
                  The service account used to publish data. Note, the service
                  account will only be accepted for non-Google Cloud plugins
                  like OPDK.

              Shorthand Example:

                  --remove-actions=actionId=string,curationConfig={curationType=string,customCuration={curation=string}},scheduleCronExpression=string,scheduleTimeZone=string,serviceAccount=string --remove-actions=actionId=string,curationConfig={curationType=string,customCuration={curation=string}},scheduleCronExpression=string,scheduleTimeZone=string,serviceAccount=string

              JSON Example:

                  --remove-actions='[{"actionId": "string", "curationConfig": {"curationType": "string", "customCuration": {"curation": "string"}}, "scheduleCronExpression": "string", "scheduleTimeZone": "string", "serviceAccount": "string"}]'

              File Example:

                  --remove-actions=path_to_file.(yaml|json)

     Update additional_config.

     At most one of these can be specified:

       --additional-config=[ADDITIONAL_CONFIG,...]
          Set additional_config to new value. The additional information for
          this plugin instance corresponding to the additional config template
          of the plugin. This information will be sent to plugin hosting
          service on each call to plugin hosted service. The key will be the
          config_variable_template.display_name to uniquely identify the config
          variable.

           KEY
              Sets KEY value.

           VALUE
              Sets VALUE value.

               boolValue
                  The config variable value in case of config variable of type
                  boolean.

               enumValue
                  The config variable value in case of config variable of type
                  enum.

                   description
                      Description of the option.

                   displayName
                      Display name of the option.

                   id
                      Id of the option.

               intValue
                  The config variable value in case of config variable of type
                  integer.

               multiIntValues
                  The config variable value in case of config variable of type
                  multi integer.

                   values
                      The config variable value of data type multi int.

               multiSelectValues
                  The config variable value in case of config variable of type
                  multi select.

                   values
                      The config variable value of data type multi select.

                       description
                          Description of the option.

                       displayName
                          Display name of the option.

                       id
                          Id of the option.

               multiStringValues
                  The config variable value in case of config variable of type
                  multi string.

                   values
                      The config variable value of data type multi string.

               secretValue
                  The config variable value in case of config variable of type
                  secret.

                   secretVersion
                      The resource name of the secret version in the format,
                      format as: projects/*/secrets/*/versions/*.

               stringValue
                  The config variable value in case of config variable of type
                  string.

          Shorthand Example:

              --additional-config=string={boolValue=boolean,enumValue={description=string,displayName=string,id=string},intValue=int,multiIntValues={values=[int]},multiSelectValues={values=[{description=string,displayName=string,id=string}]},multiStringValues={values=[string]},secretValue={secretVersion=string},stringValue=string}

          JSON Example:

              --additional-config='{"string": {"boolValue": boolean, "enumValue": {"description": "string", "displayName": "string", "id": "string"}, "intValue": int, "multiIntValues": {"values": [int]}, "multiSelectValues": {"values": [{"description": "string", "displayName": "string", "id": "string"}]}, "multiStringValues": {"values": ["string"]}, "secretValue": {"secretVersion": "string"}, "stringValue": "string"}}'

          File Example:

              --additional-config=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-additional-config=[UPDATE_ADDITIONAL_CONFIG,...]
            Update additional_config value or add key value pair. The
            additional information for this plugin instance corresponding to
            the additional config template of the plugin. This information will
            be sent to plugin hosting service on each call to plugin hosted
            service. The key will be the config_variable_template.display_name
            to uniquely identify the config variable.

             KEY
                Sets KEY value.

             VALUE
                Sets VALUE value.

                 boolValue
                    The config variable value in case of config variable of
                    type boolean.

                 enumValue
                    The config variable value in case of config variable of
                    type enum.

                     description
                        Description of the option.

                     displayName
                        Display name of the option.

                     id
                        Id of the option.

                 intValue
                    The config variable value in case of config variable of
                    type integer.

                 multiIntValues
                    The config variable value in case of config variable of
                    type multi integer.

                     values
                        The config variable value of data type multi int.

                 multiSelectValues
                    The config variable value in case of config variable of
                    type multi select.

                     values
                        The config variable value of data type multi select.

                         description
                            Description of the option.

                         displayName
                            Display name of the option.

                         id
                            Id of the option.

                 multiStringValues
                    The config variable value in case of config variable of
                    type multi string.

                     values
                        The config variable value of data type multi string.

                 secretValue
                    The config variable value in case of config variable of
                    type secret.

                     secretVersion
                        The resource name of the secret version in the format,
                        format as: projects/*/secrets/*/versions/*.

                 stringValue
                    The config variable value in case of config variable of
                    type string.

            Shorthand Example:

                --update-additional-config=string={boolValue=boolean,enumValue={description=string,displayName=string,id=string},intValue=int,multiIntValues={values=[int]},multiSelectValues={values=[{description=string,displayName=string,id=string}]},multiStringValues={values=[string]},secretValue={secretVersion=string},stringValue=string}

            JSON Example:

                --update-additional-config='{"string": {"boolValue": boolean, "enumValue": {"description": "string", "displayName": "string", "id": "string"}, "intValue": int, "multiIntValues": {"values": [int]}, "multiSelectValues": {"values": [{"description": "string", "displayName": "string", "id": "string"}]}, "multiStringValues": {"values": ["string"]}, "secretValue": {"secretVersion": "string"}, "stringValue": "string"}}'

            File Example:

                --update-additional-config=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-additional-config
              Clear additional_config value and set to empty map.

           --remove-additional-config=REMOVE_ADDITIONAL_CONFIG
              Remove existing value from map additional_config. Sets
              remove_additional_config value.

              Shorthand Example:

                  --remove-additional-config=string,string

              JSON Example:

                  --remove-additional-config=["string"]

              File Example:

                  --remove-additional-config=path_to_file.(yaml|json)

     AuthConfig represents the authentication information.

     --auth-config-type=AUTH_CONFIG_TYPE
        The authentication type. AUTH_CONFIG_TYPE must be one of:

         api-key
            API Key authentication.
         google-service-account
            Google service account authentication.
         no-auth
            No authentication.
         oauth2-client-credentials
            Oauth 2.0 client credentials grant authentication.
         user-password
            Username and password authentication.

     --clear-auth-config
        Set googleCloudApihubV1PluginInstance.authConfig back to default value.

     Arguments for the config.

     At most one of these can be specified:

       Config for authentication with API key.

       --api-key-config-http-element-location=API_KEY_CONFIG_HTTP_ELEMENT_LOCATION
          The location of the API key. The default value is QUERY.
          API_KEY_CONFIG_HTTP_ELEMENT_LOCATION must be one of:

           body
              Element is in the HTTP request body.
           cookie
              Element is in the HTTP request cookie.
           header
              Element is in the HTTP request header.
           path
              Element is in the HTTP request path.
           query
              Element is in the HTTP request query.

       --api-key-config-name=API_KEY_CONFIG_NAME
          The parameter name of the API key. E.g. If the API request is
          "https://example.com/act?api_key=<API KEY>", "api_key" would be the
          parameter name.

       Secret provides a reference to entries in Secret Manager.

       --api-key-config-secret-version=API_KEY_CONFIG_SECRET_VERSION
          The resource name of the secret version in the format, format as:
          projects/*/secrets/*/versions/*.

       Parameters to support Oauth 2.0 client credentials grant authentication.
       See https://tools.ietf.org/html/rfc6749#section-1.3.4 for more details.

       --oauth2-client-credentials-config-id=OAUTH2_CLIENT_CREDENTIALS_CONFIG_ID
          The client identifier.

       Secret provides a reference to entries in Secret Manager.

       --oauth2-client-credentials-config-secret-version=OAUTH2_CLIENT_CREDENTIALS_CONFIG_SECRET_VERSION
          The resource name of the secret version in the format, format as:
          projects/*/secrets/*/versions/*.

       Parameters to support Username and Password Authentication.

       Secret provides a reference to entries in Secret Manager.

       --user-password-config-secret-version=USER_PASSWORD_CONFIG_SECRET_VERSION
          The resource name of the secret version in the format, format as:
          projects/*/secrets/*/versions/*.

       --user-password-config-username=USER_PASSWORD_CONFIG_USERNAME
          Username.

     Update source_environments_config.

     At most one of these can be specified:

       --source-environments-config=[SOURCE_ENVIRONMENTS_CONFIG,...]
          Set source_environments_config to new value. The source environment's
          config present in the gateway instance linked to the plugin instance.
          The key is the source_environment name from the SourceEnvironment
          message.

           KEY
              Sets KEY value.

           VALUE
              Sets VALUE value.

               createTime
                  The time at which the environment was created at the source.

               sourceEnvironment
                  The name of the environment at the source. This should map to
                  [Deployment][google.cloud.apihub.v1.SourceEnvironment.source_environment].

               sourceEnvironmentUri
                  The location where additional information about source
                  environments can be found. The location should be relative
                  path of the environment manifest with respect to a plugin
                  instance.

               updateTime
                  The time at which the environment was last updated at the
                  source.

          Shorthand Example:

              --source-environments-config=string={createTime=string,sourceEnvironment=string,sourceEnvironmentUri=string,updateTime=string}

          JSON Example:

              --source-environments-config='{"string": {"createTime": "string", "sourceEnvironment": "string", "sourceEnvironmentUri": "string", "updateTime": "string"}}'

          File Example:

              --source-environments-config=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-source-environments-config=[UPDATE_SOURCE_ENVIRONMENTS_CONFIG,...]
            Update source_environments_config value or add key value pair. The
            source environment's config present in the gateway instance linked
            to the plugin instance. The key is the source_environment name from
            the SourceEnvironment message.

             KEY
                Sets KEY value.

             VALUE
                Sets VALUE value.

                 createTime
                    The time at which the environment was created at the
                    source.

                 sourceEnvironment
                    The name of the environment at the source. This should map
                    to
                    [Deployment][google.cloud.apihub.v1.SourceEnvironment.source_environment].

                 sourceEnvironmentUri
                    The location where additional information about source
                    environments can be found. The location should be relative
                    path of the environment manifest with respect to a plugin
                    instance.

                 updateTime
                    The time at which the environment was last updated at the
                    source.

            Shorthand Example:

                --update-source-environments-config=string={createTime=string,sourceEnvironment=string,sourceEnvironmentUri=string,updateTime=string}

            JSON Example:

                --update-source-environments-config='{"string": {"createTime": "string", "sourceEnvironment": "string", "sourceEnvironmentUri": "string", "updateTime": "string"}}'

            File Example:

                --update-source-environments-config=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-source-environments-config
              Clear source_environments_config value and set to empty map.

           --remove-source-environments-config=REMOVE_SOURCE_ENVIRONMENTS_CONFIG
              Remove existing value from map source_environments_config. Sets
              remove_source_environments_config value.

              Shorthand Example:

                  --remove-source-environments-config=string,string

              JSON Example:

                  --remove-source-environments-config=["string"]

              File Example:

                  --remove-source-environments-config=path_to_file.(yaml|json)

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

        $ gcloud alpha apihub plugins instances update
```

### gcloud alpha apihub plugins instances create

```text
NAME
    gcloud alpha apihub plugins instances create - create a Plugin Instance

SYNOPSIS
    gcloud alpha apihub plugins instances create
        (INSTANCE : --location=LOCATION --plugin=PLUGIN)
        --actions=[actionId=ACTIONID],[curationConfig=CURATIONCONFIG],
          [scheduleCronExpression=SCHEDULECRONEXPRESSION],
          [scheduleTimeZone=SCHEDULETIMEZONE],[serviceAccount=SERVICEACCOUNT]
        --display-name=DISPLAY_NAME
        [--additional-config=[ADDITIONAL_CONFIG,...]] [--async]
        [--source-environments-config=[SOURCE_ENVIRONMENTS_CONFIG,...]]
        [--source-project-id=SOURCE_PROJECT_ID]
        [--auth-config-type=AUTH_CONFIG_TYPE
          : --api-key-config-http-element-location=API_KEY_CONFIG_HTTP_ELEMENT_LOCATION --api-key-config-name=API_KEY_CONFIG_NAME --api-key-config-secret-version=API_KEY_CONFIG_SECRET_VERSION | --oauth2-client-credentials-config-id=OAUTH2_CLIENT_CREDENTIALS_CONFIG_ID --oauth2-client-credentials-config-secret-version=OAUTH2_CLIENT_CREDENTIALS_CONFIG_SECRET_VERSION | --user-password-config-secret-version=USER_PASSWORD_CONFIG_SECRET_VERSION --user-password-config-username=USER_PASSWORD_CONFIG_USERNAME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub plugins instances delete

```text
NAME
    gcloud alpha apihub plugins instances delete - delete a Plugin Instance

SYNOPSIS
    gcloud alpha apihub plugins instances delete
        (INSTANCE : --location=LOCATION --plugin=PLUGIN) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub plugins instances describe

```text
NAME
    gcloud alpha apihub plugins instances describe - describe a Plugin Instance

SYNOPSIS
    gcloud alpha apihub plugins instances describe
        (INSTANCE : --location=LOCATION --plugin=PLUGIN) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub plugins instances list

```text
NAME
    gcloud alpha apihub plugins instances list - list Plugin Instances

SYNOPSIS
    gcloud alpha apihub plugins instances list
        (--plugin=PLUGIN : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub plugins instances manage-source-data

```text
NAME
    gcloud alpha apihub plugins instances manage-source-data - manage
        pluginInstances

SYNOPSIS
    gcloud alpha apihub plugins instances manage-source-data
        (INSTANCE : --location=LOCATION --plugin=PLUGIN) --action=ACTION
        --data=DATA --data-type=DATA_TYPE --relative-path=RELATIVE_PATH
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apihub plugins instances create` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud apihub plugins instances create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the instance resource. |
| `gcloud apihub plugins instances create` | `--plugin=PLUGIN` | POSITIONAL ARGUMENTS | The plugin id of the instance resource. |
| `gcloud apihub plugins instances create` | `--actions=[actionId=ACTIONID],[curationConfig=CURATIONCONFIG],[scheduleCronExpression=SCHEDULECRONEXPRESSION],[scheduleTimeZone=SCHEDULETIMEZONE],[serviceAccount=SERVICEACCOUNT]` | REQUIRED FLAGS | Required, The action status for the plugin instance. |
| `gcloud apihub plugins instances create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | The display name for this plugin instance. |
| `gcloud apihub plugins instances create` | `--additional-config=[ADDITIONAL_CONFIG,...]` | OPTIONAL FLAGS | The additional information for this plugin instance corresponding to the additional config template of the plugin. |
| `gcloud apihub plugins instances create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud apihub plugins instances create` | `--source-environments-config=[SOURCE_ENVIRONMENTS_CONFIG,...]` | OPTIONAL FLAGS | The source environment's config present in the gateway instance linked to the plugin instance. |
| `gcloud apihub plugins instances create` | `--source-project-id=SOURCE_PROJECT_ID` | OPTIONAL FLAGS | The source project id of the plugin instance. |
| `gcloud apihub plugins instances create` | `--auth-config-type=AUTH_CONFIG_TYPE` | OPTIONAL FLAGS | The authentication type. |
| `gcloud apihub plugins instances create` | `--api-key-config-http-element-location=API_KEY_CONFIG_HTTP_ELEMENT_LOCATION` | OPTIONAL FLAGS | The location of the API key. |
| `gcloud apihub plugins instances create` | `--api-key-config-name=API_KEY_CONFIG_NAME` | OPTIONAL FLAGS | The parameter name of the API key. |
| `gcloud apihub plugins instances create` | `--api-key-config-secret-version=API_KEY_CONFIG_SECRET_VERSION` | OPTIONAL FLAGS | The resource name of the secret version in the format, format as: projects/\*/secrets/\*/versions/\*. |
| `gcloud apihub plugins instances create` | `--oauth2-client-credentials-config-id=OAUTH2_CLIENT_CREDENTIALS_CONFIG_ID` | OPTIONAL FLAGS | The client identifier. |
| `gcloud apihub plugins instances create` | `--oauth2-client-credentials-config-secret-version=OAUTH2_CLIENT_CREDENTIALS_CONFIG_SECRET_VERSION` | OPTIONAL FLAGS | The resource name of the secret version in the format, format as: projects/\*/secrets/\*/versions/\*. |
| `gcloud apihub plugins instances create` | `--user-password-config-secret-version=USER_PASSWORD_CONFIG_SECRET_VERSION` | OPTIONAL FLAGS | The resource name of the secret version in the format, format as: projects/\*/secrets/\*/versions/\*. |
| `gcloud apihub plugins instances create` | `--user-password-config-username=USER_PASSWORD_CONFIG_USERNAME` | OPTIONAL FLAGS | Username. |
| `gcloud apihub plugins instances delete` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud apihub plugins instances delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the instance resource. |
| `gcloud apihub plugins instances delete` | `--plugin=PLUGIN` | POSITIONAL ARGUMENTS | The plugin id of the instance resource. |
| `gcloud apihub plugins instances delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud apihub plugins instances describe` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud apihub plugins instances describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the instance resource. |
| `gcloud apihub plugins instances describe` | `--plugin=PLUGIN` | POSITIONAL ARGUMENTS | The plugin id of the instance resource. |
| `gcloud apihub plugins instances list` | `--plugin=PLUGIN` | REQUIRED FLAGS | ID of the plugin or fully qualified identifier for the plugin. |
| `gcloud apihub plugins instances list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the plugin resource. |
| `gcloud apihub plugins instances list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud apihub plugins instances list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud apihub plugins instances list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud apihub plugins instances list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud apihub plugins instances list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud apihub plugins instances manage-source-data` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud apihub plugins instances manage-source-data` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the instance resource. |
| `gcloud apihub plugins instances manage-source-data` | `--plugin=PLUGIN` | POSITIONAL ARGUMENTS | The plugin id of the instance resource. |
| `gcloud apihub plugins instances manage-source-data` | `--action=ACTION` | REQUIRED FLAGS | Action to be performed. |
| `gcloud apihub plugins instances manage-source-data` | `--data=DATA` | REQUIRED FLAGS | Data to be managed. |
| `gcloud apihub plugins instances manage-source-data` | `--data-type=DATA_TYPE` | REQUIRED FLAGS | Type of data to be managed. |
| `gcloud apihub plugins instances manage-source-data` | `--relative-path=RELATIVE_PATH` | REQUIRED FLAGS | Relative path of data being managed for a given plugin instance. |
| `gcloud apihub plugins instances update` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud apihub plugins instances update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the instance resource. |
| `gcloud apihub plugins instances update` | `--plugin=PLUGIN` | POSITIONAL ARGUMENTS | The plugin id of the instance resource. |
| `gcloud apihub plugins instances update` | `--display-name=DISPLAY_NAME` | FLAGS | The display name for this plugin instance. |
| `gcloud apihub plugins instances update` | `--source-project-id=SOURCE_PROJECT_ID` | FLAGS | The source project id of the plugin instance. |
| `gcloud apihub plugins instances update` | `--actions=[actionId=ACTIONID],[curationConfig=CURATIONCONFIG],[scheduleCronExpression=SCHEDULECRONEXPRESSION],[scheduleTimeZone=SCHEDULETIMEZONE],[serviceAccount=SERVICEACCOUNT]` | FLAGS | Set actions to new value. |
| `gcloud apihub plugins instances update` | `--add-actions=[actionId=ACTIONID],[curationConfig=CURATIONCONFIG],[scheduleCronExpression=SCHEDULECRONEXPRESSION],[scheduleTimeZone=SCHEDULETIMEZONE],[serviceAccount=SERVICEACCOUNT]` | FLAGS | Add new value to actions list. |
| `gcloud apihub plugins instances update` | `--clear-actions` | FLAGS | Clear actions value and set to empty list. |
| `gcloud apihub plugins instances update` | `--remove-actions=[actionId=ACTIONID],[curationConfig=CURATIONCONFIG],[scheduleCronExpression=SCHEDULECRONEXPRESSION],[scheduleTimeZone=SCHEDULETIMEZONE],[serviceAccount=SERVICEACCOUNT]` | FLAGS | Remove existing value from actions list. |
| `gcloud apihub plugins instances update` | `--additional-config=[ADDITIONAL_CONFIG,...]` | FLAGS | Set additional\_config to new value. |
| `gcloud apihub plugins instances update` | `--update-additional-config=[UPDATE_ADDITIONAL_CONFIG,...]` | FLAGS | Update additional\_config value or add key value pair. |
| `gcloud apihub plugins instances update` | `--clear-additional-config` | FLAGS | Clear additional\_config value and set to empty map. |
| `gcloud apihub plugins instances update` | `--remove-additional-config=REMOVE_ADDITIONAL_CONFIG` | FLAGS | Remove existing value from map additional\_config. |
| `gcloud apihub plugins instances update` | `--auth-config-type=AUTH_CONFIG_TYPE` | FLAGS | The authentication type. |
| `gcloud apihub plugins instances update` | `--clear-auth-config` | FLAGS | Set googleCloudApihubV1PluginInstance.authConfig back to default value. |
| `gcloud apihub plugins instances update` | `--api-key-config-http-element-location=API_KEY_CONFIG_HTTP_ELEMENT_LOCATION` | FLAGS | The location of the API key. |
| `gcloud apihub plugins instances update` | `--api-key-config-name=API_KEY_CONFIG_NAME` | FLAGS | The parameter name of the API key. |
| `gcloud apihub plugins instances update` | `--api-key-config-secret-version=API_KEY_CONFIG_SECRET_VERSION` | FLAGS | The resource name of the secret version in the format, format as: projects/\*/secrets/\*/versions/\*. |
| `gcloud apihub plugins instances update` | `--oauth2-client-credentials-config-id=OAUTH2_CLIENT_CREDENTIALS_CONFIG_ID` | FLAGS | The client identifier. |
| `gcloud apihub plugins instances update` | `--oauth2-client-credentials-config-secret-version=OAUTH2_CLIENT_CREDENTIALS_CONFIG_SECRET_VERSION` | FLAGS | The resource name of the secret version in the format, format as: projects/\*/secrets/\*/versions/\*. |
| `gcloud apihub plugins instances update` | `--user-password-config-secret-version=USER_PASSWORD_CONFIG_SECRET_VERSION` | FLAGS | The resource name of the secret version in the format, format as: projects/\*/secrets/\*/versions/\*. |
| `gcloud apihub plugins instances update` | `--user-password-config-username=USER_PASSWORD_CONFIG_USERNAME` | FLAGS | Username. |
| `gcloud apihub plugins instances update` | `--source-environments-config=[SOURCE_ENVIRONMENTS_CONFIG,...]` | FLAGS | Set source\_environments\_config to new value. |
| `gcloud apihub plugins instances update` | `--update-source-environments-config=[UPDATE_SOURCE_ENVIRONMENTS_CONFIG,...]` | FLAGS | Update source\_environments\_config value or add key value pair. |
| `gcloud apihub plugins instances update` | `--clear-source-environments-config` | FLAGS | Clear source\_environments\_config value and set to empty map. |
| `gcloud apihub plugins instances update` | `--remove-source-environments-config=REMOVE_SOURCE_ENVIRONMENTS_CONFIG` | FLAGS | Remove existing value from map source\_environments\_config. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`, `PLUGIN_ID`), also in their descriptions.
- Corrected from the official docs (examples that give only the command): the example of `gcloud apihub plugins instances manage-source-data` (added: `INSTANCE --location=LOCATION --plugin=PLUGIN --action=upload --data=DATA --data-type=environment-manifest --relative-path=RELATIVE_PATH`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Adapted from the official docs (values from a list): the `gcloud apihub plugins instances manage-source-data` example passes `--action=upload`, `--data-type=environment-manifest`: gcloud rejects a placeholder for a flag that takes one of a list of values, so the example uses a value that the flag description lists (not one that deletes or disables, where the list has another value). Choose the values for your task from the flag descriptions on this page.
- Corrected from the official docs: the example of `gcloud apihub plugins instances create` in `gcloud help` passes the new ID as `--plugin-instance=my-instance`, but the SYNOPSIS takes it as the positional `INSTANCE` and gcloud 593.0.0 rejects the example ("unrecognized arguments: --plugin-instance=my-instance"); with the ID as the positional argument, gcloud 593.0.0 still requires `--actions` ("argument --actions: Must be specified."), which the example omits. This page adds `--actions=actionId=ACTION_ID`, where `ACTION_ID` is one of the action IDs in the `actions_config` of the plugin (the `actionId` description of `--actions`). The DESCRIPTION of the command says "The positional argument for Plugin Instance ID is currently not supported. Please use the --plugin-instance flag to specify the Plugin Instance ID.", but gcloud 593.0.0 has no `--plugin-instance` flag; the command definition (`lib/surface/apihub/plugins/instances/_partials/_create_ga.yaml`: `is_positional: true`, `request_id_field: pluginInstanceId`) takes the ID only as the positional argument. This page passes `my-instance` as the positional argument (Adapted; the parse was checked with gcloud 593.0.0, the service behavior was not).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/plugins/instances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
