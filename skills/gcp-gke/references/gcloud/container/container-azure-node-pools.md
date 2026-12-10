---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/azure/node-pools
---

# gcloud container azure node-pools

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container azure node-pools create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container azure node-pools create - create a node pool in an Anthos
        cluster on Azure

SYNOPSIS
    gcloud container azure node-pools create
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION)
        --max-pods-per-node=MAX_PODS_PER_NODE --node-version=NODE_VERSION
        --ssh-public-key=SSH_PUBLIC_KEY --subnet-id=SUBNET_ID
        (--max-nodes=MAX_NODES --min-nodes=MIN_NODES)
        [--annotations=ANNOTATION,[ANNOTATION,...]] [--async]
        [--azure-availability-zone=AZURE_AVAILABILITY_ZONE]
        [--config-encryption-key-id=CONFIG_ENCRYPTION_KEY_ID]
        [--config-encryption-public-key=CONFIG_ENCRYPTION_PUBLIC_KEY]
        [--enable-autorepair] [--node-labels=NODE_LABEL,[NODE_LABEL,...]]
        [--node-taints=NODE_TAINT,[NODE_TAINT,...]]
        [--root-volume-size=ROOT_VOLUME_SIZE] [--tags=TAG,[TAG,...]]
        [--validate-only] [--vm-size=VM_SIZE]
        [--proxy-resource-group-id=PROXY_RESOURCE_GROUP_ID
          --proxy-secret-id=PROXY_SECRET_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) Create a node pool in an Anthos cluster on Azure.

    This command is deprecated. See
    https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement
    for more details.

EXAMPLES
    To create a node pool named my-node-pool in a cluster named CLUSTER_ID
    managed in location us-west1, run:

        $ gcloud container azure node-pools create my-node-pool \
            --cluster=CLUSTER_ID --location=us-west1 \
            --node-version=NODE_VERSION --ssh-public-key=SSH_PUBLIC_KEY \
            --subnet-id=SUBNET_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Nodepool resource - node pool to create. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument node_pool on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NODE_POOL
          ID of the nodepool or fully qualified identifier for the nodepool.

          To set the nodepool attribute:
          + provide the argument node_pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          cluster of the nodepool.

          To set the cluster attribute:
          + provide the argument node_pool on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          Google Cloud location for the nodepool.

          To set the location attribute:
          + provide the argument node_pool on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property container_azure/location.

REQUIRED FLAGS
     --max-pods-per-node=MAX_PODS_PER_NODE
        Maximum number of pods per node.

     --node-version=NODE_VERSION
        Kubernetes version to use for the node pool.

     --ssh-public-key=SSH_PUBLIC_KEY
        SSH public key to use for authentication.

     --subnet-id=SUBNET_ID
        Subnet ID of an existing VNET to use for the node pool.

     Node pool autoscaling

     This must be specified.

       --max-nodes=MAX_NODES
          Maximum number of nodes in the node pool.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --min-nodes=MIN_NODES
          Minimum number of nodes in the node pool.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

OPTIONAL FLAGS
     --annotations=ANNOTATION,[ANNOTATION,...]
        Annotations for the node pool.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --azure-availability-zone=AZURE_AVAILABILITY_ZONE
        Azure availability zone where the node pool will be created.

     --config-encryption-key-id=CONFIG_ENCRYPTION_KEY_ID
        URL the of the Azure Key Vault key (with its version) to use to encrypt
        / decrypt config data.

     --config-encryption-public-key=CONFIG_ENCRYPTION_PUBLIC_KEY
        RSA key of the Azure Key Vault public key to use for encrypting config
        data.

     --enable-autorepair
        Enable node autorepair feature for a node pool. Use
        --no-enable-autorepair to disable.

            $ gcloud container azure node-pools create --enable-autorepair

        Node autorepair is disabled by default.

     --node-labels=NODE_LABEL,[NODE_LABEL,...]
        Labels assigned to the node pool's nodes.

     --node-taints=NODE_TAINT,[NODE_TAINT,...]
        Taints assigned to nodes of the node pool. Node taint is of format
        key=value:effect. Effect must be one of: NoExecute, NoSchedule,
        PreferNoSchedule.

     --root-volume-size=ROOT_VOLUME_SIZE
        Size of the root volume. The value must be a whole number followed by a
        size unit of GB for gigabyte, or TB for terabyte. If no size unit is
        specified, GB is assumed.

     --tags=TAG,[TAG,...]
        Applies the given tags (comma separated) on the node pool. Example:

            $ gcloud container azure node-pools create EXAMPLE_NODE_POOL \
                --tags=tag1=one,tag2=two

     --validate-only
        Validate the creation of the node pool, but don't actually perform it.

     --vm-size=VM_SIZE
        Azure Virtual Machine Size (e.g. Standard_DS1_v).

     Proxy config

     --proxy-resource-group-id=PROXY_RESOURCE_GROUP_ID
        The ARM ID the of the resource group containing proxy keyvault.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --proxy-secret-id=PROXY_SECRET_ID
        The URL the of the proxy setting secret with its version.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha container azure node-pools create
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud container azure node-pools create my-node-pool \
    --cluster=CLUSTER_ID \
    --location=us-west1 \
    --node-version=NODE_VERSION \
    --ssh-public-key=SSH_PUBLIC_KEY \
    --subnet-id=SUBNET_ID \
    --max-pods-per-node=110 \
    --min-nodes=1 \
    --max-nodes=3 \
    --project=PROJECT_ID
