---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/service-attachments
---

# gcloud compute service-attachments

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute service-attachments create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute service-attachments create - create a Google Compute Engine
        service attachment

SYNOPSIS
    gcloud compute service-attachments create NAME
        --nat-subnets=NAT_SUBNETS,[NAT_SUBNETS,...]
        (--producer-forwarding-rule=PRODUCER_FORWARDING_RULE
          | --target-service=TARGET_SERVICE)
        [--connection-preference=CONNECTION_PREFERENCE;
          default="ACCEPT_AUTOMATIC"]
        [--consumer-accept-list=[PROJECT_OR_NETWORK=LIMIT,...]]
        [--consumer-reject-list=[REJECT_LIST,...]] [--description=DESCRIPTION]
        [--domain-names=[DOMAIN_NAMES,...]] [--enable-proxy-protocol]
        [--nat-ips-per-endpoint=NAT_IPS_PER_ENDPOINT]
        [--nat-subnets-region=NAT_SUBNETS_REGION]
        [--propagated-connection-limit=PROPAGATED_CONNECTION_LIMIT]
        [--reconcile-connections] [--region=REGION]
        [--global-producer-forwarding-rule
          | --producer-forwarding-rule-region=PRODUCER_FORWARDING_RULE_REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute service-attachments create is used to create service
    attachments. A service producer creates service attachments to make a
    service available to consumers. Service consumers use Private Service
    Connect endpoints to privately forward traffic to the service attachment.

EXAMPLES
    If there is an already-created internal load balancer (ILB) with the name
    MY_ILB in region us-central1 and there is an already-created Private
    Service Connect subnets MY_SUBNET1 and MY_SUBNET2, create a service
    attachment pointing to the ILB by running:

        $ gcloud compute service-attachments create \
            SERVICE_ATTACHMENT_NAME --region=us-central1 \
            --producer-forwarding-rule=MY_ILB \
            --connection-preference=ACCEPT_AUTOMATIC \
            --nat-subnets=MY_SUBNET1,MY_SUBNET2 \
            --project=PROJECT_ID

    To create a service attachment with a textual description, run:

        $ gcloud compute service-attachments create \
            SERVICE_ATTACHMENT_NAME --region=us-central1 \
            --producer-forwarding-rule=MY_ILB \
            --connection-preference=ACCEPT_AUTOMATIC \
            --nat-subnets=MY_SUBNET1,MY_SUBNET2 \
            --description='default service attachment' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the service attachment to create.

REQUIRED FLAGS
     --nat-subnets=NAT_SUBNETS,[NAT_SUBNETS,...]
        The subnetworks provided by service producer to use for NAT

     Exactly one of these must be specified:

       --producer-forwarding-rule=PRODUCER_FORWARDING_RULE
          Name or URI of the target internal forwarding rule that receives
          forwarded Private Service Connect traffic.

       --target-service=TARGET_SERVICE
          URL of the target service that receives forwarded traffic.

OPTIONAL FLAGS
     --connection-preference=CONNECTION_PREFERENCE; default="ACCEPT_AUTOMATIC"
        This defines the service attachment's connection preference.
        CONNECTION_PREFERENCE must be one of:

         ACCEPT_AUTOMATIC
            Always accept connection requests from consumers automatically.
         ACCEPT_MANUAL
            Only accept connection requests from consumers with the approval of
            the service provider.

     --consumer-accept-list=[PROJECT_OR_NETWORK=LIMIT,...]
        Specifies which consumer projects or networks are allowed to connect to
        the service attachment. Each project or network has a connection limit.
        A given service attachment can manage connections at either the project
        or network level. Therefore, both the accept and reject lists for a
        given service attachment must contain either only projects or only
        networks.

        For example, --consumer-accept-list myProjectId1=20 accepts a consumer
        project myProjectId1 with connection limit 20; --consumer-accept-list
        projects/myProjectId1/global/networks/myNet1=20 accepts a consumer
        network myNet1 with connection limit 20

        * PROJECT_OR_NETWORK - Consumer project ID, project number or network
          URL.
        * CONNECTION_LIMIT - The maximum number of allowed connections.

     --consumer-reject-list=[REJECT_LIST,...]
        Specifies a comma-separated list of projects/networks/endpoints that
        are not allowed to connect to this service attachment. The project can
        be specified using its project ID or project number and the network or
        endpoint can be specified using its URL. For a given service
        attachment, consumer accept and reject lists must contain entries of
        the same type: all projects, all networks, or all endpoints.

     --description=DESCRIPTION
        An optional, textual description for the service attachment.

     --domain-names=[DOMAIN_NAMES,...]
        Specifies a comma separated list of DNS domain names that are used
        during DNS integration on PSC connected endpoints.

     --enable-proxy-protocol
        If True, then enable the proxy protocol which is for supplying client
        TCP/IP address data in TCP connections that traverse proxies on their
        way to destination servers.

     --nat-ips-per-endpoint=NAT_IPS_PER_ENDPOINT
        The number of NAT IP addresses to be allocated per connected endpoint.

     --nat-subnets-region=NAT_SUBNETS_REGION
        Region of the subnetworks to operate on. If not specified, it will be
        set to the region of the service attachment. Overrides the default
        compute/region property value for this command invocation.

     --propagated-connection-limit=PROPAGATED_CONNECTION_LIMIT
        The maximum number of propagated Private Service Connect connections
        that can be established to this service attachment from the following
        resources:

        * If the connection preference is ACCEPT_MANUAL, the limit applies to
          each project, network, or endpoint that is listed in the consumer
          accept list.
        * If the connection preference is ACCEPT_AUTOMATIC, the limit applies
          to each project that contains a connected endpoint.

        If unspecified, the default propagated connection limit is 250.

     --reconcile-connections
        Determines whether to apply changes to consumer accept or reject lists
        to existing connections or only to new connections.

        If false, existing endpoints with a connection status of ACCEPTED or
        REJECTED are not updated.

        If true, existing endpoints with a connection status of ACCEPTED or
        REJECTED are updated based on the connection policy update. For
        example, if a project or network is removed from the
        --consumer-accept-list and added to --consumer-reject-list, all the
        endpoints in that project or network with the ACCEPTED state are set to
        REJECTED.

     --region=REGION
        Region of the service attachment to create. If not specified, you might
        be prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

     At most one of these can be specified:

       --global-producer-forwarding-rule
          If set, the target forwarding rule specified by
          --producer-forwarding-rule is global rather than regional.

       --producer-forwarding-rule-region=PRODUCER_FORWARDING_RULE_REGION
          Region of the forwarding rule to operate on. If not specified, you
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

        $ gcloud alpha compute service-attachments create

        $ gcloud beta compute service-attachments create
```

### gcloud compute service-attachments delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute service-attachments delete - delete one or more Google
        Compute Engine service attachments

SYNOPSIS
    gcloud compute service-attachments delete NAME [NAME ...] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete one or more Google Compute Engine service attachments.

EXAMPLES
    To delete a service attachment, run:

        $ gcloud compute service-attachments delete \
          SERVICE_ATTACHMENT_NAME --region=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME [NAME ...]
        Names of the service attachments to delete.

FLAGS
     --region=REGION
        Region of the service attachments to delete. If not specified, you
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

        $ gcloud alpha compute service-attachments delete

        $ gcloud beta compute service-attachments delete
```

### gcloud compute service-attachments describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute service-attachments describe - display details about a
        Google Compute Engine service attachment

SYNOPSIS
    gcloud compute service-attachments describe NAME [--region=REGION]
        [--show-nat-ips] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Display details about a Google Compute Engine service attachment.

EXAMPLES
    To describe a service attachment, run:

        $ gcloud compute service-attachments describe \
          SERVICE_ATTACHMENT_NAME --region=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the service attachment to describe.

FLAGS
     --region=REGION
        Region of the service attachment to describe. If not specified, you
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

     --show-nat-ips
        Determines whether to include the NAT IPs of connected endpoints in the
        service attachment output. If enabled (--show-nat-ips), the output will
        include the list of NAT IPs for each connected PSC endpoint and any
        endpoints propagated from them.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute service-attachments describe

        $ gcloud beta compute service-attachments describe
```

### gcloud compute service-attachments list

```text
NAME
    gcloud compute service-attachments list - list Google Compute Engine
        service attachments

SYNOPSIS
    gcloud compute service-attachments list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute service-attachments list displays all Google Compute Engine
    service attachments in a project.

    By default, service attachments from all regions are listed. The results
    can be narrowed down using a filter: --filter="region:( REGION ... )".

EXAMPLES
    To list all service attachments in a project in table form, run:

        $ gcloud compute service-attachments list

    To list the URIs of all service attachments in a project, run:

        $ gcloud compute service-attachments list --uri

    To list all service attachments in the us-central1 and europe-west1
    regions, run:

        $ gcloud compute service-attachments list \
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

        $ gcloud alpha compute service-attachments list

        $ gcloud beta compute service-attachments list
```

### gcloud compute service-attachments set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute service-attachments set-iam-policy - set the IAM policy for
        a Compute Engine service attachment

SYNOPSIS
    gcloud compute service-attachments set-iam-policy
        (SERVICE_ATTACHMENT : --region=REGION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for the given service attachment as defined in a JSON
    or YAML file.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Service attachment resource - The service attachment to set the IAM policy
     for. The arguments in this group can be used to specify the attributes of
     this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument service_attachment on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_ATTACHMENT
          ID of the service attachment or fully qualified identifier for the
          service attachment.

          To set the service_attachment attribute:
          + provide the argument service_attachment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The name of the Google Compute Engine region.

          To set the region attribute:
          + provide the argument service_attachment on the command line with
            a fully specified name;
          + provide the argument --region on the command line;
          + set the property compute/region.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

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

        $ gcloud alpha compute service-attachments set-iam-policy

        $ gcloud beta compute service-attachments set-iam-policy
```

### gcloud compute service-attachments update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute service-attachments update - update a Google Compute Engine
        service attachment

SYNOPSIS
    gcloud compute service-attachments update NAME
        [--connection-preference=CONNECTION_PREFERENCE]
        [--consumer-accept-list=[PROJECT_OR_NETWORK_OR_ENDPOINT=LIMIT,...]]
        [--consumer-reject-list=[REJECT_LIST,...]] [--description=DESCRIPTION]
        [--[no-]enable-proxy-protocol]
        [--nat-ips-per-endpoint=NAT_IPS_PER_ENDPOINT]
        [--nat-subnets=NAT_SUBNETS,[NAT_SUBNETS,...]]
        [--nat-subnets-region=NAT_SUBNETS_REGION]
        [--propagated-connection-limit=PROPAGATED_CONNECTION_LIMIT]
        [--[no-]reconcile-connections] [--region=REGION]
        [--remove-obsolete-endpoint-accept-reject-entries]
        [--target-service=TARGET_SERVICE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute service-attachments update is used to update service
    attachments. A service producer creates service attachments to make a
    service available to consumers. Service consumers use Private Service
    Connect endpoints to privately forward traffic to the service attachment.

EXAMPLES
    To update the connection policy of a service attachment to be
    ACCEPT_MANUAL, run:

        $ gcloud compute service-attachments update \
            SERVICE_ATTACHMENT_NAME --region=us-central1 \
            --connection-preference=ACCEPT_MANUAL \
            --project=PROJECT_ID

    To update all supported fields of a service attachment, run:

        $ gcloud compute service-attachments update \
            SERVICE_ATTACHMENT_NAME --region=us-central1 \
            --connection-preference=ACCEPT_AUTOMATIC \
            --nat-subnets=MY_SUBNET1,MY_SUBNET2 --enable-proxy-protocol \
            --consumer-reject-list=PROJECT_ID1,PROJECT_ID2 \
            --consumer-accept-list=PROJECT_ID3=10,PROJECT_ID4=20 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the service attachment to update.

FLAGS
     --connection-preference=CONNECTION_PREFERENCE
        This defines the service attachment's connection preference.
        CONNECTION_PREFERENCE must be one of:

         ACCEPT_AUTOMATIC
            Always accept connection requests from consumers automatically.
         ACCEPT_MANUAL
            Only accept connection requests from consumers with the approval of
            the service provider.

     --consumer-accept-list=[PROJECT_OR_NETWORK_OR_ENDPOINT=LIMIT,...]
        Specifies which consumer projects/networks/endpoints are allowed to
        connect to the service attachment. A connection limit is required for
        each accepted project/network (optional for endpoints). For a given
        service attachment, consumer accept and reject lists must contain
        entries of the same type: all projects, all networks or all endpoints.

        For example:
        * --consumer-accept-list myProjectId1=20 - Accepts a consumer project
          myProjectId1 with connection limit 20.
        * --consumer-accept-list
          projects/myProjectId1/global/networks/myNet1=20 - Accepts a consumer
          network myNet1 with connection limit 20.
        * --consumer-accept-list
          projects/myProjectId1/regions/myRegion1/forwardingRules/8167352512 -
          Accepts a consumer endpoint with ID 8167352512.

        * PROJECT_OR_NETWORK_OR_ENDPOINT - Consumer project ID/number or
          network URL or endpoint URL.
        * CONNECTION_LIMIT - The maximum number of allowed connections. This
          field is optional for endpoints.

     --consumer-reject-list=[REJECT_LIST,...]
        Specifies a comma-separated list of projects/networks/endpoints that
        are not allowed to connect to this service attachment. The project can
        be specified using its project ID or project number and the network or
        endpoint can be specified using its URL. For a given service
        attachment, consumer accept and reject lists must contain entries of
        the same type: all projects, all networks, or all endpoints.

     --description=DESCRIPTION
        An optional, textual description for the service attachment.

     --[no-]enable-proxy-protocol
        If True, then enable the proxy protocol which is for supplying client
        TCP/IP address data in TCP connections that traverse proxies on their
        way to destination servers. Use --enable-proxy-protocol to enable and
        --no-enable-proxy-protocol to disable.

     --nat-ips-per-endpoint=NAT_IPS_PER_ENDPOINT
        The number of NAT IP addresses to be allocated per connected endpoint.

     --nat-subnets=NAT_SUBNETS,[NAT_SUBNETS,...]
        The subnetworks provided by service producer to use for NAT

     --nat-subnets-region=NAT_SUBNETS_REGION
        Region of the subnetworks to operate on. If not specified, it will be
        set to the region of the service attachment. Overrides the default
        compute/region property value for this command invocation.

     --propagated-connection-limit=PROPAGATED_CONNECTION_LIMIT
        The maximum number of propagated Private Service Connect connections
        that can be established to this service attachment from the following
        resources:

        * If the connection preference is ACCEPT_MANUAL, the limit applies to
          each project, network, or endpoint that is listed in the consumer
          accept list.
        * If the connection preference is ACCEPT_AUTOMATIC, the limit applies
          to each project that contains a connected endpoint.

        If unspecified, the default propagated connection limit is 250.

     --[no-]reconcile-connections
        Determines whether to apply changes to consumer accept or reject lists
        to existing connections or only to new connections.

        If false, existing endpoints with a connection status of ACCEPTED or
        REJECTED are not updated.

        If true, existing endpoints with a connection status of ACCEPTED or
        REJECTED are updated based on the connection policy update. For
        example, if a project or network is removed from the
        --consumer-accept-list and added to --consumer-reject-list, all the
        endpoints in that project or network with the ACCEPTED state are set to
        REJECTED.

        Use --reconcile-connections to enable and --no-reconcile-connections to
        disable.

     --region=REGION
        Region of the service attachment to update. If not specified, you might
        be prompted to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

     --remove-obsolete-endpoint-accept-reject-entries
        If set to true, this flag cleans up the service attachment's consumer
        accept and reject lists by removing entries for Private Service Connect
        endpoints that are no longer connected.

        The cleanup process compares the resource ID of each endpoint in the
        lists against the currently connected endpoints. In rare cases, an
        obsolete entry will be left untouched if its resource ID collides with
        another connected endpoint from a different project.

        This flag only affects endpoint-based accept/reject entries,
        project-based and network-based entries are left unchanged.

     --target-service=TARGET_SERVICE
        URL of the target service that receives forwarded traffic.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute service-attachments update

        $ gcloud beta compute service-attachments update
```

### gcloud beta compute service-attachments create

```text
NAME
    gcloud beta compute service-attachments create - create a Google Compute
        Engine service attachment

SYNOPSIS
    gcloud beta compute service-attachments create NAME
        --nat-subnets=NAT_SUBNETS,[NAT_SUBNETS,...]
        (--producer-forwarding-rule=PRODUCER_FORWARDING_RULE
          | --target-service=TARGET_SERVICE)
        [--connection-preference=CONNECTION_PREFERENCE;
          default="ACCEPT_AUTOMATIC"]
        [--consumer-accept-list=[PROJECT_OR_NETWORK=LIMIT,...]]
        [--consumer-reject-list=[REJECT_LIST,...]] [--description=DESCRIPTION]
        [--domain-names=[DOMAIN_NAMES,...]] [--enable-proxy-protocol]
        [--nat-ips-per-endpoint=NAT_IPS_PER_ENDPOINT]
        [--nat-subnets-region=NAT_SUBNETS_REGION]
        [--propagated-connection-limit=PROPAGATED_CONNECTION_LIMIT]
        [--reconcile-connections] [--region=REGION]
        [--routing-mode=ROUTING_MODE]
        [--global-producer-forwarding-rule
          | --producer-forwarding-rule-region=PRODUCER_FORWARDING_RULE_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute service-attachments delete

```text
NAME
    gcloud beta compute service-attachments delete - delete one or more Google
        Compute Engine service attachments

SYNOPSIS
    gcloud beta compute service-attachments delete NAME [NAME ...]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute service-attachments describe

```text
NAME
    gcloud beta compute service-attachments describe - display details about a
        Google Compute Engine service attachment

SYNOPSIS
    gcloud beta compute service-attachments describe NAME [--region=REGION]
        [--show-nat-ips] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute service-attachments list

```text
NAME
    gcloud beta compute service-attachments list - list Google Compute Engine
        service attachments

SYNOPSIS
    gcloud beta compute service-attachments list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute service-attachments set-iam-policy

```text
NAME
    gcloud beta compute service-attachments set-iam-policy - set the IAM policy
        for a Compute Engine service attachment

SYNOPSIS
    gcloud beta compute service-attachments set-iam-policy
        (SERVICE_ATTACHMENT : --region=REGION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute service-attachments test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and the region is written as the `REGION` placeholder (the help has it in backticks, `` `_REGION_` ``, which a shell runs as a command substitution); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute service-attachments test-iam-permissions - test IAM
        permissions for a Compute Engine service attachment

SYNOPSIS
    gcloud beta compute service-attachments test-iam-permissions
        (SERVICE_ATTACHMENT : --region=REGION) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To test if the caller has compute.serviceAttachments.get permission on a
    service attachment, run:

        $ gcloud beta compute service-attachments test-iam-permissions \
            my-service-attachment --region=REGION \
            --permissions=compute.serviceAttachments.get \
            --project=PROJECT_ID
```

### gcloud beta compute service-attachments update

```text
NAME
    gcloud beta compute service-attachments update - update a Google Compute
        Engine service attachment

SYNOPSIS
    gcloud beta compute service-attachments update NAME
        [--connection-preference=CONNECTION_PREFERENCE]
        [--consumer-accept-list=[PROJECT_OR_NETWORK_OR_ENDPOINT=LIMIT,...]]
        [--consumer-reject-list=[REJECT_LIST,...]] [--description=DESCRIPTION]
        [--[no-]enable-proxy-protocol]
        [--nat-ips-per-endpoint=NAT_IPS_PER_ENDPOINT]
        [--nat-subnets=NAT_SUBNETS,[NAT_SUBNETS,...]]
        [--nat-subnets-region=NAT_SUBNETS_REGION]
        [--propagated-connection-limit=PROPAGATED_CONNECTION_LIMIT]
        [--[no-]reconcile-connections] [--region=REGION]
        [--remove-obsolete-endpoint-accept-reject-entries]
        [--routing-mode=ROUTING_MODE] [--target-service=TARGET_SERVICE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute service-attachments create

```text
NAME
    gcloud alpha compute service-attachments create - create a Google Compute
        Engine service attachment

SYNOPSIS
    gcloud alpha compute service-attachments create NAME
        --nat-subnets=NAT_SUBNETS,[NAT_SUBNETS,...]
        (--producer-forwarding-rule=PRODUCER_FORWARDING_RULE
          | --target-service=TARGET_SERVICE)
        [--connection-preference=CONNECTION_PREFERENCE;
          default="ACCEPT_AUTOMATIC"]
        [--consumer-accept-list=[PROJECT_OR_NETWORK=LIMIT,...]]
        [--consumer-reject-list=[REJECT_LIST,...]] [--description=DESCRIPTION]
        [--domain-names=[DOMAIN_NAMES,...]] [--enable-proxy-protocol]
        [--nat-ips-per-endpoint=NAT_IPS_PER_ENDPOINT]
        [--nat-subnets-region=NAT_SUBNETS_REGION]
        [--propagated-connection-limit=PROPAGATED_CONNECTION_LIMIT]
        [--reconcile-connections] [--region=REGION]
        [--routing-mode=ROUTING_MODE]
        [--global-producer-forwarding-rule
          | --producer-forwarding-rule-region=PRODUCER_FORWARDING_RULE_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute service-attachments delete

```text
NAME
    gcloud alpha compute service-attachments delete - delete one or more Google
        Compute Engine service attachments

SYNOPSIS
    gcloud alpha compute service-attachments delete NAME [NAME ...]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute service-attachments describe

```text
NAME
    gcloud alpha compute service-attachments describe - display details about a
        Google Compute Engine service attachment

SYNOPSIS
    gcloud alpha compute service-attachments describe NAME [--region=REGION]
        [--show-nat-ips] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute service-attachments list

```text
NAME
    gcloud alpha compute service-attachments list - list Google Compute Engine
        service attachments

SYNOPSIS
    gcloud alpha compute service-attachments list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute service-attachments set-iam-policy

```text
NAME
    gcloud alpha compute service-attachments set-iam-policy - set the IAM
        policy for a Compute Engine service attachment

SYNOPSIS
    gcloud alpha compute service-attachments set-iam-policy
        (SERVICE_ATTACHMENT : --region=REGION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute service-attachments test-iam-permissions

```text
NAME
    gcloud alpha compute service-attachments test-iam-permissions - test IAM
        permissions for a Compute Engine service attachment

SYNOPSIS
    gcloud alpha compute service-attachments test-iam-permissions
        (SERVICE_ATTACHMENT : --region=REGION) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute service-attachments update

```text
NAME
    gcloud alpha compute service-attachments update - update a Google Compute
        Engine service attachment

SYNOPSIS
    gcloud alpha compute service-attachments update NAME
        [--connection-preference=CONNECTION_PREFERENCE]
        [--consumer-accept-list=[PROJECT_OR_NETWORK_OR_ENDPOINT=LIMIT,...]]
        [--consumer-reject-list=[REJECT_LIST,...]] [--description=DESCRIPTION]
        [--[no-]enable-proxy-protocol]
        [--nat-ips-per-endpoint=NAT_IPS_PER_ENDPOINT]
        [--nat-subnets=NAT_SUBNETS,[NAT_SUBNETS,...]]
        [--nat-subnets-region=NAT_SUBNETS_REGION]
        [--propagated-connection-limit=PROPAGATED_CONNECTION_LIMIT]
        [--[no-]reconcile-connections] [--region=REGION]
        [--remove-obsolete-endpoint-accept-reject-entries]
        [--routing-mode=ROUTING_MODE] [--target-service=TARGET_SERVICE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute service-attachments create` | `NAME` | POSITIONAL ARGUMENTS | Name of the service attachment to create. |
| `gcloud compute service-attachments create` | `--nat-subnets=NAT_SUBNETS,[NAT_SUBNETS,...]` | REQUIRED FLAGS | The subnetworks provided by service producer to use for NAT |
| `gcloud compute service-attachments create` | `--producer-forwarding-rule=PRODUCER_FORWARDING_RULE` | REQUIRED FLAGS | Name or URI of the target internal forwarding rule that receives forwarded Private Service Connect traffic. |
| `gcloud compute service-attachments create` | `--target-service=TARGET_SERVICE` | REQUIRED FLAGS | URL of the target service that receives forwarded traffic. |
| `gcloud compute service-attachments create` | `--connection-preference=CONNECTION_PREFERENCE` | OPTIONAL FLAGS | This defines the service attachment's connection preference. Default: "ACCEPT\_AUTOMATIC". |
| `gcloud compute service-attachments create` | `--consumer-accept-list=[PROJECT_OR_NETWORK=LIMIT,...]` | OPTIONAL FLAGS | Specifies which consumer projects or networks are allowed to connect to the service attachment. |
| `gcloud compute service-attachments create` | `--consumer-reject-list=[REJECT_LIST,...]` | OPTIONAL FLAGS | Specifies a comma-separated list of projects/networks/endpoints that are not allowed to connect to this service attachment. |
| `gcloud compute service-attachments create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the service attachment. |
| `gcloud compute service-attachments create` | `--domain-names=[DOMAIN_NAMES,...]` | OPTIONAL FLAGS | Specifies a comma separated list of DNS domain names that are used during DNS integration on PSC connected endpoints. |
| `gcloud compute service-attachments create` | `--enable-proxy-protocol` | OPTIONAL FLAGS | If True, then enable the proxy protocol which is for supplying client TCP/IP address data in TCP connections that traverse proxies on their way to destination servers. |
| `gcloud compute service-attachments create` | `--nat-ips-per-endpoint=NAT_IPS_PER_ENDPOINT` | OPTIONAL FLAGS | The number of NAT IP addresses to be allocated per connected endpoint. |
| `gcloud compute service-attachments create` | `--nat-subnets-region=NAT_SUBNETS_REGION` | OPTIONAL FLAGS | Region of the subnetworks to operate on. |
| `gcloud compute service-attachments create` | `--propagated-connection-limit=PROPAGATED_CONNECTION_LIMIT` | OPTIONAL FLAGS | The maximum number of propagated Private Service Connect connections that can be established to this service attachment from the following resources |
| `gcloud compute service-attachments create` | `--reconcile-connections` | OPTIONAL FLAGS | Determines whether to apply changes to consumer accept or reject lists to existing connections or only to new connections. |
| `gcloud compute service-attachments create` | `--region=REGION` | OPTIONAL FLAGS | Region of the service attachment to create. |
| `gcloud compute service-attachments create` | `--global-producer-forwarding-rule` | OPTIONAL FLAGS | If set, the target forwarding rule specified by --producer-forwarding-rule is global rather than regional. |
| `gcloud compute service-attachments create` | `--producer-forwarding-rule-region=PRODUCER_FORWARDING_RULE_REGION` | OPTIONAL FLAGS | Region of the forwarding rule to operate on. |
| `gcloud compute service-attachments delete` | `NAME [NAME ...]` | POSITIONAL ARGUMENTS | Names of the service attachments to delete. |
| `gcloud compute service-attachments delete` | `--region=REGION` | FLAGS | Region of the service attachments to delete. |
| `gcloud compute service-attachments describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the service attachment to describe. |
| `gcloud compute service-attachments describe` | `--region=REGION` | FLAGS | Region of the service attachment to describe. |
| `gcloud compute service-attachments describe` | `--show-nat-ips` | FLAGS | Determines whether to include the NAT IPs of connected endpoints in the service attachment output. |
| `gcloud compute service-attachments list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute service-attachments list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute service-attachments list` | `--regions=REGION,[REGION,...]` | FLAGS | If provided, only resources from the given regions are queried. |
| `gcloud compute service-attachments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute service-attachments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute service-attachments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute service-attachments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute service-attachments list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute service-attachments set-iam-policy` | `SERVICE_ATTACHMENT` | POSITIONAL ARGUMENTS | ID of the service attachment or fully qualified identifier for the service attachment. |
| `gcloud compute service-attachments set-iam-policy` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud compute service-attachments set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud compute service-attachments update` | `NAME` | POSITIONAL ARGUMENTS | Name of the service attachment to update. |
| `gcloud compute service-attachments update` | `--connection-preference=CONNECTION_PREFERENCE` | FLAGS | This defines the service attachment's connection preference. |
| `gcloud compute service-attachments update` | `--consumer-accept-list=[PROJECT_OR_NETWORK_OR_ENDPOINT=LIMIT,...]` | FLAGS | Specifies which consumer projects/networks/endpoints are allowed to connect to the service attachment. |
| `gcloud compute service-attachments update` | `--consumer-reject-list=[REJECT_LIST,...]` | FLAGS | Specifies a comma-separated list of projects/networks/endpoints that are not allowed to connect to this service attachment. |
| `gcloud compute service-attachments update` | `--description=DESCRIPTION` | FLAGS | An optional, textual description for the service attachment. |
| `gcloud compute service-attachments update` | `--[no-]enable-proxy-protocol` | FLAGS | If True, then enable the proxy protocol which is for supplying client TCP/IP address data in TCP connections that traverse proxies on their way to destination servers. |
| `gcloud compute service-attachments update` | `--nat-ips-per-endpoint=NAT_IPS_PER_ENDPOINT` | FLAGS | The number of NAT IP addresses to be allocated per connected endpoint. |
| `gcloud compute service-attachments update` | `--nat-subnets=NAT_SUBNETS,[NAT_SUBNETS,...]` | FLAGS | The subnetworks provided by service producer to use for NAT |
| `gcloud compute service-attachments update` | `--nat-subnets-region=NAT_SUBNETS_REGION` | FLAGS | Region of the subnetworks to operate on. |
| `gcloud compute service-attachments update` | `--propagated-connection-limit=PROPAGATED_CONNECTION_LIMIT` | FLAGS | The maximum number of propagated Private Service Connect connections that can be established to this service attachment from the following resources |
| `gcloud compute service-attachments update` | `--[no-]reconcile-connections` | FLAGS | Determines whether to apply changes to consumer accept or reject lists to existing connections or only to new connections. |
| `gcloud compute service-attachments update` | `--region=REGION` | FLAGS | Region of the service attachment to update. |
| `gcloud compute service-attachments update` | `--remove-obsolete-endpoint-accept-reject-entries` | FLAGS | If set to true, this flag cleans up the service attachment's consumer accept and reject lists by removing entries for Private Service Connect endpoints that are no longer connected. |
| `gcloud compute service-attachments update` | `--target-service=TARGET_SERVICE` | FLAGS | URL of the target service that receives forwarded traffic. |
| `gcloud beta compute service-attachments test-iam-permissions` | `SERVICE_ATTACHMENT` | POSITIONAL ARGUMENTS | ID of the service attachment or fully qualified identifier for the service attachment. |
| `gcloud beta compute service-attachments test-iam-permissions` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud beta compute service-attachments test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | Permissions to be tested. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. This command group has no `get-iam-policy` command in any release track, so no read-only example replaces the removed one.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute service-attachments list NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute service-attachments list --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected and Removed lines above).
- Note on the second `update` example (the help text above keeps it): it passes accept and reject lists together with `ACCEPT_AUTOMATIC`. With that preference "the service attachment automatically accepts all inbound connection requests from any consumer", and the guide says to set the lists to empty when you change to it (https://docs.cloud.google.com/vpc/docs/manage-private-service-connect-services). To limit the consumers, use `ACCEPT_MANUAL` with the lists.
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/service-attachments (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
