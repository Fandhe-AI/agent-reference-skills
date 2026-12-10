---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/bare-metal/node-pools
---

# gcloud container bare-metal node-pools

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container bare-metal node-pools create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container bare-metal node-pools create - create a node pool in an
        Anthos cluster on bare metal

SYNOPSIS
    gcloud container bare-metal node-pools create
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION)
        (--node-configs=[labels=LABELS],[node-ip=NODE-IP]
          : --node-labels=[KEY=VALUE,...] --node-taints=[KEY=VALUE:EFFECT,...]
          --disable-serialize-image-pulls --registry-burst=REGISTRY_BURST
          --registry-pull-qps=REGISTRY_PULL_QPS)
        [--annotations=[KEY=VALUE,...]] [--async] [--display-name=DISPLAY_NAME]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a node pool in an Anthos cluster on bare metal.

EXAMPLES
    To create a node pool named my-node-pool in a cluster named CLUSTER_ID
    managed in location us-west1, run:

        $ gcloud container bare-metal node-pools create my-node-pool \
            --cluster=CLUSTER_ID --location=us-west1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Node pool resource - node pool to create The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument node_pool on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NODE_POOL
          ID of the node_pool or fully qualified identifier for the node_pool.

          To set the node_pool attribute:
          + provide the argument node_pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          cluster of the node_pool.

          To set the cluster attribute:
          + provide the argument node_pool on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          Google Cloud location for the node_pool.

          To set the location attribute:
          + provide the argument node_pool on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property container_bare_metal/location.

REQUIRED FLAGS
     Anthos on bare metal node pool configuration.

     This must be specified.

       Populate Bare Metal Node Pool node config.

       Exactly one of these must be specified:

         --node-configs=[labels=LABELS],[node-ip=NODE-IP]
            Bare Metal Node Pool node configuration.

       --node-labels=[KEY=VALUE,...]
          Labels assigned to nodes of a node pool.

       --node-taints=[KEY=VALUE:EFFECT,...]
          Node taint applied to every Kubernetes node in a node pool.

       Modifiable kubelet configurations for bare metal machines.

       --disable-serialize-image-pulls
          If set, prevent the Kubelet from pulling multiple images at a time.

       --registry-burst=REGISTRY_BURST
          Maximum size of bursty pulls, temporarily allow pulls to burst to
          this number, while still not exceeding registry_pull_qps.

       --registry-pull-qps=REGISTRY_PULL_QPS
          Limit of registry pulls per second.

OPTIONAL FLAGS
     --annotations=[KEY=VALUE,...]
        Annotations on the node pool.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --display-name=DISPLAY_NAME
        Display name for the resource.

     --validate-only
        If set, only validate the request, but do not actually perform the
        operation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container bare-metal node-pools create

        $ gcloud beta container bare-metal node-pools create
```

### gcloud container bare-metal node-pools delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `NODE_POOL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container bare-metal node-pools delete - delete a node pool in an
        Anthos cluster on bare metal

SYNOPSIS
    gcloud container bare-metal node-pools delete
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION) [--allow-missing]
        [--async] [--ignore-errors] [--validate-only] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a node pool in an Anthos cluster on bare metal.

EXAMPLES
    To delete a node pool named NODE_POOL_ID in a cluster named CLUSTER_ID
    managed in location us-west1, run:

        $ gcloud container bare-metal node-pools delete NODE_POOL_ID \
            --cluster=CLUSTER_ID --location=us-west1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Node pool resource - node pool to delete The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument node_pool on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NODE_POOL
          ID of the node_pool or fully qualified identifier for the node_pool.

          To set the node_pool attribute:
          + provide the argument node_pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          cluster of the node_pool.

          To set the cluster attribute:
          + provide the argument node_pool on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          Google Cloud location for the node_pool.

          To set the location attribute:
          + provide the argument node_pool on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property container_bare_metal/location.

FLAGS
     --allow-missing
        If set, and the Bare Metal Node Pool is not found, the request will
        succeed but no action will be taken.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --ignore-errors
        If set, the deletion of a Bare Metal Node Pool resource will succeed
        even if errors occur during deletion.

     --validate-only
        If set, only validate the request, but do not actually perform the
        operation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container bare-metal node-pools delete

        $ gcloud beta container bare-metal node-pools delete
```

### gcloud container bare-metal node-pools describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `NODE_POOL_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container bare-metal node-pools describe - describe a node pool in
        an Anthos cluster on bare metal

SYNOPSIS
    gcloud container bare-metal node-pools describe
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a node pool in an Anthos cluster on bare metal.

