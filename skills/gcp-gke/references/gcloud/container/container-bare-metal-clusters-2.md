---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/bare-metal/clusters
---

# gcloud container bare-metal clusters (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus the EXAMPLES of one read-only command on a split page that has no GA command (see Notes; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta container bare-metal clusters query-version-config

```text
NAME
    gcloud beta container bare-metal clusters query-version-config - query
        versions for creating or upgrading an Anthos on bare metal user cluster

SYNOPSIS
    gcloud beta container bare-metal clusters query-version-config
        [--location=LOCATION]
        [--cluster=CLUSTER
          | [--admin-cluster-membership=ADMIN_CLUSTER_MEMBERSHIP
          : --admin-cluster-membership-location=ADMIN_CLUSTER_MEMBERSHIP_LOCATION; default="global" --admin-cluster-membership-project=ADMIN_CLUSTER_MEMBERSHIP_PROJECT]]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud beta container bare-metal clusters query-version-config \
    --project=PROJECT_ID
```

### gcloud beta container bare-metal clusters update

```text
NAME
    gcloud beta container bare-metal clusters update - update an Anthos cluster
        on bare metal

SYNOPSIS
    gcloud beta container bare-metal clusters update
        (CLUSTER : --location=LOCATION) [--admin-users=ADMIN_USERS]
        [--allow-missing] [--async]
        [--binauthz-evaluation-mode=BINAUTHZ_EVALUATION_MODE]
        [--description=DESCRIPTION] [--enable-application-logs]
        [--login-user=LOGIN_USER]
        [--maintenance-address-cidr-blocks=[MAINTENANCE_ADDRESS_CIDR_BLOCKS,
          ...]] [--validate-only] [--version=VERSION]
        [--add-annotations=[KEY1=VALUE1,KEY2=VALUE2,...]
          | --remove-annotations=[KEY1,KEY2,...]]
        [--api-server-args=[KEY=VALUE,...]
          --control-plane-node-configs=[labels=LABELS],[node-ip=NODE-IP]
          --control-plane-node-labels=[KEY=VALUE,...]
          --control-plane-node-taints=[KEY=VALUE:EFFECT,...]
          --control-plane-registry-burst=CONTROL_PLANE_REGISTRY_BURST
          --control-plane-registry-pull-qps=CONTROL_PLANE_REGISTRY_PULL_QPS
          --disable-control-plane-serialize-image-pulls
          | --enable-control-plane-serialize-image-pulls]
        [--bgp-address-pools=[addresses=ADDRESSES],
          [avoid-buggy-ips=AVOID-BUGGY-IPS],
          [manual-assign=MANUAL-ASSIGN],[pool=POOL] --bgp-asn=BGP_ASN
          --bgp-peer-configs=[asn=ASN,
          ip=IP,control-plane-nodes=NODE_IP_1;NODE_IP_2,...]
          --bgp-load-balancer-node-configs=[node-ip=IP,
          labels=KEY1=VALUE1;KEY2=VALUE2,...]
          --bgp-load-balancer-node-labels=[KEY=VALUE,...]
          --bgp-load-balancer-node-taints=[KEY=VALUE:EFFECT,...]
          --bgp-load-balancer-registry-burst=BGP_LOAD_BALANCER_REGISTRY_BURST
          --bgp-load-balancer-registry-pull-qps=BGP_LOAD_BALANCER_REGISTRY_PULL_QPS --disable-bgp-load-balancer-serialize-image-pulls | --enable-bgp-load-balancer-serialize-image-pulls | --metal-lb-address-pools=[addresses=ADDRESSES],
          [avoid-buggy-ips=AVOID-BUGGY-IPS],
          [manual-assign=MANUAL-ASSIGN],[pool=POOL]
          --metal-lb-load-balancer-node-configs=[labels=LABELS],
          [node-ip=NODE-IP]
          --metal-lb-load-balancer-node-labels=[KEY=VALUE,...]
          --metal-lb-load-balancer-node-taints=[KEY=VALUE:EFFECT,...]
          --metal-lb-load-balancer-registry-burst=METAL_LB_LOAD_BALANCER_REGISTRY_BURST --metal-lb-load-balancer-registry-pull-qps=METAL_LB_LOAD_BALANCER_REGISTRY_PULL_QPS --disable-metal-lb-load-balancer-serialize-image-pulls | --enable-metal-lb-load-balancer-serialize-image-pulls]
        [--island-mode-service-address-cidr-blocks=SERVICE_ADDRESS,[...]
          --disable-sr-iov-config | --enable-sr-iov-config]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; it also passes `--admin-users=ADMIN_USERS`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta container bare-metal clusters update CLUSTER_ID \
    --location=LOCATION \
    --admin-users=ADMIN_USERS \
    --project=PROJECT_ID
```

