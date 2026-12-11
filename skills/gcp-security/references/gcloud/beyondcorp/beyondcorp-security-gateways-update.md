---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beyondcorp/security-gateways/update
---

# gcloud beyondcorp security-gateways update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beyondcorp security-gateways update

Adapted (not in the official docs): in this help text, the `gcloud beyondcorp security-gateways update` example adds the arguments that the SYNOPSIS requires and a field to change (`SECURITY_GATEWAY --location=LOCATION --display-name=DISPLAY_NAME`) and the target project (`--project=PROJECT_ID`), and its description is changed to match those arguments; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beyondcorp security-gateways update - update securityGateways

SYNOPSIS
    gcloud beyondcorp security-gateways update
        (SECURITY_GATEWAY : --location=LOCATION) [--async]
        [--display-name=DISPLAY_NAME] [--request-id=REQUEST_ID]
        [--clear-proxy-protocol-config --[no-]proxy-protocol-config-client-ip
          --proxy-protocol-config-gateway-identity=PROXY_PROTOCOL_CONFIG_GATEWAY_IDENTITY --contextual-headers-output-type=CONTEXTUAL_HEADERS_OUTPUT_TYPE --device-info-output-type=DEVICE_INFO_OUTPUT_TYPE --dispatch-info-output-type=DISPATCH_INFO_OUTPUT_TYPE --group-info-output-type=GROUP_INFO_OUTPUT_TYPE --user-info-output-type=USER_INFO_OUTPUT_TYPE --proxy-protocol-config-allowed-client-headers=[PROXY_PROTOCOL_CONFIG_ALLOWED_CLIENT_HEADERS,
          ...]
          | --add-proxy-protocol-config-allowed-client-headers=[ADD_PROXY_PROTOCOL_CONFIG_ALLOWED_CLIENT_HEADERS,
          ...] --clear-proxy-protocol-config-allowed-client-headers
          | --remove-proxy-protocol-config-allowed-client-headers=[REMOVE_PROXY_PROTOCOL_CONFIG_ALLOWED_CLIENT_HEADERS,
          ...]
          --proxy-protocol-config-metadata-headers=[PROXY_PROTOCOL_CONFIG_METADATA_HEADERS,
          ...]
          | --update-proxy-protocol-config-metadata-headers=[UPDATE_PROXY_PROTOCOL_CONFIG_METADATA_HEADERS,
          ...] --clear-proxy-protocol-config-metadata-headers
          | --remove-proxy-protocol-config-metadata-headers=REMOVE_PROXY_PROTOCOL_CONFIG_METADATA_HEADERS]
        [--hubs=[HUBS,...] | --update-hubs=[UPDATE_HUBS,...] --clear-hubs
          | --remove-hubs=REMOVE_HUBS]
        [--service-discovery=[apiGateway=APIGATEWAY]
          | --clear-service-discovery
          --resource-override-path=RESOURCE_OVERRIDE_PATH]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a securityGateway

