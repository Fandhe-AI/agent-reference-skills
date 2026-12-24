---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-management/network-monitoring-providers/monitoring-points
---

# gcloud network-management network-monitoring-providers monitoring-points

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-management network-monitoring-providers monitoring-points describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MONITORING_POINT_ID`, `NETWORK_MONITORING_PROVIDER_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-management network-monitoring-providers monitoring-points
        describe - describe a Monitoring Point

SYNOPSIS
    gcloud network-management network-monitoring-providers monitoring-points
        describe
        (MONITORING_POINT : --location=LOCATION
          --network-monitoring-provider=NETWORK_MONITORING_PROVIDER)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get details about a specific Monitoring Point.

    Note: The only supported location for these resources is global.

EXAMPLES
    To describe the Monitoring Point MONITORING_POINT_ID under provider
    NETWORK_MONITORING_PROVIDER_ID, run:

        $ gcloud network-management network-monitoring-providers \
            monitoring-points describe MONITORING_POINT_ID \
            --network-monitoring-provider=NETWORK_MONITORING_PROVIDER_ID --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     MonitoringPoint resource - Name of the resource. Format:
     projects/{project}/locations/{location}/networkMonitoringProviders/{network_monitoring_provider}/monitoringPoints/{monitoring_point}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument monitoring_point on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MONITORING_POINT
          ID of the monitoringPoint or fully qualified identifier for the
          monitoringPoint.

          To set the monitoring_point attribute:
          + provide the argument monitoring_point on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the monitoringPoint resource.

          To set the location attribute:
          + provide the argument monitoring_point on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --network-monitoring-provider=NETWORK_MONITORING_PROVIDER
          The networkMonitoringProvider id of the monitoringPoint resource.

          To set the network-monitoring-provider attribute:
          + provide the argument monitoring_point on the command line with a
            fully specified name;
          + provide the argument --network-monitoring-provider on the command
            line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkmanagement/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/

NOTES
    This variant is also available:

        $ gcloud alpha network-management network-monitoring-providers \
            monitoring-points describe