### gcloud alpha container bare-metal clusters create

```text
NAME
    gcloud alpha container bare-metal clusters create - create an Anthos
        cluster on bare metal

SYNOPSIS
    gcloud alpha container bare-metal clusters create
        (CLUSTER : --location=LOCATION) --version=VERSION
        (--admin-cluster-membership=ADMIN_CLUSTER_MEMBERSHIP
          : --admin-cluster-membership-location=ADMIN_CLUSTER_MEMBERSHIP_LOCATION --admin-cluster-membership-project=ADMIN_CLUSTER_MEMBERSHIP_PROJECT)
        (--control-plane-load-balancer-port=CONTROL_PLANE_LOAD_BALANCER_PORT
          (--control-plane-vip=CONTROL_PLANE_VIP
          --ingress-vip=INGRESS_VIP) (--enable-manual-lb
          | [--bgp-address-pools=[addresses=ADDRESSES],
          [avoid-buggy-ips=AVOID-BUGGY-IPS],
          [manual-assign=MANUAL-ASSIGN],[pool=POOL] --bgp-asn=BGP_ASN
          --bgp-peer-configs=[asn=ASN,
          ip=IP,control-plane-nodes=NODE_IP_1;NODE_IP_2,...]
          : [--bgp-load-balancer-node-configs=[node-ip=IP,
          labels=KEY1=VALUE1;KEY2=VALUE2,...]
          : --bgp-load-balancer-node-labels=[KEY=VALUE,...]
          --bgp-load-balancer-node-taints=[KEY=VALUE:EFFECT,...]
          --bgp-load-balancer-registry-burst=BGP_LOAD_BALANCER_REGISTRY_BURST
          --bgp-load-balancer-registry-pull-qps=BGP_LOAD_BALANCER_REGISTRY_PULL_QPS --disable-bgp-load-balancer-serialize-image-pulls]] | [--metal-lb-address-pools=[addresses=ADDRESSES],
          [avoid-buggy-ips=AVOID-BUGGY-IPS],
          [manual-assign=MANUAL-ASSIGN],[pool=POOL]
          : --metal-lb-load-balancer-node-configs=[labels=LABELS],
          [node-ip=NODE-IP]
          --metal-lb-load-balancer-node-labels=[KEY=VALUE,...]
          --metal-lb-load-balancer-node-taints=[KEY=VALUE:EFFECT,...]
          --disable-metal-lb-load-balancer-serialize-image-pulls
          --metal-lb-load-balancer-registry-burst=METAL_LB_LOAD_BALANCER_REGISTRY_BURST --metal-lb-load-balancer-registry-pull-qps=METAL_LB_LOAD_BALANCER_REGISTRY_PULL_QPS]))
        ((((--control-plane-node-configs=[labels=LABELS],[node-ip=NODE-IP]
          : --control-plane-node-labels=[KEY=VALUE,...]
          --control-plane-node-taints=[KEY=VALUE:EFFECT,...]
          --control-plane-registry-burst=CONTROL_PLANE_REGISTRY_BURST
          --control-plane-registry-pull-qps=CONTROL_PLANE_REGISTRY_PULL_QPS
          --disable-control-plane-serialize-image-pulls)))
          : --api-server-args=[KEY=VALUE,...])
        ((--lvp-node-mounts-config-path=LVP_NODE_MOUNTS_CONFIG_PATH
          --lvp-node-mounts-config-storage-class=LVP_NODE_MOUNTS_CONFIG_STORAGE_CLASS) ((--lvp-share-path=LVP_SHARE_PATH --lvp-share-storage-class=LVP_SHARE_STORAGE_CLASS) : --shared-path-pv-count=SHARED_PATH_PV_COUNT))
        [--admin-users=ADMIN_USERS] [--annotations=[KEY=VALUE,...]] [--async]
        [--binauthz-evaluation-mode=BINAUTHZ_EVALUATION_MODE]
        [--description=DESCRIPTION] [--enable-application-logs]
        [--login-user=LOGIN_USER]
        [--maintenance-address-cidr-blocks=[MAINTENANCE_ADDRESS_CIDR_BLOCKS,
          ...]] [--upgrade-control-plane=UPGRADE_CONTROL_PLANE]
        [--validate-only]
        [--container-runtime=CONTAINER_RUNTIME
          --max-pods-per-node=MAX_PODS_PER_NODE]
        [[(--island-mode-pod-address-cidr-blocks=POD_ADDRESS,[POD_ADDRESS,...]
          --island-mode-service-address-cidr-blocks=SERVICE_ADDRESS,[...])
          : --enable-advanced-networking
          --enable-multi-nic-config --enable-sr-iov-config]]
        [--uri=URI : --no-proxy=[NO_PROXY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container bare-metal clusters delete

```text
NAME
    gcloud alpha container bare-metal clusters delete - delete an Anthos
        cluster on bare metal

