---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/attachments/l2-forwarding
---

# gcloud compute interconnects attachments l2-forwarding

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute interconnects attachments l2-forwarding add-mapping

```text
NAME
    gcloud compute interconnects attachments l2-forwarding add-mapping - add
        new vlan to ip mapping rule to an L2-forwarding attachment

SYNOPSIS
    gcloud compute interconnects attachments l2-forwarding add-mapping NAME
        --vlan-key=VLAN_KEY [--appliance-ip-address=ADDRESSES]
        [--appliance-name=APPLIANCE_NAME]
        [--inner-vlan-to-appliance-mappings=[innerApplianceIpAddress=INNERAPPLIANCEIPADDRESS],
          [innerVlanTags=INNERVLANTAGS]] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects attachments l2-forwarding add-mapping add new
    vlan to ip mapping rule to an L2-forwarding attachment.

POSITIONAL ARGUMENTS
     NAME
        Name of the interconnect attachment to patch.

REQUIRED FLAGS
     --vlan-key=VLAN_KEY
        Desired VLAN key for L2 forwarding mapping for the attachment. If not
        supplied, all mappings will be displayed.

OPTIONAL FLAGS
     --appliance-ip-address=ADDRESSES
        A single IPv4 or IPv6 address used as the destination IP address for
        ingress packets that match on a VLAN tag, but do not match a more
        specific inner VLAN tag.

     --appliance-name=APPLIANCE_NAME
        The name of the L2 appliance mapping rule.

     --inner-vlan-to-appliance-mappings=[innerApplianceIpAddress=INNERAPPLIANCEIPADDRESS],[innerVlanTags=INNERVLANTAGS]
        A list of mapping rules from inner VLAN tags to IP addresses. If the
        inner VLAN is not explicitly mapped to an IP address range, the
        applianceIpAddress is used.

     --region=REGION
        Region of the interconnect attachment to patch. If not specified, you
        might be prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects attachments l2-forwarding \
            add-mapping

        $ gcloud beta compute interconnects attachments l2-forwarding \
            add-mapping
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute interconnects attachments l2-forwarding add-mapping NAME_ID \
    --vlan-key=VLAN_KEY
```

### gcloud compute interconnects attachments l2-forwarding create