```

### gcloud network-management network-monitoring-providers monitoring-points download-install-script

Adapted (not in the official docs): in this help text, the `download-install-script` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_MONITORING_PROVIDER_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-management network-monitoring-providers monitoring-points
        download-install-script - download an installation script for a
        Monitoring Point

SYNOPSIS
    gcloud network-management network-monitoring-providers monitoring-points
        download-install-script --hostname=HOSTNAME --location=LOCATION
        --monitoring-point-type=MONITORING_POINT_TYPE
        --network-monitoring-provider=NETWORK_MONITORING_PROVIDER
        --output-file=OUTPUT_FILE
        [--cloud-deployment-type=CLOUD_DEPLOYMENT_TYPE]
        [--ntp-server-address=NTP_SERVER_ADDRESS]
        [--ntp-server-secondary-address=NTP_SERVER_SECONDARY_ADDRESS]
        [--password=PASSWORD] [--time-zone=TIME_ZONE] [--use-dhcp]
        [--dns-server-address=DNS_SERVER_ADDRESS
          --dns-server-secondary-address=DNS_SERVER_SECONDARY_ADDRESS
          --domain=DOMAIN --gateway-address=GATEWAY_ADDRESS
          --netmask=NETMASK --static-ip-address=STATIC_IP_ADDRESS]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Downloads an installation script for a Monitoring Point for a given Network
    Monitoring Provider.

    The command downloads a tarball for --monitoring-point-type=container or
    --monitoring-point-type=helm, or a zip file for
    --monitoring-point-type=aws-ec2, --monitoring-point-type=azure-vm,
    --monitoring-point-type=gce-vm, --monitoring-point-type=kvm or
    --monitoring-point-type=vmware.

    The --network-monitoring-provider, --location, --monitoring-point-type, and
    --hostname arguments are required for all Monitoring Points. Additional
    arguments depend on the value of --monitoring-point-type.

    If --monitoring-point-type=aws-ec2, --monitoring-point-type=azure-vm,
    --monitoring-point-type=container, --monitoring-point-type=gce-vm, or
    --monitoring-point-type=helm is specified, no other flags are required, and
    flags like --password, --time-zone, --use-dhcp, and --static-ip-address are
    not allowed.

    For --monitoring-point-type=aws-ec2, --monitoring-point-type=azure-vm, and
    --monitoring-point-type=gce-vm, --cloud-deployment-type selects the
    deployment format of the package: cloud-formation or terraform for aws-ec2,
    bicep or terraform for azure-vm, and terraform for gce-vm. If not
    specified, aws-ec2 defaults to cloud-formation, azure-vm to bicep, and
    gce-vm to terraform. --cloud-deployment-type is not allowed for other
    types.

    If --monitoring-point-type=kvm or --monitoring-point-type=vmware is
    specified, --password and --time-zone are also required. You must also
    specify either --use-dhcp for DHCP configurations or --static-ip-address
    for static IP configurations. If using --static-ip-address,
    --gateway-address and --dns-server-address are also required.

EXAMPLES
    To download the install script for a Monitoring Point of type container,
    run:

        $ gcloud network-management network-monitoring-providers \
            monitoring-points download-install-script \
            --network-monitoring-provider=NETWORK_MONITORING_PROVIDER_ID --location=global \
            --monitoring-point-type=container \
            --hostname=container-hostname \
            --output-file=compose.container-hostname.tar.gz \
            --project=PROJECT_ID

    To download the Terraform package for a Monitoring Point of type aws-ec2,
    run:

        $ gcloud network-management network-monitoring-providers \
            monitoring-points download-install-script \
            --network-monitoring-provider=NETWORK_MONITORING_PROVIDER_ID --location=global \
            --monitoring-point-type=aws-ec2 \
            --cloud-deployment-type=terraform --hostname=aws-hostname \
            --output-file=terraform.aws-hostname.zip \
            --project=PROJECT_ID

    To download the install script for a Monitoring Point of type kvm using
    DHCP, run:

        $ gcloud network-management network-monitoring-providers \
            monitoring-points download-install-script \
            --network-monitoring-provider=NETWORK_MONITORING_PROVIDER_ID --location=global \
            --monitoring-point-type=kvm --hostname=kvm-hostname \
            --password=my-password --time-zone=America/Los_Angeles \
            --use-dhcp --output-file=kvm.kvm-hostname.zip \
            --project=PROJECT_ID

    To download the install script for a Monitoring Point of type vmware using
    a static IP, run:

        $ gcloud network-management network-monitoring-providers \
            monitoring-points download-install-script \
            --network-monitoring-provider=NETWORK_MONITORING_PROVIDER_ID --location=global \
            --monitoring-point-type=vmware --hostname=vmware-hostname \
            --password=my-password --time-zone=America/Los_Angeles \
            --static-ip-address=192.168.1.100 --netmask=255.255.255.0 \
            --gateway-address=192.168.1.1 --dns-server-address=8.8.8.8 \
            --output-file=vmwareApplianceConfig.zip \
            --project=PROJECT_ID

REQUIRED FLAGS
     --hostname=HOSTNAME
        Hostname of the Monitoring Point (example: test-vm). Must contain only
        ASCII letters, digits, and hyphens. For --monitoring-point-type=gce-vm,
        must also be 1-40 characters long, start with a lowercase letter, end
        with a lowercase letter or digit, and contain no uppercase letters.

     --location=LOCATION
        The location of the Network Monitoring Provider (example:, global).

     --monitoring-point-type=MONITORING_POINT_TYPE
        The type of the Monitoring Point. MONITORING_POINT_TYPE must be one of:
        aws-ec2, azure-vm, container, gce-vm, helm, kvm, vmware.

     --network-monitoring-provider=NETWORK_MONITORING_PROVIDER
        The ID of the Network Monitoring Provider.

     --output-file=OUTPUT_FILE
        The path to save the downloaded install script.

OPTIONAL FLAGS
     --cloud-deployment-type=CLOUD_DEPLOYMENT_TYPE
        Deployment format of the package. Allowed only for
        --monitoring-point-type values aws-ec2 (cloud-formation or terraform),
        azure-vm (bicep or terraform), and gce-vm (terraform). If not
        specified, the default format of the type is used.
        CLOUD_DEPLOYMENT_TYPE must be one of:

         bicep
            Azure Bicep package (allowed for azure-vm).
         cloud-formation
            AWS CloudFormation package (allowed for aws-ec2).
         terraform
            Terraform package (allowed for aws-ec2, azure-vm, and gce-vm).

     --ntp-server-address=NTP_SERVER_ADDRESS
        Primary NTP server address (IP address or FQDN). Allowed for types KVM
        and VMWARE only.

     --ntp-server-secondary-address=NTP_SERVER_SECONDARY_ADDRESS
        Secondary NTP server address (IP address or FQDN). Allowed for types
        KVM and VMWARE only.

     --password=PASSWORD
        Password for logging into the Monitoring Point. Required for types KVM
        and VMWARE, not allowed for CONTAINER.

     --time-zone=TIME_ZONE
        Time zone ID for the Monitoring Point (example: America/Los_Angeles).
        Required for types KVM and VMWARE, not allowed for CONTAINER.

     --use-dhcp
        Whether to use DHCP for IP address configuration. Allowed for types KVM
        and VMWARE only.

     Static IP address configuration. Allowed for types KVM and VMWARE only.

     --dns-server-address=DNS_SERVER_ADDRESS
        Primary DNS server address. Required if --static-ip-address is
        specified.

     --dns-server-secondary-address=DNS_SERVER_SECONDARY_ADDRESS
        Secondary DNS server address. Used with --static-ip-address.

     --domain=DOMAIN
        Domain name of the Monitoring Point. Used with --static-ip-address.

     --gateway-address=GATEWAY_ADDRESS
        Gateway IP address. Required if --static-ip-address is specified.

     --netmask=NETMASK
        Network mask (example: "255.255.255.0"). Used with --static-ip-address.

     --static-ip-address=STATIC_IP_ADDRESS
        Static IP address of the Monitoring Point. If specified,
        --gateway-address and --dns-server-address are required.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

BRIEF
    Download an installation script for a Monitoring Point.

NOTES
    This variant is also available:

        $ gcloud alpha network-management network-monitoring-providers \
            monitoring-points download-install-script
```

