---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/packet-mirrorings
---

# gcloud compute packet-mirrorings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute packet-mirrorings create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute packet-mirrorings create - create a Compute Engine packet
        mirroring policy

SYNOPSIS
    gcloud compute packet-mirrorings create NAME --collector-ilb=COLLECTOR_ILB
        --network=NETWORK [--async] [--description=DESCRIPTION] [--no-enable]
        [--filter-cidr-ranges=[CIDR_RANGE,...]] [--filter-direction=DIRECTION]
        [--filter-protocols=[PROTOCOL,...]]
        [--mirrored-instances=[INSTANCE,...]] [--mirrored-subnets=[SUBNET,...]]
        [--mirrored-tags=[TAG,...]] [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Compute Engine packet mirroring policy.

EXAMPLES
    Mirror all tcp traffic to/from all instances in subnet my-subnet in
    us-central1, and send the mirrored traffic to the collector-fr Forwarding
    Rule.

        $ gcloud compute packet-mirrorings create NAME_ID \
            --network my-network --region us-central1 \
            --mirrored-subnets my-subnet --collector-ilb collector-fr \
            --filter-protocols tcp \
            --project=PROJECT_ID

    Mirror all traffic between instances with tag t1 and external server with
    IP 11.22.33.44 in us-central1, and send the mirrored traffic to the
    collector-fr Forwarding Rule.

        $ gcloud compute packet-mirrorings create NAME_ID \
            --network my-network --region us-central1 --mirrored-tags t1 \
            --collector-ilb collector-fr --filter-cidr-ranges 11.22.33.44/32 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the packet mirroring to create.

REQUIRED FLAGS
     --collector-ilb=COLLECTOR_ILB
        Forwarding rule configured as collector. This must be a regional
        forwarding rule (in the same region) with load balancing scheme
        INTERNAL and isMirroringCollector set to true.

        You can provide this as the full URL to the forwarding rule, partial
        URL, or name. For example, the following are valid values:
        * https://compute.googleapis.com/compute/v1/projects/myproject/
          regions/us-central1/forwardingRules/fr-1
        * projects/myproject/regions/us-central1/forwardingRules/fr-1
        * fr-1

     --network=NETWORK
        Network for this packet mirroring. Only the packets in this network
        will be mirrored. It is mandatory that all mirrored VMs have a network
        interface controller (NIC) in the given network. All mirrored
        subnetworks should belong to the given network.

        You can provide this as the full URL to the network, partial URL, or
        name. For example, the following are valid values:
        * https://compute.googleapis.com/compute/v1/projects/myproject/
          global/networks/network-1
        * projects/myproject/global/networks/network-1
        * network-1

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Optional, textual description for the packet mirroring.

     --enable
        Enable or disable the packet mirroring policy. When the policy is
        enabled, Compute Engine copies mirrored traffic and forwards the
        traffic to the collector destination. To suspend traffic mirroring
        while preserving the configuration parameters, use --no-enable. Enabled
        by default, use --no-enable to disable.

     --filter-cidr-ranges=[CIDR_RANGE,...]
        One or more IPv4 or IPv6 CIDR ranges that apply as filters on the
        source (ingress) or destination (egress) IP in the IP header. If no
        ranges are specified, all IPv4 traffic that matches the specified
        IPProtocols is mirrored. If neither cidrRanges nor IPProtocols is
        specified, all IPv4 traffic is mirrored. To mirror all IPv4 and IPv6
        traffic, use 0.0.0.0/0,::/0

     --filter-direction=DIRECTION
        * For ingress, only ingress traffic is mirrored.
        * For egress, only egress traffic is mirrored.
        * For both (default), both directions are mirrored. DIRECTION must be
          one of: both, egress, ingress.

     --filter-protocols=[PROTOCOL,...]
        List of IP protocols that apply as filters for packet mirroring
        traffic. If unspecified, the packet mirroring applies to all traffic.
        PROTOCOL can be one of tcp, udp, icmp, esp, ah, ipip, sctp, or an IANA
        protocol number.

     --mirrored-instances=[INSTANCE,...]
        List of instances to be mirrored. You can provide this as the full or
        valid partial URL to the instance. For example, the following are valid
        values:
        * https://compute.googleapis.com/compute/v1/projects/myproject/
          zones/us-central1-a/instances/instance-
        * projects/myproject/zones/us-central1-a/instances/instance-1

     --mirrored-subnets=[SUBNET,...]
        List of subnets to be mirrored. You can provide this as the full URL to
        the subnet, partial URL, or name. For example, the following are valid
        values:
        * https://compute.googleapis.com/compute/v1/projects/myproject/
          regions/us-central1/subnetworks/subnet-1
        * projects/myproject/regions/us-central1/subnetworks/subnet-1
        * subnet-1

     --mirrored-tags=[TAG,...]
        List of virtual machine instance tags to be mirrored.

        To read more about configuring network tags, read this guide:
        https://cloud.google.com/vpc/docs/add-remove-network-tags

        The virtual machines with the provided tags must live in zones
        contained in the same region as this packet mirroring.

     --region=REGION
        Region of the packet mirroring to create. Overrides the default
        compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute packet-mirrorings create

        $ gcloud beta compute packet-mirrorings create
```

### gcloud compute packet-mirrorings delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute packet-mirrorings delete - delete a Compute Engine packet
        mirroring policy

SYNOPSIS
    gcloud compute packet-mirrorings delete NAME [NAME ...] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Compute Engine Packet Mirroring policy.

EXAMPLES
    Delete the Packet Mirroring policy NAME_ID in region us-central1.

        $ gcloud compute packet-mirrorings delete NAME_ID --region us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME [NAME ...]
        Names of the packet mirrorings to delete.

FLAGS
     --region=REGION
        Region of the packet mirrorings to delete. Overrides the default
        compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute packet-mirrorings delete

        $ gcloud beta compute packet-mirrorings delete
```

### gcloud compute packet-mirrorings describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), also in its description, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute packet-mirrorings describe - describe a Compute Engine
        packet mirroring policy

SYNOPSIS
    gcloud compute packet-mirrorings describe NAME [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Compute Engine Packet Mirroring policy.

EXAMPLES
    Describe the Packet Mirroring policy NAME_ID in region us-central1.

        $ gcloud compute packet-mirrorings describe NAME_ID --region us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the packet mirroring to describe.

FLAGS
     --region=REGION
        Region of the packet mirroring to describe. Overrides the default
        compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute packet-mirrorings describe

        $ gcloud beta compute packet-mirrorings describe
```

### gcloud compute packet-mirrorings list

```text
NAME
    gcloud compute packet-mirrorings list - list Google Compute Engine packet
        mirroring policies

SYNOPSIS
    gcloud compute packet-mirrorings list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute packet-mirrorings list displays all Google Compute Engine
    packet mirroring policies in a project.

    By default, packet mirroring policies from all regions are listed. The
    results can be narrowed down using a filter: --filter="region:( REGION ...
    )".

EXAMPLES
    To list all packet mirroring policies in a project in table form, run:

        $ gcloud compute packet-mirrorings list

    To list the URIs of all packet mirroring policies in a project, run:

        $ gcloud compute packet-mirrorings list --uri

    To list all packet mirroring policies in the us-central1 and europe-west1
    regions, run:

        $ gcloud compute packet-mirrorings list \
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

        $ gcloud alpha compute packet-mirrorings list

        $ gcloud beta compute packet-mirrorings list
```

### gcloud compute packet-mirrorings test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute packet-mirrorings test-iam-permissions - test IAM
        permissions for a Compute Engine packet mirroring policy

SYNOPSIS
    gcloud compute packet-mirrorings test-iam-permissions NAME
        --permissions=[PERMISSION,...] [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute packet-mirrorings test-iam-permissions tests the IAM
    permissions that a caller has on a Compute Engine packet mirroring policy.

    Note: This operation is designed to be used for building permission-aware
    UIs and command-line tools, not for authorization checking. This operation
    may "fail open" without warning.

EXAMPLES
    To test if the caller has compute.packetMirrorings.get permission on a
    packet mirroring policy my-pm in region us-central1, run:

        $ gcloud compute packet-mirrorings test-iam-permissions my-pm \
            --region=us-central1 --permissions=compute.packetMirrorings.get \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the packet mirroring to test IAM permissions for.

REQUIRED FLAGS
     --permissions=[PERMISSION,...]
        The set of permissions to check for the resource.

OPTIONAL FLAGS
     --region=REGION
        Region of the packet mirroring to test IAM permissions for. Overrides
        the default compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute packet-mirrorings test-iam-permissions

        $ gcloud beta compute packet-mirrorings test-iam-permissions
```

### gcloud compute packet-mirrorings update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute packet-mirrorings update - update a Compute Engine packet
        mirroring policy

SYNOPSIS
    gcloud compute packet-mirrorings update NAME [--async]
        [--collector-ilb=COLLECTOR_ILB] [--description=DESCRIPTION] [--enable]
        [--filter-direction=DIRECTION] [--region=REGION]
        [--add-filter-cidr-ranges=[CIDR_RANGE,...] | --clear-filter-cidr-ranges
          | --remove-filter-cidr-ranges=[CIDR_RANGE,...]
          | --set-filter-cidr-ranges=[CIDR_RANGE,...]]
        [--add-filter-protocols=[PROTOCOL,...] | --clear-filter-protocols
          | --remove-filter-protocols=[PROTOCOL,...]
          | --set-filter-protocols=[PROTOCOL,...]]
        [--add-mirrored-instances=[INSTANCE,...] | --clear-mirrored-instances
          | --remove-mirrored-instances=[INSTANCE,...]
          | --set-mirrored-instances=[INSTANCE,...]]
        [--add-mirrored-subnets=[SUBNET,...] | --clear-mirrored-subnets
          | --remove-mirrored-subnets=[SUBNET,...]
          | --set-mirrored-subnets=[SUBNET,...]]
        [--add-mirrored-tags=[TAG,...] | --clear-mirrored-tags
          | --remove-mirrored-tags=[TAG,...] | --set-mirrored-tags=[TAG,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Compute Engine packet mirroring policy.

EXAMPLES
    Stop mirroring by tags, add subnet-1 as a mirrored subnet.

        $ gcloud compute packet-mirrorings update NAME_ID \
            --region us-central1 --clear-mirrored-tags \
            --add-mirrored-subnets subnet-1 \
            --project=PROJECT_ID

    Change the load-balancer to send mirrored traffic to.

        $ gcloud compute packet-mirrorings update NAME_ID \
            --region us-central1 --collector-ilb new-forwarding-rule \
            --project=PROJECT_ID

    Disable a Packet Mirroring policy.

        $ gcloud compute packet-mirrorings update NAME_ID \
            --region us-central1 --no-enable \
            --project=PROJECT_ID

    Re-enable a disabled Packet Mirroring policy.

        $ gcloud compute packet-mirrorings update NAME_ID \
            --region us-central1 --enable \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the packet mirroring to update.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --collector-ilb=COLLECTOR_ILB
        Forwarding rule configured as collector. This must be a regional
        forwarding rule (in the same region) with load balancing scheme
        INTERNAL and isMirroringCollector set to true.

        You can provide this as the full URL to the forwarding rule, partial
        URL, or name. For example, the following are valid values:
        * https://compute.googleapis.com/compute/v1/projects/myproject/
          regions/us-central1/forwardingRules/fr-1
        * projects/myproject/regions/us-central1/forwardingRules/fr-1
        * fr-1

     --description=DESCRIPTION
        Optional, textual description for the packet mirroring.

     --enable
        Enable or disable the packet mirroring policy. When the policy is
        enabled, Compute Engine copies mirrored traffic and forwards the
        traffic to the collector destination. To suspend traffic mirroring
        while preserving the configuration parameters, use --no-enable.

     --filter-direction=DIRECTION
        * For ingress, only ingress traffic is mirrored.
        * For egress, only egress traffic is mirrored.
        * For both (default), both directions are mirrored. DIRECTION must be
          one of: both, egress, ingress.

     --region=REGION
        Region of the packet mirroring to update. Overrides the default
        compute/region property value for this command invocation.

     Update the filter CIDR ranges of this packet mirroring.

     At most one of these can be specified:

       --add-filter-cidr-ranges=[CIDR_RANGE,...]
          List of filter CIDR ranges to add to the packet mirroring.

       --clear-filter-cidr-ranges
          If specified, clear the existing filter CIDR ranges from the packet
          mirroring.

       --remove-filter-cidr-ranges=[CIDR_RANGE,...]
          List of filter CIDR ranges to remove from the packet mirroring.

       --set-filter-cidr-ranges=[CIDR_RANGE,...]
          List of filter CIDR ranges to be mirrored on the packet mirroring.

     Update the filter protocols of this packet mirroring.

     At most one of these can be specified:

       --add-filter-protocols=[PROTOCOL,...]
          List of filter IP protocols to add to the packet mirroring. PROTOCOL
          can be one of tcp, udp, icmp, esp, ah, ipip, sctp, or an IANA
          protocol number.

       --clear-filter-protocols
          If specified, clear the existing filter IP protocols from the packet
          mirroring.

       --remove-filter-protocols=[PROTOCOL,...]
          List of filter IP protocols to remove from the packet mirroring.
          PROTOCOL can be one of tcp, udp, icmp, esp, ah, ipip, sctp, or an
          IANA protocol number.

       --set-filter-protocols=[PROTOCOL,...]
          List of filter IP protocols to be mirrored on the packet mirroring.
          PROTOCOL can be one of tcp, udp, icmp, esp, ah, ipip, sctp, or an
          IANA protocol number.

     Update the mirrored instances of this packet mirroring.

     At most one of these can be specified:

       --add-mirrored-instances=[INSTANCE,...]
          List of instances to add to the packet mirroring.

       --clear-mirrored-instances
          If specified, clear the existing instances from the packet mirroring.

       --remove-mirrored-instances=[INSTANCE,...]
          List of instances to remove from the packet mirroring.

       --set-mirrored-instances=[INSTANCE,...]
          List of instances to be mirrored on the packet mirroring.

     Update the mirrored subnets of this packet mirroring.

     At most one of these can be specified:

       --add-mirrored-subnets=[SUBNET,...]
          List of subnets to add to the packet mirroring.

       --clear-mirrored-subnets
          If specified, clear the existing subnets from the packet mirroring.

       --remove-mirrored-subnets=[SUBNET,...]
          List of subnets to remove from the packet mirroring.

       --set-mirrored-subnets=[SUBNET,...]
          List of subnets to be mirrored on the packet mirroring.

     Update the mirrored tags of this packet mirroring.

         To read more about configuring network tags, read this guide:
         https://cloud.google.com/vpc/docs/add-remove-network-tags

         The virtual machines with the provided tags must live
         in zones contained in the same region as this packet mirroring.

     At most one of these can be specified:

       --add-mirrored-tags=[TAG,...]
          List of tags to add to the packet mirroring.

       --clear-mirrored-tags
          If specified, clear the existing tags from the packet mirroring.

       --remove-mirrored-tags=[TAG,...]
          List of tags to remove from the packet mirroring.

       --set-mirrored-tags=[TAG,...]
          List of tags to be mirrored on the packet mirroring.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute packet-mirrorings update

        $ gcloud beta compute packet-mirrorings update
```

### gcloud beta compute packet-mirrorings create

```text
NAME
    gcloud beta compute packet-mirrorings create - create a Compute Engine
        packet mirroring policy

SYNOPSIS
    gcloud beta compute packet-mirrorings create NAME
        --collector-ilb=COLLECTOR_ILB --network=NETWORK [--async]
        [--description=DESCRIPTION] [--no-enable]
        [--filter-cidr-ranges=[CIDR_RANGE,...]] [--filter-direction=DIRECTION]
        [--filter-protocols=[PROTOCOL,...]]
        [--mirrored-instances=[INSTANCE,...]] [--mirrored-subnets=[SUBNET,...]]
        [--mirrored-tags=[TAG,...]] [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute packet-mirrorings delete

```text
NAME
    gcloud beta compute packet-mirrorings delete - delete a Compute Engine
        packet mirroring policy

SYNOPSIS
    gcloud beta compute packet-mirrorings delete NAME [NAME ...]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute packet-mirrorings describe

```text
NAME
    gcloud beta compute packet-mirrorings describe - describe a Compute Engine
        packet mirroring policy

SYNOPSIS
    gcloud beta compute packet-mirrorings describe NAME [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute packet-mirrorings list

```text
NAME
    gcloud beta compute packet-mirrorings list - list Google Compute Engine
        packet mirroring policies

SYNOPSIS
    gcloud beta compute packet-mirrorings list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute packet-mirrorings test-iam-permissions

```text
NAME
    gcloud beta compute packet-mirrorings test-iam-permissions - test IAM
        permissions for a Compute Engine packet mirroring policy

SYNOPSIS
    gcloud beta compute packet-mirrorings test-iam-permissions NAME
        --permissions=[PERMISSION,...] [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute packet-mirrorings update

```text
NAME
    gcloud beta compute packet-mirrorings update - update a Compute Engine
        packet mirroring policy

SYNOPSIS
    gcloud beta compute packet-mirrorings update NAME [--async]
        [--collector-ilb=COLLECTOR_ILB] [--description=DESCRIPTION] [--enable]
        [--filter-direction=DIRECTION] [--region=REGION]
        [--add-filter-cidr-ranges=[CIDR_RANGE,...] | --clear-filter-cidr-ranges
          | --remove-filter-cidr-ranges=[CIDR_RANGE,...]
          | --set-filter-cidr-ranges=[CIDR_RANGE,...]]
        [--add-filter-protocols=[PROTOCOL,...] | --clear-filter-protocols
          | --remove-filter-protocols=[PROTOCOL,...]
          | --set-filter-protocols=[PROTOCOL,...]]
        [--add-mirrored-instances=[INSTANCE,...] | --clear-mirrored-instances
          | --remove-mirrored-instances=[INSTANCE,...]
          | --set-mirrored-instances=[INSTANCE,...]]
        [--add-mirrored-subnets=[SUBNET,...] | --clear-mirrored-subnets
          | --remove-mirrored-subnets=[SUBNET,...]
          | --set-mirrored-subnets=[SUBNET,...]]
        [--add-mirrored-tags=[TAG,...] | --clear-mirrored-tags
          | --remove-mirrored-tags=[TAG,...] | --set-mirrored-tags=[TAG,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute packet-mirrorings create

```text
NAME
    gcloud alpha compute packet-mirrorings create - create a Compute Engine
        packet mirroring policy

SYNOPSIS
    gcloud alpha compute packet-mirrorings create NAME
        --collector-ilb=COLLECTOR_ILB --network=NETWORK [--async]
        [--description=DESCRIPTION] [--no-enable]
        [--filter-cidr-ranges=[CIDR_RANGE,...]] [--filter-direction=DIRECTION]
        [--filter-protocols=[PROTOCOL,...]]
        [--mirrored-instances=[INSTANCE,...]] [--mirrored-subnets=[SUBNET,...]]
        [--mirrored-tags=[TAG,...]] [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute packet-mirrorings delete

```text
NAME
    gcloud alpha compute packet-mirrorings delete - delete a Compute Engine
        packet mirroring policy

SYNOPSIS
    gcloud alpha compute packet-mirrorings delete NAME [NAME ...]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute packet-mirrorings describe

```text
NAME
    gcloud alpha compute packet-mirrorings describe - describe a Compute Engine
        packet mirroring policy

SYNOPSIS
    gcloud alpha compute packet-mirrorings describe NAME [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute packet-mirrorings list

```text
NAME
    gcloud alpha compute packet-mirrorings list - list Google Compute Engine
        packet mirroring policies

SYNOPSIS
    gcloud alpha compute packet-mirrorings list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute packet-mirrorings test-iam-permissions

```text
NAME
    gcloud alpha compute packet-mirrorings test-iam-permissions - test IAM
        permissions for a Compute Engine packet mirroring policy

SYNOPSIS
    gcloud alpha compute packet-mirrorings test-iam-permissions NAME
        --permissions=[PERMISSION,...] [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute packet-mirrorings update

```text
NAME
    gcloud alpha compute packet-mirrorings update - update a Compute Engine
        packet mirroring policy

SYNOPSIS
    gcloud alpha compute packet-mirrorings update NAME [--async]
        [--collector-ilb=COLLECTOR_ILB] [--description=DESCRIPTION] [--enable]
        [--filter-direction=DIRECTION] [--region=REGION]
        [--add-filter-cidr-ranges=[CIDR_RANGE,...] | --clear-filter-cidr-ranges
          | --remove-filter-cidr-ranges=[CIDR_RANGE,...]
          | --set-filter-cidr-ranges=[CIDR_RANGE,...]]
        [--add-filter-protocols=[PROTOCOL,...] | --clear-filter-protocols
          | --remove-filter-protocols=[PROTOCOL,...]
          | --set-filter-protocols=[PROTOCOL,...]]
        [--add-mirrored-instances=[INSTANCE,...] | --clear-mirrored-instances
          | --remove-mirrored-instances=[INSTANCE,...]
          | --set-mirrored-instances=[INSTANCE,...]]
        [--add-mirrored-subnets=[SUBNET,...] | --clear-mirrored-subnets
          | --remove-mirrored-subnets=[SUBNET,...]
          | --set-mirrored-subnets=[SUBNET,...]]
        [--add-mirrored-tags=[TAG,...] | --clear-mirrored-tags
          | --remove-mirrored-tags=[TAG,...] | --set-mirrored-tags=[TAG,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute packet-mirrorings create` | `NAME` | POSITIONAL ARGUMENTS | Name of the packet mirroring to create. |
| `gcloud compute packet-mirrorings create` | `--collector-ilb=COLLECTOR_ILB` | REQUIRED FLAGS | Forwarding rule configured as collector. |
| `gcloud compute packet-mirrorings create` | `--network=NETWORK` | REQUIRED FLAGS | Network for this packet mirroring. |
| `gcloud compute packet-mirrorings create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute packet-mirrorings create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Optional, textual description for the packet mirroring. |
| `gcloud compute packet-mirrorings create` | `--enable` | OPTIONAL FLAGS | Enable or disable the packet mirroring policy. |
| `gcloud compute packet-mirrorings create` | `--filter-cidr-ranges=[CIDR_RANGE,...]` | OPTIONAL FLAGS | One or more IPv4 or IPv6 CIDR ranges that apply as filters on the source (ingress) or destination (egress) IP in the IP header. |
| `gcloud compute packet-mirrorings create` | `--filter-direction=DIRECTION` | OPTIONAL FLAGS | \* For ingress, only ingress traffic is mirrored. \* For egress, only egress traffic is mirrored. \* For both (default), both directions are mirrored. |
| `gcloud compute packet-mirrorings create` | `--filter-protocols=[PROTOCOL,...]` | OPTIONAL FLAGS | List of IP protocols that apply as filters for packet mirroring traffic. |
| `gcloud compute packet-mirrorings create` | `--mirrored-instances=[INSTANCE,...]` | OPTIONAL FLAGS | List of instances to be mirrored. |
| `gcloud compute packet-mirrorings create` | `--mirrored-subnets=[SUBNET,...]` | OPTIONAL FLAGS | List of subnets to be mirrored. |
| `gcloud compute packet-mirrorings create` | `--mirrored-tags=[TAG,...]` | OPTIONAL FLAGS | List of virtual machine instance tags to be mirrored. |
| `gcloud compute packet-mirrorings create` | `--region=REGION` | OPTIONAL FLAGS | Region of the packet mirroring to create. |
| `gcloud compute packet-mirrorings delete` | `NAME [NAME ...]` | POSITIONAL ARGUMENTS | Names of the packet mirrorings to delete. |
| `gcloud compute packet-mirrorings delete` | `--region=REGION` | FLAGS | Region of the packet mirrorings to delete. |
| `gcloud compute packet-mirrorings describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the packet mirroring to describe. |
| `gcloud compute packet-mirrorings describe` | `--region=REGION` | FLAGS | Region of the packet mirroring to describe. |
| `gcloud compute packet-mirrorings list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute packet-mirrorings list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute packet-mirrorings list` | `--regions=REGION,[REGION,...]` | FLAGS | If provided, only resources from the given regions are queried. |
| `gcloud compute packet-mirrorings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute packet-mirrorings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute packet-mirrorings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute packet-mirrorings list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute packet-mirrorings list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute packet-mirrorings test-iam-permissions` | `NAME` | POSITIONAL ARGUMENTS | Name of the packet mirroring to test IAM permissions for. |
| `gcloud compute packet-mirrorings test-iam-permissions` | `--permissions=[PERMISSION,...]` | REQUIRED FLAGS | The set of permissions to check for the resource. |
| `gcloud compute packet-mirrorings test-iam-permissions` | `--region=REGION` | OPTIONAL FLAGS | Region of the packet mirroring to test IAM permissions for. |
| `gcloud compute packet-mirrorings update` | `NAME` | POSITIONAL ARGUMENTS | Name of the packet mirroring to update. |
| `gcloud compute packet-mirrorings update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute packet-mirrorings update` | `--collector-ilb=COLLECTOR_ILB` | FLAGS | Forwarding rule configured as collector. |
| `gcloud compute packet-mirrorings update` | `--description=DESCRIPTION` | FLAGS | Optional, textual description for the packet mirroring. |
| `gcloud compute packet-mirrorings update` | `--enable` | FLAGS | Enable or disable the packet mirroring policy. |
| `gcloud compute packet-mirrorings update` | `--filter-direction=DIRECTION` | FLAGS | \* For ingress, only ingress traffic is mirrored. \* For egress, only egress traffic is mirrored. \* For both (default), both directions are mirrored. |
| `gcloud compute packet-mirrorings update` | `--region=REGION` | FLAGS | Region of the packet mirroring to update. |
| `gcloud compute packet-mirrorings update` | `--add-filter-cidr-ranges=[CIDR_RANGE,...]` | FLAGS | List of filter CIDR ranges to add to the packet mirroring. |
| `gcloud compute packet-mirrorings update` | `--clear-filter-cidr-ranges` | FLAGS | If specified, clear the existing filter CIDR ranges from the packet mirroring. |
| `gcloud compute packet-mirrorings update` | `--remove-filter-cidr-ranges=[CIDR_RANGE,...]` | FLAGS | List of filter CIDR ranges to remove from the packet mirroring. |
| `gcloud compute packet-mirrorings update` | `--set-filter-cidr-ranges=[CIDR_RANGE,...]` | FLAGS | List of filter CIDR ranges to be mirrored on the packet mirroring. |
| `gcloud compute packet-mirrorings update` | `--add-filter-protocols=[PROTOCOL,...]` | FLAGS | List of filter IP protocols to add to the packet mirroring. |
| `gcloud compute packet-mirrorings update` | `--clear-filter-protocols` | FLAGS | If specified, clear the existing filter IP protocols from the packet mirroring. |
| `gcloud compute packet-mirrorings update` | `--remove-filter-protocols=[PROTOCOL,...]` | FLAGS | List of filter IP protocols to remove from the packet mirroring. |
| `gcloud compute packet-mirrorings update` | `--set-filter-protocols=[PROTOCOL,...]` | FLAGS | List of filter IP protocols to be mirrored on the packet mirroring. |
| `gcloud compute packet-mirrorings update` | `--add-mirrored-instances=[INSTANCE,...]` | FLAGS | List of instances to add to the packet mirroring. |
| `gcloud compute packet-mirrorings update` | `--clear-mirrored-instances` | FLAGS | If specified, clear the existing instances from the packet mirroring. |
| `gcloud compute packet-mirrorings update` | `--remove-mirrored-instances=[INSTANCE,...]` | FLAGS | List of instances to remove from the packet mirroring. |
| `gcloud compute packet-mirrorings update` | `--set-mirrored-instances=[INSTANCE,...]` | FLAGS | List of instances to be mirrored on the packet mirroring. |
| `gcloud compute packet-mirrorings update` | `--add-mirrored-subnets=[SUBNET,...]` | FLAGS | List of subnets to add to the packet mirroring. |
| `gcloud compute packet-mirrorings update` | `--clear-mirrored-subnets` | FLAGS | If specified, clear the existing subnets from the packet mirroring. |
| `gcloud compute packet-mirrorings update` | `--remove-mirrored-subnets=[SUBNET,...]` | FLAGS | List of subnets to remove from the packet mirroring. |
| `gcloud compute packet-mirrorings update` | `--set-mirrored-subnets=[SUBNET,...]` | FLAGS | List of subnets to be mirrored on the packet mirroring. |
| `gcloud compute packet-mirrorings update` | `--add-mirrored-tags=[TAG,...]` | FLAGS | List of tags to add to the packet mirroring. |
| `gcloud compute packet-mirrorings update` | `--clear-mirrored-tags` | FLAGS | If specified, clear the existing tags from the packet mirroring. |
| `gcloud compute packet-mirrorings update` | `--remove-mirrored-tags=[TAG,...]` | FLAGS | List of tags to remove from the packet mirroring. |
| `gcloud compute packet-mirrorings update` | `--set-mirrored-tags=[TAG,...]` | FLAGS | List of tags to be mirrored on the packet mirroring. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; the name that a `create` example gives to the new resource is also written as a placeholder) are written as placeholders (`NAME_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute packet-mirrorings list NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute packet-mirrorings list --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/packet-mirrorings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