```

### gcloud container azure node-pools delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `NODE_POOL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container azure node-pools delete - delete a node pool in an Anthos
        cluster on Azure

SYNOPSIS
    gcloud container azure node-pools delete
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION) [--allow-missing]
        [--async] [--ignore-errors] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) Delete a node pool in an Anthos cluster on Azure.

    This command is deprecated. See
    https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement
    for more details.

EXAMPLES
    To delete a node pool named NODE_POOL_ID in a cluster named CLUSTER_ID
    managed in location us-west1, run:

        $ gcloud container azure node-pools delete NODE_POOL_ID \
            --cluster=CLUSTER_ID --location=us-west1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Nodepool resource - node pool to delete. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument node_pool on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NODE_POOL
          ID of the nodepool or fully qualified identifier for the nodepool.

          To set the nodepool attribute:
          + provide the argument node_pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          cluster of the nodepool.

          To set the cluster attribute:
          + provide the argument node_pool on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          Google Cloud location for the nodepool.

          To set the location attribute:
          + provide the argument node_pool on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property container_azure/location.

FLAGS
     --allow-missing
        Allow idempotent deletion of node pool. The request will still succeed
        in case the node pool does not exist.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --ignore-errors
        Force delete an Azure node pool. Deletion of the Azure node pool will
        succeed even if errors occur during deleting in-node pool resources.
        Using this parameter may result in orphaned resources in the node pool.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha container azure node-pools delete
```

### gcloud container azure node-pools describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `NODE_POOL_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container azure node-pools describe - describe a node pool in an
        Anthos cluster on Azure

SYNOPSIS
    gcloud container azure node-pools describe
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) Describe a node pool in an Anthos cluster on Azure.

    This command is deprecated. See
    https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement
    for more details.

EXAMPLES
    To describe a node pool named NODE_POOL_ID in a cluster named CLUSTER_ID
    managed in location us-west1, run:

        $ gcloud container azure node-pools describe NODE_POOL_ID \
            --cluster=CLUSTER_ID --location=us-west1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Nodepool resource - node pool to describe. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument node_pool on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NODE_POOL
          ID of the nodepool or fully qualified identifier for the nodepool.

          To set the nodepool attribute:
          + provide the argument node_pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          cluster of the nodepool.

          To set the cluster attribute:
          + provide the argument node_pool on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          Google Cloud location for the nodepool.

          To set the location attribute:
          + provide the argument node_pool on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property container_azure/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha container azure node-pools describe
```

### gcloud container azure node-pools list

```text
NAME
    gcloud container azure node-pools list - list node pools in an Anthos
        cluster on Azure

SYNOPSIS
    gcloud container azure node-pools list
        (--cluster=CLUSTER : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) List node pools in an Anthos cluster on Azure.

    This command is deprecated. See
    https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement
    for more details.

EXAMPLES
    To list all node pools in a cluster named my-cluster managed in location
    us-west1, run:

        $ gcloud container azure node-pools list --cluster=my-cluster \
            --location=us-west1

REQUIRED FLAGS
     Cluster resource - cluster to list Azure node pools. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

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
          + set the property container_azure/location.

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
    This variant is also available:

        $ gcloud alpha container azure node-pools list
```

### gcloud container azure node-pools update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `NODE_POOL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container azure node-pools update - update a node pool in an Anthos
        cluster on Azure

