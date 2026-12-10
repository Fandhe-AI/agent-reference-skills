---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/container/bare-metal/standalone-clusters
---

# gcloud container bare-metal standalone-clusters

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha container bare-metal standalone-clusters describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`STANDALONE_CLUSTER_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha container bare-metal standalone-clusters describe - describe
        an Anthos on bare metal standalone cluster

SYNOPSIS
    gcloud alpha container bare-metal standalone-clusters describe
        (STANDALONE_CLUSTER : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a cluster named STANDALONE_CLUSTER_ID managed in location us-west1, run:

        $ gcloud alpha container bare-metal standalone-clusters describe \
            STANDALONE_CLUSTER_ID --location=us-west1 \
            --project=PROJECT_ID
```

### gcloud alpha container bare-metal standalone-clusters enroll

Adapted (not in the official docs): in this help text, the `enroll` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MEMBERSHIP_ID`, `STANDALONE_CLUSTER_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha container bare-metal standalone-clusters enroll - enroll an
        Anthos on bare metal standalone cluster

SYNOPSIS
    gcloud alpha container bare-metal standalone-clusters enroll
        (STANDALONE_CLUSTER : --location=LOCATION)
        (--membership=MEMBERSHIP : --membership-location=MEMBERSHIP_LOCATION
          --membership-project=MEMBERSHIP_PROJECT) [--async]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To enroll a cluster named STANDALONE_CLUSTER_ID managed in location us-west1 with
    cluster membership of
    projects/PROJECT_ID/locations/us-west1/memberships/MEMBERSHIP_ID, run:

        $ gcloud alpha container bare-metal standalone-clusters enroll \
            STANDALONE_CLUSTER_ID --location=us-west1 \
            --membership=projects/PROJECT_ID/locations/us-west1/memberships/MEMBERSHIP_ID \
            --project=PROJECT_ID
```

### gcloud alpha container bare-metal standalone-clusters list

```text
NAME
    gcloud alpha container bare-metal standalone-clusters list - list Anthos on
        bare metal standalone clusters

SYNOPSIS
    gcloud alpha container bare-metal standalone-clusters list
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To lists all clusters managed in location us-west1, run:

        $ gcloud alpha container bare-metal standalone-clusters list \
            --location=us-west1
```

### gcloud alpha container bare-metal standalone-clusters query-version-config

Adapted (not in the official docs): in this help text, the `query-version-config` example joins the broken line continuation and passes `--standalone-cluster` (the flag in the SYNOPSIS) instead of `--cluster`; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha container bare-metal standalone-clusters query-version-config
        - query versions for upgrading an Anthos on bare metal standalone
        cluster

SYNOPSIS
    gcloud alpha container bare-metal standalone-clusters query-version-config
        [--location=LOCATION] [--standalone-cluster=STANDALONE_CLUSTER]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To query versions for upgrading a standalone cluster named my-cluster in
    location us-west1, run:

    $ gcloud alpha container bare-metal standalone-clusters query-version-config --location=us-west1 --standalone-cluster=my-cluster
```

### gcloud alpha container bare-metal standalone-clusters unenroll

Adapted (not in the official docs): in this help text, the `unenroll` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`STANDALONE_CLUSTER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha container bare-metal standalone-clusters unenroll - unenroll
        an Anthos on bare metal standalone cluster

SYNOPSIS
    gcloud alpha container bare-metal standalone-clusters unenroll
        (STANDALONE_CLUSTER : --location=LOCATION) [--allow-missing] [--async]
        [--ignore-errors] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To unenroll a standalone cluster named STANDALONE_CLUSTER_ID managed in location
    us-west1, run:

        $ gcloud alpha container bare-metal standalone-clusters unenroll \
            STANDALONE_CLUSTER_ID --location=us-west1 \
            --project=PROJECT_ID
```

### gcloud alpha container bare-metal standalone-clusters update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`STANDALONE_CLUSTER_ID`), also in its description; the `update` example adds a field to change (`--admin-users=ADMIN_USERS`) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha container bare-metal standalone-clusters update - update an
        Anthos on bare metal standalone cluster