SYNOPSIS
    gcloud alpha container bare-metal clusters delete
        (CLUSTER : --location=LOCATION) [--allow-missing] [--async] [--force]
        [--ignore-errors] [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha container bare-metal clusters delete CLUSTER_ID \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud alpha container bare-metal clusters describe

```text
NAME
    gcloud alpha container bare-metal clusters describe - describe an Anthos
        cluster on bare metal

SYNOPSIS
    gcloud alpha container bare-metal clusters describe
        (CLUSTER : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha container bare-metal clusters describe CLUSTER_ID \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud alpha container bare-metal clusters enroll

```text
NAME
    gcloud alpha container bare-metal clusters enroll - enroll an Anthos
        cluster on bare metal

SYNOPSIS
    gcloud alpha container bare-metal clusters enroll
        (CLUSTER : --location=LOCATION)
        (--admin-cluster-membership=ADMIN_CLUSTER_MEMBERSHIP
          : --admin-cluster-membership-location=ADMIN_CLUSTER_MEMBERSHIP_LOCATION --admin-cluster-membership-project=ADMIN_CLUSTER_MEMBERSHIP_PROJECT)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha container bare-metal clusters enroll CLUSTER_ID \
    --location=LOCATION \
    --admin-cluster-membership=ADMIN_CLUSTER_MEMBERSHIP \
    --admin-cluster-membership-location=ADMIN_CLUSTER_MEMBERSHIP_LOCATION \
    --admin-cluster-membership-project=ADMIN_CLUSTER_MEMBERSHIP_PROJECT \
    --project=PROJECT_ID
```

### gcloud alpha container bare-metal clusters list

```text
NAME
    gcloud alpha container bare-metal clusters list - list Anthos clusters on
        bare metal

SYNOPSIS
    gcloud alpha container bare-metal clusters list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To lists all clusters managed in location us-west1, run:

        $ gcloud alpha container bare-metal clusters list --location=us-west1
```

### gcloud alpha container bare-metal clusters query-version-config

```text
NAME
    gcloud alpha container bare-metal clusters query-version-config - query
        versions for creating or upgrading an Anthos on bare metal user cluster

SYNOPSIS
    gcloud alpha container bare-metal clusters query-version-config
        [--location=LOCATION]
        [--cluster=CLUSTER
          | [--admin-cluster-membership=ADMIN_CLUSTER_MEMBERSHIP
          : --admin-cluster-membership-location=ADMIN_CLUSTER_MEMBERSHIP_LOCATION; default="global" --admin-cluster-membership-project=ADMIN_CLUSTER_MEMBERSHIP_PROJECT]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container bare-metal clusters update

```text
NAME
    gcloud alpha container bare-metal clusters update - update an Anthos
        cluster on bare metal

SYNOPSIS
    gcloud alpha container bare-metal clusters update
        (CLUSTER : --location=LOCATION) [--admin-users=ADMIN_USERS]
        [--allow-missing] [--async]
        [--binauthz-evaluation-mode=BINAUTHZ_EVALUATION_MODE]
        [--description=DESCRIPTION] [--enable-application-logs]
        [--login-user=LOGIN_USER]
        [--maintenance-address-cidr-blocks=[MAINTENANCE_ADDRESS_CIDR_BLOCKS,
          ...]] [--upgrade-control-plane=UPGRADE_CONTROL_PLANE]
        [--validate-only] [--version=VERSION]
        [--add-annotations=[KEY1=VALUE1,KEY2=VALUE2,...]
          | --remove-annotations=[KEY1,KEY2,...]]
        [--api-server-args=[KEY=VALUE,...]
          --control-plane-node-configs=[labels=LABELS],[node-ip=NODE-IP]
          --control-plane-node-labels=[KEY=VALUE,...]
          --control-plane-node-taints=[KEY=VALUE:EFFECT,...]
          --control-plane-registry-burst=CONTROL_PLANE_REGISTRY_BURST
          --control-plane-registry-pull-qps=CONTROL_PLANE_REGISTRY_PULL_QPS
          --disable-control-plane-serialize-image-pulls
          | --enable-control-plane-serialize-image-pulls]
        [--bgp-address-pools=[addresses=ADDRESSES],
          [avoid-buggy-ips=AVOID-BUGGY-IPS],
          [manual-assign=MANUAL-ASSIGN],[pool=POOL] --bgp-asn=BGP_ASN
          --bgp-peer-configs=[asn=ASN,
          ip=IP,control-plane-nodes=NODE_IP_1;NODE_IP_2,...]
          --bgp-load-balancer-node-configs=[node-ip=IP,
          labels=KEY1=VALUE1;KEY2=VALUE2,...]
          --bgp-load-balancer-node-labels=[KEY=VALUE,...]
          --bgp-load-balancer-node-taints=[KEY=VALUE:EFFECT,...]
          --bgp-load-balancer-registry-burst=BGP_LOAD_BALANCER_REGISTRY_BURST
          --bgp-load-balancer-registry-pull-qps=BGP_LOAD_BALANCER_REGISTRY_PULL_QPS --disable-bgp-load-balancer-serialize-image-pulls | --enable-bgp-load-balancer-serialize-image-pulls | --metal-lb-address-pools=[addresses=ADDRESSES],
          [avoid-buggy-ips=AVOID-BUGGY-IPS],
          [manual-assign=MANUAL-ASSIGN],[pool=POOL]
          --metal-lb-load-balancer-node-configs=[labels=LABELS],
          [node-ip=NODE-IP]
          --metal-lb-load-balancer-node-labels=[KEY=VALUE,...]
          --metal-lb-load-balancer-node-taints=[KEY=VALUE:EFFECT,...]
          --metal-lb-load-balancer-registry-burst=METAL_LB_LOAD_BALANCER_REGISTRY_BURST --metal-lb-load-balancer-registry-pull-qps=METAL_LB_LOAD_BALANCER_REGISTRY_PULL_QPS --disable-metal-lb-load-balancer-serialize-image-pulls | --enable-metal-lb-load-balancer-serialize-image-pulls]
        [--island-mode-service-address-cidr-blocks=SERVICE_ADDRESS,[...]
          --disable-sr-iov-config | --enable-sr-iov-config]
        [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Adapted from the official docs: the help of `gcloud alpha container bare-metal clusters delete` / `gcloud alpha container bare-metal clusters describe` / `gcloud alpha container bare-metal clusters enroll` / `gcloud beta container bare-metal clusters query-version-config` / `gcloud beta container bare-metal clusters update` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud alpha container bare-metal clusters delete` / `gcloud alpha container bare-metal clusters enroll` / `gcloud beta container bare-metal clusters update`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The minimal example of `gcloud beta container bare-metal clusters update` also passes `--admin-users=ADMIN_USERS`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; use the update flags on this page for other fields.
- The alpha / beta commands on this page have GA versions; the help text and EXAMPLES of the GA commands are on [container-bare-metal-clusters-1.md](./container-bare-metal-clusters-1.md).
- So that this split page has a code example, the EXAMPLES of `gcloud alpha container bare-metal clusters list` (a read-only command) are verbatim from `gcloud alpha container bare-metal clusters list --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01); the other alpha / beta commands on this page show NAME and SYNOPSIS only.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command on this page; the EXAMPLES of `gcloud alpha container bare-metal clusters list` come from its `--help` (see the line on the split page above). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/bare-metal/clusters (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
