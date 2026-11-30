---
source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/clusters
---

# gcloud vmware private-clouds clusters

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud vmware private-clouds clusters create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PRIVATE_CLOUD_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-clouds clusters create - create a Google Cloud VMware
        Engine cluster

SYNOPSIS
    gcloud vmware private-clouds clusters create
        (CLUSTER : --location=LOCATION --private-cloud=PRIVATE_CLOUD)
        --node-type-config=[count=COUNT],
          [custom-core-count=CUSTOM-CORE-COUNT],[type=TYPE] [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a cluster in a VMware Engine private cloud. Successful creation of a
    cluster results in a cluster in READY state. Check the progress of a
    cluster using gcloud vmware private-clouds clusters list.

EXAMPLES
    To create a cluster called my-cluster in private cloud PRIVATE_CLOUD_ID,
    with 3 initial standard-72 nodes in zone us-west2-a, run:

        $ gcloud vmware private-clouds clusters create my-cluster \
            --location=us-west2-a --project=PROJECT_ID \
            --private-cloud=PRIVATE_CLOUD_ID \
            --node-type-config=type=standard-72,count=3

        Or:

        $ gcloud vmware private-clouds clusters create my-cluster \
            --private-cloud=PRIVATE_CLOUD_ID \
            --node-type-config=type=standard-72,count=3 \
            --project=PROJECT_ID \
            --location=LOCATION

        In the second example, the project and the location are passed with
        --project and --location. When a flag is omitted, the project and
        location are taken from gcloud properties core/project and compute/zone.

POSITIONAL ARGUMENTS
     Cluster resource - cluster. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CLUSTER
          ID of the cluster or fully qualified identifier for the cluster.

          To set the cluster attribute:
          + provide the argument cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

       --private-cloud=PRIVATE_CLOUD
          VMware Engine private cloud.

          To set the private-cloud attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --private-cloud on the command line.

REQUIRED FLAGS
     --node-type-config=[count=COUNT],[custom-core-count=CUSTOM-CORE-COUNT],[type=TYPE]
        Information about the type and number of nodes associated with the
        cluster.

        type (required): canonical identifier of the node type.

        count (required): number of nodes of this type in the cluster.

        custom-core-count (optional): customized number of cores available to
        each node of the type. To get a list of valid values for your node
        type, run the gcloud vmware node-types describe command and reference
        the availableCustomCoreCounts field in the output.

OPTIONAL FLAGS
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

### gcloud vmware private-clouds clusters delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `PRIVATE_CLOUD_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-clouds clusters delete - delete a Google Cloud VMware
        Engine cluster

SYNOPSIS
    gcloud vmware private-clouds clusters delete
        (CLUSTER : --location=LOCATION --private-cloud=PRIVATE_CLOUD) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a cluster in a VMware Engine private cloud.

EXAMPLES
    To delete a cluster called CLUSTER_ID in private cloud PRIVATE_CLOUD_ID and
    zone us-west2-a, run:

        $ gcloud vmware private-clouds clusters delete CLUSTER_ID \
            --location=us-west2-a --project=PROJECT_ID \
            --private-cloud=PRIVATE_CLOUD_ID

        Or:

        $ gcloud vmware private-clouds clusters delete CLUSTER_ID \
            --private-cloud=PRIVATE_CLOUD_ID \
            --project=PROJECT_ID \
            --location=LOCATION

    In the second example, the project and the location are passed with
    --project and --location. When a flag is omitted, the project and location
    are taken from gcloud properties core/project and compute/zone.

POSITIONAL ARGUMENTS
     Cluster resource - cluster. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CLUSTER
          ID of the cluster or fully qualified identifier for the cluster.

          To set the cluster attribute:
          + provide the argument cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

       --private-cloud=PRIVATE_CLOUD
          VMware Engine private cloud.

          To set the private-cloud attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --private-cloud on the command line.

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

### gcloud vmware private-clouds clusters describe

Adapted (not in the official docs): in this help text, the description of the `describe` example names the --project / --location flags that the example passes (Notes); the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `PRIVATE_CLOUD_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-clouds clusters describe - describe a Google Cloud
        VMware Engine cluster

SYNOPSIS
    gcloud vmware private-clouds clusters describe
        (CLUSTER : --location=LOCATION --private-cloud=PRIVATE_CLOUD)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Display data associated with a VMware Engine cluster, such as its node
    count, node type, and status.

EXAMPLES
    To describe a cluster called CLUSTER_ID in private cloud PRIVATE_CLOUD_ID
    and zone us-west2-a, run:

        $ gcloud vmware private-clouds clusters describe CLUSTER_ID \
            --location=us-west2-a --project=PROJECT_ID \
            --private-cloud=PRIVATE_CLOUD_ID

        Or:

        $ gcloud vmware private-clouds clusters describe CLUSTER_ID \
            --private-cloud=PRIVATE_CLOUD_ID \
            --project=PROJECT_ID \
            --location=LOCATION

        In the second example, the project and the location are passed with
        --project and --location. When a flag is omitted, the project and
        location are taken from gcloud properties core/project and compute/zone.

POSITIONAL ARGUMENTS
     Cluster resource - cluster. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CLUSTER
          ID of the cluster or fully qualified identifier for the cluster.

          To set the cluster attribute:
          + provide the argument cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

       --private-cloud=PRIVATE_CLOUD
          VMware Engine private cloud.

          To set the private-cloud attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --private-cloud on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware private-clouds clusters list

Adapted (not in the official docs): in this help text, the description of the `list` example names the --project / --location flags that the example passes (Notes); the `list` example adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-clouds clusters list - list clusters in a Google
        Cloud VMware Engine private cloud

SYNOPSIS
    gcloud vmware private-clouds clusters list
        (--private-cloud=PRIVATE_CLOUD : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List clusters in a VMware Engine private cloud.

EXAMPLES
    To list clusters in the my-private-cloud private cloud run:

        $ gcloud vmware private-clouds clusters list --location=us-west2-a \
            --project=my-project --private-cloud=my-private-cloud

        Or:

        $ gcloud vmware private-clouds clusters list \
            --private-cloud=my-private-cloud \
            --location=LOCATION

    In the second example, the location is passed with --location. When a flag
    is omitted, the project and location are taken from gcloud properties
    core/project and compute/zone.

REQUIRED FLAGS
     Private cloud resource - private_cloud. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --private-cloud on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --private-cloud=PRIVATE_CLOUD
          ID of the private cloud or fully qualified identifier for the private
          cloud.

          To set the private-cloud attribute:
          + provide the argument --private-cloud on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument --private-cloud on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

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

### gcloud vmware private-clouds clusters mount-datastore

Adapted (not in the official docs): in this help text, the `mount-datastore` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `DATASTORE_ID`, `PRIVATE_CLOUD_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-clouds clusters mount-datastore - mount a datastore
        to a Google Cloud VMware Engine cluster

SYNOPSIS
    gcloud vmware private-clouds clusters mount-datastore
        (CLUSTER : --location=LOCATION --private-cloud=PRIVATE_CLOUD)
        --datastore=DATASTORE
        (--datastore-network=PATH_TO_FILE
          | [--subnet=SUBNET : --connection-count=CONNECTION_COUNT --mtu=MTU])
        [--access-mode=ACCESS_MODE] [--async] [--ignore-colocation]
        [--nfs-version=NFS_VERSION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Mount a datastore to a cluster in a VMware Engine private cloud.

EXAMPLES
    To mount a datastore DATASTORE_ID to cluster CLUSTER_ID in private cloud
    PRIVATE_CLOUD_ID in zone us-west2-a, providing subnet, run:

        $ gcloud vmware private-clouds clusters mount-datastore CLUSTER_ID \
            --location=us-west2-a --project=PROJECT_ID \
            --private-cloud=PRIVATE_CLOUD_ID \
            --datastore=projects/PROJECT_ID/locations/us-west2-a/datastores/DATASTORE_ID --subnet=my-subnet

        Or:

        $ gcloud vmware private-clouds clusters mount-datastore CLUSTER_ID \
            --private-cloud=PRIVATE_CLOUD_ID \
            --datastore=projects/PROJECT_ID/locations/us-west2-a/datastores/DATASTORE_ID --subnet=my-subnet \
            --project=PROJECT_ID \
            --location=LOCATION

    To mount a datastore DATASTORE_ID to cluster CLUSTER_ID in private cloud
    PRIVATE_CLOUD_ID in zone us-west2-a, providing a json file for datastore
    network, run:

        $ gcloud vmware private-clouds clusters mount-datastore CLUSTER_ID \
            --location=us-west2-a --project=PROJECT_ID \
            --private-cloud=PRIVATE_CLOUD_ID \
            --datastore=projects/PROJECT_ID/locations/us-west2-a/datastores/DATASTORE_ID --datastore-network=network-config.json

        Where `network-config.json` contains:
        {
          "subnet": "my-subnet",
          "mtu": 1500,
          "connection-count": 4
        }

        In these examples, the project and the location are passed with
        --project and --location. When a flag is omitted, the project and
        location are taken from gcloud properties core/project and compute/zone.

POSITIONAL ARGUMENTS
     Cluster resource - cluster. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CLUSTER
          ID of the cluster or fully qualified identifier for the cluster.

          To set the cluster attribute:
          + provide the argument cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

       --private-cloud=PRIVATE_CLOUD
          VMware Engine private cloud.

          To set the private-cloud attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --private-cloud on the command line.

REQUIRED FLAGS
     --datastore=DATASTORE
        The datastore resource name to mount.

     Exactly one of these must be specified:

       --datastore-network=PATH_TO_FILE
          Path to a JSON file containing the datastore network configuration.
          Use a full or relative path to a local file containing the value of
          datastore_network.

       Or at least one of these can be specified:

         Datastore network configuration if not providing via file.

         --subnet=SUBNET
            Subnet to use for inlined datastore network configuration.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --connection-count=CONNECTION_COUNT
            Connection count for inlined datastore network configuration.

         --mtu=MTU
            MTU for inlined datastore network configuration.

OPTIONAL FLAGS
     --access-mode=ACCESS_MODE
        Access mode for the datastore. ACCESS_MODE must be one of: READ_WRITE,
        READ_ONLY.

     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --ignore-colocation
        If set, ignore colocation checks.

     --nfs-version=NFS_VERSION
        NFS version for the datastore. NFS_VERSION must be one of: NFS_V3,
        NFS_V4.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware private-clouds clusters nodes describe

Adapted (not in the official docs): in this help text, the description of the `describe` example names the --project / --location flags that the example passes (Notes); the `describe` example adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-clouds clusters nodes describe - describe a Google
        Cloud VMware Engine node

SYNOPSIS
    gcloud vmware private-clouds clusters nodes describe
        (NODE : --cluster=CLUSTER
          --location=LOCATION --private-cloud=PRIVATE_CLOUD)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Display data associated with a VMware Engine node, such as its name, state,
    node type, ip, fqdn.

EXAMPLES
    To describe a node called my-node in private cloud my-private-cloud cluster
    my-cluster and zone us-west2-a, run:

        $ gcloud vmware private-clouds clusters nodes describe my-node \
            --location=us-west2-a --project=my-project \
            --private-cloud=my-private-cloud --cluster=my-cluster

        Or:

        $ gcloud vmware private-clouds clusters nodes describe my-node \
            --private-cloud=my-private-cloud --cluster=my-cluster \
            --location=LOCATION

        In the second example, the location is passed with --location. When a
        flag is omitted, the project and location are taken from gcloud
        properties core/project and compute/zone.

POSITIONAL ARGUMENTS
     Node resource - node. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument node on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NODE
          ID of the node or fully qualified identifier for the node.

          To set the node attribute:
          + provide the argument node on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          Resource ID of the cluster

          To set the cluster attribute:
          + provide the argument node on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument node on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

       --private-cloud=PRIVATE_CLOUD
          VMware Engine private cloud.

          To set the private-cloud attribute:
          + provide the argument node on the command line with a fully
            specified name;
          + provide the argument --private-cloud on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware private-clouds clusters nodes list

Adapted (not in the official docs): in this help text, the description of the `list` example names the --project / --location flags that the example passes (Notes); the `list` example adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-clouds clusters nodes list - list nodes in a Google
        Cloud VMware Engine private cloud's cluster

SYNOPSIS
    gcloud vmware private-clouds clusters nodes list
        (--cluster=CLUSTER : --location=LOCATION --private-cloud=PRIVATE_CLOUD)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List nodes in a VMware Engine private cloud's cluster.

EXAMPLES
    To list nodes in the my-private-cloud private cloud and my-cluster cluster:

        $ gcloud vmware private-clouds clusters nodes list \
            --location=us-west2-a --project=my-project \
            --private-cloud=my-private-cloud --cluster=my-cluster

        Or:

        $ gcloud vmware private-clouds clusters nodes list \
            --private-cloud=my-private-cloud --cluster=my-cluster \
            --location=LOCATION

    In the second example, the location is passed with --location. When a flag
    is omitted, the project and location are taken from gcloud properties
    core/project and compute/zone.

REQUIRED FLAGS
     Cluster resource - cluster. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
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
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument --cluster on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

       --private-cloud=PRIVATE_CLOUD
          VMware Engine private cloud.

          To set the private-cloud attribute:
          + provide the argument --cluster on the command line with a fully
            specified name;
          + provide the argument --private-cloud on the command line.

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

### gcloud vmware private-clouds clusters unmount-datastore

Adapted (not in the official docs): in this help text, the `unmount-datastore` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `DATASTORE_ID`, `PRIVATE_CLOUD_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-clouds clusters unmount-datastore - unmount a
        datastore from a Google Cloud VMware Engine cluster

SYNOPSIS
    gcloud vmware private-clouds clusters unmount-datastore
        (CLUSTER : --location=LOCATION --private-cloud=PRIVATE_CLOUD)
        --datastore=DATASTORE [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Unmount a datastore from a cluster in a VMware Engine private cloud.

EXAMPLES
    To unmount a datastore DATASTORE_ID from cluster CLUSTER_ID in private
    cloud PRIVATE_CLOUD_ID in zone us-west2-a, run:

        $ gcloud vmware private-clouds clusters unmount-datastore \
            CLUSTER_ID --location=us-west2-a --project=PROJECT_ID \
            --private-cloud=PRIVATE_CLOUD_ID \
            --datastore=projects/PROJECT_ID/locations/us-west2-a/datastores/DATASTORE_ID

        Or:

        $ gcloud vmware private-clouds clusters unmount-datastore \
            CLUSTER_ID --private-cloud=PRIVATE_CLOUD_ID \
            --datastore=projects/PROJECT_ID/locations/us-west2-a/datastores/DATASTORE_ID \
            --project=PROJECT_ID \
            --location=LOCATION

        In the second example, the project and the location are passed with
        --project and --location. When a flag is omitted, the project and
        location are taken from gcloud properties core/project and compute/zone.

POSITIONAL ARGUMENTS
     Cluster resource - cluster. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CLUSTER
          ID of the cluster or fully qualified identifier for the cluster.

          To set the cluster attribute:
          + provide the argument cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

       --private-cloud=PRIVATE_CLOUD
          VMware Engine private cloud.

          To set the private-cloud attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --private-cloud on the command line.

REQUIRED FLAGS
     --datastore=DATASTORE
        The datastore resource name to unmount.

OPTIONAL FLAGS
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

### gcloud vmware private-clouds clusters update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `PRIVATE_CLOUD_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware private-clouds clusters update - update a Google Cloud VMware
        Engine cluster

SYNOPSIS
    gcloud vmware private-clouds clusters update
        (CLUSTER : --location=LOCATION --private-cloud=PRIVATE_CLOUD) [--async]
        [--node-type-config=[[count=COUNT],[type=TYPE],...]]
        [--remove-autoscaling-policy=NAME] [--remove-nodes-config=TYPE]
        [--update-nodes-config=[count=COUNT],[type=TYPE]]
        [--autoscaling-settings-from-file=AUTOSCALING_SETTINGS_FROM_FILE
          | --autoscaling-cool-down-period=AUTOSCALING_COOL_DOWN_PERIOD
          --autoscaling-max-cluster-node-count=AUTOSCALING_MAX_CLUSTER_NODE_COUNT --autoscaling-min-cluster-node-count=AUTOSCALING_MIN_CLUSTER_NODE_COUNT --update-autoscaling-policy=[consumed-memory-thresholds-scale-in=CONSUMED-MEMORY-THRESHOLDS-SCALE-IN],
          [consumed-memory-thresholds-scale-out=CONSUMED-MEMORY-THRESHOLDS-SCALE-OUT],
          [cpu-thresholds-scale-in=CPU-THRESHOLDS-SCALE-IN],
          [cpu-thresholds-scale-out=CPU-THRESHOLDS-SCALE-OUT],
          [granted-memory-thresholds-scale-in=GRANTED-MEMORY-THRESHOLDS-SCALE-IN],
          [granted-memory-thresholds-scale-out=GRANTED-MEMORY-THRESHOLDS-SCALE-OUT],
          [max-node-count=MAX-NODE-COUNT],[min-node-count=MIN-NODE-COUNT],
          [name=NAME],[node-type-id=NODE-TYPE-ID],
          [scale-out-size=SCALE-OUT-SIZE],
          [storage-thresholds-scale-in=STORAGE-THRESHOLDS-SCALE-IN],
          [storage-thresholds-scale-out=STORAGE-THRESHOLDS-SCALE-OUT]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Adjust the number of nodes in the VMware Engine cluster. Successful
    addition or removal of a node results in a cluster in READY state. Check
    the progress of a cluster using gcloud vmware private-clouds clusters list.

EXAMPLES
    To resize a cluster called CLUSTER_ID in private cloud PRIVATE_CLOUD_ID and
    zone us-west2-a to have 3 nodes of type standard-72, run:

        $ gcloud vmware private-clouds clusters update CLUSTER_ID \
            --location=us-west2-a --project=PROJECT_ID \
            --private-cloud=PRIVATE_CLOUD_ID \
            --update-nodes-config=type=standard-72,count=3

        Or:

        $ gcloud vmware private-clouds clusters update CLUSTER_ID \
            --private-cloud=PRIVATE_CLOUD_ID \
            --update-nodes-config=type=standard-72,count=3 \
            --project=PROJECT_ID \
            --location=LOCATION

        In the second example, the project and the location are passed with
        --project and --location. When a flag is omitted, the project and
        location are taken from gcloud properties core/project and compute/zone.

    To enable autoscale in a cluster called CLUSTER_ID in private cloud
    PRIVATE_CLOUD_ID and zone us-west2-a, run:

        $ gcloud vmware private-clouds clusters update CLUSTER_ID \
            --location=us-west2-a --project=PROJECT_ID \
            --private-cloud=PRIVATE_CLOUD_ID \
            --autoscaling-min-cluster-node-count=3 \
            --autoscaling-max-cluster-node-count=5 \
            --update-autoscaling-policy=name=custom-policy,node-type-id=standard-72,scale-out-size=1,storage-thresholds-scale-in=10,storage-thresholds-scale-out=80

POSITIONAL ARGUMENTS
     Cluster resource - cluster. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CLUSTER
          ID of the cluster or fully qualified identifier for the cluster.

          To set the cluster attribute:
          + provide the argument cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the private cloud or cluster.

          To set the location attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property compute/zone.

       --private-cloud=PRIVATE_CLOUD
          VMware Engine private cloud.

          To set the private-cloud attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --private-cloud on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --node-type-config=[[count=COUNT],[type=TYPE],...]
        (DEPRECATED) Information about the type and number of nodes associated
        with the cluster.

            type (required): canonical identifier of the node type.

            count (required): number of nodes of this type in the cluster.

            custom_core_count: can be passed, but the value will be ignored. Updating custom core count is not supported.

        The --node-type-config option is deprecated; please use
        --update-nodes-config and --remove-nodes-config instead.

     --remove-autoscaling-policy=NAME
        Names of autoscaling policies that should be removed from the cluster

     --remove-nodes-config=TYPE
        Type of node that should be removed from the cluster

     --update-nodes-config=[count=COUNT],[type=TYPE]
        Information about the type and number of nodes associated with the
        cluster.

        type (required): canonical identifier of the node type.

        count (required): number of nodes of this type in the cluster.

     At most one of these can be specified:

       --autoscaling-settings-from-file=AUTOSCALING_SETTINGS_FROM_FILE
          A YAML file containing the autoscaling settings to be applied to the
          cluster

       Or at least one of these can be specified:

         --autoscaling-cool-down-period=AUTOSCALING_COOL_DOWN_PERIOD
            Cool down period (in minutes) between consecutive cluster
            expansions/contractions

         --autoscaling-max-cluster-node-count=AUTOSCALING_MAX_CLUSTER_NODE_COUNT
            Maximum number of nodes in the cluster

         --autoscaling-min-cluster-node-count=AUTOSCALING_MIN_CLUSTER_NODE_COUNT
            Minimum number of nodes in the cluster

         --update-autoscaling-policy=[consumed-memory-thresholds-scale-in=CONSUMED-MEMORY-THRESHOLDS-SCALE-IN],[consumed-memory-thresholds-scale-out=CONSUMED-MEMORY-THRESHOLDS-SCALE-OUT],[cpu-thresholds-scale-in=CPU-THRESHOLDS-SCALE-IN],[cpu-thresholds-scale-out=CPU-THRESHOLDS-SCALE-OUT],[granted-memory-thresholds-scale-in=GRANTED-MEMORY-THRESHOLDS-SCALE-IN],[granted-memory-thresholds-scale-out=GRANTED-MEMORY-THRESHOLDS-SCALE-OUT],[max-node-count=MAX-NODE-COUNT],[min-node-count=MIN-NODE-COUNT],[name=NAME],[node-type-id=NODE-TYPE-ID],[scale-out-size=SCALE-OUT-SIZE],[storage-thresholds-scale-in=STORAGE-THRESHOLDS-SCALE-IN],[storage-thresholds-scale-out=STORAGE-THRESHOLDS-SCALE-OUT]
            Autoscaling policy to be applied to the cluster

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
| `gcloud vmware private-clouds clusters create` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud vmware private-clouds clusters create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the private cloud or cluster. |
| `gcloud vmware private-clouds clusters create` | `--private-cloud=PRIVATE_CLOUD` | POSITIONAL ARGUMENTS | VMware Engine private cloud. |
| `gcloud vmware private-clouds clusters create` | `--node-type-config=[count=COUNT],[custom-core-count=CUSTOM-CORE-COUNT],[type=TYPE]` | REQUIRED FLAGS | Information about the type and number of nodes associated with the cluster. |
| `gcloud vmware private-clouds clusters create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware private-clouds clusters delete` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud vmware private-clouds clusters delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the private cloud or cluster. |
| `gcloud vmware private-clouds clusters delete` | `--private-cloud=PRIVATE_CLOUD` | POSITIONAL ARGUMENTS | VMware Engine private cloud. |
| `gcloud vmware private-clouds clusters delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware private-clouds clusters describe` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud vmware private-clouds clusters describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the private cloud or cluster. |
| `gcloud vmware private-clouds clusters describe` | `--private-cloud=PRIVATE_CLOUD` | POSITIONAL ARGUMENTS | VMware Engine private cloud. |
| `gcloud vmware private-clouds clusters list` | `--private-cloud=PRIVATE_CLOUD` | REQUIRED FLAGS | ID of the private cloud or fully qualified identifier for the private cloud. |
| `gcloud vmware private-clouds clusters list` | `--location=LOCATION` | REQUIRED FLAGS | Location of the private cloud or cluster. |
| `gcloud vmware private-clouds clusters list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud vmware private-clouds clusters list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud vmware private-clouds clusters list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud vmware private-clouds clusters list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud vmware private-clouds clusters list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud vmware private-clouds clusters mount-datastore` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud vmware private-clouds clusters mount-datastore` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the private cloud or cluster. |
| `gcloud vmware private-clouds clusters mount-datastore` | `--private-cloud=PRIVATE_CLOUD` | POSITIONAL ARGUMENTS | VMware Engine private cloud. |
| `gcloud vmware private-clouds clusters mount-datastore` | `--datastore=DATASTORE` | REQUIRED FLAGS | The datastore resource name to mount. |
| `gcloud vmware private-clouds clusters mount-datastore` | `--datastore-network=PATH_TO_FILE` | REQUIRED FLAGS | Path to a JSON file containing the datastore network configuration. |
| `gcloud vmware private-clouds clusters mount-datastore` | `--subnet=SUBNET` | REQUIRED FLAGS | Subnet to use for inlined datastore network configuration. |
| `gcloud vmware private-clouds clusters mount-datastore` | `--connection-count=CONNECTION_COUNT` | REQUIRED FLAGS | Connection count for inlined datastore network configuration. |
| `gcloud vmware private-clouds clusters mount-datastore` | `--mtu=MTU` | REQUIRED FLAGS | MTU for inlined datastore network configuration. |
| `gcloud vmware private-clouds clusters mount-datastore` | `--access-mode=ACCESS_MODE` | OPTIONAL FLAGS | Access mode for the datastore. |
| `gcloud vmware private-clouds clusters mount-datastore` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware private-clouds clusters mount-datastore` | `--ignore-colocation` | OPTIONAL FLAGS | If set, ignore colocation checks. |
| `gcloud vmware private-clouds clusters mount-datastore` | `--nfs-version=NFS_VERSION` | OPTIONAL FLAGS | NFS version for the datastore. |
| `gcloud vmware private-clouds clusters nodes describe` | `NODE` | POSITIONAL ARGUMENTS | ID of the node or fully qualified identifier for the node. |
| `gcloud vmware private-clouds clusters nodes describe` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | Resource ID of the cluster |
| `gcloud vmware private-clouds clusters nodes describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the private cloud or cluster. |
| `gcloud vmware private-clouds clusters nodes describe` | `--private-cloud=PRIVATE_CLOUD` | POSITIONAL ARGUMENTS | VMware Engine private cloud. |
| `gcloud vmware private-clouds clusters nodes list` | `--cluster=CLUSTER` | REQUIRED FLAGS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud vmware private-clouds clusters nodes list` | `--location=LOCATION` | REQUIRED FLAGS | Location of the private cloud or cluster. |
| `gcloud vmware private-clouds clusters nodes list` | `--private-cloud=PRIVATE_CLOUD` | REQUIRED FLAGS | VMware Engine private cloud. |
| `gcloud vmware private-clouds clusters nodes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud vmware private-clouds clusters nodes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud vmware private-clouds clusters nodes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud vmware private-clouds clusters nodes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud vmware private-clouds clusters nodes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud vmware private-clouds clusters unmount-datastore` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud vmware private-clouds clusters unmount-datastore` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the private cloud or cluster. |
| `gcloud vmware private-clouds clusters unmount-datastore` | `--private-cloud=PRIVATE_CLOUD` | POSITIONAL ARGUMENTS | VMware Engine private cloud. |
| `gcloud vmware private-clouds clusters unmount-datastore` | `--datastore=DATASTORE` | REQUIRED FLAGS | The datastore resource name to unmount. |
| `gcloud vmware private-clouds clusters unmount-datastore` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware private-clouds clusters update` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud vmware private-clouds clusters update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the private cloud or cluster. |
| `gcloud vmware private-clouds clusters update` | `--private-cloud=PRIVATE_CLOUD` | POSITIONAL ARGUMENTS | VMware Engine private cloud. |
| `gcloud vmware private-clouds clusters update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware private-clouds clusters update` | `--node-type-config=[[count=COUNT],[type=TYPE],...]` | FLAGS | (DEPRECATED) Information about the type and number of nodes associated with the cluster. |
| `gcloud vmware private-clouds clusters update` | `--remove-autoscaling-policy=NAME` | FLAGS | Names of autoscaling policies that should be removed from the cluster |
| `gcloud vmware private-clouds clusters update` | `--remove-nodes-config=TYPE` | FLAGS | Type of node that should be removed from the cluster |
| `gcloud vmware private-clouds clusters update` | `--update-nodes-config=[count=COUNT],[type=TYPE]` | FLAGS | Information about the type and number of nodes associated with the cluster. |
| `gcloud vmware private-clouds clusters update` | `--autoscaling-settings-from-file=AUTOSCALING_SETTINGS_FROM_FILE` | FLAGS | A YAML file containing the autoscaling settings to be applied to the cluster |
| `gcloud vmware private-clouds clusters update` | `--autoscaling-cool-down-period=AUTOSCALING_COOL_DOWN_PERIOD` | FLAGS | Cool down period (in minutes) between consecutive cluster expansions/contractions |
| `gcloud vmware private-clouds clusters update` | `--autoscaling-max-cluster-node-count=AUTOSCALING_MAX_CLUSTER_NODE_COUNT` | FLAGS | Maximum number of nodes in the cluster |
| `gcloud vmware private-clouds clusters update` | `--autoscaling-min-cluster-node-count=AUTOSCALING_MIN_CLUSTER_NODE_COUNT` | FLAGS | Minimum number of nodes in the cluster |
| `gcloud vmware private-clouds clusters update` | `--update-autoscaling-policy=[consumed-memory-thresholds-scale-in=CONSUMED-MEMORY-THRESHOLDS-SCALE-IN],[consumed-memory-thresholds-scale-out=CONSUMED-MEMORY-THRESHOLDS-SCALE-OUT],[cpu-thresholds-scale-in=CPU-THRESHOLDS-SCALE-IN],[cpu-thresholds-scale-out=CPU-THRESHOLDS-SCALE-OUT],[granted-memory-thresholds-scale-in=GRANTED-MEMORY-THRESHOLDS-SCALE-IN],[granted-memory-thresholds-scale-out=GRANTED-MEMORY-THRESHOLDS-SCALE-OUT],[max-node-count=MAX-NODE-COUNT],[min-node-count=MIN-NODE-COUNT],[name=NAME],[node-type-id=NODE-TYPE-ID],[scale-out-size=SCALE-OUT-SIZE],[storage-thresholds-scale-in=STORAGE-THRESHOLDS-SCALE-IN],[storage-thresholds-scale-out=STORAGE-THRESHOLDS-SCALE-OUT]` | FLAGS | Autoscaling policy to be applied to the cluster |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `mount-datastore` / `unmount-datastore` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CLUSTER_ID`, `DATASTORE_ID`, `PRIVATE_CLOUD_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Adapted from the official docs: in EXAMPLES, a sentence that says the project or location "is taken from gcloud properties" (or that the location "is taken as global") now first says which of --project / --location the example passes, because the example on this page passes those flags; the original sentence follows verbatim after "When a flag is omitted," and describes the behavior when the flag is not given.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--location`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--location=LOCATION` and leave the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud vmware private-clouds clusters update --node-type-config`: "The --node-type-config option is deprecated; please use --update-nodes-config and --remove-nodes-config instead.".
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/clusters (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