EXAMPLES
    To describe a node pool named NODE_POOL_ID in a cluster named CLUSTER_ID
    managed in location us-west1, run:

        $ gcloud container bare-metal node-pools describe NODE_POOL_ID \
            --cluster=CLUSTER_ID --location=us-west1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Node pool resource - node pool to describe The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument node_pool on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NODE_POOL
          ID of the node_pool or fully qualified identifier for the node_pool.

          To set the node_pool attribute:
          + provide the argument node_pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          cluster of the node_pool.

          To set the cluster attribute:
          + provide the argument node_pool on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          Google Cloud location for the node_pool.

          To set the location attribute:
          + provide the argument node_pool on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property container_bare_metal/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container bare-metal node-pools describe

        $ gcloud beta container bare-metal node-pools describe
```

### gcloud container bare-metal node-pools enroll

Adapted (not in the official docs): in this help text, the `enroll` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `NODE_POOL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container bare-metal node-pools enroll - enroll a node pool of a
        user cluster in Anthos on bare metal

SYNOPSIS
    gcloud container bare-metal node-pools enroll
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION) [--async]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Enroll a node pool of a user cluster in Anthos on bare metal.

EXAMPLES
    To enroll a node pool named NODE_POOL_ID in a cluster named CLUSTER_ID
    managed in location us-west1, run:

        $ gcloud container bare-metal node-pools enroll NODE_POOL_ID \
            --cluster=CLUSTER_ID --location=us-west1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Node pool resource - node pool to enroll The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument node_pool on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NODE_POOL
          ID of the node_pool or fully qualified identifier for the node_pool.

          To set the node_pool attribute:
          + provide the argument node_pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          cluster of the node_pool.

          To set the cluster attribute:
          + provide the argument node_pool on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          Google Cloud location for the node_pool.

          To set the location attribute:
          + provide the argument node_pool on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property container_bare_metal/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --validate-only
        If set, only validate the request, but do not actually perform the
        operation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container bare-metal node-pools enroll

        $ gcloud beta container bare-metal node-pools enroll
```

### gcloud container bare-metal node-pools list

```text
NAME
    gcloud container bare-metal node-pools list - list node pools in an Anthos
        cluster on bare metal