```text
NAME
    gcloud compute interconnects attachments l2-forwarding create - create a
        Compute Engine L2 forwarding interconnect attachment

SYNOPSIS
    gcloud compute interconnects attachments l2-forwarding create NAME
        --geneve-vni=GENEVE_HEADER --interconnect=INTERCONNECT
        --network=NETWORK
        --tunnel-endpoint-ip-address=TUNNEL_ENDPOINT_IP_ADDRESS
        [--bandwidth=BANDWIDTH]
        [--default-appliance-ip-address=DEFAULT_APPLIANCE_IP_ADDRESS]
        [--description=DESCRIPTION] [--enable-admin] [--mtu=MTU]
        [--region=REGION] [--resource-manager-tags=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects attachments l2-forwarding create is used to
    create a L2 forwarding interconnect attachments. An interconnect attachment
    is what binds the underlying connectivity of an interconnect to a path into
    and out of the customer's cloud network.

POSITIONAL ARGUMENTS
     NAME
        Name of the interconnect attachment to create.

REQUIRED FLAGS
     --geneve-vni=GENEVE_HEADER
        A VNI identier for Geneve header, as defined in
        https://datatracker.ietf.org/doc/html/rfc8926, used for L2 forwarding.

     --interconnect=INTERCONNECT
        The interconnect for the interconnect attachment

     --network=NETWORK
        The Google Network to use for L2 forwarding.

     --tunnel-endpoint-ip-address=TUNNEL_ENDPOINT_IP_ADDRESS
        A single IPv4 or IPv6 address. This address will be used as the source
        IP address for L2 forwarding packets sent to the appliances, and must
        be used as the destination IP address for packets that should be sent
        out through this attachment.

OPTIONAL FLAGS
     --bandwidth=BANDWIDTH
        Provisioned capacity of the attachment. BANDWIDTH must be one of:

         50m
            50 Mbit/s
         100m
            100 Mbit/s
         200m
            200 Mbit/s
         300m
            300 Mbit/s
         400m
            400 Mbit/s
         500m
            500 Mbit/s
         1g
            1 Gbit/s
         2g
            2 Gbit/s
         5g
            5 Gbit/s
         10g
            10 Gbit/s
         20g
            20 Gbit/s
         50g
            50 Gbit/s
         100g
            100 Gbit/s

     --default-appliance-ip-address=DEFAULT_APPLIANCE_IP_ADDRESS
        A single IPv4 or IPv6 address used as the default destination IP when
        there is no VLAN mapping result found for L2 forwarding. Unset field
        indicates the unmatched packet should be dropped.

     --description=DESCRIPTION
        Human-readable plain-text description of attachment.

     --enable-admin
        Administrative status of the interconnect attachment. If not provided
        on creation, defaults to enabled. When this is enabled, the attachment
        is operational and will carry traffic. Use --no-enable-admin to disable
        it.

     --mtu=MTU
        Maximum transmission unit (MTU) is the size of the largest IP packet
        passing through this interconnect attachment. Must be one of 1440,
        1460, 1500, or 8896. If not specified, the value will default to 1440.

     --region=REGION
        Region of the interconnect attachment to create. If not specified, you
        might be prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

     --resource-manager-tags=[KEY=VALUE,...]
        A comma-separated list of Resource Manager tags to apply to the
        interconnect.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects attachments l2-forwarding create

        $ gcloud beta compute interconnects attachments l2-forwarding create
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute interconnects attachments l2-forwarding create NAME_ID \
    --geneve-vni=GENEVE_HEADER \
    --interconnect=INTERCONNECT \
    --network=NETWORK \
    --tunnel-endpoint-ip-address=TUNNEL_ENDPOINT_IP_ADDRESS
```

### gcloud compute interconnects attachments l2-forwarding describe-mapping

```text
NAME
    gcloud compute interconnects attachments l2-forwarding describe-mapping -
        describe a Compute Engine L2 forwarding interconnect attachment

SYNOPSIS
    gcloud compute interconnects attachments l2-forwarding describe-mapping
        NAME --vlan-key=VLAN_KEY [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects attachments l2-forwarding describe-mapping
    displays all data associated with Compute Engine interconnect attachment in
    a project.

POSITIONAL ARGUMENTS
     NAME
        Name of the interconnect attachment to describe.

REQUIRED FLAGS
     --vlan-key=VLAN_KEY
        Desired VLAN key for L2 forwarding mapping for the attachment. If not
        supplied, all mappings will be displayed.

OPTIONAL FLAGS
     --region=REGION
        Region of the interconnect attachment to describe. If not specified,
        you might be prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects attachments l2-forwarding \
            describe-mapping

        $ gcloud beta compute interconnects attachments l2-forwarding \
            describe-mapping
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud compute interconnects attachments l2-forwarding describe-mapping NAME_ID \
    --vlan-key=VLAN_KEY
```

### gcloud compute interconnects attachments l2-forwarding list-mapping

