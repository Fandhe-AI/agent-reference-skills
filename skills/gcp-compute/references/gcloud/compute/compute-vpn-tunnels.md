---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/vpn-tunnels
---

# gcloud compute vpn-tunnels

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute vpn-tunnels create

```text
NAME
    gcloud compute vpn-tunnels create - create a VPN tunnel

SYNOPSIS
    gcloud compute vpn-tunnels create NAME --shared-secret=SHARED_SECRET
        (--peer-address=PEER_ADDRESS
          | --peer-external-gateway=PEER_EXTERNAL_GATEWAY
          | --peer-gcp-gateway=PEER_GCP_GATEWAY
          | --peer-gcp-gateway-region=PEER_GCP_GATEWAY_REGION)
        (--target-vpn-gateway=TARGET_VPN_GATEWAY
          | --target-vpn-gateway-region=TARGET_VPN_GATEWAY_REGION
          | --vpn-gateway=VPN_GATEWAY
          | --vpn-gateway-region=VPN_GATEWAY_REGION)
        [--description=DESCRIPTION] [--ike-version=IKE_VERSION]
        [--interface=INTERFACE] [--local-traffic-selector=CIDR,[CIDR,...]]
        [--peer-external-gateway-interface=PEER_EXTERNAL_GATEWAY_INTERFACE]
        [--phase1-dh=GROUPS,[GROUPS,...]]
        [--phase1-encryption=ALGORITHMS,[ALGORITHMS,...]]
        [--phase1-integrity=ALGORITHMS,[ALGORITHMS,...]]
        [--phase1-prf=PSEUDORANDOM FUNCTIONS,[...]]
        [--phase2-encryption=ALGORITHMS,[ALGORITHMS,...]]
        [--phase2-integrity=ALGORITHMS,[ALGORITHMS,...]]
        [--phase2-pfs=ALGORITHMS,[ALGORITHMS,...]] [--region=REGION]
        [--remote-traffic-selector=CIDR,[CIDR,...]]
        [--resource-manager-tags=[KEY=VALUE,...]] [--router=ROUTER]
        [--router-region=ROUTER_REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute vpn-tunnels create is used to create a Classic VPN tunnel
    between a target VPN gateway in Google Cloud Platform and a peer address;
    or create Highly Available VPN tunnel between HA VPN gateway and another HA
    VPN gateway, or Highly Available VPN tunnel between HA VPN gateway and an
    external VPN gateway.

POSITIONAL ARGUMENTS
     NAME
        Name of the VPN Tunnel to create.

REQUIRED FLAGS
     --shared-secret=SHARED_SECRET
        Shared secret consisting of printable characters. Valid arguments match
        the regular expression [ -~]+

     Exactly one of these must be specified:

       --peer-address=PEER_ADDRESS
          Valid IPV4 address representing the remote tunnel endpoint, the peer
          address must be specified when creating Classic VPN tunnels from
          Classic Target VPN gateway

       --peer-external-gateway=PEER_EXTERNAL_GATEWAY
          Peer side external VPN gateway representing the remote tunnel
          endpoint, this flag is used when creating HA VPN tunnels from Google
          Cloud to your external VPN gateway.Either --peer-external-gateway or
          --peer-gcp-gateway must be specified when creating VPN tunnels from
          High Available VPN gateway.

       --peer-gcp-gateway=PEER_GCP_GATEWAY
          Reference to the peer side Highly Available VPN gateway.

       --peer-gcp-gateway-region=PEER_GCP_GATEWAY_REGION
          Region of the VPN Gateway to operate on. Should be the same as
          region, if not specified, it will be automatically set. Overrides the
          default compute/region property value for this command invocation.

     Exactly one of these must be specified:

       --target-vpn-gateway=TARGET_VPN_GATEWAY
          A reference to a Cloud VPN Classic Target VPN Gateway.

       --target-vpn-gateway-region=TARGET_VPN_GATEWAY_REGION
          Region of the Target VPN Gateway to operate on. Should be the same as
          region, if not specified, it will be automatically set. Overrides the
          default compute/region property value for this command invocation.

       --vpn-gateway=VPN_GATEWAY
          Name or URI of the Highly Available (HA) VPN gateway to which the VPN
          tunnel is attached. Required when configuring HA VPN tunnels and
          mutually exclusive with --target-vpn-gateway.

       --vpn-gateway-region=VPN_GATEWAY_REGION
          Region of the VPN Gateway to operate on. Should be the same as
          region, if not specified, it will be automatically set. Overrides the
          default compute/region property value for this command invocation.

OPTIONAL FLAGS
     --description=DESCRIPTION
        An optional, textual description for the VPN tunnel.

     --ike-version=IKE_VERSION
        Internet Key Exchange protocol version number. Default is 2.
        IKE_VERSION must be one of: 1, 2.

     --interface=INTERFACE
        Numeric interface ID of the VPN gateway with which this VPN tunnel is
        associated. This flag is required if the tunnel is being attached to a
        Highly Available VPN gateway. This option is only available for use
        with Highly Available VPN gateway and must be omitted if the tunnel is
        going to be connected to a Classic VPN gateway. INTERFACE must be one
        of: 0, 1.

     --local-traffic-selector=CIDR,[CIDR,...]
        Traffic selector is an agreement between IKE peers to permit traffic
        through a tunnel if the traffic matches a specified pair of local and
        remote addresses.

        --local-traffic-selector allows to configure the local addresses that
        are permitted. The value should be a comma separated list of CIDR
        formatted strings. Example: 192.168.0.0/16,10.0.0.0/24.

        Local traffic selector must be specified only for VPN tunnels that do
        not use dynamic routing with a Cloud Router. Omit this flag when
        creating a tunnel using dynamic routing, including a tunnel for a
        Highly Available VPN gateway.

     --peer-external-gateway-interface=PEER_EXTERNAL_GATEWAY_INTERFACE
        Interface ID of the external VPN gateway to which this VPN tunnel is
        connected to. This flag is required if the tunnel is being created from
        a Highly Available VPN gateway to an External Vpn Gateway.
        PEER_EXTERNAL_GATEWAY_INTERFACE must be one of: 0, 1, 2, 3.

     --phase1-dh=GROUPS,[GROUPS,...]
        Comma-separated list of Diffie-Hellman (DH) group identifiers to use
        during Internet Key Exchange (IKE) Phase 1 key exchange for the VPN
        tunnel (for example, Group-14,Group-19).

     --phase1-encryption=ALGORITHMS,[ALGORITHMS,...]
        Comma-separated list of Phase 1 encryption algorithms for the Internet
        Key Exchange (IKE) negotiation of the VPN tunnel (for example,
        AES-GCM-16-128,AES-CBC-128).

     --phase1-integrity=ALGORITHMS,[ALGORITHMS,...]
        Comma-separated list of Internet Key Exchange (IKE) Phase 1 integrity
        algorithms used to authenticate messages for the VPN tunnel (for
        example, HMAC-SHA2-256-128,HMAC-SHA2-384-192).

     --phase1-prf=PSEUDORANDOM FUNCTIONS,[...]
        Comma-separated list of Phase 1 pseudorandom function (PRF) algorithms
        used during Internet Key Exchange (IKE) negotiation to generate keying
        material (for example, PRF-HMAC-SHA2-256,PRF-HMAC-SHA2-384).

     --phase2-encryption=ALGORITHMS,[ALGORITHMS,...]
        Comma-separated list of Phase 2 (IPsec) encryption algorithms used to
        secure the data plane of the VPN tunnel (for example,
        AES-GCM-16-256,AES-CBC-256).

     --phase2-integrity=ALGORITHMS,[ALGORITHMS,...]
        Comma-separated list of Phase 2 (IPsec) integrity algorithms used
        during IPsec Security Association (SA) negotiation for the VPN tunnel
        (for example, HMAC-SHA2-256-128,HMAC-SHA1-96).

     --phase2-pfs=ALGORITHMS,[ALGORITHMS,...]
        Comma-separated list of Phase 2 Perfect Forward Secrecy (PFS)
        Diffie-Hellman group identifiers used during Internet Key Exchange
        (IKE) negotiation for the VPN tunnel (for example, Group-14,Group-5).

     --region=REGION
        Region of the VPN Tunnel to create. If not specified, you might be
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

     --remote-traffic-selector=CIDR,[CIDR,...]
        Traffic selector is an agreement between IKE peers to permit traffic
        through a tunnel if the traffic matches a specified pair of local and
        remote addresses.

        --remote-traffic-selector allows to configure the remote addresses that
        are permitted. The value should be a comma separated list of CIDR
        formatted strings. Example: 192.168.0.0/16,10.0.0.0/24.

        Remote traffic selector must be specified for VPN tunnels that do not
        use dynamic routing with a Cloud Router. Omit this flag when creating a
        tunnel using dynamic routing, including a tunnel for a Highly Available
        VPN gateway.

     --resource-manager-tags=[KEY=VALUE,...]
        A comma-separated list of Resource Manager tags to apply to the VPN
        tunnel.

     --router=ROUTER
        Name or URI of the Cloud Router to use for dynamic BGP routing over the
        VPN tunnel. Must exist in the same region and VPC network as the VPN
        gateway.

     --router-region=ROUTER_REGION
        Region of the router to operate on. If not specified, you might be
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

        $ gcloud alpha compute vpn-tunnels create

        $ gcloud beta compute vpn-tunnels create
```

