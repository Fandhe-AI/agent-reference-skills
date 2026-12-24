---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/forwarding-rules/set-target
---

# gcloud compute forwarding-rules set-target

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute forwarding-rules set-target

Adapted (not in the official docs): in this help text, the example in the `--target-grpc-proxy` description names the target project and the target proxy with placeholders (`PROJECT_ID`, `TARGET_GRPC_PROXY`), uses `INTERNAL_SELF_MANAGED` and adds `--address=IP_ADDRESS` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute forwarding-rules set-target - modify a forwarding rule to
        direct network traffic to a new target

SYNOPSIS
    gcloud compute forwarding-rules set-target NAME
        (--backend-service=BACKEND_SERVICE
          | --target-grpc-proxy=TARGET_GRPC_PROXY
          | --target-http-proxy=TARGET_HTTP_PROXY
          | --target-https-proxy=TARGET_HTTPS_PROXY
          | --target-instance=TARGET_INSTANCE | --target-pool=TARGET_POOL
          | --target-ssl-proxy=TARGET_SSL_PROXY
          | --target-tcp-proxy=TARGET_TCP_PROXY
          | --target-vpn-gateway=TARGET_VPN_GATEWAY)
        [--load-balancing-scheme=LOAD_BALANCING_SCHEME; default="EXTERNAL"]
        [--network=NETWORK] [--subnet=SUBNET] [--subnet-region=SUBNET_REGION]
        [--target-instance-zone=TARGET_INSTANCE_ZONE]
        [--target-pool-region=TARGET_POOL_REGION]
        [--target-vpn-gateway-region=TARGET_VPN_GATEWAY_REGION]
        [--backend-service-region=BACKEND_SERVICE_REGION
          | --global-backend-service] [--global | --region=REGION]
        [--global-target-http-proxy
          | --target-http-proxy-region=TARGET_HTTP_PROXY_REGION]
        [--global-target-https-proxy
          | --target-https-proxy-region=TARGET_HTTPS_PROXY_REGION]
        [--global-target-tcp-proxy
          | --target-tcp-proxy-region=TARGET_TCP_PROXY_REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute forwarding-rules set-target is used to set a new target for
    a forwarding rule. A forwarding rule directs traffic that matches a
    destination IP address (and possibly a TCP or UDP port) to a forwarding
    target (load balancer, VPN gateway or VM instance).

    Forwarding rules can be either global or regional, specified with the
    --global or --region=REGION flags. For more information about the scope of
    a forwarding rule, refer to
    https://cloud.google.com/load-balancing/docs/forwarding-rule-concepts.

    Forwarding rules can be external, internal, internal managed, or internal
    self-managed, specified with the
    --load-balancing-scheme=[EXTERNAL|EXTERNAL_MANAGED|INTERNAL|INTERNAL_MANAGED|INTERNAL_SELF_MANAGED]
    flag. External forwarding rules are accessible from the internet, while
    internal forwarding rules are only accessible from within their VPC
    networks. You can specify a reserved static external or internal IP address
    with the --address=ADDRESS flag for the forwarding rule. Otherwise, if the
    flag is unspecified, an ephemeral IP address is automatically assigned
    (global IP addresses for global forwarding rules and regional IP addresses
    for regional forwarding rules); an internal forwarding rule is
    automatically assigned an ephemeral internal IP address from the subnet
    specified with the --subnet flag. You must provide an IP address for an
    internal self-managed forwarding rule.

    Different types of load balancers work at different layers of the OSI
    networking model (http://en.wikipedia.org/wiki/Network_layer). Layer 3/4
    targets include target pools, target SSL proxies, target TCP proxies, and
    backend services. Layer 7 targets include target HTTP proxies and target
    HTTPS proxies. For more information, refer to
    https://cloud.google.com/load-balancing/docs/forwarding-rule-concepts.

        When creating a forwarding rule, exactly one of  `_--target-instance_`,
        `_--target-pool_`, `_--target-http-proxy_`, `_--target-https-proxy_`,
        `_--target-grpc-proxy_`, `_--target-ssl-proxy_`,
        `_--target-tcp-proxy_` or `_--target-vpn-gateway_`
        must be specified.

POSITIONAL ARGUMENTS
     NAME
        Name of the forwarding rule to operate on.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --backend-service=BACKEND_SERVICE
          Name or fully-qualified URI of the target backend service that
          receives the routed traffic. The specified backend service must
          already exist and be configured with a compatible load balancing
          scheme. If a regional backend service is used, its region must
          exactly match the region of the forwarding rule.

       --target-grpc-proxy=TARGET_GRPC_PROXY
          Name or full URI of the target gRPC proxy resource that receives
          traffic routed by this forwarding rule. This value must be a string
          representing an already existing target gRPC proxy. It is used to
          distribute gRPC traffic through proxy-based load balancers (such as
          Cloud Service Mesh). When specifying this flag, the forwarding rule
          must be configured with a compatible load balancing scheme (such as
          INTERNAL_MANAGED or EXTERNAL_MANAGED) and must use the TCP IP
          protocol.

          Example: $ gcloud compute forwarding-rules create
          my-grpc-forwarding-rule --global --target-grpc-proxy=TARGET_GRPC_PROXY
          --load-balancing-scheme=INTERNAL_SELF_MANAGED --address=IP_ADDRESS
          --network=default --ports=8080 --project=PROJECT_ID

       --target-http-proxy=TARGET_HTTP_PROXY
          Target HTTP proxy that receives the traffic. For the acceptable
          ports, see Port specifications
          (https://cloud.google.com/load-balancing/docs/forwarding-rule-concepts#port_specifications).

       --target-https-proxy=TARGET_HTTPS_PROXY
          Target HTTPS proxy that receives the traffic. For the acceptable
          ports, see Port specifications
          (https://cloud.google.com/load-balancing/docs/forwarding-rule-concepts#port_specifications).

       --target-instance=TARGET_INSTANCE
          Name of the target instance that receives the traffic. The target
          instance must be in a zone in the forwarding rule's region. Global
          forwarding rules cannot direct traffic to target instances. If not
          specified and the compute/zone property isn't set, you might be
          prompted to select a zone (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/zone property:

              $ gcloud config set compute/zone ZONE

          A list of zones can be fetched by running:

              $ gcloud compute zones list

          To unset the property, run:

              $ gcloud config unset compute/zone

          Alternatively, the zone can be stored in the environment variable
          CLOUDSDK_COMPUTE_ZONE.

       --target-pool=TARGET_POOL
          Target pool that receives the traffic. The target pool must be in the
          same region as the forwarding rule. Global forwarding rules cannot
          direct traffic to target pools.

       --target-ssl-proxy=TARGET_SSL_PROXY
          Target SSL proxy that receives the traffic. For the acceptable ports,
          see Port specifications
          (https://cloud.google.com/load-balancing/docs/forwarding-rule-concepts#port_specifications).

       --target-tcp-proxy=TARGET_TCP_PROXY
          Target TCP proxy that receives the traffic. For the acceptable ports,
          see Port specifications
          (https://cloud.google.com/load-balancing/docs/forwarding-rule-concepts#port_specifications).

       --target-vpn-gateway=TARGET_VPN_GATEWAY
          Target VPN gateway (Cloud VPN Classic gateway) that receives
          forwarded traffic. Acceptable values for --ports flag are: 500, 4500.

OPTIONAL FLAGS
     --load-balancing-scheme=LOAD_BALANCING_SCHEME; default="EXTERNAL"
        (DEPRECATED) This defines the forwarding rule's load balancing scheme.

        The --load-balancing-scheme option is deprecated and will be removed in
        an upcoming release. If you're currently using this argument, you
        should remove it from your workflows. LOAD_BALANCING_SCHEME must be one
        of:

         EXTERNAL
            Classic Application Load Balancers, global external proxy Network
            Load Balancers, external passthrough Network Load Balancers or
            protocol forwarding, used with one of --target-http-proxy,
            --target-https-proxy, --target-tcp-proxy, --target-ssl-proxy,
            --target-pool, --target-vpn-gateway, --target-instance.
         EXTERNAL_MANAGED
            Global and regional external Application Load Balancers, and
            regional external proxy Network Load Balancers, used with
            --target-http-proxy, --target-https-proxy, --target-tcp-proxy.
         EXTERNAL_PASSTHROUGH
            Global External Passthrough Network Load Balancers, used with
            --backend-service.
         INTERNAL
            Internal passthrough Network Load Balancers or protocol forwarding,
            used with --backend-service.
         INTERNAL_MANAGED
            Internal Application Load Balancers and internal proxy Network Load
            Balancers, used with --target-http-proxy, --target-https-proxy,
            --target-tcp-proxy.
         INTERNAL_SELF_MANAGED
            Traffic Director, used with --target-http-proxy,
            --target-https-proxy, --target-grpc-proxy, --target-tcp-proxy.

     --network=NETWORK
        (DEPRECATED) Only for --load-balancing-scheme=INTERNAL or
        --load-balancing-scheme=INTERNAL_SELF_MANAGED or
        --load-balancing-scheme=EXTERNAL_MANAGED (regional) or
        --load-balancing-scheme=INTERNAL_MANAGED) Network that this forwarding
        rule applies to. If this field is not specified, the default network is
        used. In the absence of the default network, this field must be
        specified.

        The --network option is deprecated and will be removed in an upcoming
        release. If you're currently using this argument, you should remove it
        from your workflows.

     --subnet=SUBNET
        (DEPRECATED) Only for --load-balancing-scheme=INTERNAL and
        --load-balancing-scheme=INTERNAL_MANAGED) Subnetwork that this
        forwarding rule applies to. If the network is auto mode, this flag is
        optional. If the network is custom mode, this flag is required.

        The --subnet option is deprecated and will be removed in an upcoming
        release. If you're currently using this argument, you should remove it
        from your workflows.

     --subnet-region=SUBNET_REGION
        (DEPRECATED) Region of the subnetwork to operate on. If not specified,
        the region is set to the region of the forwarding rule. Overrides the
        default compute/region property value for this command invocation.

        The --subnet-region option is deprecated and will be removed in an
        upcoming release. If you're currently using this argument, you should
        remove it from your workflows.

     --target-instance-zone=TARGET_INSTANCE_ZONE
        Zone of the target instance to operate on. Overrides the default
        compute/zone property value for this command invocation.

     --target-pool-region=TARGET_POOL_REGION
        Region of the target pool to operate on. If not specified, the region
        is set to the region of the forwarding rule. Overrides the default
        compute/region property value for this command invocation.

     --target-vpn-gateway-region=TARGET_VPN_GATEWAY_REGION
        Region of the VPN gateway to operate on. If not specified, the region
        is set to the region of the forwarding rule. Overrides the default
        compute/region property value for this command invocation.

     At most one of these can be specified:

       --backend-service-region=BACKEND_SERVICE_REGION
          Region of the backend service to operate on. If not specified, the
          region is set to the region of the forwarding rule. Overrides the
          default compute/region property value for this command invocation.

       --global-backend-service
          If set, the backend service is global.

     At most one of these can be specified:

       --global
          If set, the forwarding rule is global.

       --region=REGION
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

     At most one of these can be specified:

       --global-target-http-proxy
          If set, the http proxy is global.

       --target-http-proxy-region=TARGET_HTTP_PROXY_REGION
          Region of the http proxy to operate on. If not specified, you might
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

       --global-target-https-proxy
          If set, the https proxy is global.

       --target-https-proxy-region=TARGET_HTTPS_PROXY_REGION
          Region of the https proxy to operate on. If not specified, you might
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

       --global-target-tcp-proxy
          If set, the tcp proxy is global.

       --target-tcp-proxy-region=TARGET_TCP_PROXY_REGION
          Region of the tcp proxy to operate on. If not specified, you might be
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

        $ gcloud alpha compute forwarding-rules set-target

        $ gcloud beta compute forwarding-rules set-target
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; for each required choice it uses the first alternative (`--backend-service=BACKEND_SERVICE`); check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute forwarding-rules set-target NAME_ID \
    --backend-service=BACKEND_SERVICE
```

### gcloud beta compute forwarding-rules set-target

```text
NAME
    gcloud beta compute forwarding-rules set-target - modify a forwarding rule
        to direct network traffic to a new target

SYNOPSIS
    gcloud beta compute forwarding-rules set-target NAME
        (--backend-service=BACKEND_SERVICE
          | --target-grpc-proxy=TARGET_GRPC_PROXY
          | --target-http-proxy=TARGET_HTTP_PROXY
          | --target-https-proxy=TARGET_HTTPS_PROXY
          | --target-instance=TARGET_INSTANCE | --target-pool=TARGET_POOL
          | --target-ssl-proxy=TARGET_SSL_PROXY
          | --target-tcp-proxy=TARGET_TCP_PROXY
          | --target-vpn-gateway=TARGET_VPN_GATEWAY)
        [--load-balancing-scheme=LOAD_BALANCING_SCHEME; default="EXTERNAL"]
        [--network=NETWORK] [--subnet=SUBNET] [--subnet-region=SUBNET_REGION]
        [--target-instance-zone=TARGET_INSTANCE_ZONE]
        [--target-pool-region=TARGET_POOL_REGION]
        [--target-vpn-gateway-region=TARGET_VPN_GATEWAY_REGION]
        [--backend-service-region=BACKEND_SERVICE_REGION
          | --global-backend-service] [--global | --region=REGION]
        [--global-target-http-proxy
          | --target-http-proxy-region=TARGET_HTTP_PROXY_REGION]
        [--global-target-https-proxy
          | --target-https-proxy-region=TARGET_HTTPS_PROXY_REGION]
        [--global-target-tcp-proxy
          | --target-tcp-proxy-region=TARGET_TCP_PROXY_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute forwarding-rules set-target

```text
NAME
    gcloud alpha compute forwarding-rules set-target - modify a forwarding rule
        to direct network traffic to a new target

SYNOPSIS
    gcloud alpha compute forwarding-rules set-target NAME
        (--backend-service=BACKEND_SERVICE
          | --target-grpc-proxy=TARGET_GRPC_PROXY
          | --target-http-proxy=TARGET_HTTP_PROXY
          | --target-https-proxy=TARGET_HTTPS_PROXY
          | --target-instance=TARGET_INSTANCE | --target-pool=TARGET_POOL
          | --target-ssl-proxy=TARGET_SSL_PROXY
          | --target-tcp-proxy=TARGET_TCP_PROXY
          | --target-vpn-gateway=TARGET_VPN_GATEWAY)
        [--load-balancing-scheme=LOAD_BALANCING_SCHEME; default="EXTERNAL"]
        [--network=NETWORK] [--subnet=SUBNET] [--subnet-region=SUBNET_REGION]
        [--target-instance-zone=TARGET_INSTANCE_ZONE]
        [--target-pool-region=TARGET_POOL_REGION]
        [--target-vpn-gateway-region=TARGET_VPN_GATEWAY_REGION]
        [--backend-service-region=BACKEND_SERVICE_REGION
          | --global-backend-service] [--global | --region=REGION]
        [--global-target-http-proxy
          | --target-http-proxy-region=TARGET_HTTP_PROXY_REGION]
        [--global-target-https-proxy
          | --target-https-proxy-region=TARGET_HTTPS_PROXY_REGION]
        [--global-target-tcp-proxy
          | --target-tcp-proxy-region=TARGET_TCP_PROXY_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute forwarding-rules set-target` | `NAME` | POSITIONAL ARGUMENTS | Name of the forwarding rule to operate on. |
| `gcloud compute forwarding-rules set-target` | `--backend-service=BACKEND_SERVICE` | REQUIRED FLAGS | Name or fully-qualified URI of the target backend service that receives the routed traffic. |
| `gcloud compute forwarding-rules set-target` | `--target-grpc-proxy=TARGET_GRPC_PROXY` | REQUIRED FLAGS | Name or full URI of the target gRPC proxy resource that receives traffic routed by this forwarding rule. |
| `gcloud compute forwarding-rules set-target` | `--target-http-proxy=TARGET_HTTP_PROXY` | REQUIRED FLAGS | Target HTTP proxy that receives the traffic. |
| `gcloud compute forwarding-rules set-target` | `--target-https-proxy=TARGET_HTTPS_PROXY` | REQUIRED FLAGS | Target HTTPS proxy that receives the traffic. |
| `gcloud compute forwarding-rules set-target` | `--target-instance=TARGET_INSTANCE` | REQUIRED FLAGS | Name of the target instance that receives the traffic. |
| `gcloud compute forwarding-rules set-target` | `--target-pool=TARGET_POOL` | REQUIRED FLAGS | Target pool that receives the traffic. |
| `gcloud compute forwarding-rules set-target` | `--target-ssl-proxy=TARGET_SSL_PROXY` | REQUIRED FLAGS | Target SSL proxy that receives the traffic. |
| `gcloud compute forwarding-rules set-target` | `--target-tcp-proxy=TARGET_TCP_PROXY` | REQUIRED FLAGS | Target TCP proxy that receives the traffic. |
| `gcloud compute forwarding-rules set-target` | `--target-vpn-gateway=TARGET_VPN_GATEWAY` | REQUIRED FLAGS | Target VPN gateway (Cloud VPN Classic gateway) that receives forwarded traffic. |
| `gcloud compute forwarding-rules set-target` | `--load-balancing-scheme=LOAD_BALANCING_SCHEME` | OPTIONAL FLAGS | (DEPRECATED) This defines the forwarding rule's load balancing scheme. Default: "EXTERNAL". |
| `gcloud compute forwarding-rules set-target` | `--network=NETWORK` | OPTIONAL FLAGS | (DEPRECATED) (Only for --load-balancing-scheme=INTERNAL or --load-balancing-scheme=INTERNAL\_SELF\_MANAGED or --load-balancing-scheme=EXTERNAL\_MANAGED (regional) or --load-balancing-scheme=INTERNAL\_MANAGED) Network that this forwarding rule applies to. |
| `gcloud compute forwarding-rules set-target` | `--subnet=SUBNET` | OPTIONAL FLAGS | (DEPRECATED) (Only for --load-balancing-scheme=INTERNAL and --load-balancing-scheme=INTERNAL\_MANAGED) Subnetwork that this forwarding rule applies to. |
| `gcloud compute forwarding-rules set-target` | `--subnet-region=SUBNET_REGION` | OPTIONAL FLAGS | (DEPRECATED) Region of the subnetwork to operate on. |
| `gcloud compute forwarding-rules set-target` | `--target-instance-zone=TARGET_INSTANCE_ZONE` | OPTIONAL FLAGS | Zone of the target instance to operate on. |
| `gcloud compute forwarding-rules set-target` | `--target-pool-region=TARGET_POOL_REGION` | OPTIONAL FLAGS | Region of the target pool to operate on. |
| `gcloud compute forwarding-rules set-target` | `--target-vpn-gateway-region=TARGET_VPN_GATEWAY_REGION` | OPTIONAL FLAGS | Region of the VPN gateway to operate on. |
| `gcloud compute forwarding-rules set-target` | `--backend-service-region=BACKEND_SERVICE_REGION` | OPTIONAL FLAGS | Region of the backend service to operate on. |
| `gcloud compute forwarding-rules set-target` | `--global-backend-service` | OPTIONAL FLAGS | If set, the backend service is global. |
| `gcloud compute forwarding-rules set-target` | `--global` | OPTIONAL FLAGS | If set, the forwarding rule is global. |
| `gcloud compute forwarding-rules set-target` | `--region=REGION` | OPTIONAL FLAGS | Region of the forwarding rule to operate on. |
| `gcloud compute forwarding-rules set-target` | `--global-target-http-proxy` | OPTIONAL FLAGS | If set, the http proxy is global. |
| `gcloud compute forwarding-rules set-target` | `--target-http-proxy-region=TARGET_HTTP_PROXY_REGION` | OPTIONAL FLAGS | Region of the http proxy to operate on. |
| `gcloud compute forwarding-rules set-target` | `--global-target-https-proxy` | OPTIONAL FLAGS | If set, the https proxy is global. |
| `gcloud compute forwarding-rules set-target` | `--target-https-proxy-region=TARGET_HTTPS_PROXY_REGION` | OPTIONAL FLAGS | Region of the https proxy to operate on. |
| `gcloud compute forwarding-rules set-target` | `--global-target-tcp-proxy` | OPTIONAL FLAGS | If set, the tcp proxy is global. |
| `gcloud compute forwarding-rules set-target` | `--target-tcp-proxy-region=TARGET_TCP_PROXY_REGION` | OPTIONAL FLAGS | Region of the tcp proxy to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute forwarding-rules set-target` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute forwarding-rules set-target`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute forwarding-rules set-target --load-balancing-scheme`: "The --load-balancing-scheme option is deprecated and will be removed in an upcoming release. If you're currently using this argument, you should remove it from your workflows."; `gcloud compute forwarding-rules set-target --network`: "The --network option is deprecated and will be removed in an upcoming release. If you're currently using this argument, you should remove it from your workflows."; `gcloud compute forwarding-rules set-target --subnet`: "The --subnet option is deprecated and will be removed in an upcoming release. If you're currently using this argument, you should remove it from your workflows."; `gcloud compute forwarding-rules set-target --subnet-region`: "The --subnet-region option is deprecated and will be removed in an upcoming release. If you're currently using this argument, you should remove it from your workflows.".
- Corrected from the official docs (`## Options / Props` table only; the help text above differs only where marked Adapted): the help text of `--network` and `--subnet` has a closing parenthesis after the `--load-balancing-scheme` conditions without an opening one (`Only for ... INTERNAL_MANAGED) Network ...`); the table descriptions add the opening parenthesis (`(DEPRECATED) (Only for ...) ...`).
- Adapted (not in the official docs): the examples inside the flag descriptions that change resources also use `--project=PROJECT_ID`, and placeholders for existing resources; replace them with your values.
- Corrected from the official docs: the `--target-grpc-proxy` description names `INTERNAL_MANAGED` or `EXTERNAL_MANAGED`, but the `--load-balancing-scheme` description of this command lists `INTERNAL_SELF_MANAGED`, not those two, as used with `--target-grpc-proxy`. The example uses `INTERNAL_SELF_MANAGED` and adds `--address`, which the help requires for an internal self-managed forwarding rule (Adapted); the rest of the description is verbatim.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Adapted lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Adapted lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/forwarding-rules/set-target (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