### gcloud network-management network-monitoring-providers monitoring-points download-recreate-install-script

Adapted (not in the official docs): in this help text, the `download-recreate-install-script` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MONITORING_POINT_ID`, `NETWORK_MONITORING_PROVIDER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-management network-monitoring-providers monitoring-points
        download-recreate-install-script - download an installation script for
        recreating a Monitoring Point

SYNOPSIS
    gcloud network-management network-monitoring-providers monitoring-points
        download-recreate-install-script --location=LOCATION
        --monitoring-point=MONITORING_POINT
        --network-monitoring-provider=NETWORK_MONITORING_PROVIDER
        --output-file=OUTPUT_FILE [--hostname=HOSTNAME] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Downloads an installation script for recreating a specific Container
    Monitoring Point. The response is a tarball file.

EXAMPLES
    To download the recreate install script for monitoring point MONITORING_POINT_ID, run:

        $ gcloud network-management network-monitoring-providers \
            monitoring-points download-recreate-install-script \
            --network-monitoring-provider=NETWORK_MONITORING_PROVIDER_ID --location=global \
            --monitoring-point=MONITORING_POINT_ID --output-file=script.tar.gz \
            --project=PROJECT_ID

REQUIRED FLAGS
     --location=LOCATION
        The location of the Network Monitoring Provider (example: global).

     --monitoring-point=MONITORING_POINT
        The ID of the Monitoring Point.

     --network-monitoring-provider=NETWORK_MONITORING_PROVIDER
        The ID of the Network Monitoring Provider.

     --output-file=OUTPUT_FILE
        The path to save the downloaded install script.

OPTIONAL FLAGS
     --hostname=HOSTNAME
        The hostname of the Monitoring Point, e.g. "test-vm".

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

BRIEF
    Download an installation script for recreating a Monitoring Point.

NOTES
    This variant is also available:

        $ gcloud alpha network-management network-monitoring-providers \
            monitoring-points download-recreate-install-script