### gcloud compute vpn-tunnels delete

```text
NAME
    gcloud compute vpn-tunnels delete - delete VPN tunnels

SYNOPSIS
    gcloud compute vpn-tunnels delete NAME [NAME ...] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute vpn-tunnels delete deletes one or more Compute Engine VPN
    tunnels.

POSITIONAL ARGUMENTS
     NAME [NAME ...]
        Names of the VPN Tunnels to delete.

FLAGS
     --region=REGION
        Region of the VPN Tunnels to delete. If not specified, you might be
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

        $ gcloud alpha compute vpn-tunnels delete

        $ gcloud beta compute vpn-tunnels delete
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute vpn-tunnels delete NAME_ID
```

### gcloud compute vpn-tunnels describe

```text
NAME
    gcloud compute vpn-tunnels describe - describe a Compute Engine VPN tunnel

SYNOPSIS
    gcloud compute vpn-tunnels describe NAME [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute vpn-tunnels describe displays all data associated with a
    Compute Engine VPN tunnel in a project.

POSITIONAL ARGUMENTS
     NAME
        Name of the VPN Tunnel to describe.

FLAGS
     --region=REGION
        Region of the VPN Tunnel to describe. If not specified, you might be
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

        $ gcloud alpha compute vpn-tunnels describe

        $ gcloud beta compute vpn-tunnels describe
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud compute vpn-tunnels describe NAME_ID
```

