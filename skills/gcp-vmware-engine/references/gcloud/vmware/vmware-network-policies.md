---
source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/network-policies
---

# gcloud vmware network-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud vmware network-policies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`VMWARE_ENGINE_NETWORK_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware network-policies create - create a VMware Engine network
        policy

SYNOPSIS
    gcloud vmware network-policies create
        (NETWORK_POLICY : --location=LOCATION)
        --edge-services-cidr=EDGE_SERVICES_CIDR
        --vmware-engine-network=VMWARE_ENGINE_NETWORK [--async]
        [--description=DESCRIPTION] [--external-ip-access] [--internet-access]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a VMware Engine network policy. Only one network policy applies to a
    VMware Engine network per region. Check the progress of a network policy
    creation using gcloud vmware network-policies list.

EXAMPLES
    To create a network policy called my-network-policy which connects to the
    VMware Engine network VMWARE_ENGINE_NETWORK_ID using the edge services
    address range 192.168.0.0/26 with the internet access service enabled and
    the external IP access service disabled, run:

        $ gcloud vmware network-policies create my-network-policy \
            --location=us-west2 --project=PROJECT_ID \
            --vmware-engine-network=VMWARE_ENGINE_NETWORK_ID \
            --edge-services-cidr=192.168.0.0/26 --internet-access \
            --no-external-ip-access

    Or:

        $ gcloud vmware network-policies create my-network-policy \
            --vmware-engine-network=VMWARE_ENGINE_NETWORK_ID \
            --edge-services-cidr=192.168.0.0/26 --internet-access \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and the
    location are taken from gcloud properties core/project and compute/region
    respectively. If the --external-ip-access flag is not specified, it is taken
    as False.

POSITIONAL ARGUMENTS
     VMware Engine Network Policy resource - network_policy. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument network_policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NETWORK_POLICY
          ID of the VMware Engine Network Policy or fully qualified identifier
          for the VMware Engine Network Policy.

          To set the network-policy attribute:
          + provide the argument network_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument network_policy on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/region.

REQUIRED FLAGS
     --edge-services-cidr=EDGE_SERVICES_CIDR
        IP address range to use for internet access and external IP access
        gateways, in CIDR notation. An RFC 1918 CIDR block with a "/26" prefix
        is required.

     --vmware-engine-network=VMWARE_ENGINE_NETWORK
        Resource ID of the VMware Engine network to attach the new policy to.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        User-provided description of the network policy.

     --external-ip-access
        Enable or disable network service that allows external IP addresses to
        be assigned to VMware workloads. To enable this service,
        internet-access must also be enabled. Use --no-external-ip-access to
        disable. If the flag is not provided, access to VMware workloads
        through external IP addresses is disabled.

     --internet-access
        Enable or disable network service that allows VMware workloads to
        access the internet. Use --no-internet-access to disable. If the flag
        is not provided, internet access is disabled.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware network-policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_POLICY_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware network-policies delete - delete a VMware Engine network
        policy

