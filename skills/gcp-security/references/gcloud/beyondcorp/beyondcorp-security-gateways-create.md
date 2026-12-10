---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beyondcorp/security-gateways/create
---

# gcloud beyondcorp security-gateways create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beyondcorp security-gateways create

Adapted (not in the official docs): in this help text, the `gcloud beyondcorp security-gateways create` example adds the arguments that the SYNOPSIS requires (`SECURITY_GATEWAY --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beyondcorp security-gateways create - create securityGateways

SYNOPSIS
    gcloud beyondcorp security-gateways create
        (SECURITY_GATEWAY : --location=LOCATION) [--async]
        [--display-name=DISPLAY_NAME] [--hubs=[HUBS,...]]
        [--request-id=REQUEST_ID]
        [--proxy-protocol-config-allowed-client-headers=[PROXY_PROTOCOL_CONFIG_ALLOWED_CLIENT_HEADERS,
          ...] --proxy-protocol-config-client-ip
          --proxy-protocol-config-gateway-identity=PROXY_PROTOCOL_CONFIG_GATEWAY_IDENTITY --proxy-protocol-config-metadata-headers=[PROXY_PROTOCOL_CONFIG_METADATA_HEADERS,
          ...] --contextual-headers-output-type=CONTEXTUAL_HEADERS_OUTPUT_TYPE
          --device-info-output-type=DEVICE_INFO_OUTPUT_TYPE
          --dispatch-info-output-type=DISPATCH_INFO_OUTPUT_TYPE
          --group-info-output-type=GROUP_INFO_OUTPUT_TYPE
          --user-info-output-type=USER_INFO_OUTPUT_TYPE]
        [--resource-override-path=RESOURCE_OVERRIDE_PATH
          | --service-discovery=[apiGateway=APIGATEWAY]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a securityGateway

EXAMPLES
    To create the securityGateway, run:

        $ gcloud beyondcorp security-gateways create SECURITY_GATEWAY --location=LOCATION --project=PROJECT_ID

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

     --hubs=[HUBS,...]
        Map of Hubs that represents regional data path deployment with Google
        Cloud Platform region as a key.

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

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes since the first request.

     The configuration for the proxy.

     --proxy-protocol-config-allowed-client-headers=[PROXY_PROTOCOL_CONFIG_ALLOWED_CLIENT_HEADERS,...]
        List of the allowed client header names.

     --proxy-protocol-config-client-ip
        Client IP configuration. The client IP address is included if true.

     --proxy-protocol-config-gateway-identity=PROXY_PROTOCOL_CONFIG_GATEWAY_IDENTITY
        The security gateway identity configuration.
        PROXY_PROTOCOL_CONFIG_GATEWAY_IDENTITY must be (only one value is
        supported):

         resource-name
            Resource name for gateway identity, in the format:
            projects/{project_id}/locations/{location_id}/securityGateways/{security_gateway_id}

     --proxy-protocol-config-metadata-headers=[PROXY_PROTOCOL_CONFIG_METADATA_HEADERS,...]
        Custom resource specific headers along with the values. The names
        should conform to RFC 9110: >Field names can contain alphanumeric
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

     Set the value of
     googleCloudBeyondcorpSecuritygatewaysV1SecurityGateway.serviceDiscovery by
     using flag [service-discovery] or flags [].

     At most one of these can be specified:

         Settings related to the Service Discovery.

         If Service Discovery is done through API, defines its settings.

         API operation descriptor.

         --resource-override-path=RESOURCE_OVERRIDE_PATH
            Contains the URI path fragment where HTTP request is sent.

       --service-discovery=[apiGateway=APIGATEWAY]
          Settings related to the Service Discovery.

          Shorthand Example:

              --service-discovery=apiGateway={resourceOverride={path=string}}

          JSON Example:

              --service-discovery='{"apiGateway": {"resourceOverride": {"path": "string"}}}'

          File Example:

              --service-discovery=path_to_file.(yaml|json)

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

        $ gcloud beta beyondcorp security-gateways create
```

### gcloud beta beyondcorp security-gateways create

```text
NAME
    gcloud beta beyondcorp security-gateways create - create securityGateways

SYNOPSIS
    gcloud beta beyondcorp security-gateways create
        (SECURITY_GATEWAY : --location=LOCATION) [--async]
        [--display-name=DISPLAY_NAME] [--hubs=[HUBS,...]]
        [--request-id=REQUEST_ID]
        [--proxy-protocol-config-allowed-client-headers=[PROXY_PROTOCOL_CONFIG_ALLOWED_CLIENT_HEADERS,
          ...] --proxy-protocol-config-client-ip
          --proxy-protocol-config-gateway-identity=PROXY_PROTOCOL_CONFIG_GATEWAY_IDENTITY --proxy-protocol-config-metadata-headers=[PROXY_PROTOCOL_CONFIG_METADATA_HEADERS,
          ...] --contextual-headers-output-type=CONTEXTUAL_HEADERS_OUTPUT_TYPE
          --device-info-output-type=DEVICE_INFO_OUTPUT_TYPE
          --dispatch-info-output-type=DISPATCH_INFO_OUTPUT_TYPE
          --group-info-output-type=GROUP_INFO_OUTPUT_TYPE
          --user-info-output-type=USER_INFO_OUTPUT_TYPE]
        [--resource-override-path=RESOURCE_OVERRIDE_PATH
          | --service-discovery=[apiGateway=APIGATEWAY]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beyondcorp security-gateways create` | `SECURITY_GATEWAY` | POSITIONAL ARGUMENTS | ID of the securityGateway or fully qualified identifier for the securityGateway. |
| `gcloud beyondcorp security-gateways create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the securityGateway resource. |
| `gcloud beyondcorp security-gateways create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beyondcorp security-gateways create` | `--display-name=DISPLAY_NAME` | FLAGS | An arbitrary user-provided name for the SecurityGateway. |
| `gcloud beyondcorp security-gateways create` | `--hubs=[HUBS,...]` | FLAGS | Map of Hubs that represents regional data path deployment with Google Cloud Platform region as a key. |
| `gcloud beyondcorp security-gateways create` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud beyondcorp security-gateways create` | `--proxy-protocol-config-allowed-client-headers=[PROXY_PROTOCOL_CONFIG_ALLOWED_CLIENT_HEADERS,...]` | FLAGS | List of the allowed client header names. |
| `gcloud beyondcorp security-gateways create` | `--proxy-protocol-config-client-ip` | FLAGS | Client IP configuration. |
| `gcloud beyondcorp security-gateways create` | `--proxy-protocol-config-gateway-identity=PROXY_PROTOCOL_CONFIG_GATEWAY_IDENTITY` | FLAGS | The security gateway identity configuration. |
| `gcloud beyondcorp security-gateways create` | `--proxy-protocol-config-metadata-headers=[PROXY_PROTOCOL_CONFIG_METADATA_HEADERS,...]` | FLAGS | Custom resource specific headers along with the values. |
| `gcloud beyondcorp security-gateways create` | `--contextual-headers-output-type=CONTEXTUAL_HEADERS_OUTPUT_TYPE` | FLAGS | Default output type for all enabled headers. |
| `gcloud beyondcorp security-gateways create` | `--device-info-output-type=DEVICE_INFO_OUTPUT_TYPE` | FLAGS | The output type details for the delegated device. |
| `gcloud beyondcorp security-gateways create` | `--dispatch-info-output-type=DISPATCH_INFO_OUTPUT_TYPE` | FLAGS | The output type details for the delegated dispatch information. |
| `gcloud beyondcorp security-gateways create` | `--group-info-output-type=GROUP_INFO_OUTPUT_TYPE` | FLAGS | The output type of the delegated group information. |
| `gcloud beyondcorp security-gateways create` | `--user-info-output-type=USER_INFO_OUTPUT_TYPE` | FLAGS | The delegated user's information. |
| `gcloud beyondcorp security-gateways create` | `--resource-override-path=RESOURCE_OVERRIDE_PATH` | FLAGS | Contains the URI path fragment where HTTP request is sent. |
| `gcloud beyondcorp security-gateways create` | `--service-discovery=[apiGateway=APIGATEWAY]` | FLAGS | Settings related to the Service Discovery. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples that give only the command): the example of `gcloud beyondcorp security-gateways create` (added: `SECURITY_GATEWAY --location=LOCATION`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Incomplete example: the example gives only the command; gcloud 593.0.0 fails with "argument (SECURITY_GATEWAY : --location=LOCATION): Must be specified.". Add the required arguments (see SYNOPSIS and FLAGS on this page).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beyondcorp/security-gateways/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