### gcloud compute vpn-tunnels list

```text
NAME
    gcloud compute vpn-tunnels list - list Google Compute Engine VPN tunnels

SYNOPSIS
    gcloud compute vpn-tunnels list [NAME ...] [--regexp=REGEXP, -r REGEXP]
        [--regions=REGION,[REGION,...]] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute vpn-tunnels list displays all Google Compute Engine VPN
    tunnels in a project.

    By default, VPN tunnels from all regions are listed. The results can be
    narrowed down using a filter: --filter="region:( REGION ... )".

EXAMPLES
    To list all VPN tunnels in a project in table form, run:

        $ gcloud compute vpn-tunnels list

    To list the URIs of all VPN tunnels in a project, run:

        $ gcloud compute vpn-tunnels list --uri

    To list all VPN tunnels in the us-central1 and europe-west1 regions, run:

        $ gcloud compute vpn-tunnels list \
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

        $ gcloud alpha compute vpn-tunnels list

        $ gcloud beta compute vpn-tunnels list
```

### gcloud beta compute vpn-tunnels create

```text
NAME
    gcloud beta compute vpn-tunnels create - create a VPN tunnel

SYNOPSIS
    gcloud beta compute vpn-tunnels create NAME --shared-secret=SHARED_SECRET
        (--peer-address=PEER_ADDRESS
          | --peer-external-gateway=PEER_EXTERNAL_GATEWAY
          | --peer-gcp-gateway=PEER_GCP_GATEWAY
          | --peer-gcp-gateway-region=PEER_GCP_GATEWAY_REGION)
        (--target-vpn-gateway=TARGET_VPN_GATEWAY
          | --target-vpn-gateway-region=TARGET_VPN_GATEWAY_REGION
          | --vpn-gateway=VPN_GATEWAY
          | --vpn-gateway-region=VPN_GATEWAY_REGION)
        [--capacity-tier=CAPACITY_TIER] [--description=DESCRIPTION]
        [--ike-version=IKE_VERSION] [--interface=INTERFACE]
        [--local-traffic-selector=CIDR,[CIDR,...]]
        [--peer-external-gateway-interface=PEER_EXTERNAL_GATEWAY_INTERFACE]
        [--phase1-dh=GROUPS,[GROUPS,...]]
        [--phase1-encryption=ALGORITHMS,[ALGORITHMS,...]]
        [--phase1-integrity=ALGORITHMS,[ALGORITHMS,...]]
        [--phase1-prf=PSEUDORANDOM FUNCTIONS,[...]]
        [--phase2-encryption=ALGORITHMS,[ALGORITHMS,...]]
        [--phase2-integrity=ALGORITHMS,[ALGORITHMS,...]]
        [--phase2-pfs=ALGORITHMS,[ALGORITHMS,...]] [--region=REGION]
        [--remote-traffic-selector=CIDR,[CIDR,...]]
        [--resource-manager-tags=[KEY=VALUE,...]] [--router=ROUTER]
        [--router-region=ROUTER_REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute vpn-tunnels delete

```text
NAME
    gcloud beta compute vpn-tunnels delete - delete VPN tunnels