```

### gcloud network-management network-monitoring-providers monitoring-points download-server-connect-config

Adapted (not in the official docs): in this help text, the `download-server-connect-config` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_MONITORING_PROVIDER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-management network-monitoring-providers monitoring-points
        download-server-connect-config - download the server connect
        configuration

SYNOPSIS
    gcloud network-management network-monitoring-providers monitoring-points
        download-server-connect-config --location=LOCATION
        --network-monitoring-provider=NETWORK_MONITORING_PROVIDER
        --output-file=OUTPUT_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Downloads the server connect configuration for a given Network Monitoring
    Provider. The response is a zip file.

EXAMPLES
    To download the server connect configuration for provider NETWORK_MONITORING_PROVIDER_ID, run:

        $ gcloud network-management network-monitoring-providers \
            monitoring-points download-server-connect-config \
            --network-monitoring-provider=NETWORK_MONITORING_PROVIDER_ID --location=global \
            --output-file=config.zip \
            --project=PROJECT_ID

REQUIRED FLAGS
     --location=LOCATION
        The location of the Network Monitoring Provider (example: global).

     --network-monitoring-provider=NETWORK_MONITORING_PROVIDER
        The ID of the Network Monitoring Provider.

     --output-file=OUTPUT_FILE
        The path to save the downloaded server connect configuration.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

BRIEF
    Download the server connect configuration.

NOTES
    This variant is also available:

        $ gcloud alpha network-management network-monitoring-providers \
            monitoring-points download-server-connect-config
```

### gcloud network-management network-monitoring-providers monitoring-points list

```text
NAME
    gcloud network-management network-monitoring-providers monitoring-points
        list - list Monitoring Points

SYNOPSIS
    gcloud network-management network-monitoring-providers monitoring-points
        list
        (--network-monitoring-provider=NETWORK_MONITORING_PROVIDER
          : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Monitoring Points for a given Network Monitoring Provider.

    Note: The only supported location for these resources is global.

EXAMPLES
    To list all Monitoring Points for the provider my-provider-id, run:

        $ gcloud network-management network-monitoring-providers \
            monitoring-points list \
            --network-monitoring-provider=my-provider-id --location=global

REQUIRED FLAGS
     NetworkMonitoringProvider resource - Parent value for
     ListMonitoringPointsRequest. Format:
     projects/{project}/locations/{location}/networkMonitoringProviders/{network_monitoring_provider}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --network-monitoring-provider on the command
        line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --network-monitoring-provider=NETWORK_MONITORING_PROVIDER
          ID of the networkMonitoringProvider or fully qualified identifier for
          the networkMonitoringProvider.

          To set the network-monitoring-provider attribute:
          + provide the argument --network-monitoring-provider on the command
            line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location id of the networkMonitoringProvider resource.

          To set the location attribute:
          + provide the argument --network-monitoring-provider on the command
            line with a fully specified name;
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
    This command uses the networkmanagement/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/

NOTES
    This variant is also available:

        $ gcloud alpha network-management network-monitoring-providers \
            monitoring-points list
```

### gcloud alpha network-management network-monitoring-providers monitoring-points describe

```text
NAME
    gcloud alpha network-management network-monitoring-providers
        monitoring-points describe - describe a Monitoring Point

SYNOPSIS
    gcloud alpha network-management network-monitoring-providers
        monitoring-points describe
        (MONITORING_POINT : --location=LOCATION
          --network-monitoring-provider=NETWORK_MONITORING_PROVIDER)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-management network-monitoring-providers monitoring-points download-install-script

```text
NAME
    gcloud alpha network-management network-monitoring-providers
        monitoring-points download-install-script - download an installation
        script for a Monitoring Point

SYNOPSIS
    gcloud alpha network-management network-monitoring-providers
        monitoring-points download-install-script --hostname=HOSTNAME
        --location=LOCATION --monitoring-point-type=MONITORING_POINT_TYPE
        --network-monitoring-provider=NETWORK_MONITORING_PROVIDER
        --output-file=OUTPUT_FILE
        [--cloud-deployment-type=CLOUD_DEPLOYMENT_TYPE]
        [--ntp-server-address=NTP_SERVER_ADDRESS]
        [--ntp-server-secondary-address=NTP_SERVER_SECONDARY_ADDRESS]
        [--password=PASSWORD] [--time-zone=TIME_ZONE] [--use-dhcp]
        [--dns-server-address=DNS_SERVER_ADDRESS
          --dns-server-secondary-address=DNS_SERVER_SECONDARY_ADDRESS
          --domain=DOMAIN --gateway-address=GATEWAY_ADDRESS
          --netmask=NETMASK --static-ip-address=STATIC_IP_ADDRESS]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-management network-monitoring-providers monitoring-points download-recreate-install-script