SYNOPSIS
    gcloud container azure node-pools update
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION) [--async]
        [--enable-autorepair] [--node-version=NODE_VERSION]
        [--ssh-public-key=SSH_PUBLIC_KEY] [--validate-only]
        [--annotations=ANNOTATION,[ANNOTATION,...] | --clear-annotations]
        [--max-nodes=MAX_NODES --min-nodes=MIN_NODES] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) Update a node pool in an Anthos cluster on Azure.

    This command is deprecated. See
    https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement
    for more details.

EXAMPLES
    To update a node pool named NODE_POOL_ID in a cluster named CLUSTER_ID
    managed in location us-west1, run:

        $ gcloud container azure node-pools update NODE_POOL_ID \
            --cluster=CLUSTER_ID --location=us-west1 \
            --node-version=NODE_VERSION \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Nodepool resource - node pool to update. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument node_pool on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NODE_POOL
          ID of the nodepool or fully qualified identifier for the nodepool.

          To set the nodepool attribute:
          + provide the argument node_pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          cluster of the nodepool.

          To set the cluster attribute:
          + provide the argument node_pool on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          Google Cloud location for the nodepool.

          To set the location attribute:
          + provide the argument node_pool on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property container_azure/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --enable-autorepair
        Enable node autorepair feature for a node pool. Use
        --no-enable-autorepair to disable.

            $ gcloud container azure node-pools update --enable-autorepair

     --node-version=NODE_VERSION
        Kubernetes version to use for the node pool.

     --ssh-public-key=SSH_PUBLIC_KEY
        SSH public key to use for authentication.

     --validate-only
        Validate the update of the node pool, but don't actually perform it.

     Annotations

     At most one of these can be specified:

       --annotations=ANNOTATION,[ANNOTATION,...]
          Annotations for the node pool.

       --clear-annotations
          Clear the annotations for the node pool.

     Node pool autoscaling

     --max-nodes=MAX_NODES
        Maximum number of nodes in the node pool.

     --min-nodes=MIN_NODES
        Minimum number of nodes in the node pool.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha container azure node-pools update
```

### gcloud alpha container azure node-pools create

```text
NAME
    gcloud alpha container azure node-pools create - create a node pool in an
        Anthos cluster on Azure