Adapted (not in the official docs): in this help text, the `gcloud compute interconnects attachments l2-forwarding list-mapping` example adds the arguments that the SYNOPSIS requires (`NAME`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute interconnects attachments l2-forwarding list-mapping - list
        Google Compute Engine interconnect attachments

SYNOPSIS
    gcloud compute interconnects attachments l2-forwarding list-mapping NAME
        [--region=REGION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects attachments l2-forwarding list-mapping
    displays all Google Compute Engine interconnect attachments in a project.

    By default, interconnect attachments from all regions are listed. The
    results can be narrowed down using a filter: --filter="region:( REGION ...
    )".

EXAMPLES
    To list all interconnect attachments in a project in table form, run:

        $ gcloud compute interconnects attachments l2-forwarding list-mapping NAME --project=PROJECT_ID

    To list the URIs of all interconnect attachments in a project, run:

        $ gcloud compute interconnects attachments l2-forwarding \
            list-mapping --uri

    To list all interconnect attachments in the us-central1 and europe-west1
    regions, run:

        $ gcloud compute interconnects attachments l2-forwarding \
            list-mapping --filter="region:( us-central1 europe-west1 )"

POSITIONAL ARGUMENTS
     NAME
        Name of the interconnect attachment to describe.

FLAGS
     --region=REGION
        Region of the interconnect attachment to describe. If not specified,
        you might be prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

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

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects attachments l2-forwarding \
            list-mapping

        $ gcloud beta compute interconnects attachments l2-forwarding \
            list-mapping
```

### gcloud compute interconnects attachments l2-forwarding remove-mapping

```text
NAME
    gcloud compute interconnects attachments l2-forwarding remove-mapping -
        remove vlan to ip mapping rule to an L2-forwarding attachment

SYNOPSIS
    gcloud compute interconnects attachments l2-forwarding remove-mapping NAME
        --vlan-key=VLAN_KEY [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects attachments l2-forwarding remove-mapping
    remove vlan to ip mapping rule to an L2-forwarding attachment.

POSITIONAL ARGUMENTS
     NAME
        Name of the interconnect attachment to create.

REQUIRED FLAGS
     --vlan-key=VLAN_KEY
        Desired VLAN key for L2 forwarding mapping for the attachment. If not
        supplied, all mappings will be displayed.

OPTIONAL FLAGS
     --region=REGION
        Region of the interconnect attachment to create. If not specified, you
        might be prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects attachments l2-forwarding \
            remove-mapping

        $ gcloud beta compute interconnects attachments l2-forwarding \
            remove-mapping
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute interconnects attachments l2-forwarding remove-mapping NAME_ID \
    --vlan-key=VLAN_KEY
```

### gcloud compute interconnects attachments l2-forwarding update

```text
NAME
    gcloud compute interconnects attachments l2-forwarding update - update a
        Compute Engine L2 forwarding interconnect attachment

SYNOPSIS
    gcloud compute interconnects attachments l2-forwarding update NAME
        [--bandwidth=BANDWIDTH]
        [--default-appliance-ip-address=DEFAULT_APPLIANCE_IP_ADDRESS]
        [--description=DESCRIPTION] [--enable-admin]
        [--geneve-vni=GENEVE_HEADER] [--mtu=MTU] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects attachments l2-forwarding update is used to
    update interconnect attachments. An interconnect attachment is what binds
    the underlying connectivity of an interconnect to a path into and out of
    the customer's cloud network.

POSITIONAL ARGUMENTS
     NAME
        Name of the interconnect attachment to patch.

FLAGS
     --bandwidth=BANDWIDTH
        Provisioned capacity of the attachment. BANDWIDTH must be one of:

         50m
            50 Mbit/s
         100m
            100 Mbit/s
         200m
            200 Mbit/s
         300m
            300 Mbit/s
         400m
            400 Mbit/s
         500m
            500 Mbit/s
         1g
            1 Gbit/s
         2g
            2 Gbit/s
         5g
            5 Gbit/s
         10g
            10 Gbit/s
         20g
            20 Gbit/s
         50g
            50 Gbit/s
         100g
            100 Gbit/s

     --default-appliance-ip-address=DEFAULT_APPLIANCE_IP_ADDRESS
        A single IPv4 or IPv6 address used as the default destination IP when
        there is no VLAN mapping result found for L2 forwarding. Unset field
        indicates the unmatched packet should be dropped.

     --description=DESCRIPTION
        Human-readable plain-text description of attachment.

     --enable-admin
        Administrative status of the interconnect attachment. If not provided
        on creation, defaults to enabled. When this is enabled, the attachment
        is operational and will carry traffic. Use --no-enable-admin to disable
        it.

     --geneve-vni=GENEVE_HEADER
        A VNI identier for Geneve header, as defined in
        https://datatracker.ietf.org/doc/html/rfc8926, used for L2 forwarding.

     --mtu=MTU
        Maximum transmission unit (MTU) is the size of the largest IP packet
        passing through this interconnect attachment. Must be one of 1440,
        1460, 1500, or 8896. If not specified, the value will default to 1440.

     --region=REGION
        Region of the interconnect attachment to patch. If not specified, you
        might be prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects attachments l2-forwarding update

        $ gcloud beta compute interconnects attachments l2-forwarding update
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; it also passes `--default-appliance-ip-address=DEFAULT_APPLIANCE_IP_ADDRESS`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute interconnects attachments l2-forwarding update NAME_ID \
    --default-appliance-ip-address=DEFAULT_APPLIANCE_IP_ADDRESS
```

### gcloud compute interconnects attachments l2-forwarding update-mapping

```text
NAME
    gcloud compute interconnects attachments l2-forwarding update-mapping -
        update vlan to ip mapping rule to an L2-forwarding attachment

SYNOPSIS
    gcloud compute interconnects attachments l2-forwarding update-mapping NAME
        --vlan-key=VLAN_KEY [--appliance-ip-address=ADDRESSES]
        [--appliance-name=APPLIANCE_NAME]
        [--inner-vlan-to-appliance-mappings=[innerApplianceIpAddress=INNERAPPLIANCEIPADDRESS],
          [innerVlanTags=INNERVLANTAGS]] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects attachments l2-forwarding update-mapping
    update vlan to ip mapping rule to an L2-forwarding attachment.

POSITIONAL ARGUMENTS
     NAME
        Name of the interconnect attachment to create.

REQUIRED FLAGS
     --vlan-key=VLAN_KEY
        Desired VLAN key for L2 forwarding mapping for the attachment. If not
        supplied, all mappings will be displayed.

OPTIONAL FLAGS
     --appliance-ip-address=ADDRESSES
        A single IPv4 or IPv6 address used as the destination IP address for
        ingress packets that match on a VLAN tag, but do not match a more
        specific inner VLAN tag.

     --appliance-name=APPLIANCE_NAME
        The name of the L2 appliance mapping rule.

     --inner-vlan-to-appliance-mappings=[innerApplianceIpAddress=INNERAPPLIANCEIPADDRESS],[innerVlanTags=INNERVLANTAGS]
        A list of mapping rules from inner VLAN tags to IP addresses. If the
        inner VLAN is not explicitly mapped to an IP address range, the
        applianceIpAddress is used.

     --region=REGION
        Region of the interconnect attachment to create. If not specified, you
        might be prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects attachments l2-forwarding \
            update-mapping

        $ gcloud beta compute interconnects attachments l2-forwarding \
            update-mapping
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute interconnects attachments l2-forwarding update-mapping NAME_ID \
    --vlan-key=VLAN_KEY
```

### gcloud beta compute interconnects attachments l2-forwarding add-mapping

```text
NAME
    gcloud beta compute interconnects attachments l2-forwarding add-mapping -
        add new vlan to ip mapping rule to an L2-forwarding attachment

SYNOPSIS
    gcloud beta compute interconnects attachments l2-forwarding add-mapping
        NAME --vlan-key=VLAN_KEY [--appliance-ip-address=ADDRESSES]
        [--appliance-name=APPLIANCE_NAME]
        [--inner-vlan-to-appliance-mappings=[innerApplianceIpAddress=INNERAPPLIANCEIPADDRESS],
          [innerVlanTags=INNERVLANTAGS]] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute interconnects attachments l2-forwarding create

```text
NAME
    gcloud beta compute interconnects attachments l2-forwarding create - create
        a Compute Engine L2 forwarding interconnect attachment

SYNOPSIS
    gcloud beta compute interconnects attachments l2-forwarding create NAME
        --geneve-vni=GENEVE_HEADER --interconnect=INTERCONNECT
        --network=NETWORK
        --tunnel-endpoint-ip-address=TUNNEL_ENDPOINT_IP_ADDRESS
        [--bandwidth=BANDWIDTH]
        [--default-appliance-ip-address=DEFAULT_APPLIANCE_IP_ADDRESS]
        [--description=DESCRIPTION] [--enable-admin] [--mtu=MTU]
        [--region=REGION] [--resource-manager-tags=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute interconnects attachments l2-forwarding describe-mapping

```text
NAME
    gcloud beta compute interconnects attachments l2-forwarding
        describe-mapping - describe a Compute Engine L2 forwarding interconnect
        attachment

SYNOPSIS
    gcloud beta compute interconnects attachments l2-forwarding
        describe-mapping NAME --vlan-key=VLAN_KEY [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute interconnects attachments l2-forwarding list-mapping

```text
NAME
    gcloud beta compute interconnects attachments l2-forwarding list-mapping -
        list Google Compute Engine interconnect attachments

SYNOPSIS
    gcloud beta compute interconnects attachments l2-forwarding list-mapping
        NAME [--region=REGION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute interconnects attachments l2-forwarding remove-mapping

```text
NAME
    gcloud beta compute interconnects attachments l2-forwarding remove-mapping
        - remove vlan to ip mapping rule to an L2-forwarding attachment

SYNOPSIS
    gcloud beta compute interconnects attachments l2-forwarding remove-mapping
        NAME --vlan-key=VLAN_KEY [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute interconnects attachments l2-forwarding update

```text
NAME
    gcloud beta compute interconnects attachments l2-forwarding update - update
        a Compute Engine L2 forwarding interconnect attachment

SYNOPSIS
    gcloud beta compute interconnects attachments l2-forwarding update NAME
        [--bandwidth=BANDWIDTH]
        [--default-appliance-ip-address=DEFAULT_APPLIANCE_IP_ADDRESS]
        [--description=DESCRIPTION] [--enable-admin]
        [--geneve-vni=GENEVE_HEADER] [--mtu=MTU] [--region=REGION]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute interconnects attachments l2-forwarding update-mapping

```text
NAME
    gcloud beta compute interconnects attachments l2-forwarding update-mapping
        - update vlan to ip mapping rule to an L2-forwarding attachment

SYNOPSIS
    gcloud beta compute interconnects attachments l2-forwarding update-mapping
        NAME --vlan-key=VLAN_KEY [--appliance-ip-address=ADDRESSES]
        [--appliance-name=APPLIANCE_NAME]
        [--inner-vlan-to-appliance-mappings=[innerApplianceIpAddress=INNERAPPLIANCEIPADDRESS],
          [innerVlanTags=INNERVLANTAGS]] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects attachments l2-forwarding add-mapping

```text
NAME
    gcloud alpha compute interconnects attachments l2-forwarding add-mapping -
        add new vlan to ip mapping rule to an L2-forwarding attachment

SYNOPSIS
    gcloud alpha compute interconnects attachments l2-forwarding add-mapping
        NAME --vlan-key=VLAN_KEY [--appliance-ip-address=ADDRESSES]
        [--appliance-name=APPLIANCE_NAME]
        [--inner-vlan-to-appliance-mappings=[innerApplianceIpAddress=INNERAPPLIANCEIPADDRESS],
          [innerVlanTags=INNERVLANTAGS]] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects attachments l2-forwarding create

```text
NAME
    gcloud alpha compute interconnects attachments l2-forwarding create -
        create a Compute Engine L2 forwarding interconnect attachment

SYNOPSIS
    gcloud alpha compute interconnects attachments l2-forwarding create NAME
        --geneve-vni=GENEVE_HEADER --interconnect=INTERCONNECT
        --network=NETWORK
        --tunnel-endpoint-ip-address=TUNNEL_ENDPOINT_IP_ADDRESS
        [--bandwidth=BANDWIDTH]
        [--default-appliance-ip-address=DEFAULT_APPLIANCE_IP_ADDRESS]
        [--description=DESCRIPTION] [--dry-run] [--enable-admin] [--mtu=MTU]
        [--region=REGION] [--resource-manager-tags=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects attachments l2-forwarding describe-mapping

```text
NAME
    gcloud alpha compute interconnects attachments l2-forwarding
        describe-mapping - describe a Compute Engine L2 forwarding interconnect
        attachment

SYNOPSIS
    gcloud alpha compute interconnects attachments l2-forwarding
        describe-mapping NAME --vlan-key=VLAN_KEY [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects attachments l2-forwarding list-mapping

```text
NAME
    gcloud alpha compute interconnects attachments l2-forwarding list-mapping -
        list Google Compute Engine interconnect attachments

SYNOPSIS
    gcloud alpha compute interconnects attachments l2-forwarding list-mapping
        NAME [--region=REGION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects attachments l2-forwarding remove-mapping

```text
NAME
    gcloud alpha compute interconnects attachments l2-forwarding remove-mapping
        - remove vlan to ip mapping rule to an L2-forwarding attachment

SYNOPSIS
    gcloud alpha compute interconnects attachments l2-forwarding remove-mapping
        NAME --vlan-key=VLAN_KEY [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects attachments l2-forwarding update

```text
NAME
    gcloud alpha compute interconnects attachments l2-forwarding update -
        update a Compute Engine L2 forwarding interconnect attachment

SYNOPSIS
    gcloud alpha compute interconnects attachments l2-forwarding update NAME
        [--bandwidth=BANDWIDTH]
        [--default-appliance-ip-address=DEFAULT_APPLIANCE_IP_ADDRESS]
        [--description=DESCRIPTION] [--enable-admin]
        [--geneve-vni=GENEVE_HEADER] [--mtu=MTU] [--region=REGION]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects attachments l2-forwarding update-mapping

```text
NAME
    gcloud alpha compute interconnects attachments l2-forwarding update-mapping
        - update vlan to ip mapping rule to an L2-forwarding attachment

SYNOPSIS
    gcloud alpha compute interconnects attachments l2-forwarding update-mapping
        NAME --vlan-key=VLAN_KEY [--appliance-ip-address=ADDRESSES]
        [--appliance-name=APPLIANCE_NAME]
        [--inner-vlan-to-appliance-mappings=[innerApplianceIpAddress=INNERAPPLIANCEIPADDRESS],
          [innerVlanTags=INNERVLANTAGS]] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute interconnects attachments l2-forwarding add-mapping` | `NAME` | POSITIONAL ARGUMENTS | Name of the interconnect attachment to patch. |
| `gcloud compute interconnects attachments l2-forwarding add-mapping` | `--vlan-key=VLAN_KEY` | REQUIRED FLAGS | Desired VLAN key for L2 forwarding mapping for the attachment. |
| `gcloud compute interconnects attachments l2-forwarding add-mapping` | `--appliance-ip-address=ADDRESSES` | OPTIONAL FLAGS | A single IPv4 or IPv6 address used as the destination IP address for ingress packets that match on a VLAN tag, but do not match a more specific inner VLAN tag. |
| `gcloud compute interconnects attachments l2-forwarding add-mapping` | `--appliance-name=APPLIANCE_NAME` | OPTIONAL FLAGS | The name of the L2 appliance mapping rule. |
| `gcloud compute interconnects attachments l2-forwarding add-mapping` | `--inner-vlan-to-appliance-mappings=[innerApplianceIpAddress=INNERAPPLIANCEIPADDRESS],[innerVlanTags=INNERVLANTAGS]` | OPTIONAL FLAGS | A list of mapping rules from inner VLAN tags to IP addresses. |
| `gcloud compute interconnects attachments l2-forwarding add-mapping` | `--region=REGION` | OPTIONAL FLAGS | Region of the interconnect attachment to patch. |
| `gcloud compute interconnects attachments l2-forwarding create` | `NAME` | POSITIONAL ARGUMENTS | Name of the interconnect attachment to create. |
| `gcloud compute interconnects attachments l2-forwarding create` | `--geneve-vni=GENEVE_HEADER` | REQUIRED FLAGS | A VNI identier for Geneve header, as defined in https://datatracker.ietf.org/doc/html/rfc8926, used for L2 forwarding. |
| `gcloud compute interconnects attachments l2-forwarding create` | `--interconnect=INTERCONNECT` | REQUIRED FLAGS | The interconnect for the interconnect attachment |
| `gcloud compute interconnects attachments l2-forwarding create` | `--network=NETWORK` | REQUIRED FLAGS | The Google Network to use for L2 forwarding. |
| `gcloud compute interconnects attachments l2-forwarding create` | `--tunnel-endpoint-ip-address=TUNNEL_ENDPOINT_IP_ADDRESS` | REQUIRED FLAGS | A single IPv4 or IPv6 address. |
| `gcloud compute interconnects attachments l2-forwarding create` | `--bandwidth=BANDWIDTH` | OPTIONAL FLAGS | Provisioned capacity of the attachment. |
| `gcloud compute interconnects attachments l2-forwarding create` | `--default-appliance-ip-address=DEFAULT_APPLIANCE_IP_ADDRESS` | OPTIONAL FLAGS | A single IPv4 or IPv6 address used as the default destination IP when there is no VLAN mapping result found for L2 forwarding. |
| `gcloud compute interconnects attachments l2-forwarding create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Human-readable plain-text description of attachment. |
| `gcloud compute interconnects attachments l2-forwarding create` | `--enable-admin` | OPTIONAL FLAGS | Administrative status of the interconnect attachment. |
| `gcloud compute interconnects attachments l2-forwarding create` | `--mtu=MTU` | OPTIONAL FLAGS | Maximum transmission unit (MTU) is the size of the largest IP packet passing through this interconnect attachment. |
| `gcloud compute interconnects attachments l2-forwarding create` | `--region=REGION` | OPTIONAL FLAGS | Region of the interconnect attachment to create. |
| `gcloud compute interconnects attachments l2-forwarding create` | `--resource-manager-tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | A comma-separated list of Resource Manager tags to apply to the interconnect. |
| `gcloud compute interconnects attachments l2-forwarding describe-mapping` | `NAME` | POSITIONAL ARGUMENTS | Name of the interconnect attachment to describe. |
| `gcloud compute interconnects attachments l2-forwarding describe-mapping` | `--vlan-key=VLAN_KEY` | REQUIRED FLAGS | Desired VLAN key for L2 forwarding mapping for the attachment. |
| `gcloud compute interconnects attachments l2-forwarding describe-mapping` | `--region=REGION` | OPTIONAL FLAGS | Region of the interconnect attachment to describe. |
| `gcloud compute interconnects attachments l2-forwarding list-mapping` | `NAME` | POSITIONAL ARGUMENTS | Name of the interconnect attachment to describe. |
| `gcloud compute interconnects attachments l2-forwarding list-mapping` | `--region=REGION` | FLAGS | Region of the interconnect attachment to describe. |
| `gcloud compute interconnects attachments l2-forwarding list-mapping` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute interconnects attachments l2-forwarding list-mapping` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute interconnects attachments l2-forwarding list-mapping` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute interconnects attachments l2-forwarding list-mapping` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute interconnects attachments l2-forwarding list-mapping` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute interconnects attachments l2-forwarding remove-mapping` | `NAME` | POSITIONAL ARGUMENTS | Name of the interconnect attachment to create. |
| `gcloud compute interconnects attachments l2-forwarding remove-mapping` | `--vlan-key=VLAN_KEY` | REQUIRED FLAGS | Desired VLAN key for L2 forwarding mapping for the attachment. |
| `gcloud compute interconnects attachments l2-forwarding remove-mapping` | `--region=REGION` | OPTIONAL FLAGS | Region of the interconnect attachment to create. |
| `gcloud compute interconnects attachments l2-forwarding update` | `NAME` | POSITIONAL ARGUMENTS | Name of the interconnect attachment to patch. |
| `gcloud compute interconnects attachments l2-forwarding update` | `--bandwidth=BANDWIDTH` | FLAGS | Provisioned capacity of the attachment. |
| `gcloud compute interconnects attachments l2-forwarding update` | `--default-appliance-ip-address=DEFAULT_APPLIANCE_IP_ADDRESS` | FLAGS | A single IPv4 or IPv6 address used as the default destination IP when there is no VLAN mapping result found for L2 forwarding. |
| `gcloud compute interconnects attachments l2-forwarding update` | `--description=DESCRIPTION` | FLAGS | Human-readable plain-text description of attachment. |
| `gcloud compute interconnects attachments l2-forwarding update` | `--enable-admin` | FLAGS | Administrative status of the interconnect attachment. |
| `gcloud compute interconnects attachments l2-forwarding update` | `--geneve-vni=GENEVE_HEADER` | FLAGS | A VNI identier for Geneve header, as defined in https://datatracker.ietf.org/doc/html/rfc8926, used for L2 forwarding. |
| `gcloud compute interconnects attachments l2-forwarding update` | `--mtu=MTU` | FLAGS | Maximum transmission unit (MTU) is the size of the largest IP packet passing through this interconnect attachment. |
| `gcloud compute interconnects attachments l2-forwarding update` | `--region=REGION` | FLAGS | Region of the interconnect attachment to patch. |
| `gcloud compute interconnects attachments l2-forwarding update-mapping` | `NAME` | POSITIONAL ARGUMENTS | Name of the interconnect attachment to create. |
| `gcloud compute interconnects attachments l2-forwarding update-mapping` | `--vlan-key=VLAN_KEY` | REQUIRED FLAGS | Desired VLAN key for L2 forwarding mapping for the attachment. |
| `gcloud compute interconnects attachments l2-forwarding update-mapping` | `--appliance-ip-address=ADDRESSES` | OPTIONAL FLAGS | A single IPv4 or IPv6 address used as the destination IP address for ingress packets that match on a VLAN tag, but do not match a more specific inner VLAN tag. |
| `gcloud compute interconnects attachments l2-forwarding update-mapping` | `--appliance-name=APPLIANCE_NAME` | OPTIONAL FLAGS | The name of the L2 appliance mapping rule. |
| `gcloud compute interconnects attachments l2-forwarding update-mapping` | `--inner-vlan-to-appliance-mappings=[innerApplianceIpAddress=INNERAPPLIANCEIPADDRESS],[innerVlanTags=INNERVLANTAGS]` | OPTIONAL FLAGS | A list of mapping rules from inner VLAN tags to IP addresses. |
| `gcloud compute interconnects attachments l2-forwarding update-mapping` | `--region=REGION` | OPTIONAL FLAGS | Region of the interconnect attachment to create. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute interconnects attachments l2-forwarding add-mapping` / `gcloud compute interconnects attachments l2-forwarding create` / `gcloud compute interconnects attachments l2-forwarding describe-mapping` / `gcloud compute interconnects attachments l2-forwarding remove-mapping` / `gcloud compute interconnects attachments l2-forwarding update` / `gcloud compute interconnects attachments l2-forwarding update-mapping` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute interconnects attachments l2-forwarding add-mapping` / `gcloud compute interconnects attachments l2-forwarding create` / `gcloud compute interconnects attachments l2-forwarding remove-mapping` / `gcloud compute interconnects attachments l2-forwarding update` / `gcloud compute interconnects attachments l2-forwarding update-mapping`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The minimal example of `gcloud compute interconnects attachments l2-forwarding update` also passes `--default-appliance-ip-address=DEFAULT_APPLIANCE_IP_ADDRESS`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; use the update flags on this page for other fields.
- Corrected from the official docs (examples that give only the command): the example of `gcloud compute interconnects attachments l2-forwarding list-mapping` (added: `NAME`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above). The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/attachments/l2-forwarding (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