```text
NAME
    gcloud alpha network-management network-monitoring-providers
        monitoring-points download-recreate-install-script - download an
        installation script for recreating a Monitoring Point

SYNOPSIS
    gcloud alpha network-management network-monitoring-providers
        monitoring-points download-recreate-install-script --location=LOCATION
        --monitoring-point=MONITORING_POINT
        --network-monitoring-provider=NETWORK_MONITORING_PROVIDER
        --output-file=OUTPUT_FILE [--hostname=HOSTNAME] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-management network-monitoring-providers monitoring-points download-server-connect-config

```text
NAME
    gcloud alpha network-management network-monitoring-providers
        monitoring-points download-server-connect-config - download the server
        connect configuration for a Network Monitoring Provider

SYNOPSIS
    gcloud alpha network-management network-monitoring-providers
        monitoring-points download-server-connect-config --location=LOCATION
        --network-monitoring-provider=NETWORK_MONITORING_PROVIDER
        --output-file=OUTPUT_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-management network-monitoring-providers monitoring-points list

```text
NAME
    gcloud alpha network-management network-monitoring-providers
        monitoring-points list - list Monitoring Points

SYNOPSIS
    gcloud alpha network-management network-monitoring-providers
        monitoring-points list
        (--network-monitoring-provider=NETWORK_MONITORING_PROVIDER
          : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-management network-monitoring-providers monitoring-points describe` | `MONITORING_POINT` | POSITIONAL ARGUMENTS | ID of the monitoringPoint or fully qualified identifier for the monitoringPoint. |