SYNOPSIS
    gcloud alpha container bare-metal standalone-clusters update
        (STANDALONE_CLUSTER : --location=LOCATION) [--admin-users=ADMIN_USERS]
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
          --control-plane-node-taints=[KEY=VALUE:EFFECT,...]]
        [--bgp-lb-address-pools=[addresses=ADDRESSES],
          [avoid-buggy-ips=AVOID-BUGGY-IPS],
          [manual-assign=MANUAL-ASSIGN],[pool=POOL] --bgp-lb-asn=BGP_LB_ASN
          --bgp-lb-peer-configs=[asn=ASN],
          [control-plane-nodes=CONTROL-PLANE-NODES],[ip-address=IP-ADDRESS]
          --bgp-lb-load-balancer-node-configs=[labels=LABELS],[node-ip=NODE-IP]
          --bgp-lb-load-balancer-node-labels=[KEY=VALUE,...]
          --bgp-lb-load-balancer-node-taints=[KEY=VALUE:EFFECT,...]
          | --metal-lb-address-pools=[addresses=ADDRESSES],
          [avoid-buggy-ips=AVOID-BUGGY-IPS],
          [manual-assign=MANUAL-ASSIGN],[pool=POOL]
          --metal-lb-load-balancer-node-configs=[labels=LABELS],
          [node-ip=NODE-IP]
          --metal-lb-load-balancer-node-labels=[KEY=VALUE,...]
          --metal-lb-load-balancer-node-taints=[KEY=VALUE:EFFECT,...]]
        [--island-mode-service-address-cidr-blocks=SERVICE_ADDRESS,[...]
          --disable-sr-iov-config | --enable-sr-iov-config]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a standalone cluster named STANDALONE_CLUSTER_ID managed in location
    us-west1, run:

        $ gcloud alpha container bare-metal standalone-clusters update \
            STANDALONE_CLUSTER_ID --location=us-west1 \
            --project=PROJECT_ID --admin-users=ADMIN_USERS
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha container bare-metal standalone-clusters describe` | `STANDALONE_CLUSTER` | POSITIONAL ARGUMENTS | ID of the standalone\_cluster or fully qualified identifier for the standalone\_cluster. |
| `gcloud alpha container bare-metal standalone-clusters describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the standalone\_cluster. |
| `gcloud alpha container bare-metal standalone-clusters enroll` | `STANDALONE_CLUSTER` | POSITIONAL ARGUMENTS | ID of the standalone\_cluster or fully qualified identifier for the standalone\_cluster. |
| `gcloud alpha container bare-metal standalone-clusters enroll` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the standalone\_cluster. |
| `gcloud alpha container bare-metal standalone-clusters enroll` | `--membership=MEMBERSHIP` | REQUIRED FLAGS | ID of the membership or fully qualified identifier for the membership. |
| `gcloud alpha container bare-metal standalone-clusters enroll` | `--membership-location=MEMBERSHIP_LOCATION` | REQUIRED FLAGS | Google Cloud location for the membership. |
| `gcloud alpha container bare-metal standalone-clusters enroll` | `--membership-project=MEMBERSHIP_PROJECT` | REQUIRED FLAGS | Google Cloud project for the membership. |
| `gcloud alpha container bare-metal standalone-clusters enroll` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha container bare-metal standalone-clusters list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha container bare-metal standalone-clusters list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha container bare-metal standalone-clusters list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha container bare-metal standalone-clusters list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha container bare-metal standalone-clusters list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha container bare-metal standalone-clusters list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha container bare-metal standalone-clusters query-version-config` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha container bare-metal standalone-clusters query-version-config` | `--standalone-cluster=STANDALONE_CLUSTER` | FLAGS | ID of the standalone\_cluster or fully qualified identifier for the standalone\_cluster. |
| `gcloud alpha container bare-metal standalone-clusters unenroll` | `STANDALONE_CLUSTER` | POSITIONAL ARGUMENTS | ID of the standalone\_cluster or fully qualified identifier for the standalone\_cluster. |
| `gcloud alpha container bare-metal standalone-clusters unenroll` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the standalone\_cluster. |
| `gcloud alpha container bare-metal standalone-clusters unenroll` | `--allow-missing` | FLAGS | If set, and the Bare Metal standalone cluster is not found, the request will succeed but no action will be taken. |
| `gcloud alpha container bare-metal standalone-clusters unenroll` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha container bare-metal standalone-clusters unenroll` | `--ignore-errors` | FLAGS | If set, the unenrollment of a bare metal standalone cluster resource will succeed even if errors occur during unenrollment. |
| `gcloud alpha container bare-metal standalone-clusters update` | `STANDALONE_CLUSTER` | POSITIONAL ARGUMENTS | ID of the standalone\_cluster or fully qualified identifier for the standalone\_cluster. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the standalone\_cluster. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--admin-users=ADMIN_USERS` | FLAGS | Users that will be granted the cluster-admin role on the cluster, providing full access to the cluster. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--allow-missing` | FLAGS | If set, and the Anthos standalone cluster on bare metal is not found, the update request will try to create a new standalone cluster with the provided configuration. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--binauthz-evaluation-mode=BINAUTHZ_EVALUATION_MODE` | FLAGS | Set Binary Authorization evaluation mode for this cluster. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--description=DESCRIPTION` | FLAGS | Description for the resource. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--enable-application-logs` | FLAGS | Whether collection of application logs/metrics should be enabled (in addition to system logs/metrics). |
| `gcloud alpha container bare-metal standalone-clusters update` | `--login-user=LOGIN_USER` | FLAGS | User name used to access node machines. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--maintenance-address-cidr-blocks=[MAINTENANCE_ADDRESS_CIDR_BLOCKS,...]` | FLAGS | IPv4 addresses to be placed into maintenance mode. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--validate-only` | FLAGS | If set, only validate the request, but do not actually perform the operation. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--version=VERSION` | FLAGS | Anthos on bare metal version for the standalone cluster resource. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--add-annotations=[KEY1=VALUE1,KEY2=VALUE2,...]` | FLAGS | Add the given key-value pairs to the current annotations, or update its value if the key already exists. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--remove-annotations=[KEY1,KEY2,...]` | FLAGS | Remove annotations of the given keys. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--api-server-args=[KEY=VALUE,...]` | FLAGS | API Server argument configuration. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--control-plane-node-configs=[labels=LABELS],[node-ip=NODE-IP]` | FLAGS | Control plane node configuration. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--control-plane-node-labels=[KEY=VALUE,...]` | FLAGS | Labels assigned to nodes of a node pool. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--control-plane-node-taints=[KEY=VALUE:EFFECT,...]` | FLAGS | Node taint applied to every Kubernetes node in a node pool. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--bgp-lb-address-pools=[addresses=ADDRESSES],[avoid-buggy-ips=AVOID-BUGGY-IPS],[manual-assign=MANUAL-ASSIGN],[pool=POOL]` | FLAGS | BGP LB address pools configuration. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--bgp-lb-asn=BGP_LB_ASN` | FLAGS | BGP autonomous system number (ASN) of the cluster. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--bgp-lb-peer-configs=[asn=ASN],[control-plane-nodes=CONTROL-PLANE-NODES],[ip-address=IP-ADDRESS]` | FLAGS | BGP LB peer configuration. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--bgp-lb-load-balancer-node-configs=[labels=LABELS],[node-ip=NODE-IP]` | FLAGS | BGP LB load balancer node configuration. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--bgp-lb-load-balancer-node-labels=[KEY=VALUE,...]` | FLAGS | Labels assigned to nodes of a BGP LB node pool. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--bgp-lb-load-balancer-node-taints=[KEY=VALUE:EFFECT,...]` | FLAGS | Node taint applied to every node in a BGP LB node pool. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--metal-lb-address-pools=[addresses=ADDRESSES],[avoid-buggy-ips=AVOID-BUGGY-IPS],[manual-assign=MANUAL-ASSIGN],[pool=POOL]` | FLAGS | MetalLB address pools configuration. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--metal-lb-load-balancer-node-configs=[labels=LABELS],[node-ip=NODE-IP]` | FLAGS | MetalLB load balancer node configuration. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--metal-lb-load-balancer-node-labels=[KEY=VALUE,...]` | FLAGS | Labels assigned to nodes of a MetalLB node pool. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--metal-lb-load-balancer-node-taints=[KEY=VALUE:EFFECT,...]` | FLAGS | Node taint applied to every node in a MetalLB node pool. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--island-mode-service-address-cidr-blocks=SERVICE_ADDRESS,[...]` | FLAGS | IPv4 address range for all services in the cluster. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--disable-sr-iov-config` | FLAGS | If set, the SR-IOV operator won't be installed. |
| `gcloud alpha container bare-metal standalone-clusters update` | `--enable-sr-iov-config` | FLAGS | If set, install the SR-IOV operator. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `enroll` / `unenroll` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`MEMBERSHIP_ID`, `STANDALONE_CLUSTER_ID`), also in their descriptions.
- Corrected from the official docs (`query-version-config` example): the `gcloud alpha container bare-metal standalone-clusters query-version-config` example in `gcloud help` has a literal backslash followed by spaces in the middle of the line (not a line continuation) and passes `--cluster`, which the SYNOPSIS does not define; the example here is on one line and uses `--standalone-cluster` (Adapted).
- Corrected from the official docs (update example): the `gcloud alpha container bare-metal standalone-clusters update` example in `gcloud help` names no field to change (it passes only the resource to change and its location); the example here adds `--admin-users=ADMIN_USERS`, the first update flag in the SYNOPSIS that takes a single value, and its description says which field it changes. Use the update flags on this page for other fields.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/container/bare-metal/standalone-clusters (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