SYNOPSIS
    gcloud alpha container azure node-pools create
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION)
        --max-pods-per-node=MAX_PODS_PER_NODE --node-version=NODE_VERSION
        --ssh-public-key=SSH_PUBLIC_KEY --subnet-id=SUBNET_ID
        (--max-nodes=MAX_NODES --min-nodes=MIN_NODES)
        [--annotations=ANNOTATION,[ANNOTATION,...]] [--async]
        [--azure-availability-zone=AZURE_AVAILABILITY_ZONE]
        [--config-encryption-key-id=CONFIG_ENCRYPTION_KEY_ID]
        [--config-encryption-public-key=CONFIG_ENCRYPTION_PUBLIC_KEY]
        [--enable-autorepair] [--image-type=IMAGE_TYPE]
        [--node-labels=NODE_LABEL,[NODE_LABEL,...]]
        [--node-taints=NODE_TAINT,[NODE_TAINT,...]]
        [--root-volume-size=ROOT_VOLUME_SIZE] [--tags=TAG,[TAG,...]]
        [--validate-only] [--vm-size=VM_SIZE]
        [--proxy-resource-group-id=PROXY_RESOURCE_GROUP_ID
          --proxy-secret-id=PROXY_SECRET_ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container azure node-pools delete

```text
NAME
    gcloud alpha container azure node-pools delete - delete a node pool in an
        Anthos cluster on Azure

SYNOPSIS
    gcloud alpha container azure node-pools delete
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION) [--allow-missing]
        [--async] [--ignore-errors] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container azure node-pools describe

```text
NAME
    gcloud alpha container azure node-pools describe - describe a node pool in
        an Anthos cluster on Azure

SYNOPSIS
    gcloud alpha container azure node-pools describe
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container azure node-pools list

```text
NAME
    gcloud alpha container azure node-pools list - list node pools in an Anthos
        cluster on Azure

SYNOPSIS
    gcloud alpha container azure node-pools list
        (--cluster=CLUSTER : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container azure node-pools update

```text
NAME
    gcloud alpha container azure node-pools update - update a node pool in an
        Anthos cluster on Azure

SYNOPSIS
    gcloud alpha container azure node-pools update
        (NODE_POOL : --cluster=CLUSTER --location=LOCATION) [--async]
        [--enable-autorepair] [--node-version=NODE_VERSION]
        [--ssh-public-key=SSH_PUBLIC_KEY] [--validate-only]
        [--annotations=ANNOTATION,[ANNOTATION,...] | --clear-annotations]
        [--max-nodes=MAX_NODES --min-nodes=MIN_NODES] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container azure node-pools create` | `NODE_POOL` | POSITIONAL ARGUMENTS | ID of the nodepool or fully qualified identifier for the nodepool. |
| `gcloud container azure node-pools create` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | cluster of the nodepool. |
| `gcloud container azure node-pools create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the nodepool. |
| `gcloud container azure node-pools create` | `--max-pods-per-node=MAX_PODS_PER_NODE` | REQUIRED FLAGS | Maximum number of pods per node. |
| `gcloud container azure node-pools create` | `--node-version=NODE_VERSION` | REQUIRED FLAGS | Kubernetes version to use for the node pool. |
| `gcloud container azure node-pools create` | `--ssh-public-key=SSH_PUBLIC_KEY` | REQUIRED FLAGS | SSH public key to use for authentication. |
| `gcloud container azure node-pools create` | `--subnet-id=SUBNET_ID` | REQUIRED FLAGS | Subnet ID of an existing VNET to use for the node pool. |
| `gcloud container azure node-pools create` | `--max-nodes=MAX_NODES` | REQUIRED FLAGS | Maximum number of nodes in the node pool. |
| `gcloud container azure node-pools create` | `--min-nodes=MIN_NODES` | REQUIRED FLAGS | Minimum number of nodes in the node pool. |
| `gcloud container azure node-pools create` | `--annotations=ANNOTATION,[ANNOTATION,...]` | OPTIONAL FLAGS | Annotations for the node pool. |
| `gcloud container azure node-pools create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container azure node-pools create` | `--azure-availability-zone=AZURE_AVAILABILITY_ZONE` | OPTIONAL FLAGS | Azure availability zone where the node pool will be created. |
| `gcloud container azure node-pools create` | `--config-encryption-key-id=CONFIG_ENCRYPTION_KEY_ID` | OPTIONAL FLAGS | URL the of the Azure Key Vault key (with its version) to use to encrypt / decrypt config data. |
| `gcloud container azure node-pools create` | `--config-encryption-public-key=CONFIG_ENCRYPTION_PUBLIC_KEY` | OPTIONAL FLAGS | RSA key of the Azure Key Vault public key to use for encrypting config data. |
| `gcloud container azure node-pools create` | `--enable-autorepair` | OPTIONAL FLAGS | Enable node autorepair feature for a node pool. |
| `gcloud container azure node-pools create` | `--node-labels=NODE_LABEL,[NODE_LABEL,...]` | OPTIONAL FLAGS | Labels assigned to the node pool's nodes. |
| `gcloud container azure node-pools create` | `--node-taints=NODE_TAINT,[NODE_TAINT,...]` | OPTIONAL FLAGS | Taints assigned to nodes of the node pool. |
| `gcloud container azure node-pools create` | `--root-volume-size=ROOT_VOLUME_SIZE` | OPTIONAL FLAGS | Size of the root volume. |
| `gcloud container azure node-pools create` | `--tags=TAG,[TAG,...]` | OPTIONAL FLAGS | Applies the given tags (comma separated) on the node pool. |
| `gcloud container azure node-pools create` | `--validate-only` | OPTIONAL FLAGS | Validate the creation of the node pool, but don't actually perform it. |
| `gcloud container azure node-pools create` | `--vm-size=VM_SIZE` | OPTIONAL FLAGS | Azure Virtual Machine Size (e.g. Standard\_DS1\_v). |
| `gcloud container azure node-pools create` | `--proxy-resource-group-id=PROXY_RESOURCE_GROUP_ID` | OPTIONAL FLAGS | The ARM ID the of the resource group containing proxy keyvault. |
| `gcloud container azure node-pools create` | `--proxy-secret-id=PROXY_SECRET_ID` | OPTIONAL FLAGS | The URL the of the proxy setting secret with its version. |
| `gcloud container azure node-pools delete` | `NODE_POOL` | POSITIONAL ARGUMENTS | ID of the nodepool or fully qualified identifier for the nodepool. |
| `gcloud container azure node-pools delete` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | cluster of the nodepool. |
| `gcloud container azure node-pools delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the nodepool. |
| `gcloud container azure node-pools delete` | `--allow-missing` | FLAGS | Allow idempotent deletion of node pool. |
| `gcloud container azure node-pools delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container azure node-pools delete` | `--ignore-errors` | FLAGS | Force delete an Azure node pool. |
| `gcloud container azure node-pools describe` | `NODE_POOL` | POSITIONAL ARGUMENTS | ID of the nodepool or fully qualified identifier for the nodepool. |
| `gcloud container azure node-pools describe` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | cluster of the nodepool. |
| `gcloud container azure node-pools describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the nodepool. |
| `gcloud container azure node-pools list` | `--cluster=CLUSTER` | REQUIRED FLAGS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud container azure node-pools list` | `--location=LOCATION` | REQUIRED FLAGS | Google Cloud location for the cluster. |
| `gcloud container azure node-pools list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container azure node-pools list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud container azure node-pools list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud container azure node-pools list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container azure node-pools list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud container azure node-pools update` | `NODE_POOL` | POSITIONAL ARGUMENTS | ID of the nodepool or fully qualified identifier for the nodepool. |
| `gcloud container azure node-pools update` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | cluster of the nodepool. |
| `gcloud container azure node-pools update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the nodepool. |
| `gcloud container azure node-pools update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container azure node-pools update` | `--enable-autorepair` | FLAGS | Enable node autorepair feature for a node pool. |
| `gcloud container azure node-pools update` | `--node-version=NODE_VERSION` | FLAGS | Kubernetes version to use for the node pool. |
| `gcloud container azure node-pools update` | `--ssh-public-key=SSH_PUBLIC_KEY` | FLAGS | SSH public key to use for authentication. |
| `gcloud container azure node-pools update` | `--validate-only` | FLAGS | Validate the update of the node pool, but don't actually perform it. |
| `gcloud container azure node-pools update` | `--annotations=ANNOTATION,[ANNOTATION,...]` | FLAGS | Annotations for the node pool. |
| `gcloud container azure node-pools update` | `--clear-annotations` | FLAGS | Clear the annotations for the node pool. |
| `gcloud container azure node-pools update` | `--max-nodes=MAX_NODES` | FLAGS | Maximum number of nodes in the node pool. |
| `gcloud container azure node-pools update` | `--min-nodes=MIN_NODES` | FLAGS | Minimum number of nodes in the node pool. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CLUSTER_ID`, `NODE_POOL_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud container azure node-pools create`: "Create a node pool in an Anthos cluster on Azure. This command is deprecated. See https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement for more details."; `gcloud container azure node-pools delete`: "Delete a node pool in an Anthos cluster on Azure. This command is deprecated. See https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement for more details."; `gcloud container azure node-pools describe`: "Describe a node pool in an Anthos cluster on Azure. This command is deprecated. See https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement for more details."; `gcloud container azure node-pools list`: "List node pools in an Anthos cluster on Azure. This command is deprecated. See https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement for more details."; `gcloud container azure node-pools update`: "Update a node pool in an Anthos cluster on Azure. This command is deprecated. See https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement for more details.".
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example omits `--max-pods-per-node` and the `--min-nodes` / `--max-nodes` pair, which the SYNOPSIS requires (gcloud 593.0.0: "Must be specified"); the runnable form adds sample values `--max-pods-per-node=110 --min-nodes=1 --max-nodes=3` (integers; choose your own).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Deprecated alpha / beta commands (the 593.0.0 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud alpha container azure node-pools create`: "Create a node pool in an Anthos cluster on Azure. This command is deprecated. See https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement for more details."; `gcloud alpha container azure node-pools delete`: "Delete a node pool in an Anthos cluster on Azure. This command is deprecated. See https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement for more details."; `gcloud alpha container azure node-pools describe`: "Describe a node pool in an Anthos cluster on Azure. This command is deprecated. See https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement for more details."; `gcloud alpha container azure node-pools list`: "List node pools in an Anthos cluster on Azure. This command is deprecated. See https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement for more details."; `gcloud alpha container azure node-pools update`: "Update a node pool in an Anthos cluster on Azure. This command is deprecated. See https://cloud.google.com/kubernetes-engine/multi-cloud/docs/azure/deprecations/deprecation-announcement for more details.". Do not start new work with them; use the command that the quote names, where it names one.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/azure/node-pools (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