SYNOPSIS
    gcloud container bare-metal node-pools list
        (--cluster=CLUSTER : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List node pools in an Anthos cluster on bare metal.

EXAMPLES
    To list all node pools in a cluster named my-cluster managed in location
    us-west1, run:

        $ gcloud container bare-metal node-pools list --cluster=my-cluster \
            --location=us-west1

REQUIRED FLAGS
     Cluster resource - cluster to list The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --cluster=CLUSTER
          ID of the cluster or fully qualified identifier for the cluster.

          To set the cluster attribute:
          + provide the argument --cluster on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          Google Cloud location for the cluster.

          To set the location attribute:
          + provide the argument --cluster on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property container_bare_metal/location.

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

        $ gcloud alpha container bare-metal node-pools list

        $ gcloud beta container bare-metal node-pools list
```

### gcloud container bare-metal node-pools update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `NODE_POOL_ID`), also in its description; the example adds a field to change (`--display-name=DISPLAY_NAME`) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container bare-metal node-pools update - update a node pool in an
        Anthos cluster on bare metal

SYNOPSIS
    gcloud container bare-metal node-pools update
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION) [--allow-missing]
        [--async] [--display-name=DISPLAY_NAME] [--validate-only]
        [--node-configs=[labels=LABELS],[node-ip=NODE-IP]
          --node-labels=[KEY=VALUE,...] --node-taints=[KEY=VALUE:EFFECT,...]
          --registry-burst=REGISTRY_BURST
          --registry-pull-qps=REGISTRY_PULL_QPS --disable-serialize-image-pulls
          | --enable-serialize-image-pulls] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a node pool in an Anthos cluster on bare metal.

EXAMPLES
    To update a node pool named NODE_POOL_ID in a cluster named CLUSTER_ID
    managed in location us-west1, run:

        $ gcloud container bare-metal node-pools update NODE_POOL_ID \
            --cluster=CLUSTER_ID --location=us-west1 \
            --project=PROJECT_ID --display-name=DISPLAY_NAME

POSITIONAL ARGUMENTS
     Node pool resource - node pool to update The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument node_pool on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NODE_POOL
          ID of the node_pool or fully qualified identifier for the node_pool.

          To set the node_pool attribute:
          + provide the argument node_pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          cluster of the node_pool.

          To set the cluster attribute:
          + provide the argument node_pool on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          Google Cloud location for the node_pool.

          To set the location attribute:
          + provide the argument node_pool on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property container_bare_metal/location.

FLAGS
     --allow-missing
        If set, and the Anthos cluster on bare metal is not found, the update
        request will try to create a new cluster with the provided
        configuration.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --display-name=DISPLAY_NAME
        Display name for the resource.

     --validate-only
        If set, only validate the request, but do not actually perform the
        operation.

     Anthos on bare metal node pool configuration.

     Populate Bare Metal Node Pool node config.

     At most one of these can be specified:

       --node-configs=[labels=LABELS],[node-ip=NODE-IP]
          Bare Metal Node Pool node configuration.

     --node-labels=[KEY=VALUE,...]
        Labels assigned to nodes of a node pool.

     --node-taints=[KEY=VALUE:EFFECT,...]
        Node taint applied to every Kubernetes node in a node pool.

     Modifiable kubelet configurations for bare metal machines.

     --registry-burst=REGISTRY_BURST
        Maximum size of bursty pulls, temporarily allow pulls to burst to this
        number, while still not exceeding registry_pull_qps.

     --registry-pull-qps=REGISTRY_PULL_QPS
        Limit of registry pulls per second.

     At most one of these can be specified:

       --disable-serialize-image-pulls
          If set, prevent the Kubelet from pulling multiple images at a time.

       --enable-serialize-image-pulls
          If set, enable the Kubelet to pull multiple images at a time.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container bare-metal node-pools update

        $ gcloud beta container bare-metal node-pools update
```

### gcloud beta container bare-metal node-pools create

```text
NAME
    gcloud beta container bare-metal node-pools create - create a node pool in
        an Anthos cluster on bare metal

SYNOPSIS
    gcloud beta container bare-metal node-pools create
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION)
        (--node-configs=[labels=LABELS],[node-ip=NODE-IP]
          : --node-labels=[KEY=VALUE,...] --node-taints=[KEY=VALUE:EFFECT,...]
          --disable-serialize-image-pulls --registry-burst=REGISTRY_BURST
          --registry-pull-qps=REGISTRY_PULL_QPS)
        [--annotations=[KEY=VALUE,...]] [--async] [--display-name=DISPLAY_NAME]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container bare-metal node-pools delete

```text
NAME
    gcloud beta container bare-metal node-pools delete - delete a node pool in
        an Anthos cluster on bare metal

SYNOPSIS
    gcloud beta container bare-metal node-pools delete
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION) [--allow-missing]
        [--async] [--ignore-errors] [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container bare-metal node-pools describe

```text
NAME
    gcloud beta container bare-metal node-pools describe - describe a node pool
        in an Anthos cluster on bare metal

SYNOPSIS
    gcloud beta container bare-metal node-pools describe
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container bare-metal node-pools enroll

```text
NAME
    gcloud beta container bare-metal node-pools enroll - enroll a node pool of
        a user cluster in Anthos on bare metal

SYNOPSIS
    gcloud beta container bare-metal node-pools enroll
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION) [--async]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container bare-metal node-pools list

```text
NAME
    gcloud beta container bare-metal node-pools list - list node pools in an
        Anthos cluster on bare metal

SYNOPSIS
    gcloud beta container bare-metal node-pools list
        (--cluster=CLUSTER : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container bare-metal node-pools update

```text
NAME
    gcloud beta container bare-metal node-pools update - update a node pool in
        an Anthos cluster on bare metal

SYNOPSIS
    gcloud beta container bare-metal node-pools update
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION) [--allow-missing]
        [--async] [--display-name=DISPLAY_NAME] [--validate-only]
        [--node-configs=[labels=LABELS],[node-ip=NODE-IP]
          --node-labels=[KEY=VALUE,...] --node-taints=[KEY=VALUE:EFFECT,...]
          --registry-burst=REGISTRY_BURST
          --registry-pull-qps=REGISTRY_PULL_QPS --disable-serialize-image-pulls
          | --enable-serialize-image-pulls] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container bare-metal node-pools create

