---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beyondcorp/security-gateways/applications
---

# gcloud beyondcorp security-gateways applications (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beyondcorp security-gateways applications update

Adapted (not in the official docs): in this help text, the `gcloud beyondcorp security-gateways applications update` example adds the arguments that the SYNOPSIS requires and a field to change (`APPLICATION --location=LOCATION --security-gateway=SECURITY_GATEWAY --display-name=DISPLAY_NAME`) and the target project (`--project=PROJECT_ID`), and its description is changed to match those arguments; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beyondcorp security-gateways applications update - update
        applications

SYNOPSIS
    gcloud beyondcorp security-gateways applications update
        (APPLICATION : --location=LOCATION --security-gateway=SECURITY_GATEWAY)
        [--async] [--display-name=DISPLAY_NAME] [--request-id=REQUEST_ID]
        [--schema=SCHEMA]
        [--endpoint-matchers=[hostname=HOSTNAME],[ports=PORTS]
          | --add-endpoint-matchers=[hostname=HOSTNAME],[ports=PORTS]
          --clear-endpoint-matchers
          | --remove-endpoint-matchers=[hostname=HOSTNAME],[ports=PORTS]]
        [--upstreams=[egressPolicy=EGRESSPOLICY],
          [external=EXTERNAL],[network=NETWORK],[proxyProtocol=PROXYPROTOCOL]
          | --add-upstreams=[egressPolicy=EGRESSPOLICY],
          [external=EXTERNAL],[network=NETWORK],[proxyProtocol=PROXYPROTOCOL]
          --clear-upstreams
          | --remove-upstreams=[egressPolicy=EGRESSPOLICY],
          [external=EXTERNAL],[network=NETWORK],[proxyProtocol=PROXYPROTOCOL]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an application

EXAMPLES
    To update the display name of the application, run:

        $ gcloud beyondcorp security-gateways applications update APPLICATION --location=LOCATION --security-gateway=SECURITY_GATEWAY --display-name=DISPLAY_NAME --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Application resource - Identifier. Name of the resource. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument application on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       APPLICATION
          ID of the application or fully qualified identifier for the
          application.

          To set the application attribute:
          + provide the argument application on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the application resource. We support only global
          location.

          To set the location attribute:
          + provide the argument application on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --security-gateway=SECURITY_GATEWAY
          The securityGateway id of the application resource.

          To set the security-gateway attribute:
          + provide the argument application on the command line with a fully
            specified name;
          + provide the argument --security-gateway on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --display-name=DISPLAY_NAME
        An arbitrary user-provided name for the application resource. Cannot
        exceed 64 characters.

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

     --schema=SCHEMA
        Type of the external application. SCHEMA must be one of:

         api-gateway
            Service Discovery API endpoint when Service Discovery is enabled in
            Gateway.
         proxy-gateway
            Proxy which routes traffic to actual applications, like Netscaler
            Gateway.

     Update endpoint_matchers.

     At most one of these can be specified:

       --endpoint-matchers=[hostname=HOSTNAME],[ports=PORTS]
          Set endpoint_matchers to new value. An array of conditions to match
          the application's network endpoint. Each element in the array is an
          EndpointMatcher object, which defines a specific combination of a
          hostname pattern and one or more ports. The application is considered
          matched if at least one of the EndpointMatcher conditions in this
          array is met (the conditions are combined using OR logic). Each
          EndpointMatcher must contain a hostname pattern, such as
          "example.com", and one or more port numbers specified as a string,
          such as "443".

          Hostname and port number examples: ".example.com", "443"
          "example.com" and "22" "example.com" and "22,33".

           hostname
              Hostname of the application.

           ports
              The ports of the application.

          Shorthand Example:

              --endpoint-matchers=hostname=string,ports=[int] --endpoint-matchers=hostname=string,ports=[int]

          JSON Example:

              --endpoint-matchers='[{"hostname": "string", "ports": [int]}]'

          File Example:

              --endpoint-matchers=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --add-endpoint-matchers=[hostname=HOSTNAME],[ports=PORTS]
            Add new value to endpoint_matchers list. An array of conditions to
            match the application's network endpoint. Each element in the array
            is an EndpointMatcher object, which defines a specific combination
            of a hostname pattern and one or more ports. The application is
            considered matched if at least one of the EndpointMatcher
            conditions in this array is met (the conditions are combined using
            OR logic). Each EndpointMatcher must contain a hostname pattern,
            such as "example.com", and one or more port numbers specified as a
            string, such as "443".

            Hostname and port number examples: ".example.com", "443"
            "example.com" and "22" "example.com" and "22,33".

             hostname
                Hostname of the application.

             ports
                The ports of the application.

            Shorthand Example:

                --add-endpoint-matchers=hostname=string,ports=[int] --add-endpoint-matchers=hostname=string,ports=[int]

            JSON Example:

                --add-endpoint-matchers='[{"hostname": "string", "ports": [int]}]'

            File Example:

                --add-endpoint-matchers=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-endpoint-matchers
              Clear endpoint_matchers value and set to empty list.

           --remove-endpoint-matchers=[hostname=HOSTNAME],[ports=PORTS]
              Remove existing value from endpoint_matchers list. An array of
              conditions to match the application's network endpoint. Each
              element in the array is an EndpointMatcher object, which defines
              a specific combination of a hostname pattern and one or more
              ports. The application is considered matched if at least one of
              the EndpointMatcher conditions in this array is met (the
              conditions are combined using OR logic). Each EndpointMatcher
              must contain a hostname pattern, such as "example.com", and one
              or more port numbers specified as a string, such as "443".

              Hostname and port number examples: ".example.com", "443"
              "example.com" and "22" "example.com" and "22,33".

               hostname
                  Hostname of the application.

               ports
                  The ports of the application.

              Shorthand Example:

                  --remove-endpoint-matchers=hostname=string,ports=[int] --remove-endpoint-matchers=hostname=string,ports=[int]

              JSON Example:

                  --remove-endpoint-matchers='[{"hostname": "string", "ports": [int]}]'

              File Example:

                  --remove-endpoint-matchers=path_to_file.(yaml|json)

     Update upstreams.

     At most one of these can be specified:

       --upstreams=[egressPolicy=EGRESSPOLICY],[external=EXTERNAL],[network=NETWORK],[proxyProtocol=PROXYPROTOCOL]
          Set upstreams to new value. Which upstream resources to forward
          traffic to.

           egressPolicy
              Routing policy information.

               regions
                  List of the regions where the application sends traffic.

           external
              List of the external endpoints to forward traffic to.

               endpoints
                  List of the endpoints to forward traffic to.

                   hostname
                      Hostname of the endpoint.

                   port
                      Port of the endpoint.

           network
              Network to forward traffic to.

               name
                  Network name is of the format:
                  projects/{project}/global/networks/{network}.

           proxyProtocol
              Enables proxy protocol configuration for the upstream.

               allowedClientHeaders
                  List of the allowed client header names.

               clientIp
                  Client IP configuration. The client IP address is included if
                  true.

               contextualHeaders
                  Configuration for the contextual headers.

                   deviceInfo
                      The device information configuration.

                       outputType
                          The output type details for the delegated device.

                   dispatchInfo
                      The dispatch information configuration.

                       outputType
                          The output type details for the delegated dispatch
                          information.

                   groupInfo
                      Group details.

                       outputType
                          The output type of the delegated group information.

                   outputType
                      Default output type for all enabled headers.

                   userInfo
                      User details.

                       outputType
                          The delegated user's information.

               gatewayIdentity
                  The security gateway identity configuration.

               metadataHeaders
                  Custom resource specific headers along with the values. The
                  names should conform to RFC 9110: >Field names can contain
                  alphanumeric characters, hyphens, and periods, can contain
                  only ASCII-printable characters and tabs, and must start with
                  a letter.

                   KEY
                      Sets KEY value.

                   VALUE
                      Sets VALUE value.

          Shorthand Example:

              --upstreams=egressPolicy={regions=[string]},external={endpoints=[{hostname=string,port=int}]},network={name=string},proxyProtocol={allowedClientHeaders=[string],clientIp=boolean,contextualHeaders={deviceInfo={outputType=string},dispatchInfo={outputType=string},groupInfo={outputType=string},outputType=string,userInfo={outputType=string}},gatewayIdentity=string,metadataHeaders={string=string}} --upstreams=egressPolicy={regions=[string]},external={endpoints=[{hostname=string,port=int}]},network={name=string},proxyProtocol={allowedClientHeaders=[string],clientIp=boolean,contextualHeaders={deviceInfo={outputType=string},dispatchInfo={outputType=string},groupInfo={outputType=string},outputType=string,userInfo={outputType=string}},gatewayIdentity=string,metadataHeaders={string=string}}

          JSON Example:

              --upstreams='[{"egressPolicy": {"regions": ["string"]}, "external": {"endpoints": [{"hostname": "string", "port": int}]}, "network": {"name": "string"}, "proxyProtocol": {"allowedClientHeaders": ["string"], "clientIp": boolean, "contextualHeaders": {"deviceInfo": {"outputType": "string"}, "dispatchInfo": {"outputType": "string"}, "groupInfo": {"outputType": "string"}, "outputType": "string", "userInfo": {"outputType": "string"}}, "gatewayIdentity": "string", "metadataHeaders": {"string": "string"}}}]'

          File Example:

              --upstreams=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --add-upstreams=[egressPolicy=EGRESSPOLICY],[external=EXTERNAL],[network=NETWORK],[proxyProtocol=PROXYPROTOCOL]
            Add new value to upstreams list. Which upstream resources to
            forward traffic to.

             egressPolicy
                Routing policy information.

                 regions
                    List of the regions where the application sends traffic.

             external
                List of the external endpoints to forward traffic to.

                 endpoints
                    List of the endpoints to forward traffic to.

                     hostname
                        Hostname of the endpoint.

                     port
                        Port of the endpoint.

             network
                Network to forward traffic to.

                 name
                    Network name is of the format:
                    projects/{project}/global/networks/{network}.

             proxyProtocol
                Enables proxy protocol configuration for the upstream.

                 allowedClientHeaders
                    List of the allowed client header names.

                 clientIp
                    Client IP configuration. The client IP address is included
                    if true.

                 contextualHeaders
                    Configuration for the contextual headers.

                     deviceInfo
                        The device information configuration.

                         outputType
                            The output type details for the delegated device.

                     dispatchInfo
                        The dispatch information configuration.

                         outputType
                            The output type details for the delegated dispatch
                            information.

                     groupInfo
                        Group details.

                         outputType
                            The output type of the delegated group information.

                     outputType
                        Default output type for all enabled headers.

                     userInfo
                        User details.

                         outputType
                            The delegated user's information.

                 gatewayIdentity
                    The security gateway identity configuration.

                 metadataHeaders
                    Custom resource specific headers along with the values. The
                    names should conform to RFC 9110: >Field names can contain
                    alphanumeric characters, hyphens, and periods, can contain
                    only ASCII-printable characters and tabs, and must start
                    with a letter.

                     KEY
                        Sets KEY value.

                     VALUE
                        Sets VALUE value.

            Shorthand Example:

                --add-upstreams=egressPolicy={regions=[string]},external={endpoints=[{hostname=string,port=int}]},network={name=string},proxyProtocol={allowedClientHeaders=[string],clientIp=boolean,contextualHeaders={deviceInfo={outputType=string},dispatchInfo={outputType=string},groupInfo={outputType=string},outputType=string,userInfo={outputType=string}},gatewayIdentity=string,metadataHeaders={string=string}} --add-upstreams=egressPolicy={regions=[string]},external={endpoints=[{hostname=string,port=int}]},network={name=string},proxyProtocol={allowedClientHeaders=[string],clientIp=boolean,contextualHeaders={deviceInfo={outputType=string},dispatchInfo={outputType=string},groupInfo={outputType=string},outputType=string,userInfo={outputType=string}},gatewayIdentity=string,metadataHeaders={string=string}}

            JSON Example:

                --add-upstreams='[{"egressPolicy": {"regions": ["string"]}, "external": {"endpoints": [{"hostname": "string", "port": int}]}, "network": {"name": "string"}, "proxyProtocol": {"allowedClientHeaders": ["string"], "clientIp": boolean, "contextualHeaders": {"deviceInfo": {"outputType": "string"}, "dispatchInfo": {"outputType": "string"}, "groupInfo": {"outputType": "string"}, "outputType": "string", "userInfo": {"outputType": "string"}}, "gatewayIdentity": "string", "metadataHeaders": {"string": "string"}}}]'

            File Example:

                --add-upstreams=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-upstreams
              Clear upstreams value and set to empty list.

           --remove-upstreams=[egressPolicy=EGRESSPOLICY],[external=EXTERNAL],[network=NETWORK],[proxyProtocol=PROXYPROTOCOL]
              Remove existing value from upstreams list. Which upstream
              resources to forward traffic to.

               egressPolicy
                  Routing policy information.

                   regions
                      List of the regions where the application sends traffic.

               external
                  List of the external endpoints to forward traffic to.

                   endpoints
                      List of the endpoints to forward traffic to.

                       hostname
                          Hostname of the endpoint.

                       port
                          Port of the endpoint.

               network
                  Network to forward traffic to.

                   name
                      Network name is of the format:
                      projects/{project}/global/networks/{network}.

               proxyProtocol
                  Enables proxy protocol configuration for the upstream.

                   allowedClientHeaders
                      List of the allowed client header names.

                   clientIp
                      Client IP configuration. The client IP address is
                      included if true.

                   contextualHeaders
                      Configuration for the contextual headers.

                       deviceInfo
                          The device information configuration.

                           outputType
                              The output type details for the delegated device.

                       dispatchInfo
                          The dispatch information configuration.

                           outputType
                              The output type details for the delegated
                              dispatch information.

                       groupInfo
                          Group details.

                           outputType
                              The output type of the delegated group
                              information.

                       outputType
                          Default output type for all enabled headers.

                       userInfo
                          User details.

                           outputType
                              The delegated user's information.

                   gatewayIdentity
                      The security gateway identity configuration.

                   metadataHeaders
                      Custom resource specific headers along with the values.
                      The names should conform to RFC 9110: >Field names can
                      contain alphanumeric characters, hyphens, and periods,
                      can contain only ASCII-printable characters and tabs, and
                      must start with a letter.

                       KEY
                          Sets KEY value.

                       VALUE
                          Sets VALUE value.

              Shorthand Example:

                  --remove-upstreams=egressPolicy={regions=[string]},external={endpoints=[{hostname=string,port=int}]},network={name=string},proxyProtocol={allowedClientHeaders=[string],clientIp=boolean,contextualHeaders={deviceInfo={outputType=string},dispatchInfo={outputType=string},groupInfo={outputType=string},outputType=string,userInfo={outputType=string}},gatewayIdentity=string,metadataHeaders={string=string}} --remove-upstreams=egressPolicy={regions=[string]},external={endpoints=[{hostname=string,port=int}]},network={name=string},proxyProtocol={allowedClientHeaders=[string],clientIp=boolean,contextualHeaders={deviceInfo={outputType=string},dispatchInfo={outputType=string},groupInfo={outputType=string},outputType=string,userInfo={outputType=string}},gatewayIdentity=string,metadataHeaders={string=string}}

              JSON Example:

                  --remove-upstreams='[{"egressPolicy": {"regions": ["string"]}, "external": {"endpoints": [{"hostname": "string", "port": int}]}, "network": {"name": "string"}, "proxyProtocol": {"allowedClientHeaders": ["string"], "clientIp": boolean, "contextualHeaders": {"deviceInfo": {"outputType": "string"}, "dispatchInfo": {"outputType": "string"}, "groupInfo": {"outputType": "string"}, "outputType": "string", "userInfo": {"outputType": "string"}}, "gatewayIdentity": "string", "metadataHeaders": {"string": "string"}}}]'

              File Example:

                  --remove-upstreams=path_to_file.(yaml|json)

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

        $ gcloud beta beyondcorp security-gateways applications update
```

### gcloud beta beyondcorp security-gateways applications add-iam-policy-binding

```text
NAME
    gcloud beta beyondcorp security-gateways applications
        add-iam-policy-binding - add an IAM policy binding to a security
        gateway application

SYNOPSIS
    gcloud beta beyondcorp security-gateways applications
        add-iam-policy-binding
        (APPLICATION : --location=LOCATION --security-gateway=SECURITY_GATEWAY)
        --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta beyondcorp security-gateways applications add-iam-policy-binding APPLICATION_ID \
    --location=LOCATION \
    --security-gateway=SECURITY_GATEWAY \
    --member=PRINCIPAL \
    --role=ROLE \
    --project=PROJECT_ID
```

### gcloud beta beyondcorp security-gateways applications create

```text
NAME
    gcloud beta beyondcorp security-gateways applications create - create
        applications

SYNOPSIS
    gcloud beta beyondcorp security-gateways applications create
        (APPLICATION : --location=LOCATION --security-gateway=SECURITY_GATEWAY)
        [--async] [--display-name=DISPLAY_NAME]
        [--endpoint-matchers=[hostname=HOSTNAME],[ports=PORTS]]
        [--request-id=REQUEST_ID] [--schema=SCHEMA]
        [--upstreams=[egressPolicy=EGRESSPOLICY],
          [external=EXTERNAL],[network=NETWORK],[proxyProtocol=PROXYPROTOCOL]]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta beyondcorp security-gateways applications create APPLICATION_ID \
    --location=LOCATION \
    --security-gateway=SECURITY_GATEWAY \
    --project=PROJECT_ID
```

### gcloud beta beyondcorp security-gateways applications delete

```text
NAME
    gcloud beta beyondcorp security-gateways applications delete - delete
        applications

SYNOPSIS
    gcloud beta beyondcorp security-gateways applications delete
        (APPLICATION : --location=LOCATION --security-gateway=SECURITY_GATEWAY)
        [--async] [--request-id=REQUEST_ID] [--validate-only]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta beyondcorp security-gateways applications delete APPLICATION_ID \
    --location=LOCATION \
    --security-gateway=SECURITY_GATEWAY \
    --project=PROJECT_ID
```

### gcloud beta beyondcorp security-gateways applications describe

```text
NAME
    gcloud beta beyondcorp security-gateways applications describe - describe
        applications

SYNOPSIS
    gcloud beta beyondcorp security-gateways applications describe
        (APPLICATION : --location=LOCATION --security-gateway=SECURITY_GATEWAY)
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud beta beyondcorp security-gateways applications describe APPLICATION_ID \
    --location=LOCATION \
    --security-gateway=SECURITY_GATEWAY \
    --project=PROJECT_ID
```

### gcloud beta beyondcorp security-gateways applications get-iam-policy

```text
NAME
    gcloud beta beyondcorp security-gateways applications get-iam-policy - get
        the IAM policy for a security gateway application

SYNOPSIS
    gcloud beta beyondcorp security-gateways applications get-iam-policy
        (APPLICATION : --location=LOCATION --security-gateway=SECURITY_GATEWAY)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud beta beyondcorp security-gateways applications get-iam-policy APPLICATION_ID \
    --location=LOCATION \
    --security-gateway=SECURITY_GATEWAY \
    --project=PROJECT_ID
```

### gcloud beta beyondcorp security-gateways applications list

```text
NAME
    gcloud beta beyondcorp security-gateways applications list - list
        applications

SYNOPSIS
    gcloud beta beyondcorp security-gateways applications list
        (--security-gateway=SECURITY_GATEWAY : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud beta beyondcorp security-gateways applications list \
    --security-gateway=SECURITY_GATEWAY \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud beta beyondcorp security-gateways applications remove-iam-policy-binding

```text
NAME
    gcloud beta beyondcorp security-gateways applications
        remove-iam-policy-binding - remove an IAM policy binding from a
        security gateway application

SYNOPSIS
    gcloud beta beyondcorp security-gateways applications
        remove-iam-policy-binding
        (APPLICATION : --location=LOCATION --security-gateway=SECURITY_GATEWAY)
        --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta beyondcorp security-gateways applications remove-iam-policy-binding APPLICATION_ID \
    --location=LOCATION \
    --security-gateway=SECURITY_GATEWAY \
    --member=PRINCIPAL \
    --role=ROLE \
    --project=PROJECT_ID
```

### gcloud beta beyondcorp security-gateways applications set-iam-policy

```text
NAME
    gcloud beta beyondcorp security-gateways applications set-iam-policy - set
        the IAM policy for a security gateway application

SYNOPSIS
    gcloud beta beyondcorp security-gateways applications set-iam-policy
        (APPLICATION : --location=LOCATION --security-gateway=SECURITY_GATEWAY)
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta beyondcorp security-gateways applications update

```text
NAME
    gcloud beta beyondcorp security-gateways applications update - update
        applications

SYNOPSIS
    gcloud beta beyondcorp security-gateways applications update
        (APPLICATION : --location=LOCATION --security-gateway=SECURITY_GATEWAY)
        [--async] [--display-name=DISPLAY_NAME] [--request-id=REQUEST_ID]
        [--schema=SCHEMA]
        [--endpoint-matchers=[hostname=HOSTNAME],[ports=PORTS]
          | --add-endpoint-matchers=[hostname=HOSTNAME],[ports=PORTS]
          --clear-endpoint-matchers
          | --remove-endpoint-matchers=[hostname=HOSTNAME],[ports=PORTS]]
        [--upstreams=[egressPolicy=EGRESSPOLICY],
          [external=EXTERNAL],[network=NETWORK],[proxyProtocol=PROXYPROTOCOL]
          | --add-upstreams=[egressPolicy=EGRESSPOLICY],
          [external=EXTERNAL],[network=NETWORK],[proxyProtocol=PROXYPROTOCOL]
          --clear-upstreams
          | --remove-upstreams=[egressPolicy=EGRESSPOLICY],
          [external=EXTERNAL],[network=NETWORK],[proxyProtocol=PROXYPROTOCOL]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beyondcorp security-gateways applications update` | `APPLICATION` | POSITIONAL ARGUMENTS | ID of the application or fully qualified identifier for the application. |
| `gcloud beyondcorp security-gateways applications update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the application resource. |
| `gcloud beyondcorp security-gateways applications update` | `--security-gateway=SECURITY_GATEWAY` | POSITIONAL ARGUMENTS | The securityGateway id of the application resource. |
| `gcloud beyondcorp security-gateways applications update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beyondcorp security-gateways applications update` | `--display-name=DISPLAY_NAME` | FLAGS | An arbitrary user-provided name for the application resource. |
| `gcloud beyondcorp security-gateways applications update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud beyondcorp security-gateways applications update` | `--schema=SCHEMA` | FLAGS | Type of the external application. |
| `gcloud beyondcorp security-gateways applications update` | `--endpoint-matchers=[hostname=HOSTNAME],[ports=PORTS]` | FLAGS | Set endpoint\_matchers to new value. |
| `gcloud beyondcorp security-gateways applications update` | `--add-endpoint-matchers=[hostname=HOSTNAME],[ports=PORTS]` | FLAGS | Add new value to endpoint\_matchers list. |
| `gcloud beyondcorp security-gateways applications update` | `--clear-endpoint-matchers` | FLAGS | Clear endpoint\_matchers value and set to empty list. |
| `gcloud beyondcorp security-gateways applications update` | `--remove-endpoint-matchers=[hostname=HOSTNAME],[ports=PORTS]` | FLAGS | Remove existing value from endpoint\_matchers list. |
| `gcloud beyondcorp security-gateways applications update` | `--upstreams=[egressPolicy=EGRESSPOLICY],[external=EXTERNAL],[network=NETWORK],[proxyProtocol=PROXYPROTOCOL]` | FLAGS | Set upstreams to new value. |
| `gcloud beyondcorp security-gateways applications update` | `--add-upstreams=[egressPolicy=EGRESSPOLICY],[external=EXTERNAL],[network=NETWORK],[proxyProtocol=PROXYPROTOCOL]` | FLAGS | Add new value to upstreams list. |
| `gcloud beyondcorp security-gateways applications update` | `--clear-upstreams` | FLAGS | Clear upstreams value and set to empty list. |
| `gcloud beyondcorp security-gateways applications update` | `--remove-upstreams=[egressPolicy=EGRESSPOLICY],[external=EXTERNAL],[network=NETWORK],[proxyProtocol=PROXYPROTOCOL]` | FLAGS | Remove existing value from upstreams list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud beta beyondcorp security-gateways applications add-iam-policy-binding` / `gcloud beta beyondcorp security-gateways applications create` / `gcloud beta beyondcorp security-gateways applications delete` / `gcloud beta beyondcorp security-gateways applications describe` / `gcloud beta beyondcorp security-gateways applications get-iam-policy` / `gcloud beta beyondcorp security-gateways applications list` / `gcloud beta beyondcorp security-gateways applications remove-iam-policy-binding` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud beta beyondcorp security-gateways applications add-iam-policy-binding` / `gcloud beta beyondcorp security-gateways applications create` / `gcloud beta beyondcorp security-gateways applications delete` / `gcloud beta beyondcorp security-gateways applications remove-iam-policy-binding`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples that give only the command): the example of `gcloud beyondcorp security-gateways applications update` (added: `APPLICATION --location=LOCATION --security-gateway=SECURITY_GATEWAY --display-name=DISPLAY_NAME`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (update example): the `gcloud beyondcorp security-gateways applications update` example names no field to change; the example here adds `--display-name=DISPLAY_NAME`, the first update flag in the SYNOPSIS that takes a single value, and its description says which field it changes. Use the update flags on this page for other fields.
- Corrected from the official docs (example description): the description of the `gcloud beyondcorp security-gateways applications update` example in `gcloud help` ("To update the application, run:") does not match the arguments that the example now passes; this page writes "To update the display name of the application, run:" (Adapted).
- Incomplete example: the `update` example gives only the command; gcloud 593.0.0 fails with "argument (APPLICATION : --location=LOCATION --security-gateway=SECURITY_GATEWAY): Must be specified.". Add the required arguments (see SYNOPSIS and FLAGS on this page).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beyondcorp/security-gateways/applications (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
