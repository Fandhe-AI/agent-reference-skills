---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/vpn-gateways
---

# gcloud compute vpn-gateways

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute vpn-gateways create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the new resource with a placeholder (`NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute vpn-gateways create - create a new Compute Engine Highly
        Available VPN gateway

SYNOPSIS
    gcloud compute vpn-gateways create NAME --network=NETWORK
        [--description=DESCRIPTION] [--gateway-ip-version=GATEWAY_IP_VERSION]
        [--interconnect-attachments=[INTERCONNECT_ATTACHMENTS,...]]
        [--region=REGION] [--resource-manager-tags=[KEY=VALUE,...]]
        [--stack-type=STACK_TYPE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute vpn-gateways create creates a new Highly Available VPN
    gateway.

    Highly Available VPN Gateway provides a means to create a VPN solution with
    a higher availability SLA compared to Classic Target VPN Gateway. Highly
    Available VPN gateways are simply referred to as VPN gateways in the API
    documentation and gcloud commands. A VPN Gateway can reference one or more
    VPN tunnels that connect it to external VPN gateways or Cloud VPN Gateways.

EXAMPLES
    To create a VPN gateway, run:

        $ gcloud compute vpn-gateways create NAME_ID \
          --region=us-central1 --network=default \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the VPN Gateway to create.

REQUIRED FLAGS
     --network=NETWORK
        A reference to a network to which the VPN gateway is attached.

OPTIONAL FLAGS
     --description=DESCRIPTION
        An optional, textual description for the VPN gateway.

     --gateway-ip-version=GATEWAY_IP_VERSION
        IP version of the HA VPN gateway. You must specify either IPv4 or IPv6.
        If you do not specify this field, every HA VPN gateway interface will
        be configured with an IPv4 address. GATEWAY_IP_VERSION must be one of:

         IPV4
            Every HA-VPN gateway interface is configured with an IPv4 address.
         IPV6
            Every HA-VPN gateway interface is configured with an IPv6 address.

     --interconnect-attachments=[INTERCONNECT_ATTACHMENTS,...]
        Names of interconnect attachments (VLAN attachments) associated with
        the VPN gateway interfaces. You must specify this field when using a
        VPN gateway for HA VPN over Cloud Interconnect. Otherwise, this field
        is optional.

        For example, --interconnect-attachments
        attachment-a-zone1,attachment-a-zone2 associates VPN gateway with
        attachment from zone1 on interface 0 and with attachment from zone2 on
        interface 1.

     --region=REGION
        Region of the VPN Gateway to create. If not specified, you might be
        prompted to select a region (interactive mode only).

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
        A comma-separated list of Resource Manager tags to apply to the VPN
        gateway.

     --stack-type=STACK_TYPE
        The stack type of the protocol(s) enabled on this VPN gateway. If not
        provided, IPV4_ONLY will be used. STACK_TYPE must be one of:

         IPV4_IPV6
            Both IPv4 and IPv6 protocols are enabled on this VPN gateway.
         IPV4_ONLY
            Only IPv4 protocol is enabled on this VPN gateway.
         IPV6_ONLY
            Only IPv6 protocol is enabled on this VPN gateway.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute vpn-gateways create

        $ gcloud beta compute vpn-gateways create
```

### gcloud compute vpn-gateways delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute vpn-gateways delete - delete Compute Engine Highly Available
        VPN Gateways

SYNOPSIS
    gcloud compute vpn-gateways delete NAME [NAME ...] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute vpn-gateways delete is used to delete one or more Compute
    Engine Highly Available VPN Gateways. VPN Gateways can only be deleted when
    no VPN tunnels refer to them.

    Highly Available VPN Gateway provides a means to create a VPN solution with
    a higher availability SLA compared to Classic Target VPN Gateway. Highly
    Available VPN gateways are simply referred to as VPN gateways in the API
    documentation and gcloud commands. A VPN Gateway can reference one or more
    VPN tunnels that connect it to external VPN gateways or Cloud VPN Gateways.

EXAMPLES
    To delete a VPN gateway, run:

        $ gcloud compute vpn-gateways delete NAME_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME [NAME ...]
        Names of the VPN Gateways to delete.

FLAGS
     --region=REGION
        Region of the VPN Gateways to delete. If not specified, you might be
        prompted to select a region (interactive mode only).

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

        $ gcloud alpha compute vpn-gateways delete

        $ gcloud beta compute vpn-gateways delete
```

### gcloud compute vpn-gateways describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute vpn-gateways describe - describe a Compute Engine Highly
        Available VPN Gateway

SYNOPSIS
    gcloud compute vpn-gateways describe NAME [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute vpn-gateways describe is used to display all data associated
    with a Compute Engine Highly Available VPN Gateway in a project.

    Highly Available VPN Gateway provides a means to create a VPN solution with
    a higher availability SLA compared to Classic Target VPN Gateway. Highly
    Available VPN gateways are simply referred to as VPN gateways in the API
    documentation and gcloud commands. A VPN Gateway can reference one or more
    VPN tunnels that connect it to external VPN gateways or Cloud VPN Gateways.

EXAMPLES
    To describe a VPN gateway, run:

        $ gcloud compute vpn-gateways describe NAME_ID \
          --region=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the VPN Gateway to describe.

FLAGS
     --region=REGION
        Region of the VPN Gateway to describe. If not specified, you might be
        prompted to select a region (interactive mode only).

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

        $ gcloud alpha compute vpn-gateways describe

        $ gcloud beta compute vpn-gateways describe
```

### gcloud compute vpn-gateways get-status

```text
NAME
    gcloud compute vpn-gateways get-status - get status of a Compute Engine
        Highly Available VPN Gateway

SYNOPSIS
    gcloud compute vpn-gateways get-status NAME [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute vpn-gateways get-status is used to display high availability
    configuration status for the Cloud VPN gateway, the command will show you
    the high availability configuration status for VPN tunnels associated with
    each peer gateway to which the Cloud VPN gateway is connected; the peer
    gateway could be either a Cloud VPN gateway or an external VPN gateway.

EXAMPLES
    To get status of a VPN gateway, run:

        $ gcloud compute vpn-gateways get-status my-gateway \
          --region=us-central1

POSITIONAL ARGUMENTS
     NAME
        Name of the VPN Gateway to describe.

FLAGS
     --region=REGION
        Region of the VPN Gateway to describe. If not specified, you might be
        prompted to select a region (interactive mode only).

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

        $ gcloud alpha compute vpn-gateways get-status

        $ gcloud beta compute vpn-gateways get-status
```

### gcloud compute vpn-gateways list

```text
NAME
    gcloud compute vpn-gateways list - list Google Compute Engine Highly
        Available VPN Gateways

SYNOPSIS
    gcloud compute vpn-gateways list [NAME ...] [--regexp=REGEXP, -r REGEXP]
        [--regions=REGION,[REGION,...]] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute vpn-gateways list displays all Google Compute Engine Highly
    Available VPN Gateways in a project.

    By default, Highly Available VPN Gateways from all regions are listed. The
    results can be narrowed down using a filter: --filter="region:( REGION ...
    )".

EXAMPLES
    To list all Highly Available VPN Gateways in a project in table form, run:

        $ gcloud compute vpn-gateways list

    To list the URIs of all Highly Available VPN Gateways in a project, run:

        $ gcloud compute vpn-gateways list --uri

    To list all Highly Available VPN Gateways in the us-central1 and
    europe-west1 regions, run:

        $ gcloud compute vpn-gateways list \
            --filter="region:( us-central1 europe-west1 )"

POSITIONAL ARGUMENTS
     [NAME ...]
        (DEPRECATED) If provided, show details for the specified names and/or
        URIs of resources.

        Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )"
        instead.

FLAGS
     --regexp=REGEXP, -r REGEXP
        (DEPRECATED) Regular expression to filter the names of the results on.
        Any names that do not match the entire regular expression will be
        filtered out.

        Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.

     --regions=REGION,[REGION,...]
        If provided, only resources from the given regions are queried.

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

        $ gcloud alpha compute vpn-gateways list

        $ gcloud beta compute vpn-gateways list
```

### gcloud compute vpn-gateways test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute vpn-gateways test-iam-permissions - test IAM permissions for
        a Compute Engine VPN gateway

SYNOPSIS
    gcloud compute vpn-gateways test-iam-permissions
        (VPN_GATEWAY : --region=REGION) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Returns permissions that a caller has on the specified Compute Engine VPN
    gateway.

EXAMPLES
    To test if the caller has 'compute.vpnGateways.get' permission on a VPN
    gateway, run:

        $ gcloud compute vpn-gateways test-iam-permissions my-vpn-gateway \
            --region=us-central1 --permissions=compute.vpnGateways.get \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     VPN gateway resource - VPN gateway you want to test the IAM permissions
     of. The arguments in this group can be used to specify the attributes of
     this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument vpn_gateway on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       VPN_GATEWAY
          ID of the VPN gateway or fully qualified identifier for the VPN
          gateway.

          To set the vpn_gateway attribute:
          + provide the argument vpn_gateway on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Google Compute Engine region.

          To set the region attribute:
          + provide the argument vpn_gateway on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property compute/region.

REQUIRED FLAGS
     --permissions=[PERMISSIONS,...]
        Permissions to be tested.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute vpn-gateways test-iam-permissions

        $ gcloud beta compute vpn-gateways test-iam-permissions
```

### gcloud compute vpn-gateways update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`NAME --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute vpn-gateways update - update a Compute Engine Highly
        Available VPN gateway

SYNOPSIS
    gcloud compute vpn-gateways update NAME [--region=REGION]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute vpn-gateways update updates labels for a Compute Engine
    Highly Available VPN gateway.

    For example:

        $ gcloud compute vpn-gateways update example-gateway \
            --region us-central1 \
          --update-labels=k0=value1,k1=value2 --remove-labels=k3

    will add/update labels k0 and k1 and remove labels with key k3.

    Labels can be used to identify the VPN gateway and to filter them as in

        $ gcloud compute vpn-gateways list --filter='labels.k1:value2'

    To list existing labels

        $ gcloud compute vpn-gateways describe example-gateway \
            --format="default(labels)"

EXAMPLES
    To update labels for a VPN gateway, run:

        $ gcloud compute vpn-gateways update NAME_ID \
          --region=us-central1 --update-labels=k0=value1,k1=value2 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the VPN Gateway to update.

FLAGS
     --region=REGION
        Region of the VPN Gateway to update. If not specified, you might be
        prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud compute vpn-gateways update NAME --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud compute vpn-gateways update NAME --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute vpn-gateways update

        $ gcloud beta compute vpn-gateways update
```

### gcloud beta compute vpn-gateways create

```text
NAME
    gcloud beta compute vpn-gateways create - create a new Compute Engine
        Highly Available VPN gateway

SYNOPSIS
    gcloud beta compute vpn-gateways create NAME --network=NETWORK
        [--description=DESCRIPTION] [--gateway-ip-version=GATEWAY_IP_VERSION]
        [--interconnect-attachments=[INTERCONNECT_ATTACHMENTS,...]]
        [--region=REGION] [--resource-manager-tags=[KEY=VALUE,...]]
        [--stack-type=STACK_TYPE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute vpn-gateways delete

```text
NAME
    gcloud beta compute vpn-gateways delete - delete Compute Engine Highly
        Available VPN Gateways

SYNOPSIS
    gcloud beta compute vpn-gateways delete NAME [NAME ...] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute vpn-gateways describe

```text
NAME
    gcloud beta compute vpn-gateways describe - describe a Compute Engine
        Highly Available VPN Gateway

SYNOPSIS
    gcloud beta compute vpn-gateways describe NAME [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute vpn-gateways get-status

```text
NAME
    gcloud beta compute vpn-gateways get-status - get status of a Compute
        Engine Highly Available VPN Gateway

SYNOPSIS
    gcloud beta compute vpn-gateways get-status NAME [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute vpn-gateways list

```text
NAME
    gcloud beta compute vpn-gateways list - list Google Compute Engine Highly
        Available VPN Gateways

SYNOPSIS
    gcloud beta compute vpn-gateways list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute vpn-gateways test-iam-permissions

```text
NAME
    gcloud beta compute vpn-gateways test-iam-permissions - test IAM
        permissions for a Compute Engine VPN gateway

SYNOPSIS
    gcloud beta compute vpn-gateways test-iam-permissions
        (VPN_GATEWAY : --region=REGION) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute vpn-gateways update

```text
NAME
    gcloud beta compute vpn-gateways update - update a Compute Engine Highly
        Available VPN gateway

SYNOPSIS
    gcloud beta compute vpn-gateways update NAME [--region=REGION]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute vpn-gateways config export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder, and adds `--region=REGION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute vpn-gateways config export - export the configuration
        for a Compute Engine vpn gateway

SYNOPSIS
    gcloud alpha compute vpn-gateways config export
        ([VPN_GATEWAY : --region=REGION] --all) [--path=PATH; default="-"]
        [--resource-format=RESOURCE_FORMAT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a vpn gateway, run:

        $ gcloud alpha compute vpn-gateways config export my-vpn-gateway \
            --project=PROJECT_ID \
            --region=REGION

    To export the configuration for a vpn gateway to a file, run:

        $ gcloud alpha compute vpn-gateways config export my-vpn-gateway \
            --path=/path/to/dir/ \
            --project=PROJECT_ID \
            --region=REGION

    To export the configuration for a vpn gateway in Terraform HCL format, run:

        $ gcloud alpha compute vpn-gateways config export my-vpn-gateway \
            --resource-format=terraform \
            --project=PROJECT_ID \
            --region=REGION

    To export the configurations for all vpn gateways within a project, run:

        $ gcloud alpha compute vpn-gateways config export --all \
            --project=PROJECT_ID
```

### gcloud alpha compute vpn-gateways create

```text
NAME
    gcloud alpha compute vpn-gateways create - create a new Compute Engine
        Highly Available VPN gateway

SYNOPSIS
    gcloud alpha compute vpn-gateways create NAME --network=NETWORK
        [--description=DESCRIPTION] [--gateway-ip-version=GATEWAY_IP_VERSION]
        [--interconnect-attachments=[INTERCONNECT_ATTACHMENTS,...]]
        [--region=REGION] [--resource-manager-tags=[KEY=VALUE,...]]
        [--stack-type=STACK_TYPE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute vpn-gateways delete

```text
NAME
    gcloud alpha compute vpn-gateways delete - delete Compute Engine Highly
        Available VPN Gateways

SYNOPSIS
    gcloud alpha compute vpn-gateways delete NAME [NAME ...] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute vpn-gateways describe

```text
NAME
    gcloud alpha compute vpn-gateways describe - describe a Compute Engine
        Highly Available VPN Gateway

SYNOPSIS
    gcloud alpha compute vpn-gateways describe NAME [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute vpn-gateways get-status

```text
NAME
    gcloud alpha compute vpn-gateways get-status - get status of a Compute
        Engine Highly Available VPN Gateway

SYNOPSIS
    gcloud alpha compute vpn-gateways get-status NAME [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute vpn-gateways list

```text
NAME
    gcloud alpha compute vpn-gateways list - list Google Compute Engine Highly
        Available VPN Gateways

SYNOPSIS
    gcloud alpha compute vpn-gateways list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute vpn-gateways test-iam-permissions

```text
NAME
    gcloud alpha compute vpn-gateways test-iam-permissions - test IAM
        permissions for a Compute Engine VPN gateway

SYNOPSIS
    gcloud alpha compute vpn-gateways test-iam-permissions
        (VPN_GATEWAY : --region=REGION) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute vpn-gateways update

```text
NAME
    gcloud alpha compute vpn-gateways update - update a Compute Engine Highly
        Available VPN gateway

SYNOPSIS
    gcloud alpha compute vpn-gateways update NAME [--region=REGION]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute vpn-gateways create` | `NAME` | POSITIONAL ARGUMENTS | Name of the VPN Gateway to create. |
| `gcloud compute vpn-gateways create` | `--network=NETWORK` | REQUIRED FLAGS | A reference to a network to which the VPN gateway is attached. |
| `gcloud compute vpn-gateways create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the VPN gateway. |
| `gcloud compute vpn-gateways create` | `--gateway-ip-version=GATEWAY_IP_VERSION` | OPTIONAL FLAGS | IP version of the HA VPN gateway. |
| `gcloud compute vpn-gateways create` | `--interconnect-attachments=[INTERCONNECT_ATTACHMENTS,...]` | OPTIONAL FLAGS | Names of interconnect attachments (VLAN attachments) associated with the VPN gateway interfaces. |
| `gcloud compute vpn-gateways create` | `--region=REGION` | OPTIONAL FLAGS | Region of the VPN Gateway to create. |
| `gcloud compute vpn-gateways create` | `--resource-manager-tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | A comma-separated list of Resource Manager tags to apply to the VPN gateway. |
| `gcloud compute vpn-gateways create` | `--stack-type=STACK_TYPE` | OPTIONAL FLAGS | The stack type of the protocol(s) enabled on this VPN gateway. |
| `gcloud compute vpn-gateways delete` | `NAME [NAME ...]` | POSITIONAL ARGUMENTS | Names of the VPN Gateways to delete. |
| `gcloud compute vpn-gateways delete` | `--region=REGION` | FLAGS | Region of the VPN Gateways to delete. |
| `gcloud compute vpn-gateways describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the VPN Gateway to describe. |
| `gcloud compute vpn-gateways describe` | `--region=REGION` | FLAGS | Region of the VPN Gateway to describe. |
| `gcloud compute vpn-gateways get-status` | `NAME` | POSITIONAL ARGUMENTS | Name of the VPN Gateway to describe. |
| `gcloud compute vpn-gateways get-status` | `--region=REGION` | FLAGS | Region of the VPN Gateway to describe. |
| `gcloud compute vpn-gateways list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute vpn-gateways list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute vpn-gateways list` | `--regions=REGION,[REGION,...]` | FLAGS | If provided, only resources from the given regions are queried. |
| `gcloud compute vpn-gateways list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute vpn-gateways list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute vpn-gateways list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute vpn-gateways list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute vpn-gateways list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute vpn-gateways test-iam-permissions` | `VPN_GATEWAY` | POSITIONAL ARGUMENTS | ID of the VPN gateway or fully qualified identifier for the VPN gateway. |
| `gcloud compute vpn-gateways test-iam-permissions` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud compute vpn-gateways test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | Permissions to be tested. |
| `gcloud compute vpn-gateways update` | `NAME` | POSITIONAL ARGUMENTS | Name of the VPN Gateway to update. |
| `gcloud compute vpn-gateways update` | `--region=REGION` | FLAGS | Region of the VPN Gateway to update. |
| `gcloud compute vpn-gateways update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud compute vpn-gateways update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud compute vpn-gateways update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud alpha compute vpn-gateways config export` | `VPN_GATEWAY` | POSITIONAL ARGUMENTS | ID of the VPN gateway or fully qualified identifier for the VPN gateway. |
| `gcloud alpha compute vpn-gateways config export` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud alpha compute vpn-gateways config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha compute vpn-gateways config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha compute vpn-gateways config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `export` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; the name that a `create` example gives to the new resource is also written as a placeholder) are written as placeholders (`NAME_ID`), also in their descriptions. Examples that omit the `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION`.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud compute vpn-gateways update` (added: `NAME --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud compute vpn-gateways list NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute vpn-gateways list --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples and flag descriptions marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/vpn-gateways (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
