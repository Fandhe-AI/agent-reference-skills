---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/forwarding-rules/create
---

# gcloud compute forwarding-rules create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute forwarding-rules create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the example in the `--target-grpc-proxy` description names the target project and the target proxy with placeholders (`PROJECT_ID`, `TARGET_GRPC_PROXY`), uses `INTERNAL_SELF_MANAGED` and adds `--address=IP_ADDRESS` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute forwarding-rules create - create a forwarding rule to direct
        network traffic to a load balancer

SYNOPSIS
    gcloud compute forwarding-rules create NAME
        (--backend-service=BACKEND_SERVICE
          | --target-google-apis-bundle=TARGET_GOOGLE_APIS_BUNDLE
          | --target-grpc-proxy=TARGET_GRPC_PROXY
          | --target-http-proxy=TARGET_HTTP_PROXY
          | --target-https-proxy=TARGET_HTTPS_PROXY
          | --target-instance=TARGET_INSTANCE | --target-pool=TARGET_POOL
          | --target-service-attachment=TARGET_SERVICE_ATTACHMENT
          | --target-ssl-proxy=TARGET_SSL_PROXY
          | --target-tcp-proxy=TARGET_TCP_PROXY
          | --target-vpn-gateway=TARGET_VPN_GATEWAY) [--allow-global-access]
        [--allow-psc-global-access] [--description=DESCRIPTION]
        [--disable-automate-dns-zone] [--ip-collection=IP_COLLECTION]
        [--ip-protocol=IP_PROTOCOL] [--ip-version=IP_VERSION]
        [--is-mirroring-collector]
        [--load-balancing-scheme=LOAD_BALANCING_SCHEME]
        [--metadata-filter=[filter-labels=FILTER-LABELS],
          [filter-match-criteria=FILTER-MATCH-CRITERIA]] [--network=NETWORK]
        [--network-tier=NETWORK_TIER]
        [--service-directory-registration=SERVICE_DIRECTORY_REGISTRATION]
        [--service-label=SERVICE_LABEL]
        [--source-ip-ranges=SOURCE_IP_RANGE,[...]] [--subnet=SUBNET]
        [--subnet-region=SUBNET_REGION]
        [--target-instance-zone=TARGET_INSTANCE_ZONE]
        [--target-pool-region=TARGET_POOL_REGION]
        [--target-service-attachment-region=TARGET_SERVICE_ATTACHMENT_REGION]
        [--target-vpn-gateway-region=TARGET_VPN_GATEWAY_REGION]
        [--address=ADDRESS | --ip-addresses=IP_ADDRESSES,[...]]
        [--address-region=ADDRESS_REGION | --global-address]
        [--backend-service-region=BACKEND_SERVICE_REGION
          | --global-backend-service] [--global | --region=REGION]
        [--global-ip-collection | --ip-collection-region=IP_COLLECTION_REGION]
        [--global-target-http-proxy
          | --target-http-proxy-region=TARGET_HTTP_PROXY_REGION]
        [--global-target-https-proxy
          | --target-https-proxy-region=TARGET_HTTPS_PROXY_REGION]
        [--global-target-tcp-proxy
          | --target-tcp-proxy-region=TARGET_TCP_PROXY_REGION]
        [--port-range=[PORT | START_PORT-END_PORT] | --ports=ALL | [PORT
          | START_PORT-END_PORT],[...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute forwarding-rules create is used to create a forwarding rule.
    A forwarding rule directs traffic that matches a destination IP address
    (and possibly a TCP or UDP port) to a forwarding target (load balancer, VPN
    gateway or VM instance).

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

    When creating a forwarding rule, exactly one of --target-instance,
    --target-pool, --target-http-proxy, --target-https-proxy,
    --target-grpc-proxy, --target-ssl-proxy, --target-tcp-proxy,
    --target-vpn-gateway, --backend-service or --target-google-apis-bundle must
    be specified.

EXAMPLES
    To create a global forwarding rule that will forward all traffic on port
    8080 for IP address ADDRESS to a target http proxy PROXY, run:

        $ gcloud compute forwarding-rules create RULE_NAME --global \
            --target-http-proxy=PROXY --ports=8080 --address=ADDRESS \
            --project=PROJECT_ID

    To create a regional forwarding rule for the subnet SUBNET_NAME on the
    default network that will forward all traffic on ports 80-82 to a backend
    service SERVICE_NAME, run:

        $ gcloud compute forwarding-rules create RULE_NAME \
            --load-balancing-scheme=INTERNAL \
            --backend-service=SERVICE_NAME --subnet=SUBNET_NAME \
            --network=default --region=REGION --ports=80-82 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the forwarding rule to create.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --backend-service=BACKEND_SERVICE
          Name or fully-qualified URI of the target backend service that
          receives the routed traffic. The specified backend service must
          already exist and be configured with a compatible load balancing
          scheme. If a regional backend service is used, its region must
          exactly match the region of the forwarding rule.

       --target-google-apis-bundle=TARGET_GOOGLE_APIS_BUNDLE
          Target bundle of Google APIs that will receive forwarded traffic via
          Private Service Connect. Acceptable values are all-apis, meaning all
          Google APIs, or vpc-sc, meaning just the APIs that support VPC
          Service Controls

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

       --target-service-attachment=TARGET_SERVICE_ATTACHMENT
          Target service attachment that receives the traffic. The target
          service attachment must be in the same region as the forwarding rule.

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
     --allow-global-access
        If True, then clients from all regions can access this internal
        forwarding rule. This can only be specified for forwarding rules with
        the LOAD_BALANCING_SCHEME set to INTERNAL or INTERNAL_MANAGED. For
        forwarding rules of type INTERNAL, the target must be either a backend
        service or a target instance.

     --allow-psc-global-access
        If specified, clients from all regions can access this Private Service
        Connect forwarding rule. This can only be specified if the forwarding
        rule's target is a service attachment (--target-service-attachment).

     --description=DESCRIPTION
        Optional textual description for the forwarding rule.

     --disable-automate-dns-zone
        If specified, then a DNS zone will not be auto-generated for this
        Private Service Connect forwarding rule. This can only be specified if
        the forwarding rule's target is a service attachment
        (--target-service-attachment=SERVICE_ATTACHMENT) or Google APIs bundle
        (--target-google-apis-bundle=API_BUNDLE)

     --ip-collection=IP_COLLECTION
        Resource reference to a public delegated prefix. The
        PublicDelegatedPrefix (PDP) must be a sub-prefix in
        EXTERNAL_IPV6_FORWARDING_RULE_CREATION mode.

     --ip-protocol=IP_PROTOCOL
        IP protocol that the rule will serve. The default is TCP.

        Note that if the load-balancing scheme is INTERNAL, the protocol must
        be one of: TCP, UDP, L3_DEFAULT.

        For a load-balancing scheme that is EXTERNAL, all IP_PROTOCOL options
        are valid.

        IP_PROTOCOL must be one of: AH, ESP, ICMP, SCTP, TCP, UDP, L3_DEFAULT.

     --ip-version=IP_VERSION
        Version of the IP address to be allocated or assigned. The default is
        IPv4. IP_VERSION must be one of: IPV4, IPV6.

     --is-mirroring-collector
        If set, this forwarding rule can be used as a collector for packet
        mirroring. This can only be specified for forwarding rules with the
        LOAD_BALANCING_SCHEME set to INTERNAL.

     --load-balancing-scheme=LOAD_BALANCING_SCHEME
        This defines the forwarding rule's load balancing scheme. Note that it
        defaults to EXTERNAL and is not applicable for Private Service Connect
        forwarding rules. LOAD_BALANCING_SCHEME must be one of:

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

     --metadata-filter=[filter-labels=FILTER-LABELS],[filter-match-criteria=FILTER-MATCH-CRITERIA]
        Opaque filter criteria used by load balancer to restrict routing
        configuration to a limited set of xDS compliant clients.

         filter-match-criteria
            Specifies how individual filter label matches contribute toward the
            overall metadata filter match. Supported values are MATCH_ANY and
            MATCH_ALL.

         filter-labels
            A list of label/value pairs that must match labels in the provided
            metadata based on filter-match-criteria, e.g.,
            {'key1':'val1','key2':'val2'}.

            Can be specified multiple times for multiple metadata filters.

     --network=NETWORK
        (Only for --load-balancing-scheme=INTERNAL or
        --load-balancing-scheme=INTERNAL_SELF_MANAGED or
        --load-balancing-scheme=EXTERNAL_MANAGED (regional) or
        --load-balancing-scheme=INTERNAL_MANAGED) Network that this forwarding
        rule applies to. If this field is not specified, the default network is
        used. In the absence of the default network, this field must be
        specified.

     --network-tier=NETWORK_TIER
        Network tier to assign to the forwarding rules. NETWORK_TIER must be
        one of: PREMIUM, STANDARD. The default value is PREMIUM.

     --service-directory-registration=SERVICE_DIRECTORY_REGISTRATION
        The Service Directory service in which to register this forwarding rule
        as an endpoint. The Service Directory service must be in the same
        project and region as the forwarding rule you are creating.

     --service-label=SERVICE_LABEL
        (Only for Internal Load Balancing):
        https://cloud.google.com/load-balancing/docs/dns-names/ The DNS label
        to use as the prefix of the fully qualified domain name for this
        forwarding rule. The full name will be internally generated and output
        as dnsName. If this field is not specified, no DNS record will be
        generated and no DNS name will be output. You cannot use the
        --service-label flag if the forwarding rule references an internal IP
        address that has the --purpose=SHARED_LOADBALANCER_VIP flag set.

     --source-ip-ranges=SOURCE_IP_RANGE,[...]
        List of comma-separated IP addresses or IP ranges. If set, this
        forwarding rule only forwards traffic when the packet's source IP
        address matches one of the IP ranges set here.

     --subnet=SUBNET
        (Only for --load-balancing-scheme=INTERNAL and
        --load-balancing-scheme=INTERNAL_MANAGED) Subnetwork that this
        forwarding rule applies to. If the network is auto mode, this flag is
        optional. If the network is custom mode, this flag is required.

     --subnet-region=SUBNET_REGION
        Region of the subnetwork to operate on. If not specified, the region is
        set to the region of the forwarding rule. Overrides the default
        compute/region property value for this command invocation.

     --target-instance-zone=TARGET_INSTANCE_ZONE
        Zone of the target instance to operate on. Overrides the default
        compute/zone property value for this command invocation.

     --target-pool-region=TARGET_POOL_REGION
        Region of the target pool to operate on. If not specified, the region
        is set to the region of the forwarding rule. Overrides the default
        compute/region property value for this command invocation.

     --target-service-attachment-region=TARGET_SERVICE_ATTACHMENT_REGION
        Region of the target service attachment to operate on. If not
        specified, you might be prompted to select a region (interactive mode
        only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

     --target-vpn-gateway-region=TARGET_VPN_GATEWAY_REGION
        Region of the VPN gateway to operate on. If not specified, the region
        is set to the region of the forwarding rule. Overrides the default
        compute/region property value for this command invocation.

     At most one of these can be specified:

       --address=ADDRESS
          The IP address that the forwarding rule serves. When a client sends
          traffic to this IP address, the forwarding rule directs the traffic
          to the target that you specify in the forwarding rule.

          If you don't specify a reserved IP address, an ephemeral IP address
          is assigned. You can specify the IP address as a literal IP address
          or as a reference to an existing Address resource. The following
          examples are all valid:
          + 100.1.2.3
          + 2600:1901::/96
          + https://compute.googleapis.com/compute/v1/projects/project-1/regions/us-central1/addresses/address-1
          + projects/project-1/regions/us-central1/addresses/address-1
          + projects/project-1/global/addresses/address-1
          + address-1

          The load-balancing-scheme (EXTERNAL, EXTERNAL_MANAGED, INTERNAL,
          INTERNAL_SELF_MANAGED, INTERNAL_MANAGED) and the target of the
          forwarding rule determine the type of IP address that you can use.
          The address type must be external for load-balancing-scheme EXTERNAL
          or EXTERNAL_MANAGED. For other load-balancing-schemes, the address
          type must be internal. For detailed information, refer to
          https://cloud.google.com/load-balancing/docs/forwarding-rule-concepts#ip_address_specifications.

          For load-balancing-scheme EXTERNAL_PASSTHROUGH (used with global
          External Passthrough Network Load Balancers), use the --ip-addresses
          argument to specify the IP addresses instead.

       --ip-addresses=IP_ADDRESSES,[...]
          The global IP addresses that the forwarding rule serves. This flag is
          only used for global forwarding rules with the EXTERNAL_PASSTHROUGH
          load balancing scheme, and must be used in place of the --address
          flag.

          One or two comma-separated global IP addresses may be provided. If
          one address is provided, the other will be auto-allocated. If two
          addresses are provided, one must have purpose
          PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP0 and the other must have
          purpose PASSTHROUGH_LOAD_BALANCER_AVAILABILITY_GROUP1.

          If you don't specify IP addresses, ephemeral IP addresses are
          assigned. You can specify each IP address as a literal IP address or
          as a reference to an existing Address resource. The following
          examples are all valid:
          + 100.1.2.3
          + 2600:1901::/96
          + https://compute.googleapis.com/compute/v1/projects/project-1/global/addresses/address-1
          + projects/project-1/global/addresses/address-1
          + address-1

     At most one of these can be specified:

       --address-region=ADDRESS_REGION
          Region of the address to operate on. If not specified, you might be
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

       --global-address
          If set, the address is global.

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
          Region of the forwarding rule to create. If not specified, you might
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

       --global-ip-collection
          If set, the public delegated prefix is global.

       --ip-collection-region=IP_COLLECTION_REGION
          Region of the public delegated prefix to operate on. If not
          specified, the region is set to the region of the forwarding rule.
          Overrides the default compute/region property value for this command
          invocation.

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

     At most one of these can be specified:

       --port-range=[PORT | START_PORT-END_PORT]
          DEPRECATED, use --ports. If specified, only packets addressed to
          ports in the specified range are forwarded. For more information,
          refer to
          https://cloud.google.com/load-balancing/docs/forwarding-rule-concepts#port_specifications.

       --ports=ALL | [PORT | START_PORT-END_PORT],[...]
          List of comma-separated ports. The forwarding rule forwards packets
          with matching destination ports. Port specification requirements vary
          depending on the load-balancing scheme and target. For more
          information, refer to
          https://cloud.google.com/load-balancing/docs/forwarding-rule-concepts#port_specifications.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute forwarding-rules create

        $ gcloud beta compute forwarding-rules create
```

### gcloud beta compute forwarding-rules create

```text
NAME
    gcloud beta compute forwarding-rules create - create a forwarding rule to
        direct network traffic to a load balancer

SYNOPSIS
    gcloud beta compute forwarding-rules create NAME
        (--backend-service=BACKEND_SERVICE
          | --target-google-apis-bundle=TARGET_GOOGLE_APIS_BUNDLE
          | --target-grpc-proxy=TARGET_GRPC_PROXY
          | --target-http-proxy=TARGET_HTTP_PROXY
          | --target-https-proxy=TARGET_HTTPS_PROXY
          | --target-instance=TARGET_INSTANCE | --target-pool=TARGET_POOL
          | --target-service-attachment=TARGET_SERVICE_ATTACHMENT
          | --target-ssl-proxy=TARGET_SSL_PROXY
          | --target-tcp-proxy=TARGET_TCP_PROXY
          | --target-vpn-gateway=TARGET_VPN_GATEWAY) [--allow-global-access]
        [--allow-psc-global-access] [--description=DESCRIPTION]
        [--disable-automate-dns-zone] [--ip-collection=IP_COLLECTION]
        [--ip-protocol=IP_PROTOCOL] [--ip-version=IP_VERSION]
        [--is-mirroring-collector]
        [--load-balancing-scheme=LOAD_BALANCING_SCHEME]
        [--metadata-filter=[filter-labels=FILTER-LABELS],
          [filter-match-criteria=FILTER-MATCH-CRITERIA]] [--network=NETWORK]
        [--network-tier=NETWORK_TIER]
        [--service-directory-registration=SERVICE_DIRECTORY_REGISTRATION]
        [--service-label=SERVICE_LABEL]
        [--source-ip-ranges=SOURCE_IP_RANGE,[...]] [--subnet=SUBNET]
        [--subnet-region=SUBNET_REGION]
        [--target-instance-zone=TARGET_INSTANCE_ZONE]
        [--target-pool-region=TARGET_POOL_REGION]
        [--target-service-attachment-region=TARGET_SERVICE_ATTACHMENT_REGION]
        [--target-vpn-gateway-region=TARGET_VPN_GATEWAY_REGION]
        [--address=ADDRESS | --ip-addresses=IP_ADDRESSES,[...]]
        [--address-region=ADDRESS_REGION | --global-address]
        [--backend-service-region=BACKEND_SERVICE_REGION
          | --global-backend-service] [--global | --region=REGION]
        [--global-ip-collection | --ip-collection-region=IP_COLLECTION_REGION]
        [--global-target-http-proxy
          | --target-http-proxy-region=TARGET_HTTP_PROXY_REGION]
        [--global-target-https-proxy
          | --target-https-proxy-region=TARGET_HTTPS_PROXY_REGION]
        [--global-target-tcp-proxy
          | --target-tcp-proxy-region=TARGET_TCP_PROXY_REGION]
        [--port-range=[PORT | START_PORT-END_PORT] | --ports=ALL | [PORT
          | START_PORT-END_PORT],[...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute forwarding-rules create

```text
NAME
    gcloud alpha compute forwarding-rules create - create a forwarding rule to
        direct network traffic to a load balancer

SYNOPSIS
    gcloud alpha compute forwarding-rules create NAME
        (--backend-service=BACKEND_SERVICE
          | --target-google-apis-bundle=TARGET_GOOGLE_APIS_BUNDLE
          | --target-grpc-proxy=TARGET_GRPC_PROXY
          | --target-http-proxy=TARGET_HTTP_PROXY
          | --target-https-proxy=TARGET_HTTPS_PROXY
          | --target-instance=TARGET_INSTANCE | --target-pool=TARGET_POOL
          | --target-service-attachment=TARGET_SERVICE_ATTACHMENT
          | --target-ssl-proxy=TARGET_SSL_PROXY
          | --target-tcp-proxy=TARGET_TCP_PROXY
          | --target-vpn-gateway=TARGET_VPN_GATEWAY) [--allow-global-access]
        [--allow-psc-global-access] [--description=DESCRIPTION]
        [--disable-automate-dns-zone] [--ip-collection=IP_COLLECTION]
        [--ip-protocol=IP_PROTOCOL] [--ip-version=IP_VERSION]
        [--is-mirroring-collector]
        [--load-balancing-scheme=LOAD_BALANCING_SCHEME]
        [--metadata-filter=[filter-labels=FILTER-LABELS],
          [filter-match-criteria=FILTER-MATCH-CRITERIA]] [--network=NETWORK]
        [--network-tier=NETWORK_TIER]
        [--service-directory-registration=SERVICE_DIRECTORY_REGISTRATION]
        [--service-label=SERVICE_LABEL]
        [--source-ip-ranges=SOURCE_IP_RANGE,[...]] [--subnet=SUBNET]
        [--subnet-region=SUBNET_REGION]
        [--target-instance-zone=TARGET_INSTANCE_ZONE]
        [--target-pool-region=TARGET_POOL_REGION]
        [--target-service-attachment-region=TARGET_SERVICE_ATTACHMENT_REGION]
        [--target-vpn-gateway-region=TARGET_VPN_GATEWAY_REGION]
        [--address=ADDRESS | --ip-addresses=IP_ADDRESSES,[...]]
        [--address-region=ADDRESS_REGION | --global-address]
        [--backend-service-region=BACKEND_SERVICE_REGION
          | --global-backend-service] [--global | --region=REGION]
        [--global-ip-collection | --ip-collection-region=IP_COLLECTION_REGION]
        [--global-target-http-proxy
          | --target-http-proxy-region=TARGET_HTTP_PROXY_REGION]
        [--global-target-https-proxy
          | --target-https-proxy-region=TARGET_HTTPS_PROXY_REGION]
        [--global-target-tcp-proxy
          | --target-tcp-proxy-region=TARGET_TCP_PROXY_REGION]
        [--network-attachment=NETWORK_ATTACHMENT
          : --service-class-id=SERVICE_CLASS_ID]
        [--port-range=[PORT | START_PORT-END_PORT] | --ports=ALL | [PORT
          | START_PORT-END_PORT],[...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute forwarding-rules create` | `NAME` | POSITIONAL ARGUMENTS | Name of the forwarding rule to create. |
| `gcloud compute forwarding-rules create` | `--backend-service=BACKEND_SERVICE` | REQUIRED FLAGS | Name or fully-qualified URI of the target backend service that receives the routed traffic. |
| `gcloud compute forwarding-rules create` | `--target-google-apis-bundle=TARGET_GOOGLE_APIS_BUNDLE` | REQUIRED FLAGS | Target bundle of Google APIs that will receive forwarded traffic via Private Service Connect. |
| `gcloud compute forwarding-rules create` | `--target-grpc-proxy=TARGET_GRPC_PROXY` | REQUIRED FLAGS | Name or full URI of the target gRPC proxy resource that receives traffic routed by this forwarding rule. |
| `gcloud compute forwarding-rules create` | `--target-http-proxy=TARGET_HTTP_PROXY` | REQUIRED FLAGS | Target HTTP proxy that receives the traffic. |
| `gcloud compute forwarding-rules create` | `--target-https-proxy=TARGET_HTTPS_PROXY` | REQUIRED FLAGS | Target HTTPS proxy that receives the traffic. |
| `gcloud compute forwarding-rules create` | `--target-instance=TARGET_INSTANCE` | REQUIRED FLAGS | Name of the target instance that receives the traffic. |
| `gcloud compute forwarding-rules create` | `--target-pool=TARGET_POOL` | REQUIRED FLAGS | Target pool that receives the traffic. |
| `gcloud compute forwarding-rules create` | `--target-service-attachment=TARGET_SERVICE_ATTACHMENT` | REQUIRED FLAGS | Target service attachment that receives the traffic. |
| `gcloud compute forwarding-rules create` | `--target-ssl-proxy=TARGET_SSL_PROXY` | REQUIRED FLAGS | Target SSL proxy that receives the traffic. |
| `gcloud compute forwarding-rules create` | `--target-tcp-proxy=TARGET_TCP_PROXY` | REQUIRED FLAGS | Target TCP proxy that receives the traffic. |
| `gcloud compute forwarding-rules create` | `--target-vpn-gateway=TARGET_VPN_GATEWAY` | REQUIRED FLAGS | Target VPN gateway (Cloud VPN Classic gateway) that receives forwarded traffic. |
| `gcloud compute forwarding-rules create` | `--allow-global-access` | OPTIONAL FLAGS | If True, then clients from all regions can access this internal forwarding rule. |
| `gcloud compute forwarding-rules create` | `--allow-psc-global-access` | OPTIONAL FLAGS | If specified, clients from all regions can access this Private Service Connect forwarding rule. |
| `gcloud compute forwarding-rules create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Optional textual description for the forwarding rule. |
| `gcloud compute forwarding-rules create` | `--disable-automate-dns-zone` | OPTIONAL FLAGS | If specified, then a DNS zone will not be auto-generated for this Private Service Connect forwarding rule. |
| `gcloud compute forwarding-rules create` | `--ip-collection=IP_COLLECTION` | OPTIONAL FLAGS | Resource reference to a public delegated prefix. |
| `gcloud compute forwarding-rules create` | `--ip-protocol=IP_PROTOCOL` | OPTIONAL FLAGS | IP protocol that the rule will serve. |
| `gcloud compute forwarding-rules create` | `--ip-version=IP_VERSION` | OPTIONAL FLAGS | Version of the IP address to be allocated or assigned. |
| `gcloud compute forwarding-rules create` | `--is-mirroring-collector` | OPTIONAL FLAGS | If set, this forwarding rule can be used as a collector for packet mirroring. |
| `gcloud compute forwarding-rules create` | `--load-balancing-scheme=LOAD_BALANCING_SCHEME` | OPTIONAL FLAGS | This defines the forwarding rule's load balancing scheme. |
| `gcloud compute forwarding-rules create` | `--metadata-filter=[filter-labels=FILTER-LABELS],[filter-match-criteria=FILTER-MATCH-CRITERIA]` | OPTIONAL FLAGS | Opaque filter criteria used by load balancer to restrict routing configuration to a limited set of xDS compliant clients. |
| `gcloud compute forwarding-rules create` | `--network=NETWORK` | OPTIONAL FLAGS | (Only for --load-balancing-scheme=INTERNAL or --load-balancing-scheme=INTERNAL\_SELF\_MANAGED or --load-balancing-scheme=EXTERNAL\_MANAGED (regional) or --load-balancing-scheme=INTERNAL\_MANAGED) Network that this forwarding rule applies to. |
| `gcloud compute forwarding-rules create` | `--network-tier=NETWORK_TIER` | OPTIONAL FLAGS | Network tier to assign to the forwarding rules. |
| `gcloud compute forwarding-rules create` | `--service-directory-registration=SERVICE_DIRECTORY_REGISTRATION` | OPTIONAL FLAGS | The Service Directory service in which to register this forwarding rule as an endpoint. |
| `gcloud compute forwarding-rules create` | `--service-label=SERVICE_LABEL` | OPTIONAL FLAGS | (Only for Internal Load Balancing): https://cloud.google.com/load-balancing/docs/dns-names/ The DNS label to use as the prefix of the fully qualified domain name for this forwarding rule. |
| `gcloud compute forwarding-rules create` | `--source-ip-ranges=SOURCE_IP_RANGE,[...]` | OPTIONAL FLAGS | List of comma-separated IP addresses or IP ranges. |
| `gcloud compute forwarding-rules create` | `--subnet=SUBNET` | OPTIONAL FLAGS | (Only for --load-balancing-scheme=INTERNAL and --load-balancing-scheme=INTERNAL\_MANAGED) Subnetwork that this forwarding rule applies to. |
| `gcloud compute forwarding-rules create` | `--subnet-region=SUBNET_REGION` | OPTIONAL FLAGS | Region of the subnetwork to operate on. |
| `gcloud compute forwarding-rules create` | `--target-instance-zone=TARGET_INSTANCE_ZONE` | OPTIONAL FLAGS | Zone of the target instance to operate on. |
| `gcloud compute forwarding-rules create` | `--target-pool-region=TARGET_POOL_REGION` | OPTIONAL FLAGS | Region of the target pool to operate on. |
| `gcloud compute forwarding-rules create` | `--target-service-attachment-region=TARGET_SERVICE_ATTACHMENT_REGION` | OPTIONAL FLAGS | Region of the target service attachment to operate on. |
| `gcloud compute forwarding-rules create` | `--target-vpn-gateway-region=TARGET_VPN_GATEWAY_REGION` | OPTIONAL FLAGS | Region of the VPN gateway to operate on. |
| `gcloud compute forwarding-rules create` | `--address=ADDRESS` | OPTIONAL FLAGS | The IP address that the forwarding rule serves. |
| `gcloud compute forwarding-rules create` | `--ip-addresses=IP_ADDRESSES,[...]` | OPTIONAL FLAGS | The global IP addresses that the forwarding rule serves. |
| `gcloud compute forwarding-rules create` | `--address-region=ADDRESS_REGION` | OPTIONAL FLAGS | Region of the address to operate on. |
| `gcloud compute forwarding-rules create` | `--global-address` | OPTIONAL FLAGS | If set, the address is global. |
| `gcloud compute forwarding-rules create` | `--backend-service-region=BACKEND_SERVICE_REGION` | OPTIONAL FLAGS | Region of the backend service to operate on. |
| `gcloud compute forwarding-rules create` | `--global-backend-service` | OPTIONAL FLAGS | If set, the backend service is global. |
| `gcloud compute forwarding-rules create` | `--global` | OPTIONAL FLAGS | If set, the forwarding rule is global. |
| `gcloud compute forwarding-rules create` | `--region=REGION` | OPTIONAL FLAGS | Region of the forwarding rule to create. |
| `gcloud compute forwarding-rules create` | `--global-ip-collection` | OPTIONAL FLAGS | If set, the public delegated prefix is global. |
| `gcloud compute forwarding-rules create` | `--ip-collection-region=IP_COLLECTION_REGION` | OPTIONAL FLAGS | Region of the public delegated prefix to operate on. |
| `gcloud compute forwarding-rules create` | `--global-target-http-proxy` | OPTIONAL FLAGS | If set, the http proxy is global. |
| `gcloud compute forwarding-rules create` | `--target-http-proxy-region=TARGET_HTTP_PROXY_REGION` | OPTIONAL FLAGS | Region of the http proxy to operate on. |
| `gcloud compute forwarding-rules create` | `--global-target-https-proxy` | OPTIONAL FLAGS | If set, the https proxy is global. |
| `gcloud compute forwarding-rules create` | `--target-https-proxy-region=TARGET_HTTPS_PROXY_REGION` | OPTIONAL FLAGS | Region of the https proxy to operate on. |
| `gcloud compute forwarding-rules create` | `--global-target-tcp-proxy` | OPTIONAL FLAGS | If set, the tcp proxy is global. |
| `gcloud compute forwarding-rules create` | `--target-tcp-proxy-region=TARGET_TCP_PROXY_REGION` | OPTIONAL FLAGS | Region of the tcp proxy to operate on. |
| `gcloud compute forwarding-rules create` | `--port-range=[PORT \| START_PORT-END_PORT]` | OPTIONAL FLAGS | DEPRECATED, use --ports. |
| `gcloud compute forwarding-rules create` | `--ports=ALL \| [PORT \| START_PORT-END_PORT],[...]` | OPTIONAL FLAGS | List of comma-separated ports. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Adapted (not in the official docs): the examples inside the flag descriptions that change resources also use `--project=PROJECT_ID`, and placeholders for existing resources; replace them with your values.
- Corrected from the official docs: the `--target-grpc-proxy` description names `INTERNAL_MANAGED` or `EXTERNAL_MANAGED`, but the `--load-balancing-scheme` description of this command lists `INTERNAL_SELF_MANAGED`, not those two, as used with `--target-grpc-proxy`. The example uses `INTERNAL_SELF_MANAGED` and adds `--address`, which the help requires for an internal self-managed forwarding rule (Adapted); the rest of the description is verbatim.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute forwarding-rules create --port-range`: "DEPRECATED, use --ports.".
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/forwarding-rules/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