| `gcloud network-management network-monitoring-providers monitoring-points describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the monitoringPoint resource. |
| `gcloud network-management network-monitoring-providers monitoring-points describe` | `--network-monitoring-provider=NETWORK_MONITORING_PROVIDER` | POSITIONAL ARGUMENTS | The networkMonitoringProvider id of the monitoringPoint resource. |
| `gcloud network-management network-monitoring-providers monitoring-points download-install-script` | `--hostname=HOSTNAME` | REQUIRED FLAGS | Hostname of the Monitoring Point (example: test-vm). |
| `gcloud network-management network-monitoring-providers monitoring-points download-install-script` | `--location=LOCATION` | REQUIRED FLAGS | The location of the Network Monitoring Provider (example:, global). |
| `gcloud network-management network-monitoring-providers monitoring-points download-install-script` | `--monitoring-point-type=MONITORING_POINT_TYPE` | REQUIRED FLAGS | The type of the Monitoring Point. |
| `gcloud network-management network-monitoring-providers monitoring-points download-install-script` | `--network-monitoring-provider=NETWORK_MONITORING_PROVIDER` | REQUIRED FLAGS | The ID of the Network Monitoring Provider. |
| `gcloud network-management network-monitoring-providers monitoring-points download-install-script` | `--output-file=OUTPUT_FILE` | REQUIRED FLAGS | The path to save the downloaded install script. |
| `gcloud network-management network-monitoring-providers monitoring-points download-install-script` | `--cloud-deployment-type=CLOUD_DEPLOYMENT_TYPE` | OPTIONAL FLAGS | Deployment format of the package. |
| `gcloud network-management network-monitoring-providers monitoring-points download-install-script` | `--ntp-server-address=NTP_SERVER_ADDRESS` | OPTIONAL FLAGS | Primary NTP server address (IP address or FQDN). |
| `gcloud network-management network-monitoring-providers monitoring-points download-install-script` | `--ntp-server-secondary-address=NTP_SERVER_SECONDARY_ADDRESS` | OPTIONAL FLAGS | Secondary NTP server address (IP address or FQDN). |
| `gcloud network-management network-monitoring-providers monitoring-points download-install-script` | `--password=PASSWORD` | OPTIONAL FLAGS | Password for logging into the Monitoring Point. |
| `gcloud network-management network-monitoring-providers monitoring-points download-install-script` | `--time-zone=TIME_ZONE` | OPTIONAL FLAGS | Time zone ID for the Monitoring Point (example: America/Los\_Angeles). |
| `gcloud network-management network-monitoring-providers monitoring-points download-install-script` | `--use-dhcp` | OPTIONAL FLAGS | Whether to use DHCP for IP address configuration. |
| `gcloud network-management network-monitoring-providers monitoring-points download-install-script` | `--dns-server-address=DNS_SERVER_ADDRESS` | OPTIONAL FLAGS | Primary DNS server address. |
| `gcloud network-management network-monitoring-providers monitoring-points download-install-script` | `--dns-server-secondary-address=DNS_SERVER_SECONDARY_ADDRESS` | OPTIONAL FLAGS | Secondary DNS server address. |
| `gcloud network-management network-monitoring-providers monitoring-points download-install-script` | `--domain=DOMAIN` | OPTIONAL FLAGS | Domain name of the Monitoring Point. |
| `gcloud network-management network-monitoring-providers monitoring-points download-install-script` | `--gateway-address=GATEWAY_ADDRESS` | OPTIONAL FLAGS | Gateway IP address. |
| `gcloud network-management network-monitoring-providers monitoring-points download-install-script` | `--netmask=NETMASK` | OPTIONAL FLAGS | Network mask (example: "255.255.255.0"). |
| `gcloud network-management network-monitoring-providers monitoring-points download-install-script` | `--static-ip-address=STATIC_IP_ADDRESS` | OPTIONAL FLAGS | Static IP address of the Monitoring Point. |
| `gcloud network-management network-monitoring-providers monitoring-points download-recreate-install-script` | `--location=LOCATION` | REQUIRED FLAGS | The location of the Network Monitoring Provider (example: global). |
| `gcloud network-management network-monitoring-providers monitoring-points download-recreate-install-script` | `--monitoring-point=MONITORING_POINT` | REQUIRED FLAGS | The ID of the Monitoring Point. |
| `gcloud network-management network-monitoring-providers monitoring-points download-recreate-install-script` | `--network-monitoring-provider=NETWORK_MONITORING_PROVIDER` | REQUIRED FLAGS | The ID of the Network Monitoring Provider. |
| `gcloud network-management network-monitoring-providers monitoring-points download-recreate-install-script` | `--output-file=OUTPUT_FILE` | REQUIRED FLAGS | The path to save the downloaded install script. |
| `gcloud network-management network-monitoring-providers monitoring-points download-recreate-install-script` | `--hostname=HOSTNAME` | OPTIONAL FLAGS | The hostname of the Monitoring Point, e.g. "test-vm". |
| `gcloud network-management network-monitoring-providers monitoring-points download-server-connect-config` | `--location=LOCATION` | REQUIRED FLAGS | The location of the Network Monitoring Provider (example: global). |
| `gcloud network-management network-monitoring-providers monitoring-points download-server-connect-config` | `--network-monitoring-provider=NETWORK_MONITORING_PROVIDER` | REQUIRED FLAGS | The ID of the Network Monitoring Provider. |
| `gcloud network-management network-monitoring-providers monitoring-points download-server-connect-config` | `--output-file=OUTPUT_FILE` | REQUIRED FLAGS | The path to save the downloaded server connect configuration. |
| `gcloud network-management network-monitoring-providers monitoring-points list` | `--network-monitoring-provider=NETWORK_MONITORING_PROVIDER` | REQUIRED FLAGS | ID of the networkMonitoringProvider or fully qualified identifier for the networkMonitoringProvider. |
| `gcloud network-management network-monitoring-providers monitoring-points list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the networkMonitoringProvider resource. |
| `gcloud network-management network-monitoring-providers monitoring-points list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-management network-monitoring-providers monitoring-points list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-management network-monitoring-providers monitoring-points list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-management network-monitoring-providers monitoring-points list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-management network-monitoring-providers monitoring-points list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `download-install-script` / `download-recreate-install-script` / `download-server-connect-config` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`MONITORING_POINT_ID`, `NETWORK_MONITORING_PROVIDER_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-management/network-monitoring-providers/monitoring-points (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