EXAMPLES
    To update the display name of the securityGateway, run:

        $ gcloud beyondcorp security-gateways update SECURITY_GATEWAY --location=LOCATION --display-name=DISPLAY_NAME --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SecurityGateway resource - Identifier. Name of the resource. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument security_gateway on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SECURITY_GATEWAY
          ID of the securityGateway or fully qualified identifier for the
          securityGateway.

          To set the security_gateway attribute:
          + provide the argument security_gateway on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the securityGateway resource. We support only
          global location.

          To set the location attribute:
          + provide the argument security_gateway on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --display-name=DISPLAY_NAME
        An arbitrary user-provided name for the SecurityGateway. Cannot exceed
        64 characters.

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes after the first request.

        For example, consider a situation where you make an initial request and
        the request timed out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

     The configuration for the proxy.

     --clear-proxy-protocol-config
        Set
        googleCloudBeyondcorpSecuritygatewaysV1SecurityGateway.proxyProtocolConfig
        back to default value.

     --[no-]proxy-protocol-config-client-ip
        Client IP configuration. The client IP address is included if true. Use
        --proxy-protocol-config-client-ip to enable and
        --no-proxy-protocol-config-client-ip to disable.

     --proxy-protocol-config-gateway-identity=PROXY_PROTOCOL_CONFIG_GATEWAY_IDENTITY
        The security gateway identity configuration.
        PROXY_PROTOCOL_CONFIG_GATEWAY_IDENTITY must be (only one value is
        supported):

         resource-name
            Resource name for gateway identity, in the format:
            projects/{project_id}/locations/{location_id}/securityGateways/{security_gateway_id}

     Contextual headers configuration.

     --contextual-headers-output-type=CONTEXTUAL_HEADERS_OUTPUT_TYPE
        Default output type for all enabled headers.
        CONTEXTUAL_HEADERS_OUTPUT_TYPE must be one of:

         json
            JSON output type.
         none
            Explicitly disable header output.
         protobuf
            Protobuf output type.

     The delegated device information configuration.

     --device-info-output-type=DEVICE_INFO_OUTPUT_TYPE
        The output type details for the delegated device.
        DEVICE_INFO_OUTPUT_TYPE must be one of:

         json
            JSON output type.
         none
            Explicitly disable header output.
         protobuf
            Protobuf output type.

     The delegated dispatch information configuration.

     --dispatch-info-output-type=DISPATCH_INFO_OUTPUT_TYPE
        The output type details for the delegated dispatch information.
        DISPATCH_INFO_OUTPUT_TYPE must be one of:

         json
            JSON output type.
         none
            Explicitly disable header output.
         protobuf
            Protobuf output type.

     The delegated group configuration details.

     --group-info-output-type=GROUP_INFO_OUTPUT_TYPE
        The output type of the delegated group information.
        GROUP_INFO_OUTPUT_TYPE must be one of:

         json
            JSON output type.
         none
            Explicitly disable header output.
         protobuf
            Protobuf output type.

     The configuration information for the delegated user.

     --user-info-output-type=USER_INFO_OUTPUT_TYPE
        The delegated user's information. USER_INFO_OUTPUT_TYPE must be one of:

         json
            JSON output type.
         none
            Explicitly disable header output.
         protobuf
            Protobuf output type.

     Update proxy_protocol_config_allowed_client_headers.

     At most one of these can be specified:

       --proxy-protocol-config-allowed-client-headers=[PROXY_PROTOCOL_CONFIG_ALLOWED_CLIENT_HEADERS,...]
          Set proxy_protocol_config_allowed_client_headers to new value.

       Or at least one of these can be specified:

         --add-proxy-protocol-config-allowed-client-headers=[ADD_PROXY_PROTOCOL_CONFIG_ALLOWED_CLIENT_HEADERS,...]
            Add new value to proxy_protocol_config_allowed_client_headers list.

         At most one of these can be specified:

           --clear-proxy-protocol-config-allowed-client-headers
              Clear proxy_protocol_config_allowed_client_headers value and set
              to empty list.

           --remove-proxy-protocol-config-allowed-client-headers=[REMOVE_PROXY_PROTOCOL_CONFIG_ALLOWED_CLIENT_HEADERS,...]
              Remove existing value from
              proxy_protocol_config_allowed_client_headers list.

     Update proxy_protocol_config_metadata_headers.

     At most one of these can be specified:

       --proxy-protocol-config-metadata-headers=[PROXY_PROTOCOL_CONFIG_METADATA_HEADERS,...]
          Set proxy_protocol_config_metadata_headers to new value. Custom
          resource specific headers along with the values. The names should
          conform to RFC 9110: >Field names can contain alphanumeric
          characters, hyphens, and periods, can contain only ASCII-printable
          characters and tabs, and must start with a letter.

           KEY
              Sets KEY value.

           VALUE
              Sets VALUE value.

          Shorthand Example:

              --proxy-protocol-config-metadata-headers=string=string

          JSON Example:

              --proxy-protocol-config-metadata-headers='{"string": "string"}'

          File Example:

              --proxy-protocol-config-metadata-headers=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-proxy-protocol-config-metadata-headers=[UPDATE_PROXY_PROTOCOL_CONFIG_METADATA_HEADERS,...]
            Update proxy_protocol_config_metadata_headers value or add key
            value pair. Custom resource specific headers along with the values.
            The names should conform to RFC 9110: >Field names can contain
            alphanumeric characters, hyphens, and periods, can contain only
            ASCII-printable characters and tabs, and must start with a letter.

             KEY
                Sets KEY value.

             VALUE
                Sets VALUE value.

            Shorthand Example:

                --update-proxy-protocol-config-metadata-headers=string=string

            JSON Example:

                --update-proxy-protocol-config-metadata-headers='{"string": "string"}'

            File Example:

                --update-proxy-protocol-config-metadata-headers=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-proxy-protocol-config-metadata-headers
              Clear proxy_protocol_config_metadata_headers value and set to
              empty map.

           --remove-proxy-protocol-config-metadata-headers=REMOVE_PROXY_PROTOCOL_CONFIG_METADATA_HEADERS
              Remove existing value from map
              proxy_protocol_config_metadata_headers. Sets
              remove_proxy_protocol_config_metadata_headers value.

              Shorthand Example:

                  --remove-proxy-protocol-config-metadata-headers=string,string

              JSON Example:

                  --remove-proxy-protocol-config-metadata-headers=["string"]

              File Example:

                  --remove-proxy-protocol-config-metadata-headers=path_to_file.(yaml|json)

     Update hubs.

     At most one of these can be specified:

       --hubs=[HUBS,...]
          Set hubs to new value. Map of Hubs that represents regional data path
          deployment with Google Cloud Platform region as a key.

           KEY
              Sets KEY value.

           VALUE
              Sets VALUE value.

          Shorthand Example:

              --hubs=string

          JSON Example:

              --hubs='{"string": {}}'

          File Example:

              --hubs=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-hubs=[UPDATE_HUBS,...]
            Update hubs value or add key value pair. Map of Hubs that
            represents regional data path deployment with Google Cloud Platform
            region as a key.

             KEY
                Sets KEY value.

             VALUE
                Sets VALUE value.

            Shorthand Example:

                --update-hubs=string

            JSON Example:

                --update-hubs='{"string": {}}'

            File Example:

                --update-hubs=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-hubs
              Clear hubs value and set to empty map.

           --remove-hubs=REMOVE_HUBS
              Remove existing value from map hubs. Sets remove_hubs value.

              Shorthand Example:

                  --remove-hubs=string,string

              JSON Example:

                  --remove-hubs=["string"]

              File Example:

                  --remove-hubs=path_to_file.(yaml|json)

     Set the value of
     googleCloudBeyondcorpSecuritygatewaysV1SecurityGateway.serviceDiscovery by
     using flag [service-discovery] or flags [].

     At most one of these can be specified:

       --service-discovery=[apiGateway=APIGATEWAY]
          Settings related to the Service Discovery.

          Shorthand Example:

              --service-discovery=apiGateway={resourceOverride={path=string}}

          JSON Example:

              --service-discovery='{"apiGateway": {"resourceOverride": {"path": "string"}}}'

          File Example:

              --service-discovery=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         Settings related to the Service Discovery.

         --clear-service-discovery
            Set
            googleCloudBeyondcorpSecuritygatewaysV1SecurityGateway.serviceDiscovery
            back to default value.

         If Service Discovery is done through API, defines its settings.

         API operation descriptor.

         --resource-override-path=RESOURCE_OVERRIDE_PATH
            Contains the URI path fragment where HTTP request is sent.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the beyondcorp/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/