```text
NAME
    gcloud alpha container bare-metal node-pools create - create a node pool in
        an Anthos cluster on bare metal

SYNOPSIS
    gcloud alpha container bare-metal node-pools create
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION)
        (--node-configs=[labels=LABELS],[node-ip=NODE-IP]
          : --node-labels=[KEY=VALUE,...] --node-taints=[KEY=VALUE:EFFECT,...]
          --disable-serialize-image-pulls --registry-burst=REGISTRY_BURST
          --registry-pull-qps=REGISTRY_PULL_QPS)
        [--annotations=[KEY=VALUE,...]] [--async] [--display-name=DISPLAY_NAME]
        [--validate-only] [--version=VERSION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container bare-metal node-pools delete

```text
NAME
    gcloud alpha container bare-metal node-pools delete - delete a node pool in
        an Anthos cluster on bare metal

SYNOPSIS
    gcloud alpha container bare-metal node-pools delete
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION) [--allow-missing]
        [--async] [--ignore-errors] [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container bare-metal node-pools describe

```text
NAME
    gcloud alpha container bare-metal node-pools describe - describe a node
        pool in an Anthos cluster on bare metal

SYNOPSIS
    gcloud alpha container bare-metal node-pools describe
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container bare-metal node-pools enroll

```text
NAME
    gcloud alpha container bare-metal node-pools enroll - enroll a node pool of
        a user cluster in Anthos on bare metal

SYNOPSIS
    gcloud alpha container bare-metal node-pools enroll
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION) [--async]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container bare-metal node-pools list

```text
NAME
    gcloud alpha container bare-metal node-pools list - list node pools in an
        Anthos cluster on bare metal

SYNOPSIS
    gcloud alpha container bare-metal node-pools list
        (--cluster=CLUSTER : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container bare-metal node-pools update

```text
NAME
    gcloud alpha container bare-metal node-pools update - update a node pool in
        an Anthos cluster on bare metal