SYNOPSIS
    gcloud vmware network-policies delete
        (NETWORK_POLICY : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a VMware Engine network policy.

EXAMPLES
    To delete a network policy called NETWORK_POLICY_ID in project PROJECT_ID
    and region us-west2, run:

        $ gcloud vmware network-policies delete NETWORK_POLICY_ID \
            --location=us-west2 --project=PROJECT_ID

    Or:

        $ gcloud vmware network-policies delete NETWORK_POLICY_ID \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and the
    location are taken from gcloud properties core/project and compute/region
    respectively.

POSITIONAL ARGUMENTS
     VMware Engine Network Policy resource - network_policy. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument network_policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NETWORK_POLICY
          ID of the VMware Engine Network Policy or fully qualified identifier
          for the VMware Engine Network Policy.

          To set the network-policy attribute:
          + provide the argument network_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument network_policy on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/region.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware network-policies describe

Adapted (not in the official docs): in this help text, the description of the `describe` example names the --project / --location flags that the example passes (Notes); the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_POLICY_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware network-policies describe - describe a VMware Engine network
        policy

SYNOPSIS
    gcloud vmware network-policies describe
        (NETWORK_POLICY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a VMware Engine network policy.

EXAMPLES
    To get a description of a network policy called NETWORK_POLICY_ID in
    project PROJECT_ID and region us-west2, run:

        $ gcloud vmware network-policies describe NETWORK_POLICY_ID \
            --location=us-west2 --project=PROJECT_ID

    Or:

        $ gcloud vmware network-policies describe NETWORK_POLICY_ID \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and the
    location are taken from gcloud properties core/project and compute/region
    respectively.

POSITIONAL ARGUMENTS
     VMware Engine Network Policy resource - network_policy. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument network_policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NETWORK_POLICY
          ID of the VMware Engine Network Policy or fully qualified identifier
          for the VMware Engine Network Policy.

          To set the network-policy attribute:
          + provide the argument network_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument network_policy on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware network-policies external-access-rules create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`EXTERNAL_ADDRESS_ID`, `NETWORK_POLICY_ID`, `PRIVATE_CLOUD_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the `external-access-rules create` examples use the placeholder `SOURCE_CIDR` for `--source-ranges`; replace it with the CIDR of the clients you manage (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware network-policies external-access-rules create - create a
        VMware Engine external access firewall rule

SYNOPSIS
    gcloud vmware network-policies external-access-rules create
        (EXTERNAL_ACCESS_RULE
          : --location=LOCATION --network-policy=NETWORK_POLICY)
        --destination-ranges=DESTINATION_IP_RANGES,[...]
        --ip-protocol=IP_PROTOCOL --priority=PRIORITY
        --source-ranges=SOURCE_IP_RANGES,[...]
        [--action=ACTION; default="ALLOW"] [--async]
        [--description=DESCRIPTION]
        [--destination-ports=DESTINATION_PORTS,[...]]
        [--source-ports=SOURCE_PORTS,[...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a VMware Engine external access firewall rule. Check the progress of
    a VMware Engine external access firewall rule creation using gcloud vmware
    network-policies external-access-rules list.

EXAMPLES
    To create an external access firewall rule called my-external-access-rule
    associated with the network policy NETWORK_POLICY_ID in the us-west2
    region, run:

        $ gcloud vmware network-policies external-access-rules create \
            my-external-access-rule --network-policy=NETWORK_POLICY_ID \
            --priority=1000 --ip-protocol=TCP \
            --source-ranges=SOURCE_CIDR \
            --destination-ranges=projects/PROJECT_ID/locations/us-west2-a/privateClouds/PRIVATE_CLOUD_ID/externalAddresses/EXTERNAL_ADDRESS_ID --source-ports=22,10000-11000 \
            --destination-ports=22 --action=ALLOW --location=us-west2 \
            --project=PROJECT_ID

    Or:

        $ gcloud vmware network-policies external-access-rules create \
            my-external-access-rule --network-policy=NETWORK_POLICY_ID \
            --priority=1000 --ip-protocol=TCP \
            --source-ranges=SOURCE_CIDR \
            --destination-ranges=projects/PROJECT_ID/locations/us-west2-a/privateClouds/PRIVATE_CLOUD_ID/externalAddresses/EXTERNAL_ADDRESS_ID --source-ports=22,10000-11000 \
            --destination-ports=22 \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and the
    location are taken from gcloud properties core/project and compute/region
    respectively. The --action field also isn't specified, so its value defaults
    to ALLOW.

POSITIONAL ARGUMENTS
     VMware Engine External Access Rule resource - external_access_rule. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument external_access_rule on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       EXTERNAL_ACCESS_RULE
          ID of the VMware Engine External Access Rule or fully qualified
          identifier for the VMware Engine External Access Rule.

          To set the external-access-rule attribute:
          + provide the argument external_access_rule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument external_access_rule on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/region.

       --network-policy=NETWORK_POLICY
          VMware Engine network policy

          To set the network-policy attribute:
          + provide the argument external_access_rule on the command line
            with a fully specified name;
          + provide the argument --network-policy on the command line.

REQUIRED FLAGS
     --destination-ranges=DESTINATION_IP_RANGES,[...]
        A list of destination IP addresses that the rule applies to. Each entry
        in the list can be an ExternalAddress resource name or 0.0.0.0/0. When
        the value is set to 0.0.0.0/0, all IP addresses are allowed.

     --ip-protocol=IP_PROTOCOL
        Internet protocol covered by the rule. Valid values are TCP, UDP, and
        ICMP. IP_PROTOCOL must be one of: TCP, UDP, ICMP.

     --priority=PRIORITY
        Priority of this external access rule. Valid values are numbers between
        100 and 4096, with 100 being the highest priority. Firewall rules are
        processed from highest to lowest priority.

     --source-ranges=SOURCE_IP_RANGES,[...]
        A list of source IP addresses that the rule applies to. Each entry in
        the list can be a CIDR notation or a single IP address. When the value
        is set to 0.0.0.0/0, all IP addresses are allowed.

OPTIONAL FLAGS
     --action=ACTION; default="ALLOW"
        Whether the firewall rule allows or denies traffic based on a
        successful rule match. By default, the action is ALLOW. ACTION must be
        one of: ALLOW, DENY.

     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        User-provided description of the external access rule.

     --destination-ports=DESTINATION_PORTS,[...]
        List of allowed destination ports. Each entry must be either an integer
        or a range.

     --source-ports=SOURCE_PORTS,[...]
        List of allowed source ports. Each entry must be either an integer or a
        range.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware network-policies external-access-rules delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`EXTERNAL_ACCESS_RULE_ID`, `NETWORK_POLICY_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware network-policies external-access-rules delete - delete a
        VMware Engine external access rule

SYNOPSIS
    gcloud vmware network-policies external-access-rules delete
        (EXTERNAL_ACCESS_RULE
          : --location=LOCATION --network-policy=NETWORK_POLICY) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a VMware Engine external access firewall rule.

EXAMPLES
    To delete an external access firewall rule called EXTERNAL_ACCESS_RULE_ID
    in project PROJECT_ID and region us-west2 associated with network policy
    NETWORK_POLICY_ID, run:

        $ gcloud vmware network-policies external-access-rules delete \
            EXTERNAL_ACCESS_RULE_ID --location=us-west2 \
            --project=PROJECT_ID --network-policy=NETWORK_POLICY_ID

    Or:

        $ gcloud vmware network-policies external-access-rules delete \
            EXTERNAL_ACCESS_RULE_ID --network-policy=NETWORK_POLICY_ID \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and the
    location are taken from gcloud properties core/project and compute/region
    respectively.

POSITIONAL ARGUMENTS
     VMware Engine External Access Rule resource - external_access_rule. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument external_access_rule on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       EXTERNAL_ACCESS_RULE
          ID of the VMware Engine External Access Rule or fully qualified
          identifier for the VMware Engine External Access Rule.

          To set the external-access-rule attribute:
          + provide the argument external_access_rule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument external_access_rule on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/region.

       --network-policy=NETWORK_POLICY
          VMware Engine network policy

          To set the network-policy attribute:
          + provide the argument external_access_rule on the command line
            with a fully specified name;
          + provide the argument --network-policy on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware network-policies external-access-rules describe

Adapted (not in the official docs): in this help text, the description of the `describe` example names the --project / --location flags that the example passes (Notes); the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`EXTERNAL_ACCESS_RULE_ID`, `NETWORK_POLICY_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware network-policies external-access-rules describe - describe a
        VMware Engine external access rule

SYNOPSIS
    gcloud vmware network-policies external-access-rules describe
        (EXTERNAL_ACCESS_RULE
          : --location=LOCATION --network-policy=NETWORK_POLICY)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a VMware Engine external access firewall rule.

EXAMPLES
    To get a description of an external access firewall rule called
    EXTERNAL_ACCESS_RULE_ID in project PROJECT_ID and region us-west2
    associated with network policy NETWORK_POLICY_ID, run:

        $ gcloud vmware network-policies external-access-rules describe \
            EXTERNAL_ACCESS_RULE_ID --network-policy=NETWORK_POLICY_ID \
            --location=us-west2 --project=PROJECT_ID

    Or:

        $ gcloud vmware network-policies external-access-rules describe \
            EXTERNAL_ACCESS_RULE_ID --network-policy=NETWORK_POLICY_ID \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and the
    location are taken from gcloud properties core/project and compute/region
    respectively.

POSITIONAL ARGUMENTS
     VMware Engine External Access Rule resource - external_access_rule. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument external_access_rule on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       EXTERNAL_ACCESS_RULE
          ID of the VMware Engine External Access Rule or fully qualified
          identifier for the VMware Engine External Access Rule.

          To set the external-access-rule attribute:
          + provide the argument external_access_rule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument external_access_rule on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/region.

       --network-policy=NETWORK_POLICY
          VMware Engine network policy

          To set the network-policy attribute:
          + provide the argument external_access_rule on the command line
            with a fully specified name;
          + provide the argument --network-policy on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware network-policies external-access-rules list

Adapted (not in the official docs): in this help text, the description of the `list` example names the --project / --location flags that the example passes (Notes); the `list` example adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the `--format` example of `external-access-rules list` passes the required network policy and location (Notes); the description of the `list` example says "newest to oldest", the order that `--sort-by=~create_time` gives (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware network-policies external-access-rules list - list VMware
        Engine external access rules

SYNOPSIS
    gcloud vmware network-policies external-access-rules list
        (--network-policy=NETWORK_POLICY : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List VMware Engine external access firewall rules.

EXAMPLES
    To list external access firewall rules in your project in the region
    us-west2 associated with network policy my-network-policy, sorted from
    newest to oldest, run:

        $ gcloud vmware network-policies external-access-rules list \
            --location=us-west2 --project=my-project \
            --network-policy=my-network-policy --sort-by=~create_time

    Or:

        $ gcloud vmware network-policies external-access-rules list \
            --sort-by=~create_time --network-policy=my-network-policy \
            --location=LOCATION

    In the second example, the location is passed with --location. When a flag
    is omitted, the project and the location are taken from gcloud properties
    core/project and compute/region respectively.

    To list custom set of fields of external access firewall rules in a
    project, run:

        $ gcloud vmware network-policies external-access-rules list \
            --network-policy=my-network-policy --location=us-west2 \
            --format="table(
                name.segment(-1):label=NAME,,
                priority,
                ipProtocol,
                sourceIpRanges.flatten(show='values'),
                sourcePorts.list(),
                destinationIpRanges.flatten(show='values'),
                destinationPorts.list(),
                action
            )"

REQUIRED FLAGS
     VMware Engine Network Policy resource - network_policy. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument --network-policy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --network-policy=NETWORK_POLICY
          ID of the VMware Engine Network Policy or fully qualified identifier
          for the VMware Engine Network Policy.

          To set the network-policy attribute:
          + provide the argument --network-policy on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument --network-policy on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/region.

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
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined.

```bash
gcloud vmware network-policies external-access-rules list \
    --network-policy=my-network-policy --location=us-west2 \
    --format="table( name.segment(-1):label=NAME,, priority, ipProtocol, sourceIpRanges.flatten(show='values'), sourcePorts.list(), destinationIpRanges.flatten(show='values'), destinationPorts.list(), action )"
```

### gcloud vmware network-policies external-access-rules update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`EXTERNAL_ACCESS_RULE_ID`, `NETWORK_POLICY_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the description of the `update` example names the `compute/region` property (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware network-policies external-access-rules update - update a
        VMware Engine network policy

SYNOPSIS
    gcloud vmware network-policies external-access-rules update
        (EXTERNAL_ACCESS_RULE
          : --location=LOCATION --network-policy=NETWORK_POLICY)
        [--action=ACTION] [--async] [--description=DESCRIPTION]
        [--destination-ports=DESTINATION_PORTS,[...]]
        [--destination-ranges=DESTINATION_IP_RANGES,[...]]
        [--ip-protocol=IP_PROTOCOL] [--priority=PRIORITY]
        [--source-ports=SOURCE_PORTS,[...]]
        [--source-ranges=SOURCE_IP_RANGES,[...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a VMware Engine external access firewall rule.

EXAMPLES
    To update an external access firewall rule named EXTERNAL_ACCESS_RULE_ID so
    that it denies the traffic for that rule, run:

        $ gcloud vmware network-policies external-access-rules update \
            EXTERNAL_ACCESS_RULE_ID --network-policy=NETWORK_POLICY_ID \
            --action=DENY --location=us-west2 --project=PROJECT_ID

    Or:

        $ gcloud vmware network-policies external-access-rules update \
            EXTERNAL_ACCESS_RULE_ID --network-policy=NETWORK_POLICY_ID \
            --action=DENY \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and the
    location are taken from gcloud properties core/project and compute/region
    respectively.

POSITIONAL ARGUMENTS
     VMware Engine External Access Rule resource - external_access_rule. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument external_access_rule on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       EXTERNAL_ACCESS_RULE
          ID of the VMware Engine External Access Rule or fully qualified
          identifier for the VMware Engine External Access Rule.

          To set the external-access-rule attribute:
          + provide the argument external_access_rule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument external_access_rule on the command line
            with a fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/region.

       --network-policy=NETWORK_POLICY
          VMware Engine network policy

          To set the network-policy attribute:
          + provide the argument external_access_rule on the command line
            with a fully specified name;
          + provide the argument --network-policy on the command line.

FLAGS
     --action=ACTION
        Whether the firewall rule allows or denies traffic based on a
        successful rule match. ACTION must be one of: ALLOW, DENY.

     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        User-provided description of the external access rule.

     --destination-ports=DESTINATION_PORTS,[...]
        List of allowed destination ports. Each entry must be either an integer
        or a range.

     --destination-ranges=DESTINATION_IP_RANGES,[...]
        A list of destination IP addresses that the rule applies to. Each entry
        in the list be an ExternalAddress resource name or 0.0.0.0/0. When the
        value is set to 0.0.0.0/0, all IP addresses are allowed.

     --ip-protocol=IP_PROTOCOL
        Internet protocol covered by the rule. Valid values are TCP, UDP, and
        ICMP. IP_PROTOCOL must be one of: TCP, UDP, ICMP.

     --priority=PRIORITY
        Priority of this external access rule. Valid values are numbers between
        100 and 4096, with 100 being the highest priority. Firewall rules are
        processed from highest to lowest priority.

     --source-ports=SOURCE_PORTS,[...]
        List of allowed source ports. Each entry must be either an integer or a
        range.

     --source-ranges=SOURCE_IP_RANGES,[...]
        A list of source IP addresses that the rule applies to. Each entry in
        the list can be a CIDR notation or a single IP address. When the value
        is set to 0.0.0.0/0, all IP addresses are allowed.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware network-policies list

Adapted (not in the official docs): in this help text, the description of the `list` example says "newest to oldest", the order that `--sort-by=~create_time` gives (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware network-policies list - list VMware Engine network policies

SYNOPSIS
    gcloud vmware network-policies list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List VMware Engine network policies.

EXAMPLES
    To list network policies in your project in the region us-west2 sorted from
    newest to oldest, run:

        $ gcloud vmware network-policies list --location=us-west2 \
            --project=my-project --sort-by=~create_time

    Or:

        $ gcloud vmware network-policies list --sort-by=~create_time

    In the second example, the project and the location are taken from gcloud
    properties core/project and compute/region respectively.

    To list network policies in your project from all regions, run:

        $ gcloud vmware network-policies list --location=- \
            --project=my-project

    Or:

        $ gcloud vmware network-policies list --location=-

    In the last example, the project is taken from gcloud properties
    core/project.

FLAGS
     Location resource - location. This represents a Cloud resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property compute/region with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property compute/region.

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
```

### gcloud vmware network-policies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_POLICY_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the description of the `update` example names the `compute/region` property (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware network-policies update - update a VMware Engine network
        policy

SYNOPSIS
    gcloud vmware network-policies update
        (NETWORK_POLICY : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--edge-services-cidr=EDGE_SERVICES_CIDR]
        [--external-ip-access] [--internet-access] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a VMware Engine network policy.

EXAMPLES
    To update a network policy named NETWORK_POLICY_ID so that it disables the
    external IP access service, run:

        $ gcloud vmware network-policies update NETWORK_POLICY_ID \
            --location=us-west2 --project=PROJECT_ID --no-external-ip-access

    Or:

        $ gcloud vmware network-policies update NETWORK_POLICY_ID \
            --no-external-ip-access \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and the
    location are taken from gcloud properties core/project and compute/region
    respectively.

POSITIONAL ARGUMENTS
     VMware Engine Network Policy resource - network_policy. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument network_policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NETWORK_POLICY
          ID of the VMware Engine Network Policy or fully qualified identifier
          for the VMware Engine Network Policy.

          To set the network-policy attribute:
          + provide the argument network_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The resource name of the location.

          To set the location attribute:
          + provide the argument network_policy on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/region.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        Updated description for the network policy.

     --edge-services-cidr=EDGE_SERVICES_CIDR
        Updated IP address range to use for internet access and external IP
        access gateways, in CIDR notation.

     --external-ip-access
        Enable or disable network service that allows external IP addresses to
        be assigned to VMware workloads. To enable this service,
        internet-access must also be enabled. Use --no-external-ip-access to
        disable.

     --internet-access
        Enable or disable network service that allows VMware workloads to
        access the internet. Use --no-internet-access to disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud vmware network-policies create` | `NETWORK_POLICY` | POSITIONAL ARGUMENTS | ID of the VMware Engine Network Policy or fully qualified identifier for the VMware Engine Network Policy. |
| `gcloud vmware network-policies create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource name of the location. |
| `gcloud vmware network-policies create` | `--edge-services-cidr=EDGE_SERVICES_CIDR` | REQUIRED FLAGS | IP address range to use for internet access and external IP access gateways, in CIDR notation. |
| `gcloud vmware network-policies create` | `--vmware-engine-network=VMWARE_ENGINE_NETWORK` | REQUIRED FLAGS | Resource ID of the VMware Engine network to attach the new policy to. |
| `gcloud vmware network-policies create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware network-policies create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | User-provided description of the network policy. |
| `gcloud vmware network-policies create` | `--external-ip-access` | OPTIONAL FLAGS | Enable or disable network service that allows external IP addresses to be assigned to VMware workloads. |
| `gcloud vmware network-policies create` | `--internet-access` | OPTIONAL FLAGS | Enable or disable network service that allows VMware workloads to access the internet. |
| `gcloud vmware network-policies delete` | `NETWORK_POLICY` | POSITIONAL ARGUMENTS | ID of the VMware Engine Network Policy or fully qualified identifier for the VMware Engine Network Policy. |
| `gcloud vmware network-policies delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource name of the location. |
| `gcloud vmware network-policies delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware network-policies describe` | `NETWORK_POLICY` | POSITIONAL ARGUMENTS | ID of the VMware Engine Network Policy or fully qualified identifier for the VMware Engine Network Policy. |
| `gcloud vmware network-policies describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource name of the location. |
| `gcloud vmware network-policies external-access-rules create` | `EXTERNAL_ACCESS_RULE` | POSITIONAL ARGUMENTS | ID of the VMware Engine External Access Rule or fully qualified identifier for the VMware Engine External Access Rule. |
| `gcloud vmware network-policies external-access-rules create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource name of the location. |
| `gcloud vmware network-policies external-access-rules create` | `--network-policy=NETWORK_POLICY` | POSITIONAL ARGUMENTS | VMware Engine network policy |
| `gcloud vmware network-policies external-access-rules create` | `--destination-ranges=DESTINATION_IP_RANGES,[...]` | REQUIRED FLAGS | A list of destination IP addresses that the rule applies to. |
| `gcloud vmware network-policies external-access-rules create` | `--ip-protocol=IP_PROTOCOL` | REQUIRED FLAGS | Internet protocol covered by the rule. |
| `gcloud vmware network-policies external-access-rules create` | `--priority=PRIORITY` | REQUIRED FLAGS | Priority of this external access rule. |
| `gcloud vmware network-policies external-access-rules create` | `--source-ranges=SOURCE_IP_RANGES,[...]` | REQUIRED FLAGS | A list of source IP addresses that the rule applies to. |
| `gcloud vmware network-policies external-access-rules create` | `--action=ACTION` | OPTIONAL FLAGS | Whether the firewall rule allows or denies traffic based on a successful rule match. Default: "ALLOW". |
| `gcloud vmware network-policies external-access-rules create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware network-policies external-access-rules create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | User-provided description of the external access rule. |
| `gcloud vmware network-policies external-access-rules create` | `--destination-ports=DESTINATION_PORTS,[...]` | OPTIONAL FLAGS | List of allowed destination ports. |
| `gcloud vmware network-policies external-access-rules create` | `--source-ports=SOURCE_PORTS,[...]` | OPTIONAL FLAGS | List of allowed source ports. |
| `gcloud vmware network-policies external-access-rules delete` | `EXTERNAL_ACCESS_RULE` | POSITIONAL ARGUMENTS | ID of the VMware Engine External Access Rule or fully qualified identifier for the VMware Engine External Access Rule. |
| `gcloud vmware network-policies external-access-rules delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource name of the location. |
| `gcloud vmware network-policies external-access-rules delete` | `--network-policy=NETWORK_POLICY` | POSITIONAL ARGUMENTS | VMware Engine network policy |
| `gcloud vmware network-policies external-access-rules delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware network-policies external-access-rules describe` | `EXTERNAL_ACCESS_RULE` | POSITIONAL ARGUMENTS | ID of the VMware Engine External Access Rule or fully qualified identifier for the VMware Engine External Access Rule. |
| `gcloud vmware network-policies external-access-rules describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource name of the location. |
| `gcloud vmware network-policies external-access-rules describe` | `--network-policy=NETWORK_POLICY` | POSITIONAL ARGUMENTS | VMware Engine network policy |
| `gcloud vmware network-policies external-access-rules list` | `--network-policy=NETWORK_POLICY` | REQUIRED FLAGS | ID of the VMware Engine Network Policy or fully qualified identifier for the VMware Engine Network Policy. |
| `gcloud vmware network-policies external-access-rules list` | `--location=LOCATION` | REQUIRED FLAGS | The resource name of the location. |
| `gcloud vmware network-policies external-access-rules list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud vmware network-policies external-access-rules list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud vmware network-policies external-access-rules list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud vmware network-policies external-access-rules list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud vmware network-policies external-access-rules list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud vmware network-policies external-access-rules update` | `EXTERNAL_ACCESS_RULE` | POSITIONAL ARGUMENTS | ID of the VMware Engine External Access Rule or fully qualified identifier for the VMware Engine External Access Rule. |
| `gcloud vmware network-policies external-access-rules update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource name of the location. |
| `gcloud vmware network-policies external-access-rules update` | `--network-policy=NETWORK_POLICY` | POSITIONAL ARGUMENTS | VMware Engine network policy |
| `gcloud vmware network-policies external-access-rules update` | `--action=ACTION` | FLAGS | Whether the firewall rule allows or denies traffic based on a successful rule match. |
| `gcloud vmware network-policies external-access-rules update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware network-policies external-access-rules update` | `--description=DESCRIPTION` | FLAGS | User-provided description of the external access rule. |
| `gcloud vmware network-policies external-access-rules update` | `--destination-ports=DESTINATION_PORTS,[...]` | FLAGS | List of allowed destination ports. |
| `gcloud vmware network-policies external-access-rules update` | `--destination-ranges=DESTINATION_IP_RANGES,[...]` | FLAGS | A list of destination IP addresses that the rule applies to. |
| `gcloud vmware network-policies external-access-rules update` | `--ip-protocol=IP_PROTOCOL` | FLAGS | Internet protocol covered by the rule. |
| `gcloud vmware network-policies external-access-rules update` | `--priority=PRIORITY` | FLAGS | Priority of this external access rule. |
| `gcloud vmware network-policies external-access-rules update` | `--source-ports=SOURCE_PORTS,[...]` | FLAGS | List of allowed source ports. |
| `gcloud vmware network-policies external-access-rules update` | `--source-ranges=SOURCE_IP_RANGES,[...]` | FLAGS | A list of source IP addresses that the rule applies to. |
| `gcloud vmware network-policies list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud vmware network-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud vmware network-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud vmware network-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud vmware network-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud vmware network-policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud vmware network-policies update` | `NETWORK_POLICY` | POSITIONAL ARGUMENTS | ID of the VMware Engine Network Policy or fully qualified identifier for the VMware Engine Network Policy. |
| `gcloud vmware network-policies update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The resource name of the location. |
| `gcloud vmware network-policies update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware network-policies update` | `--description=DESCRIPTION` | FLAGS | Updated description for the network policy. |
| `gcloud vmware network-policies update` | `--edge-services-cidr=EDGE_SERVICES_CIDR` | FLAGS | Updated IP address range to use for internet access and external IP access gateways, in CIDR notation. |
| `gcloud vmware network-policies update` | `--external-ip-access` | FLAGS | Enable or disable network service that allows external IP addresses to be assigned to VMware workloads. |
| `gcloud vmware network-policies update` | `--internet-access` | FLAGS | Enable or disable network service that allows VMware workloads to access the internet. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`EXTERNAL_ACCESS_RULE_ID`, `EXTERNAL_ADDRESS_ID`, `NETWORK_POLICY_ID`, `PRIVATE_CLOUD_ID`, `VMWARE_ENGINE_NETWORK_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Adapted from the official docs: in EXAMPLES, a sentence that says the project or location "is taken from gcloud properties" (or that the location "is taken as global") now first says which of --project / --location the example passes, because the example on this page passes those flags; the original sentence follows verbatim after "When a flag is omitted," and describes the behavior when the flag is not given.
- Adapted from the official docs: the two `create` examples of `gcloud vmware network-policies external-access-rules` in `gcloud help` pass `--source-ranges=34.148.30.114/32`, a fixed public IP address, with `--destination-ports=22` and `ALLOW` (the second example omits `--action`, which defaults to `ALLOW`). Running an example after replacing only the other values would allow SSH from an address you may not control, so this page uses the placeholder `SOURCE_CIDR`; replace it with the CIDR of the clients you manage.
- Corrected from the official docs: the `--format` example of `gcloud vmware network-policies external-access-rules list` in `gcloud help` ("To list custom set of fields of external access firewall rules in a project") passes no network policy, but the SYNOPSIS requires `(--network-policy=NETWORK_POLICY : --location=LOCATION)` and gcloud 593.0.0 rejects the example ("argument (--network-policy : --location): Must be specified."). This page adds `--network-policy=my-network-policy --location=us-west2`, the values of the first `list` example (Adapted).
- Corrected from the official docs: the descriptions of the `list` examples that pass `--sort-by=~create_time` say "sorted from oldest to newest", but the `--sort-by` description in the same help says that the default order is ascending and that a field prefixed with `~` is sorted in descending order, so these examples list the newest first. This page changes "oldest to newest" to "newest to oldest" in those descriptions and leaves the examples as they are (Adapted).
- Corrected from the official docs: in EXAMPLES of `update`, `gcloud help` says that the location is taken from the property `compute/regions`, which gcloud does not have; the POSITIONAL ARGUMENTS of the same command name `compute/region`. This page writes `compute/region` (Adapted).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--location`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--location=LOCATION` and leave the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/network-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