NOTES
    This variant is also available:

        $ gcloud beta beyondcorp security-gateways update
```

### gcloud beta beyondcorp security-gateways update

```text
NAME
    gcloud beta beyondcorp security-gateways update - update securityGateways

SYNOPSIS
    gcloud beta beyondcorp security-gateways update
        (SECURITY_GATEWAY : --location=LOCATION) [--async]
        [--display-name=DISPLAY_NAME] [--request-id=REQUEST_ID]
        [--clear-proxy-protocol-config --[no-]proxy-protocol-config-client-ip
          --proxy-protocol-config-gateway-identity=PROXY_PROTOCOL_CONFIG_GATEWAY_IDENTITY --contextual-headers-output-type=CONTEXTUAL_HEADERS_OUTPUT_TYPE --device-info-output-type=DEVICE_INFO_OUTPUT_TYPE --dispatch-info-output-type=DISPATCH_INFO_OUTPUT_TYPE --group-info-output-type=GROUP_INFO_OUTPUT_TYPE --user-info-output-type=USER_INFO_OUTPUT_TYPE --proxy-protocol-config-allowed-client-headers=[PROXY_PROTOCOL_CONFIG_ALLOWED_CLIENT_HEADERS,
          ...]
          | --add-proxy-protocol-config-allowed-client-headers=[ADD_PROXY_PROTOCOL_CONFIG_ALLOWED_CLIENT_HEADERS,
          ...] --clear-proxy-protocol-config-allowed-client-headers
          | --remove-proxy-protocol-config-allowed-client-headers=[REMOVE_PROXY_PROTOCOL_CONFIG_ALLOWED_CLIENT_HEADERS,
          ...]
          --proxy-protocol-config-metadata-headers=[PROXY_PROTOCOL_CONFIG_METADATA_HEADERS,
          ...]
          | --update-proxy-protocol-config-metadata-headers=[UPDATE_PROXY_PROTOCOL_CONFIG_METADATA_HEADERS,
          ...] --clear-proxy-protocol-config-metadata-headers
          | --remove-proxy-protocol-config-metadata-headers=REMOVE_PROXY_PROTOCOL_CONFIG_METADATA_HEADERS]
        [--hubs=[HUBS,...] | --update-hubs=[UPDATE_HUBS,...] --clear-hubs
          | --remove-hubs=REMOVE_HUBS]
        [--service-discovery=[apiGateway=APIGATEWAY]
          | --clear-service-discovery
          --resource-override-path=RESOURCE_OVERRIDE_PATH]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beyondcorp security-gateways update` | `SECURITY_GATEWAY` | POSITIONAL ARGUMENTS | ID of the securityGateway or fully qualified identifier for the securityGateway. |
| `gcloud beyondcorp security-gateways update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the securityGateway resource. |
| `gcloud beyondcorp security-gateways update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beyondcorp security-gateways update` | `--display-name=DISPLAY_NAME` | FLAGS | An arbitrary user-provided name for the SecurityGateway. |
| `gcloud beyondcorp security-gateways update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud beyondcorp security-gateways update` | `--clear-proxy-protocol-config` | FLAGS | Set googleCloudBeyondcorpSecuritygatewaysV1SecurityGateway.proxyProtocolConfig back to default value. |
| `gcloud beyondcorp security-gateways update` | `--[no-]proxy-protocol-config-client-ip` | FLAGS | Client IP configuration. |
| `gcloud beyondcorp security-gateways update` | `--proxy-protocol-config-gateway-identity=PROXY_PROTOCOL_CONFIG_GATEWAY_IDENTITY` | FLAGS | The security gateway identity configuration. |
| `gcloud beyondcorp security-gateways update` | `--contextual-headers-output-type=CONTEXTUAL_HEADERS_OUTPUT_TYPE` | FLAGS | Default output type for all enabled headers. |
| `gcloud beyondcorp security-gateways update` | `--device-info-output-type=DEVICE_INFO_OUTPUT_TYPE` | FLAGS | The output type details for the delegated device. |
| `gcloud beyondcorp security-gateways update` | `--dispatch-info-output-type=DISPATCH_INFO_OUTPUT_TYPE` | FLAGS | The output type details for the delegated dispatch information. |
| `gcloud beyondcorp security-gateways update` | `--group-info-output-type=GROUP_INFO_OUTPUT_TYPE` | FLAGS | The output type of the delegated group information. |
| `gcloud beyondcorp security-gateways update` | `--user-info-output-type=USER_INFO_OUTPUT_TYPE` | FLAGS | The delegated user's information. |
| `gcloud beyondcorp security-gateways update` | `--proxy-protocol-config-allowed-client-headers=[PROXY_PROTOCOL_CONFIG_ALLOWED_CLIENT_HEADERS,...]` | FLAGS | Set proxy\_protocol\_config\_allowed\_client\_headers to new value. |
| `gcloud beyondcorp security-gateways update` | `--add-proxy-protocol-config-allowed-client-headers=[ADD_PROXY_PROTOCOL_CONFIG_ALLOWED_CLIENT_HEADERS,...]` | FLAGS | Add new value to proxy\_protocol\_config\_allowed\_client\_headers list. |
| `gcloud beyondcorp security-gateways update` | `--clear-proxy-protocol-config-allowed-client-headers` | FLAGS | Clear proxy\_protocol\_config\_allowed\_client\_headers value and set to empty list. |
| `gcloud beyondcorp security-gateways update` | `--remove-proxy-protocol-config-allowed-client-headers=[REMOVE_PROXY_PROTOCOL_CONFIG_ALLOWED_CLIENT_HEADERS,...]` | FLAGS | Remove existing value from proxy\_protocol\_config\_allowed\_client\_headers list. |
| `gcloud beyondcorp security-gateways update` | `--proxy-protocol-config-metadata-headers=[PROXY_PROTOCOL_CONFIG_METADATA_HEADERS,...]` | FLAGS | Set proxy\_protocol\_config\_metadata\_headers to new value. |
| `gcloud beyondcorp security-gateways update` | `--update-proxy-protocol-config-metadata-headers=[UPDATE_PROXY_PROTOCOL_CONFIG_METADATA_HEADERS,...]` | FLAGS | Update proxy\_protocol\_config\_metadata\_headers value or add key value pair. |
| `gcloud beyondcorp security-gateways update` | `--clear-proxy-protocol-config-metadata-headers` | FLAGS | Clear proxy\_protocol\_config\_metadata\_headers value and set to empty map. |
| `gcloud beyondcorp security-gateways update` | `--remove-proxy-protocol-config-metadata-headers=REMOVE_PROXY_PROTOCOL_CONFIG_METADATA_HEADERS` | FLAGS | Remove existing value from map proxy\_protocol\_config\_metadata\_headers. |
| `gcloud beyondcorp security-gateways update` | `--hubs=[HUBS,...]` | FLAGS | Set hubs to new value. |
| `gcloud beyondcorp security-gateways update` | `--update-hubs=[UPDATE_HUBS,...]` | FLAGS | Update hubs value or add key value pair. |
| `gcloud beyondcorp security-gateways update` | `--clear-hubs` | FLAGS | Clear hubs value and set to empty map. |
| `gcloud beyondcorp security-gateways update` | `--remove-hubs=REMOVE_HUBS` | FLAGS | Remove existing value from map hubs. |
| `gcloud beyondcorp security-gateways update` | `--service-discovery=[apiGateway=APIGATEWAY]` | FLAGS | Settings related to the Service Discovery. |
| `gcloud beyondcorp security-gateways update` | `--clear-service-discovery` | FLAGS | Set googleCloudBeyondcorpSecuritygatewaysV1SecurityGateway.serviceDiscovery back to default value. |
| `gcloud beyondcorp security-gateways update` | `--resource-override-path=RESOURCE_OVERRIDE_PATH` | FLAGS | Contains the URI path fragment where HTTP request is sent. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples that give only the command): the example of `gcloud beyondcorp security-gateways update` (added: `SECURITY_GATEWAY --location=LOCATION --display-name=DISPLAY_NAME`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (update example): the `gcloud beyondcorp security-gateways update` example names no field to change; the example here adds `--display-name=DISPLAY_NAME`, the first update flag in the SYNOPSIS that takes a single value, and its description says which field it changes. Use the update flags on this page for other fields.
- Corrected from the official docs (example description): the description of the `gcloud beyondcorp security-gateways update` example in `gcloud help` ("To update the securityGateway, run:") does not match the arguments that the example now passes; this page writes "To update the display name of the securityGateway, run:" (Adapted).
- Incomplete example: the example gives only the command; gcloud 593.0.0 fails with "argument (SECURITY_GATEWAY : --location=LOCATION): Must be specified.". Add the required arguments (see SYNOPSIS and FLAGS on this page).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beyondcorp/security-gateways/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