SYNOPSIS
    gcloud beta compute vpn-tunnels delete NAME [NAME ...] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute vpn-tunnels describe

```text
NAME
    gcloud beta compute vpn-tunnels describe - describe a Compute Engine VPN
        tunnel

SYNOPSIS
    gcloud beta compute vpn-tunnels describe NAME [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute vpn-tunnels list

```text
NAME
    gcloud beta compute vpn-tunnels list - list Google Compute Engine VPN
        tunnels

SYNOPSIS
    gcloud beta compute vpn-tunnels list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute vpn-tunnels update

```text
NAME
    gcloud beta compute vpn-tunnels update - update a Compute Engine VPN tunnel

SYNOPSIS
    gcloud beta compute vpn-tunnels update NAME [--region=REGION]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute vpn-tunnels config export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder, and adds `--region=REGION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute vpn-tunnels config export - export the configuration
        for a Compute Engine vpn tunnel

SYNOPSIS
    gcloud alpha compute vpn-tunnels config export
        ([VPN_TUNNEL : --region=REGION] --all) [--path=PATH; default="-"]
        [--resource-format=RESOURCE_FORMAT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a vpn tunnel, run:

        $ gcloud alpha compute vpn-tunnels config export my-vpn-tunnel \
            --project=PROJECT_ID \
            --region=REGION

    To export the configuration for a vpn tunnel to a file, run:

        $ gcloud alpha compute vpn-tunnels config export my-vpn-tunnel \
            --path=/path/to/dir/ \
            --project=PROJECT_ID \
            --region=REGION

    To export the configuration for a vpn tunnel in Terraform HCL format, run:

        $ gcloud alpha compute vpn-tunnels config export my-vpn-tunnel \
            --resource-format=terraform \
            --project=PROJECT_ID \
            --region=REGION

    To export the configurations for all vpn tunnels within a project, run:

        $ gcloud alpha compute vpn-tunnels config export --all \
            --project=PROJECT_ID
```

### gcloud alpha compute vpn-tunnels create

```text
NAME
    gcloud alpha compute vpn-tunnels create - create a VPN tunnel

SYNOPSIS
    gcloud alpha compute vpn-tunnels create NAME --shared-secret=SHARED_SECRET
        (--peer-address=PEER_ADDRESS
          | --peer-external-gateway=PEER_EXTERNAL_GATEWAY
          | --peer-gcp-gateway=PEER_GCP_GATEWAY
          | --peer-gcp-gateway-region=PEER_GCP_GATEWAY_REGION)
        (--target-vpn-gateway=TARGET_VPN_GATEWAY
          | --target-vpn-gateway-region=TARGET_VPN_GATEWAY_REGION
          | --vpn-gateway=VPN_GATEWAY
          | --vpn-gateway-region=VPN_GATEWAY_REGION)
        [--capacity-tier=CAPACITY_TIER] [--description=DESCRIPTION]
        [--ike-version=IKE_VERSION] [--interface=INTERFACE]
        [--local-traffic-selector=CIDR,[CIDR,...]]
        [--peer-external-gateway-interface=PEER_EXTERNAL_GATEWAY_INTERFACE]
        [--phase1-dh=GROUPS,[GROUPS,...]]
        [--phase1-encryption=ALGORITHMS,[ALGORITHMS,...]]
        [--phase1-integrity=ALGORITHMS,[ALGORITHMS,...]]
        [--phase1-prf=PSEUDORANDOM FUNCTIONS,[...]]
        [--phase2-encryption=ALGORITHMS,[ALGORITHMS,...]]
        [--phase2-integrity=ALGORITHMS,[ALGORITHMS,...]]
        [--phase2-pfs=ALGORITHMS,[ALGORITHMS,...]]
        [--pqc-phase1-key-exchanges=[KEY_EXCHANGES;...]]
        [--pqc-phase1-mode=PQC_PHASE1_MODE]
        [--pqc-phase2-key-exchanges=[KEY_EXCHANGES;...]]
        [--pqc-phase2-mode=PQC_PHASE2_MODE] [--region=REGION]
        [--remote-traffic-selector=CIDR,[CIDR,...]]
        [--resource-manager-tags=[KEY=VALUE,...]] [--router=ROUTER]
        [--router-region=ROUTER_REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute vpn-tunnels delete

```text
NAME
    gcloud alpha compute vpn-tunnels delete - delete VPN tunnels

SYNOPSIS
    gcloud alpha compute vpn-tunnels delete NAME [NAME ...] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute vpn-tunnels describe

```text
NAME
    gcloud alpha compute vpn-tunnels describe - describe a Compute Engine VPN
        tunnel

SYNOPSIS
    gcloud alpha compute vpn-tunnels describe NAME [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute vpn-tunnels list

```text
NAME
    gcloud alpha compute vpn-tunnels list - list Google Compute Engine VPN
        tunnels

SYNOPSIS
    gcloud alpha compute vpn-tunnels list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute vpn-tunnels test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute vpn-tunnels test-iam-permissions - test IAM
        permissions for a Compute Engine VPN tunnel

SYNOPSIS
    gcloud alpha compute vpn-tunnels test-iam-permissions
        (VPN_TUNNEL : --region=REGION) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To test if the caller has compute.vpnTunnels.get permission on a VPN
    tunnel, run:

        $ gcloud alpha compute vpn-tunnels test-iam-permissions \
            my-vpn-tunnel --region=`_REGION_` \
            --permissions=compute.vpnTunnels.get \
            --project=PROJECT_ID
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud alpha compute vpn-tunnels test-iam-permissions my-vpn-tunnel \
    --region=REGION \
    --permissions=compute.vpnTunnels.get \
    --project=PROJECT_ID
```

### gcloud alpha compute vpn-tunnels update

```text
NAME
    gcloud alpha compute vpn-tunnels update - update a Compute Engine VPN
        tunnel

SYNOPSIS
    gcloud alpha compute vpn-tunnels update NAME [--region=REGION]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute vpn-tunnels create` | `NAME` | POSITIONAL ARGUMENTS | Name of the VPN Tunnel to create. |
| `gcloud compute vpn-tunnels create` | `--shared-secret=SHARED_SECRET` | REQUIRED FLAGS | Shared secret consisting of printable characters. |
| `gcloud compute vpn-tunnels create` | `--peer-address=PEER_ADDRESS` | REQUIRED FLAGS | Valid IPV4 address representing the remote tunnel endpoint, the peer address must be specified when creating Classic VPN tunnels from Classic Target VPN gateway |
| `gcloud compute vpn-tunnels create` | `--peer-external-gateway=PEER_EXTERNAL_GATEWAY` | REQUIRED FLAGS | Peer side external VPN gateway representing the remote tunnel endpoint, this flag is used when creating HA VPN tunnels from Google Cloud to your external VPN gateway.Either --peer-external-gateway or --peer-gcp-gateway must be specified when creating VPN tunnels from High Available VPN gateway. |
| `gcloud compute vpn-tunnels create` | `--peer-gcp-gateway=PEER_GCP_GATEWAY` | REQUIRED FLAGS | Reference to the peer side Highly Available VPN gateway. |
| `gcloud compute vpn-tunnels create` | `--peer-gcp-gateway-region=PEER_GCP_GATEWAY_REGION` | REQUIRED FLAGS | Region of the VPN Gateway to operate on. |
| `gcloud compute vpn-tunnels create` | `--target-vpn-gateway=TARGET_VPN_GATEWAY` | REQUIRED FLAGS | A reference to a Cloud VPN Classic Target VPN Gateway. |
| `gcloud compute vpn-tunnels create` | `--target-vpn-gateway-region=TARGET_VPN_GATEWAY_REGION` | REQUIRED FLAGS | Region of the Target VPN Gateway to operate on. |
| `gcloud compute vpn-tunnels create` | `--vpn-gateway=VPN_GATEWAY` | REQUIRED FLAGS | Name or URI of the Highly Available (HA) VPN gateway to which the VPN tunnel is attached. |
| `gcloud compute vpn-tunnels create` | `--vpn-gateway-region=VPN_GATEWAY_REGION` | REQUIRED FLAGS | Region of the VPN Gateway to operate on. |
| `gcloud compute vpn-tunnels create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the VPN tunnel. |
| `gcloud compute vpn-tunnels create` | `--ike-version=IKE_VERSION` | OPTIONAL FLAGS | Internet Key Exchange protocol version number. |
| `gcloud compute vpn-tunnels create` | `--interface=INTERFACE` | OPTIONAL FLAGS | Numeric interface ID of the VPN gateway with which this VPN tunnel is associated. |
| `gcloud compute vpn-tunnels create` | `--local-traffic-selector=CIDR,[CIDR,...]` | OPTIONAL FLAGS | Traffic selector is an agreement between IKE peers to permit traffic through a tunnel if the traffic matches a specified pair of local and remote addresses. |
| `gcloud compute vpn-tunnels create` | `--peer-external-gateway-interface=PEER_EXTERNAL_GATEWAY_INTERFACE` | OPTIONAL FLAGS | Interface ID of the external VPN gateway to which this VPN tunnel is connected to. |
| `gcloud compute vpn-tunnels create` | `--phase1-dh=GROUPS,[GROUPS,...]` | OPTIONAL FLAGS | Comma-separated list of Diffie-Hellman (DH) group identifiers to use during Internet Key Exchange (IKE) Phase 1 key exchange for the VPN tunnel (for example, Group-14,Group-19). |
| `gcloud compute vpn-tunnels create` | `--phase1-encryption=ALGORITHMS,[ALGORITHMS,...]` | OPTIONAL FLAGS | Comma-separated list of Phase 1 encryption algorithms for the Internet Key Exchange (IKE) negotiation of the VPN tunnel (for example, AES-GCM-16-128,AES-CBC-128). |
| `gcloud compute vpn-tunnels create` | `--phase1-integrity=ALGORITHMS,[ALGORITHMS,...]` | OPTIONAL FLAGS | Comma-separated list of Internet Key Exchange (IKE) Phase 1 integrity algorithms used to authenticate messages for the VPN tunnel (for example, HMAC-SHA2-256-128,HMAC-SHA2-384-192). |
| `gcloud compute vpn-tunnels create` | `--phase1-prf=PSEUDORANDOM FUNCTIONS,[...]` | OPTIONAL FLAGS | Comma-separated list of Phase 1 pseudorandom function (PRF) algorithms used during Internet Key Exchange (IKE) negotiation to generate keying material (for example, PRF-HMAC-SHA2-256,PRF-HMAC-SHA2-384). |
| `gcloud compute vpn-tunnels create` | `--phase2-encryption=ALGORITHMS,[ALGORITHMS,...]` | OPTIONAL FLAGS | Comma-separated list of Phase 2 (IPsec) encryption algorithms used to secure the data plane of the VPN tunnel (for example, AES-GCM-16-256,AES-CBC-256). |
| `gcloud compute vpn-tunnels create` | `--phase2-integrity=ALGORITHMS,[ALGORITHMS,...]` | OPTIONAL FLAGS | Comma-separated list of Phase 2 (IPsec) integrity algorithms used during IPsec Security Association (SA) negotiation for the VPN tunnel (for example, HMAC-SHA2-256-128,HMAC-SHA1-96). |
| `gcloud compute vpn-tunnels create` | `--phase2-pfs=ALGORITHMS,[ALGORITHMS,...]` | OPTIONAL FLAGS | Comma-separated list of Phase 2 Perfect Forward Secrecy (PFS) Diffie-Hellman group identifiers used during Internet Key Exchange (IKE) negotiation for the VPN tunnel (for example, Group-14,Group-5). |
| `gcloud compute vpn-tunnels create` | `--region=REGION` | OPTIONAL FLAGS | Region of the VPN Tunnel to create. |
| `gcloud compute vpn-tunnels create` | `--remote-traffic-selector=CIDR,[CIDR,...]` | OPTIONAL FLAGS | Traffic selector is an agreement between IKE peers to permit traffic through a tunnel if the traffic matches a specified pair of local and remote addresses. |
| `gcloud compute vpn-tunnels create` | `--resource-manager-tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | A comma-separated list of Resource Manager tags to apply to the VPN tunnel. |
| `gcloud compute vpn-tunnels create` | `--router=ROUTER` | OPTIONAL FLAGS | Name or URI of the Cloud Router to use for dynamic BGP routing over the VPN tunnel. |
| `gcloud compute vpn-tunnels create` | `--router-region=ROUTER_REGION` | OPTIONAL FLAGS | Region of the router to operate on. |
| `gcloud compute vpn-tunnels delete` | `NAME [NAME ...]` | POSITIONAL ARGUMENTS | Names of the VPN Tunnels to delete. |
| `gcloud compute vpn-tunnels delete` | `--region=REGION` | FLAGS | Region of the VPN Tunnels to delete. |
| `gcloud compute vpn-tunnels describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the VPN Tunnel to describe. |
| `gcloud compute vpn-tunnels describe` | `--region=REGION` | FLAGS | Region of the VPN Tunnel to describe. |
| `gcloud compute vpn-tunnels list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute vpn-tunnels list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute vpn-tunnels list` | `--regions=REGION,[REGION,...]` | FLAGS | If provided, only resources from the given regions are queried. |
| `gcloud compute vpn-tunnels list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute vpn-tunnels list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute vpn-tunnels list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute vpn-tunnels list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute vpn-tunnels list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta compute vpn-tunnels update` | `NAME` | POSITIONAL ARGUMENTS | Name of the VPN Tunnel to update. |
| `gcloud beta compute vpn-tunnels update` | `--region=REGION` | FLAGS | Region of the VPN Tunnel to update. |
| `gcloud beta compute vpn-tunnels update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud beta compute vpn-tunnels update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud beta compute vpn-tunnels update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud alpha compute vpn-tunnels config export` | `VPN_TUNNEL` | POSITIONAL ARGUMENTS | ID of the VPN tunnel or fully qualified identifier for the VPN tunnel. |
| `gcloud alpha compute vpn-tunnels config export` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud alpha compute vpn-tunnels config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha compute vpn-tunnels config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha compute vpn-tunnels config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |
| `gcloud alpha compute vpn-tunnels test-iam-permissions` | `VPN_TUNNEL` | POSITIONAL ARGUMENTS | ID of the VPN tunnel or fully qualified identifier for the VPN tunnel. |
| `gcloud alpha compute vpn-tunnels test-iam-permissions` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud alpha compute vpn-tunnels test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | Permissions to be tested. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute vpn-tunnels delete` / `gcloud compute vpn-tunnels describe` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute vpn-tunnels delete`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- No example (not in the official docs): the help of `gcloud beta compute vpn-tunnels update` has no EXAMPLES in any release track on this page, and its SYNOPSIS has no update flag that takes a single value to use as a placeholder, so this page adds no minimal example for it; see the SYNOPSIS and the flag descriptions above.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION`.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `test-iam-permissions` example writes the region as `` --region=`_REGION_` ``, which the shell runs as a command substitution; the runnable form writes the placeholder without backticks (`--region=REGION`).
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute vpn-tunnels list NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute vpn-tunnels list --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/vpn-tunnels (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
