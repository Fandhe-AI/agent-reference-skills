---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/plugins/create
---

# gcloud apihub plugins create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apihub plugins create

Adapted (not in the official docs): in this help text, the `create` example is removed (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub plugins create - create a Plugin

SYNOPSIS
    gcloud apihub plugins create (PLUGIN : --location=LOCATION)
        --display-name=DISPLAY_NAME
        [--actions-config=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[triggerMode=TRIGGERMODE]]
        [--description=DESCRIPTION]
        [--documentation-external-uri=DOCUMENTATION_EXTERNAL_URI]
        [--gateway-type=GATEWAY_TYPE]
        [--hosting-service-uri=HOSTING_SERVICE_URI]
        [--plugin-category=PLUGIN_CATEGORY]
        [--auth-config-template-supported-types=[AUTH_CONFIG_TEMPLATE_SUPPORTED_TYPES,
          ...]
          --config-template-additional=[description=DESCRIPTION],
          [enumOptions=ENUMOPTIONS],[id=ID],
          [multiSelectOptions=MULTISELECTOPTIONS],[required=REQUIRED],
          [validationRegex=VALIDATIONREGEX],[valueType=VALUETYPE]]
        [--enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --json-values=[JSON_VALUES,...]
          | --string-values=[STRING_VALUES,...]
          | --uri-values=[URI_VALUES,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a plugin

    Note: The positional argument for Plugin ID is currently not supported.
    Please use the --plugin flag to specify the Plugin ID.

POSITIONAL ARGUMENTS
     Plugin resource - Identifier. The name of the plugin. Format:
     projects/{project}/locations/{location}/plugins/{plugin} The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument plugin on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PLUGIN
          ID of the plugin or fully qualified identifier for the plugin.

          To set the plugin attribute:
          + provide the argument plugin on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the plugin resource.

          To set the location attribute:
          + provide the argument plugin on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        The display name of the plugin. Max length is 50 characters (Unicode
        code points).

OPTIONAL FLAGS
     --actions-config=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[triggerMode=TRIGGERMODE]
        The configuration of actions supported by the plugin. **REQUIRED**:
        This field must be provided when creating or updating a Plugin. The
        server will reject requests if this field is missing.

         description
            The description of the operation performed by the action.

         displayName
            The display name of the action.

         id
            The id of the action.

         triggerMode
            The trigger mode supported by the action.

        Shorthand Example:

            --actions-config=description=string,displayName=string,id=string,triggerMode=string --actions-config=description=string,displayName=string,id=string,triggerMode=string

        JSON Example:

            --actions-config='[{"description": "string", "displayName": "string", "id": "string", "triggerMode": "string"}]'

        File Example:

            --actions-config=path_to_file.(yaml|json)

     --description=DESCRIPTION
        The plugin description. Max length is 2000 characters (Unicode code
        points).

     Documentation details.

     --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI
        The uri of the externally hosted documentation.

     --gateway-type=GATEWAY_TYPE
        The type of the gateway. GATEWAY_TYPE must be one of:

         api-discovery
            The gateway type is API Discovery.
         apigee-edge-private-cloud
            The gateway type is Apigee Edge Private Cloud.
         apigee-edge-public-cloud
            The gateway type is Apigee Edge Public Cloud.
         apigee-x-and-hybrid
            The gateway type is Apigee X and Hybrid.
         cloud-api-gateway
            The gateway type is Cloud API Gateway.
         cloud-endpoints
            The gateway type is Cloud Endpoints.
         others
            The gateway type for any other types of gateways.

     The information related to the service implemented by the plugin
     developer, used to invoke the plugin's functionality.

     --hosting-service-uri=HOSTING_SERVICE_URI
        The URI of the service implemented by the plugin developer, used to
        invoke the plugin's functionality. This information is only required
        for user defined plugins.

     --plugin-category=PLUGIN_CATEGORY
        The category of the plugin, identifying its primary category or
        purpose. This field is required for all plugins. PLUGIN_CATEGORY must
        be one of:

         api-gateway
            API_GATEWAY plugins represent plugins built for API Gateways like
            Apigee.
         api-producer
            API_PRODUCER plugins represent plugins built for API Producers like
            Cloud Run, Application Integration etc.

     ConfigTemplate represents the configuration template for a plugin.

     AuthConfigTemplate represents the authentication template for a plugin.

     --auth-config-template-supported-types=[AUTH_CONFIG_TEMPLATE_SUPPORTED_TYPES,...]
        The list of authentication types supported by the plugin.
        AUTH_CONFIG_TEMPLATE_SUPPORTED_TYPES must be one of:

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

     --config-template-additional=[description=DESCRIPTION],[enumOptions=ENUMOPTIONS],[id=ID],[multiSelectOptions=MULTISELECTOPTIONS],[required=REQUIRED],[validationRegex=VALIDATIONREGEX],[valueType=VALUETYPE]
        The list of additional configuration variables for the plugin's
        configuration.

         description
            Description.

         enumOptions
            Enum options. To be populated if ValueType is ENUM.

             description
                Description of the option.

             displayName
                Display name of the option.

             id
                Id of the option.

         id
            ID of the config variable. Must be unique within the configuration.

         multiSelectOptions
            Multi select options. To be populated if ValueType is MULTI_SELECT.

             description
                Description of the option.

             displayName
                Display name of the option.

             id
                Id of the option.

         required
            Flag represents that this ConfigVariable must be provided for a
            PluginInstance.

         validationRegex
            Regular expression in RE2 syntax used for validating the value of a
            ConfigVariable.

         valueType
            Type of the parameter: string, int, bool etc.

        Shorthand Example:

            --config-template-additional=description=string,enumOptions=[{description=string,displayName=string,id=string}],id=string,multiSelectOptions=[{description=string,displayName=string,id=string}],required=boolean,validationRegex=string,valueType=string --config-template-additional=description=string,enumOptions=[{description=string,displayName=string,id=string}],id=string,multiSelectOptions=[{description=string,displayName=string,id=string}],required=boolean,validationRegex=string,valueType=string

        JSON Example:

            --config-template-additional='[{"description": "string", "enumOptions": [{"description": "string", "displayName": "string", "id": "string"}], "id": "string", "multiSelectOptions": [{"description": "string", "displayName": "string", "id": "string"}], "required": boolean, "validationRegex": "string", "valueType": "string"}]'

        File Example:

            --config-template-additional=path_to_file.(yaml|json)

     The attribute values associated with resource.

     Arguments for the Value.

     At most one of these can be specified:

       The attribute values of data type enum.

       --enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          Required, The attribute values in case attribute data type is enum.

           description
              The detailed description of the allowed value.

           displayName
              The display name of the allowed value.

           id
              The ID of the allowed value.
              - If provided, the same will be used. The service will throw an
                error if the specified id is already used by another allowed
                value in the same attribute resource.
              - If not provided, a system generated id derived from the
                display name will be used. In this case, the service will
                handle conflict resolution by adding a system generated suffix
                in case of duplicates.

              This value should be 4-63 characters, and valid characters are
              /[a-z][0-9]-/.

           immutable
              When set to true, the allowed value cannot be updated or deleted
              by the user. It can only be true for System defined attributes.

          Shorthand Example:

              --enum-values=description=string,displayName=string,id=string,immutable=boolean --enum-values=description=string,displayName=string,id=string,immutable=boolean

          JSON Example:

              --enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

          File Example:

              --enum-values=path_to_file.(yaml|json)

       The attribute values of data type string or JSON.

       --json-values=[JSON_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --string-values=[STRING_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --uri-values=[URI_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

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

        $ gcloud alpha apihub plugins create
```

### gcloud alpha apihub plugins create

```text
NAME
    gcloud alpha apihub plugins create - create a Plugin

SYNOPSIS
    gcloud alpha apihub plugins create (PLUGIN : --location=LOCATION)
        --display-name=DISPLAY_NAME
        [--actions-config=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[triggerMode=TRIGGERMODE]]
        [--description=DESCRIPTION]
        [--documentation-external-uri=DOCUMENTATION_EXTERNAL_URI]
        [--gateway-type=GATEWAY_TYPE]
        [--hosting-service-uri=HOSTING_SERVICE_URI]
        [--plugin-category=PLUGIN_CATEGORY]
        [--auth-config-template-supported-types=[AUTH_CONFIG_TEMPLATE_SUPPORTED_TYPES,
          ...]
          --config-template-additional=[description=DESCRIPTION],
          [enumOptions=ENUMOPTIONS],[id=ID],
          [multiSelectOptions=MULTISELECTOPTIONS],[required=REQUIRED],
          [validationRegex=VALIDATIONREGEX],[valueType=VALUETYPE]]
        [--enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --json-values=[JSON_VALUES,...]
          | --string-values=[STRING_VALUES,...]
          | --uri-values=[URI_VALUES,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apihub plugins create` | `PLUGIN` | POSITIONAL ARGUMENTS | ID of the plugin or fully qualified identifier for the plugin. |
| `gcloud apihub plugins create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the plugin resource. |
| `gcloud apihub plugins create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | The display name of the plugin. |
| `gcloud apihub plugins create` | `--actions-config=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[triggerMode=TRIGGERMODE]` | OPTIONAL FLAGS | The configuration of actions supported by the plugin. \*\*REQUIRED\*\*: This field must be provided when creating or updating a Plugin. |
| `gcloud apihub plugins create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The plugin description. |
| `gcloud apihub plugins create` | `--documentation-external-uri=DOCUMENTATION_EXTERNAL_URI` | OPTIONAL FLAGS | The uri of the externally hosted documentation. |
| `gcloud apihub plugins create` | `--gateway-type=GATEWAY_TYPE` | OPTIONAL FLAGS | The type of the gateway. |
| `gcloud apihub plugins create` | `--hosting-service-uri=HOSTING_SERVICE_URI` | OPTIONAL FLAGS | The URI of the service implemented by the plugin developer, used to invoke the plugin's functionality. |
| `gcloud apihub plugins create` | `--plugin-category=PLUGIN_CATEGORY` | OPTIONAL FLAGS | The category of the plugin, identifying its primary category or purpose. |
| `gcloud apihub plugins create` | `--auth-config-template-supported-types=[AUTH_CONFIG_TEMPLATE_SUPPORTED_TYPES,...]` | OPTIONAL FLAGS | The list of authentication types supported by the plugin. |
| `gcloud apihub plugins create` | `--config-template-additional=[description=DESCRIPTION],[enumOptions=ENUMOPTIONS],[id=ID],[multiSelectOptions=MULTISELECTOPTIONS],[required=REQUIRED],[validationRegex=VALIDATIONREGEX],[valueType=VALUETYPE]` | OPTIONAL FLAGS | The list of additional configuration variables for the plugin's configuration. |
| `gcloud apihub plugins create` | `--enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | OPTIONAL FLAGS | Required, The attribute values in case attribute data type is enum. |
| `gcloud apihub plugins create` | `--json-values=[JSON_VALUES,...]` | OPTIONAL FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub plugins create` | `--string-values=[STRING_VALUES,...]` | OPTIONAL FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub plugins create` | `--uri-values=[URI_VALUES,...]` | OPTIONAL FLAGS | The attribute values in case attribute data type is string or JSON. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `create` example of `gcloud apihub plugins create` in `gcloud help` ("To create a plugin with the ID my-plugin") passes the ID as `--plugin=my-plugin` (the SYNOPSIS takes it as the positional `PLUGIN`; the DESCRIPTION says "The positional argument for Plugin ID is currently not supported. Please use the --plugin flag to specify the Plugin ID.", but gcloud 593.0.0 has no `--plugin` flag and its parser takes the ID only as the positional `PLUGIN`) and `--type=apigee`, and gcloud 593.0.0 rejects it ("unrecognized arguments"); gcloud 593.0.0 has no `--type` flag (it suggests `--gateway-type`), and `--gateway-type` takes one of `apigee-edge-private-cloud`, `apigee-edge-public-cloud` and `apigee-x-and-hybrid` (and other values), not `apigee`. The value to pass is not given in the help or the Discovery document (the help does not say which of these the `apigee` value means), so this page removes the example instead of guessing it: follow the SYNOPSIS and the flag descriptions above.
- Text taken verbatim (except the examples marked Adapted (see the Removed line above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Removed line above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/plugins/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