SYNOPSIS
    gcloud alpha container bare-metal node-pools update
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION) [--allow-missing]
        [--async] [--display-name=DISPLAY_NAME] [--validate-only]
        [--version=VERSION]
        [--node-configs=[labels=LABELS],[node-ip=NODE-IP]
          --node-labels=[KEY=VALUE,...] --node-taints=[KEY=VALUE:EFFECT,...]
          --registry-burst=REGISTRY_BURST
          --registry-pull-qps=REGISTRY_PULL_QPS --disable-serialize-image-pulls
          | --enable-serialize-image-pulls] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container bare-metal node-pools create` | `NODE_POOL` | POSITIONAL ARGUMENTS | ID of the node\_pool or fully qualified identifier for the node\_pool. |
| `gcloud container bare-metal node-pools create` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | cluster of the node\_pool. |
| `gcloud container bare-metal node-pools create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the node\_pool. |
| `gcloud container bare-metal node-pools create` | `--node-configs=[labels=LABELS],[node-ip=NODE-IP]` | REQUIRED FLAGS | Bare Metal Node Pool node configuration. |
| `gcloud container bare-metal node-pools create` | `--node-labels=[KEY=VALUE,...]` | REQUIRED FLAGS | Labels assigned to nodes of a node pool. |
| `gcloud container bare-metal node-pools create` | `--node-taints=[KEY=VALUE:EFFECT,...]` | REQUIRED FLAGS | Node taint applied to every Kubernetes node in a node pool. |
| `gcloud container bare-metal node-pools create` | `--disable-serialize-image-pulls` | REQUIRED FLAGS | If set, prevent the Kubelet from pulling multiple images at a time. |
| `gcloud container bare-metal node-pools create` | `--registry-burst=REGISTRY_BURST` | REQUIRED FLAGS | Maximum size of bursty pulls, temporarily allow pulls to burst to this number, while still not exceeding registry\_pull\_qps. |
| `gcloud container bare-metal node-pools create` | `--registry-pull-qps=REGISTRY_PULL_QPS` | REQUIRED FLAGS | Limit of registry pulls per second. |
| `gcloud container bare-metal node-pools create` | `--annotations=[KEY=VALUE,...]` | OPTIONAL FLAGS | Annotations on the node pool. |
| `gcloud container bare-metal node-pools create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container bare-metal node-pools create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Display name for the resource. |
| `gcloud container bare-metal node-pools create` | `--validate-only` | OPTIONAL FLAGS | If set, only validate the request, but do not actually perform the operation. |
| `gcloud container bare-metal node-pools delete` | `NODE_POOL` | POSITIONAL ARGUMENTS | ID of the node\_pool or fully qualified identifier for the node\_pool. |
| `gcloud container bare-metal node-pools delete` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | cluster of the node\_pool. |
| `gcloud container bare-metal node-pools delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the node\_pool. |
| `gcloud container bare-metal node-pools delete` | `--allow-missing` | FLAGS | If set, and the Bare Metal Node Pool is not found, the request will succeed but no action will be taken. |
| `gcloud container bare-metal node-pools delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container bare-metal node-pools delete` | `--ignore-errors` | FLAGS | If set, the deletion of a Bare Metal Node Pool resource will succeed even if errors occur during deletion. |
| `gcloud container bare-metal node-pools delete` | `--validate-only` | FLAGS | If set, only validate the request, but do not actually perform the operation. |
| `gcloud container bare-metal node-pools describe` | `NODE_POOL` | POSITIONAL ARGUMENTS | ID of the node\_pool or fully qualified identifier for the node\_pool. |
| `gcloud container bare-metal node-pools describe` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | cluster of the node\_pool. |
| `gcloud container bare-metal node-pools describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the node\_pool. |
| `gcloud container bare-metal node-pools enroll` | `NODE_POOL` | POSITIONAL ARGUMENTS | ID of the node\_pool or fully qualified identifier for the node\_pool. |
| `gcloud container bare-metal node-pools enroll` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | cluster of the node\_pool. |
| `gcloud container bare-metal node-pools enroll` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the node\_pool. |
| `gcloud container bare-metal node-pools enroll` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container bare-metal node-pools enroll` | `--validate-only` | FLAGS | If set, only validate the request, but do not actually perform the operation. |
| `gcloud container bare-metal node-pools list` | `--cluster=CLUSTER` | REQUIRED FLAGS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud container bare-metal node-pools list` | `--location=LOCATION` | REQUIRED FLAGS | Google Cloud location for the cluster. |
| `gcloud container bare-metal node-pools list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container bare-metal node-pools list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud container bare-metal node-pools list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud container bare-metal node-pools list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container bare-metal node-pools list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud container bare-metal node-pools update` | `NODE_POOL` | POSITIONAL ARGUMENTS | ID of the node\_pool or fully qualified identifier for the node\_pool. |
| `gcloud container bare-metal node-pools update` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | cluster of the node\_pool. |
| `gcloud container bare-metal node-pools update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the node\_pool. |
| `gcloud container bare-metal node-pools update` | `--allow-missing` | FLAGS | If set, and the Anthos cluster on bare metal is not found, the update request will try to create a new cluster with the provided configuration. |
| `gcloud container bare-metal node-pools update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container bare-metal node-pools update` | `--display-name=DISPLAY_NAME` | FLAGS | Display name for the resource. |
| `gcloud container bare-metal node-pools update` | `--validate-only` | FLAGS | If set, only validate the request, but do not actually perform the operation. |
| `gcloud container bare-metal node-pools update` | `--node-configs=[labels=LABELS],[node-ip=NODE-IP]` | FLAGS | Bare Metal Node Pool node configuration. |
| `gcloud container bare-metal node-pools update` | `--node-labels=[KEY=VALUE,...]` | FLAGS | Labels assigned to nodes of a node pool. |
| `gcloud container bare-metal node-pools update` | `--node-taints=[KEY=VALUE:EFFECT,...]` | FLAGS | Node taint applied to every Kubernetes node in a node pool. |
| `gcloud container bare-metal node-pools update` | `--registry-burst=REGISTRY_BURST` | FLAGS | Maximum size of bursty pulls, temporarily allow pulls to burst to this number, while still not exceeding registry\_pull\_qps. |
| `gcloud container bare-metal node-pools update` | `--registry-pull-qps=REGISTRY_PULL_QPS` | FLAGS | Limit of registry pulls per second. |
| `gcloud container bare-metal node-pools update` | `--disable-serialize-image-pulls` | FLAGS | If set, prevent the Kubelet from pulling multiple images at a time. |
| `gcloud container bare-metal node-pools update` | `--enable-serialize-image-pulls` | FLAGS | If set, enable the Kubelet to pull multiple images at a time. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `enroll` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CLUSTER_ID`, `NODE_POOL_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs (update example): the `gcloud container bare-metal node-pools update` example in `gcloud help` names no field to change (it passes only the resource to change, its cluster and location); the example here adds `--display-name=DISPLAY_NAME` as the field to change (Adapted). Use the update flags on this page for other fields.
- Incomplete example: the `create` example gives only the node pool name, `--cluster` and `--location`; gcloud 593.0.0 rejects it ("Exactly one of --node-configs must be specified"), because the SYNOPSIS requires the node configuration (`--node-configs`, for example `--node-configs=node-ip=NODE_IP`). Use the SYNOPSIS and flags on this page to complete the command.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/bare-metal/node-pools (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
