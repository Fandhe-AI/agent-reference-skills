---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/bare-metal/admin-clusters
---

# gcloud container bare-metal admin-clusters

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container bare-metal admin-clusters create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container bare-metal admin-clusters create - create an Anthos on
        bare metal admin cluster

SYNOPSIS
    gcloud container bare-metal admin-clusters create
        (ADMIN_CLUSTER : --location=LOCATION) --version=VERSION
        (--control-plane-load-balancer-port=CONTROL_PLANE_LOAD_BALANCER_PORT
          --control-plane-vip=CONTROL_PLANE_VIP : --enable-manual-lb)
        ((((--control-plane-node-configs=[labels=LABELS],[node-ip=NODE-IP]
          : --control-plane-node-labels=[KEY=VALUE,...]
          --control-plane-node-taints=[KEY=VALUE:EFFECT,...])))
          : --api-server-args=[KEY=VALUE,...])
        (--island-mode-pod-address-cidr-blocks=POD_ADDRESS,[POD_ADDRESS,...]
          --island-mode-service-address-cidr-blocks=SERVICE_ADDRESS,[...])
        ((--lvp-node-mounts-config-path=LVP_NODE_MOUNTS_CONFIG_PATH
          --lvp-node-mounts-config-storage-class=LVP_NODE_MOUNTS_CONFIG_STORAGE_CLASS) ((--lvp-share-path=LVP_SHARE_PATH --lvp-share-storage-class=LVP_SHARE_STORAGE_CLASS) : --shared-path-pv-count=SHARED_PATH_PV_COUNT))
        [--admin-users=ADMIN_USERS] [--annotations=[KEY=VALUE,...]] [--async]
        [--binauthz-evaluation-mode=BINAUTHZ_EVALUATION_MODE]
        [--description=DESCRIPTION] [--enable-application-logs]
        [--login-user=LOGIN_USER]
        [--maintenance-address-cidr-blocks=[MAINTENANCE_ADDRESS_CIDR_BLOCKS,
          ...]] [--max-pods-per-node=MAX_PODS_PER_NODE] [--validate-only]
        [--uri=URI : --no-proxy=[NO_PROXY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an Anthos on bare metal admin cluster.

EXAMPLES
    To create a cluster named my-cluster managed in location us-west1, run:

        $ gcloud container bare-metal admin-clusters create my-cluster \
            --location=us-west1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Admin cluster resource - admin cluster to create The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument admin_cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ADMIN_CLUSTER
          ID of the admin_cluster or fully qualified identifier for the
          admin_cluster.

          To set the admin_cluster attribute:
          + provide the argument admin_cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location for the admin_cluster.

          To set the location attribute:
          + provide the argument admin_cluster on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property container_bare_metal/location.

REQUIRED FLAGS
     --version=VERSION
        Anthos cluster on bare metal version for the admin cluster resource.

     Anthos on bare metal admin cluster load balancer configuration.

     This must be specified.

       Control plane load balancer port configuration.

       This must be specified.

         --control-plane-load-balancer-port=CONTROL_PLANE_LOAD_BALANCER_PORT
            Control plane load balancer port configuration.

       VIPs used by the load balancer.

       This must be specified.

         --control-plane-vip=CONTROL_PLANE_VIP
            VIP for the Kubernetes API of this cluster.

       Manual load balancer configuration.

       --enable-manual-lb
          ManualLB typed load balancers configuration.

     Anthos on bare metal cluster control plane configuration.

     At least one of these must be specified:

       --api-server-args=[KEY=VALUE,...]
          API Server argument configuration.

       Anthos on bare metal cluster control plane node pool configuration.

       This must be specified.

         Anthos on bare metal node pool configuration for control plane nodes.

         This must be specified.

           Anthos on bare metal node configuration for control plane nodes.

           This must be specified.

             Populate control plane node config.

             Exactly one of these must be specified:

               --control-plane-node-configs=[labels=LABELS],[node-ip=NODE-IP]
                  Control plane node configuration.

             --control-plane-node-labels=[KEY=VALUE,...]
                Labels assigned to nodes of a node pool.

             --control-plane-node-taints=[KEY=VALUE:EFFECT,...]
                Node taint applied to every Kubernetes node in a node pool.

     Populate one of the network configs.

     This must be specified.

       Island mode CIDR network configuration.

       --island-mode-pod-address-cidr-blocks=POD_ADDRESS,[POD_ADDRESS,...]
          IPv4 address range for all pods in the cluster.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --island-mode-service-address-cidr-blocks=SERVICE_ADDRESS,[...]
          IPv4 address range for all services in the cluster.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

     Anthos on bare metal cluster storage configuration.

     This must be specified.

       LVP node mounts class and path used by the storage.

       This must be specified.

         --lvp-node-mounts-config-path=LVP_NODE_MOUNTS_CONFIG_PATH
            Path for the LVP node mounts class.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --lvp-node-mounts-config-storage-class=LVP_NODE_MOUNTS_CONFIG_STORAGE_CLASS
            Storage class for LVP node mounts.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

       LVP share configuration.

       At least one of these must be specified:

         --shared-path-pv-count=SHARED_PATH_PV_COUNT
            Number of subdirectories to create under path.

         LVP share class and path used by the storage.

         This must be specified.

           --lvp-share-path=LVP_SHARE_PATH
              Path for the LVP share class.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           --lvp-share-storage-class=LVP_SHARE_STORAGE_CLASS
              Storage class for LVP share.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

OPTIONAL FLAGS
     Anthos on bare metal admin cluster security configuration.

     Admin cluster authorization configurations

     --admin-users=ADMIN_USERS
        Users that will be granted the view role on the admin cluster,
        providing view only access to the cluster.

     --annotations=[KEY=VALUE,...]
        Annotations on the Anthos on bare metal resource.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --binauthz-evaluation-mode=BINAUTHZ_EVALUATION_MODE
        Set Binary Authorization evaluation mode for this cluster.
        BINAUTHZ_EVALUATION_MODE must be one of: DISABLED,
        PROJECT_SINGLETON_POLICY_ENFORCE.

     --description=DESCRIPTION
        Description for the resource.

     Anthos on bare metal cluster operations configuration.

     --enable-application-logs
        Whether collection of application logs/metrics should be enabled (in
        addition to system logs/metrics).

     Anthos on bare metal node access related settings for the admin cluster.

     --login-user=LOGIN_USER
        User name used to access node machines.

     Anthos on bare metal cluster maintenance configuration.

     --maintenance-address-cidr-blocks=[MAINTENANCE_ADDRESS_CIDR_BLOCKS,...]
        IPv4 addresses to be placed into maintenance mode.

     Anthos on bare metal admin cluster workload node configuration.

     --max-pods-per-node=MAX_PODS_PER_NODE
        Maximum number of pods a node can run.

     --validate-only
        If set, only validate the request, but do not actually perform the
        operation.

     Anthos on bare metal cluster proxy configuration.

     --uri=URI
        Address of the proxy server.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --no-proxy=[NO_PROXY,...]
        List of IPs, hostnames, and domains that should skip the proxy.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container bare-metal admin-clusters create

        $ gcloud beta container bare-metal admin-clusters create
```

### gcloud container bare-metal admin-clusters describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ADMIN_CLUSTER_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container bare-metal admin-clusters describe - describe an Anthos on
        bare metal admin cluster

SYNOPSIS
    gcloud container bare-metal admin-clusters describe
        (ADMIN_CLUSTER : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an Anthos on bare metal admin cluster.

EXAMPLES
    To describe an admin cluster named ADMIN_CLUSTER_ID managed in location us-west1,
    run:

        $ gcloud container bare-metal admin-clusters describe ADMIN_CLUSTER_ID \
            --location=us-west1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Admin cluster resource - admin cluster to describe The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument admin_cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ADMIN_CLUSTER
          ID of the admin_cluster or fully qualified identifier for the
          admin_cluster.

          To set the admin_cluster attribute:
          + provide the argument admin_cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location for the admin_cluster.

          To set the location attribute:
          + provide the argument admin_cluster on the command line with a
            fully specified name;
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

        $ gcloud alpha container bare-metal admin-clusters describe

        $ gcloud beta container bare-metal admin-clusters describe
```

### gcloud container bare-metal admin-clusters enroll

Adapted (not in the official docs): in this help text, the `enroll` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ADMIN_CLUSTER_ID`, `MEMBERSHIP_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container bare-metal admin-clusters enroll - enroll an Anthos on
        bare metal admin cluster

SYNOPSIS
    gcloud container bare-metal admin-clusters enroll
        (ADMIN_CLUSTER : --location=LOCATION)
        (--admin-cluster-membership=ADMIN_CLUSTER_MEMBERSHIP
          : --admin-cluster-membership-location=ADMIN_CLUSTER_MEMBERSHIP_LOCATION; default="global")
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Enroll an Anthos on bare metal admin cluster.

EXAMPLES
    To enroll a cluster named ADMIN_CLUSTER_ID managed in location us-west1 with
    admin cluster membership of
    projects/PROJECT_ID/locations/us-west1/memberships/MEMBERSHIP_ID,
    run:

        $ gcloud container bare-metal admin-clusters enroll ADMIN_CLUSTER_ID \
            --location=us-west1 \
            --admin-cluster-membership=projects/PROJECT_ID/locations/us-west1/memberships/MEMBERSHIP_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Admin cluster resource - admin cluster to enroll The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument admin_cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ADMIN_CLUSTER
          ID of the admin_cluster or fully qualified identifier for the
          admin_cluster.

          To set the admin_cluster attribute:
          + provide the argument admin_cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location for the admin_cluster.

          To set the location attribute:
          + provide the argument admin_cluster on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property container_bare_metal/location.

REQUIRED FLAGS
     Admin cluster membership resource - membership of the admin cluster.
     Membership can be the membership ID or the full resource name. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --admin-cluster-membership on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --admin-cluster-membership=ADMIN_CLUSTER_MEMBERSHIP
          ID of the admin_cluster_membership or fully qualified identifier for
          the admin_cluster_membership.

          To set the admin_cluster_membership attribute:
          + provide the argument --admin-cluster-membership on the command
            line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --admin-cluster-membership-location=ADMIN_CLUSTER_MEMBERSHIP_LOCATION; default="global"
          Google Cloud location for the admin_cluster_membership.

          To set the location attribute:
          + provide the argument --admin-cluster-membership on the command
            line with a fully specified name;
          + provide the argument --admin-cluster-membership-location on the
            command line.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container bare-metal admin-clusters enroll

        $ gcloud beta container bare-metal admin-clusters enroll
```

### gcloud container bare-metal admin-clusters list

```text
NAME
    gcloud container bare-metal admin-clusters list - list Anthos on bare metal
        admin clusters

SYNOPSIS
    gcloud container bare-metal admin-clusters list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Anthos on bare metal admin clusters.

EXAMPLES
    To list all admin clusters managed in location us-west1, run:

        $ gcloud container bare-metal admin-clusters list --location=us-west1

FLAGS
     Location resource - Google Cloud location to list Anthos on bare metal
     admin clusters. This represents a Cloud resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property container_bare_metal/location with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property container_bare_metal/location.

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

        $ gcloud alpha container bare-metal admin-clusters list

        $ gcloud beta container bare-metal admin-clusters list
```

### gcloud container bare-metal admin-clusters query-version-config

```text
NAME
    gcloud container bare-metal admin-clusters query-version-config - query
        versions for creating or upgrading an Anthos on bare metal admin
        cluster

SYNOPSIS
    gcloud container bare-metal admin-clusters query-version-config
        [--admin-cluster=ADMIN_CLUSTER] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Query versions for creating or upgrading an Anthos on bare metal admin
    cluster.

EXAMPLES
    To query versions for creating an admin cluster in location us-west1, run:

        $ gcloud container bare-metal admin-clusters query-version-config \
            --location=us-west1

    To query versions for upgrading an admin cluster named my-admin-cluster in
    location us-west1, run:

        $ gcloud container bare-metal admin-clusters query-version-config \
            --location=us-west1 --admin-cluster=my-admin-cluster

FLAGS
     Use cases for querying versions.

     Upgrade an Anthos on bare metal admin cluster use case.

     Admin cluster resource - Admin cluster to query versions for upgrade. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --admin-cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --admin-cluster on the command line with a fully
        specified name;
      * provide the argument --location on the command line;
      * set the property container_bare_metal/location.

     --admin-cluster=ADMIN_CLUSTER
        ID of the admin_cluster or fully qualified identifier for the
        admin_cluster.

        To set the admin_cluster attribute:
        * provide the argument --admin-cluster on the command line.

     Location resource - Google Cloud location to query versions. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property container_bare_metal/location with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property container_bare_metal/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container bare-metal admin-clusters \
            query-version-config

        $ gcloud beta container bare-metal admin-clusters \
            query-version-config
```

### gcloud container bare-metal admin-clusters unenroll

Adapted (not in the official docs): in this help text, the `unenroll` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ADMIN_CLUSTER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container bare-metal admin-clusters unenroll - unenroll an Anthos on
        bare metal admin cluster so that it is no longer managed by the Anthos
        On-Prem API

SYNOPSIS
    gcloud container bare-metal admin-clusters unenroll
        (ADMIN_CLUSTER : --location=LOCATION) [--allow-missing] [--async]
        [--ignore-errors] [--validate-only] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Unenroll an Anthos on bare metal admin cluster so that it is no longer
    managed by the Anthos On-Prem API.

EXAMPLES
    To unenroll an admin cluster named ADMIN_CLUSTER_ID managed in location us-west1,
    run:

        $ gcloud container bare-metal admin-clusters unenroll ADMIN_CLUSTER_ID \
            --location=us-west1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Admin cluster resource - admin cluster to unenroll The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument admin_cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ADMIN_CLUSTER
          ID of the admin_cluster or fully qualified identifier for the
          admin_cluster.

          To set the admin_cluster attribute:
          + provide the argument admin_cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location for the admin_cluster.

          To set the location attribute:
          + provide the argument admin_cluster on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property container_bare_metal/location.

FLAGS
     --allow-missing
        If set, and the Bare Metal cluster is not found, the request will
        succeed but no action will be taken.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --ignore-errors
        If set, the unenrollment of a bare metal admin cluster resource will
        succeed even if errors occur during unenrollment.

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

        $ gcloud alpha container bare-metal admin-clusters unenroll

        $ gcloud beta container bare-metal admin-clusters unenroll
```

### gcloud container bare-metal admin-clusters update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ADMIN_CLUSTER_ID`), also in its description; the `update` example adds a field to change (`--description=DESCRIPTION`) and says in its description that it sets the description (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container bare-metal admin-clusters update - update an Anthos on
        bare metal admin cluster

SYNOPSIS
    gcloud container bare-metal admin-clusters update
        (ADMIN_CLUSTER : --location=LOCATION) [--async]
        [--binauthz-evaluation-mode=BINAUTHZ_EVALUATION_MODE]
        [--description=DESCRIPTION] [--enable-application-logs]
        [--island-mode-service-address-cidr-blocks=SERVICE_ADDRESS,[...]]
        [--login-user=LOGIN_USER]
        [--maintenance-address-cidr-blocks=[MAINTENANCE_ADDRESS_CIDR_BLOCKS,
          ...]] [--max-pods-per-node=MAX_PODS_PER_NODE] [--validate-only]
        [--version=VERSION]
        [--api-server-args=[KEY=VALUE,...]
          --control-plane-node-configs=[labels=LABELS],[node-ip=NODE-IP]
          --control-plane-node-labels=[KEY=VALUE,...]
          --control-plane-node-taints=[KEY=VALUE:EFFECT,...]]
        [--no-proxy=[NO_PROXY,...] --uri=URI] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an Anthos on bare metal admin cluster.

EXAMPLES
    To update the description of a cluster named ADMIN_CLUSTER_ID managed in
    location us-west1, run:

        $ gcloud container bare-metal admin-clusters update ADMIN_CLUSTER_ID \
            --location=us-west1 \
            --project=PROJECT_ID --description=DESCRIPTION

POSITIONAL ARGUMENTS
     Admin cluster resource - admin cluster to update The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument admin_cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ADMIN_CLUSTER
          ID of the admin_cluster or fully qualified identifier for the
          admin_cluster.

          To set the admin_cluster attribute:
          + provide the argument admin_cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud location for the admin_cluster.

          To set the location attribute:
          + provide the argument admin_cluster on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property container_bare_metal/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --binauthz-evaluation-mode=BINAUTHZ_EVALUATION_MODE
        Set Binary Authorization evaluation mode for this cluster.
        BINAUTHZ_EVALUATION_MODE must be one of: DISABLED,
        PROJECT_SINGLETON_POLICY_ENFORCE.

     --description=DESCRIPTION
        Description for the resource.

     Anthos on bare metal cluster operations configuration.

     --enable-application-logs
        Whether collection of application logs/metrics should be enabled (in
        addition to system logs/metrics).

     Populate one of the network configs.

     Island mode CIDR network configuration.

     --island-mode-service-address-cidr-blocks=SERVICE_ADDRESS,[...]
        IPv4 address range for all services in the cluster.

     Anthos on bare metal node access related settings for the admin cluster.

     --login-user=LOGIN_USER
        User name used to access node machines.

     Anthos on bare metal cluster maintenance configuration.

     --maintenance-address-cidr-blocks=[MAINTENANCE_ADDRESS_CIDR_BLOCKS,...]
        IPv4 addresses to be placed into maintenance mode.

     Anthos on bare metal admin cluster workload node configuration.

     --max-pods-per-node=MAX_PODS_PER_NODE
        Maximum number of pods a node can run.

     --validate-only
        If set, only validate the request, but do not actually perform the
        operation.

     --version=VERSION
        Anthos cluster on bare metal version for the admin cluster resource.

     Anthos on bare metal cluster control plane configuration.

     --api-server-args=[KEY=VALUE,...]
        API Server argument configuration.

     Anthos on bare metal cluster control plane node pool configuration.

     Anthos on bare metal node pool configuration for control plane nodes.

     Anthos on bare metal node configuration for control plane nodes.

     Populate control plane node config.

     At most one of these can be specified:

       --control-plane-node-configs=[labels=LABELS],[node-ip=NODE-IP]
          Control plane node configuration.

     --control-plane-node-labels=[KEY=VALUE,...]
        Labels assigned to nodes of a node pool.

     --control-plane-node-taints=[KEY=VALUE:EFFECT,...]
        Node taint applied to every Kubernetes node in a node pool.

     Anthos on bare metal cluster proxy configuration.

     --no-proxy=[NO_PROXY,...]
        List of IPs, hostnames, and domains that should skip the proxy.

     --uri=URI
        Address of the proxy server.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container bare-metal admin-clusters update

        $ gcloud beta container bare-metal admin-clusters update
```

### gcloud beta container bare-metal admin-clusters create

```text
NAME
    gcloud beta container bare-metal admin-clusters create - create an Anthos
        on bare metal admin cluster

SYNOPSIS
    gcloud beta container bare-metal admin-clusters create
        (ADMIN_CLUSTER : --location=LOCATION) --version=VERSION
        (--control-plane-load-balancer-port=CONTROL_PLANE_LOAD_BALANCER_PORT
          --control-plane-vip=CONTROL_PLANE_VIP : --enable-manual-lb)
        ((((--control-plane-node-configs=[labels=LABELS],[node-ip=NODE-IP]
          : --control-plane-node-labels=[KEY=VALUE,...]
          --control-plane-node-taints=[KEY=VALUE:EFFECT,...])))
          : --api-server-args=[KEY=VALUE,...])
        (--island-mode-pod-address-cidr-blocks=POD_ADDRESS,[POD_ADDRESS,...]
          --island-mode-service-address-cidr-blocks=SERVICE_ADDRESS,[...])
        ((--lvp-node-mounts-config-path=LVP_NODE_MOUNTS_CONFIG_PATH
          --lvp-node-mounts-config-storage-class=LVP_NODE_MOUNTS_CONFIG_STORAGE_CLASS) ((--lvp-share-path=LVP_SHARE_PATH --lvp-share-storage-class=LVP_SHARE_STORAGE_CLASS) : --shared-path-pv-count=SHARED_PATH_PV_COUNT))
        [--admin-users=ADMIN_USERS] [--annotations=[KEY=VALUE,...]] [--async]
        [--binauthz-evaluation-mode=BINAUTHZ_EVALUATION_MODE]
        [--description=DESCRIPTION] [--enable-application-logs]
        [--login-user=LOGIN_USER]
        [--maintenance-address-cidr-blocks=[MAINTENANCE_ADDRESS_CIDR_BLOCKS,
          ...]] [--max-pods-per-node=MAX_PODS_PER_NODE] [--validate-only]
        [--uri=URI : --no-proxy=[NO_PROXY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container bare-metal admin-clusters describe

```text
NAME
    gcloud beta container bare-metal admin-clusters describe - describe an
        Anthos on bare metal admin cluster

SYNOPSIS
    gcloud beta container bare-metal admin-clusters describe
        (ADMIN_CLUSTER : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container bare-metal admin-clusters enroll

```text
NAME
    gcloud beta container bare-metal admin-clusters enroll - enroll an Anthos
        on bare metal admin cluster

SYNOPSIS
    gcloud beta container bare-metal admin-clusters enroll
        (ADMIN_CLUSTER : --location=LOCATION)
        (--admin-cluster-membership=ADMIN_CLUSTER_MEMBERSHIP
          : --admin-cluster-membership-location=ADMIN_CLUSTER_MEMBERSHIP_LOCATION; default="global")
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container bare-metal admin-clusters list

```text
NAME
    gcloud beta container bare-metal admin-clusters list - list Anthos on bare
        metal admin clusters

SYNOPSIS
    gcloud beta container bare-metal admin-clusters list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container bare-metal admin-clusters query-version-config

```text
NAME
    gcloud beta container bare-metal admin-clusters query-version-config -
        query versions for creating or upgrading an Anthos on bare metal admin
        cluster

SYNOPSIS
    gcloud beta container bare-metal admin-clusters query-version-config
        [--admin-cluster=ADMIN_CLUSTER] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container bare-metal admin-clusters unenroll

```text
NAME
    gcloud beta container bare-metal admin-clusters unenroll - unenroll an
        Anthos on bare metal admin cluster so that it is no longer managed by
        the Anthos On-Prem API

SYNOPSIS
    gcloud beta container bare-metal admin-clusters unenroll
        (ADMIN_CLUSTER : --location=LOCATION) [--allow-missing] [--async]
        [--ignore-errors] [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container bare-metal admin-clusters update

```text
NAME
    gcloud beta container bare-metal admin-clusters update - update an Anthos
        on bare metal admin cluster

SYNOPSIS
    gcloud beta container bare-metal admin-clusters update
        (ADMIN_CLUSTER : --location=LOCATION) [--async]
        [--binauthz-evaluation-mode=BINAUTHZ_EVALUATION_MODE]
        [--description=DESCRIPTION] [--enable-application-logs]
        [--island-mode-service-address-cidr-blocks=SERVICE_ADDRESS,[...]]
        [--login-user=LOGIN_USER]
        [--maintenance-address-cidr-blocks=[MAINTENANCE_ADDRESS_CIDR_BLOCKS,
          ...]] [--max-pods-per-node=MAX_PODS_PER_NODE] [--validate-only]
        [--version=VERSION]
        [--api-server-args=[KEY=VALUE,...]
          --control-plane-node-configs=[labels=LABELS],[node-ip=NODE-IP]
          --control-plane-node-labels=[KEY=VALUE,...]
          --control-plane-node-taints=[KEY=VALUE:EFFECT,...]]
        [--no-proxy=[NO_PROXY,...] --uri=URI] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container bare-metal admin-clusters create

```text
NAME
    gcloud alpha container bare-metal admin-clusters create - create an Anthos
        on bare metal admin cluster

SYNOPSIS
    gcloud alpha container bare-metal admin-clusters create
        (ADMIN_CLUSTER : --location=LOCATION) --version=VERSION
        (--control-plane-load-balancer-port=CONTROL_PLANE_LOAD_BALANCER_PORT
          --control-plane-vip=CONTROL_PLANE_VIP : --enable-manual-lb)
        ((((--control-plane-node-configs=[labels=LABELS],[node-ip=NODE-IP]
          : --control-plane-node-labels=[KEY=VALUE,...]
          --control-plane-node-taints=[KEY=VALUE:EFFECT,...])))
          : --api-server-args=[KEY=VALUE,...])
        (--island-mode-pod-address-cidr-blocks=POD_ADDRESS,[POD_ADDRESS,...]
          --island-mode-service-address-cidr-blocks=SERVICE_ADDRESS,[...])
        ((--lvp-node-mounts-config-path=LVP_NODE_MOUNTS_CONFIG_PATH
          --lvp-node-mounts-config-storage-class=LVP_NODE_MOUNTS_CONFIG_STORAGE_CLASS) ((--lvp-share-path=LVP_SHARE_PATH --lvp-share-storage-class=LVP_SHARE_STORAGE_CLASS) : --shared-path-pv-count=SHARED_PATH_PV_COUNT))
        [--admin-users=ADMIN_USERS] [--annotations=[KEY=VALUE,...]] [--async]
        [--binauthz-evaluation-mode=BINAUTHZ_EVALUATION_MODE]
        [--description=DESCRIPTION] [--enable-application-logs]
        [--login-user=LOGIN_USER]
        [--maintenance-address-cidr-blocks=[MAINTENANCE_ADDRESS_CIDR_BLOCKS,
          ...]] [--max-pods-per-node=MAX_PODS_PER_NODE] [--validate-only]
        [--uri=URI : --no-proxy=[NO_PROXY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container bare-metal admin-clusters describe

```text
NAME
    gcloud alpha container bare-metal admin-clusters describe - describe an
        Anthos on bare metal admin cluster

SYNOPSIS
    gcloud alpha container bare-metal admin-clusters describe
        (ADMIN_CLUSTER : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container bare-metal admin-clusters enroll

```text
NAME
    gcloud alpha container bare-metal admin-clusters enroll - enroll an Anthos
        on bare metal admin cluster

SYNOPSIS
    gcloud alpha container bare-metal admin-clusters enroll
        (ADMIN_CLUSTER : --location=LOCATION)
        (--admin-cluster-membership=ADMIN_CLUSTER_MEMBERSHIP
          : --admin-cluster-membership-location=ADMIN_CLUSTER_MEMBERSHIP_LOCATION; default="global")
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container bare-metal admin-clusters list

```text
NAME
    gcloud alpha container bare-metal admin-clusters list - list Anthos on bare
        metal admin clusters

SYNOPSIS
    gcloud alpha container bare-metal admin-clusters list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container bare-metal admin-clusters query-version-config

```text
NAME
    gcloud alpha container bare-metal admin-clusters query-version-config -
        query versions for creating or upgrading an Anthos on bare metal admin
        cluster

SYNOPSIS
    gcloud alpha container bare-metal admin-clusters query-version-config
        [--admin-cluster=ADMIN_CLUSTER] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container bare-metal admin-clusters unenroll

```text
NAME
    gcloud alpha container bare-metal admin-clusters unenroll - unenroll an
        Anthos on bare metal admin cluster so that it is no longer managed by
        the Anthos On-Prem API

SYNOPSIS
    gcloud alpha container bare-metal admin-clusters unenroll
        (ADMIN_CLUSTER : --location=LOCATION) [--allow-missing] [--async]
        [--ignore-errors] [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container bare-metal admin-clusters update

```text
NAME
    gcloud alpha container bare-metal admin-clusters update - update an Anthos
        on bare metal admin cluster

SYNOPSIS
    gcloud alpha container bare-metal admin-clusters update
        (ADMIN_CLUSTER : --location=LOCATION) [--async]
        [--binauthz-evaluation-mode=BINAUTHZ_EVALUATION_MODE]
        [--description=DESCRIPTION] [--enable-application-logs]
        [--island-mode-service-address-cidr-blocks=SERVICE_ADDRESS,[...]]
        [--login-user=LOGIN_USER]
        [--maintenance-address-cidr-blocks=[MAINTENANCE_ADDRESS_CIDR_BLOCKS,
          ...]] [--max-pods-per-node=MAX_PODS_PER_NODE] [--validate-only]
        [--version=VERSION]
        [--api-server-args=[KEY=VALUE,...]
          --control-plane-node-configs=[labels=LABELS],[node-ip=NODE-IP]
          --control-plane-node-labels=[KEY=VALUE,...]
          --control-plane-node-taints=[KEY=VALUE:EFFECT,...]]
        [--no-proxy=[NO_PROXY,...] --uri=URI] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container bare-metal admin-clusters create` | `ADMIN_CLUSTER` | POSITIONAL ARGUMENTS | ID of the admin\_cluster or fully qualified identifier for the admin\_cluster. |
| `gcloud container bare-metal admin-clusters create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the admin\_cluster. |
| `gcloud container bare-metal admin-clusters create` | `--version=VERSION` | REQUIRED FLAGS | Anthos cluster on bare metal version for the admin cluster resource. |
| `gcloud container bare-metal admin-clusters create` | `--control-plane-load-balancer-port=CONTROL_PLANE_LOAD_BALANCER_PORT` | REQUIRED FLAGS | Control plane load balancer port configuration. |
| `gcloud container bare-metal admin-clusters create` | `--control-plane-vip=CONTROL_PLANE_VIP` | REQUIRED FLAGS | VIP for the Kubernetes API of this cluster. |
| `gcloud container bare-metal admin-clusters create` | `--enable-manual-lb` | REQUIRED FLAGS | ManualLB typed load balancers configuration. |
| `gcloud container bare-metal admin-clusters create` | `--api-server-args=[KEY=VALUE,...]` | REQUIRED FLAGS | API Server argument configuration. |
| `gcloud container bare-metal admin-clusters create` | `--control-plane-node-configs=[labels=LABELS],[node-ip=NODE-IP]` | REQUIRED FLAGS | Control plane node configuration. |
| `gcloud container bare-metal admin-clusters create` | `--control-plane-node-labels=[KEY=VALUE,...]` | REQUIRED FLAGS | Labels assigned to nodes of a node pool. |
| `gcloud container bare-metal admin-clusters create` | `--control-plane-node-taints=[KEY=VALUE:EFFECT,...]` | REQUIRED FLAGS | Node taint applied to every Kubernetes node in a node pool. |
| `gcloud container bare-metal admin-clusters create` | `--island-mode-pod-address-cidr-blocks=POD_ADDRESS,[POD_ADDRESS,...]` | REQUIRED FLAGS | IPv4 address range for all pods in the cluster. |
| `gcloud container bare-metal admin-clusters create` | `--island-mode-service-address-cidr-blocks=SERVICE_ADDRESS,[...]` | REQUIRED FLAGS | IPv4 address range for all services in the cluster. |
| `gcloud container bare-metal admin-clusters create` | `--lvp-node-mounts-config-path=LVP_NODE_MOUNTS_CONFIG_PATH` | REQUIRED FLAGS | Path for the LVP node mounts class. |
| `gcloud container bare-metal admin-clusters create` | `--lvp-node-mounts-config-storage-class=LVP_NODE_MOUNTS_CONFIG_STORAGE_CLASS` | REQUIRED FLAGS | Storage class for LVP node mounts. |
| `gcloud container bare-metal admin-clusters create` | `--shared-path-pv-count=SHARED_PATH_PV_COUNT` | REQUIRED FLAGS | Number of subdirectories to create under path. |
| `gcloud container bare-metal admin-clusters create` | `--lvp-share-path=LVP_SHARE_PATH` | REQUIRED FLAGS | Path for the LVP share class. |
| `gcloud container bare-metal admin-clusters create` | `--lvp-share-storage-class=LVP_SHARE_STORAGE_CLASS` | REQUIRED FLAGS | Storage class for LVP share. |
| `gcloud container bare-metal admin-clusters create` | `--admin-users=ADMIN_USERS` | OPTIONAL FLAGS | Users that will be granted the view role on the admin cluster, providing view only access to the cluster. |
| `gcloud container bare-metal admin-clusters create` | `--annotations=[KEY=VALUE,...]` | OPTIONAL FLAGS | Annotations on the Anthos on bare metal resource. |
| `gcloud container bare-metal admin-clusters create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container bare-metal admin-clusters create` | `--binauthz-evaluation-mode=BINAUTHZ_EVALUATION_MODE` | OPTIONAL FLAGS | Set Binary Authorization evaluation mode for this cluster. |
| `gcloud container bare-metal admin-clusters create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description for the resource. |
| `gcloud container bare-metal admin-clusters create` | `--enable-application-logs` | OPTIONAL FLAGS | Whether collection of application logs/metrics should be enabled (in addition to system logs/metrics). |
| `gcloud container bare-metal admin-clusters create` | `--login-user=LOGIN_USER` | OPTIONAL FLAGS | User name used to access node machines. |
| `gcloud container bare-metal admin-clusters create` | `--maintenance-address-cidr-blocks=[MAINTENANCE_ADDRESS_CIDR_BLOCKS,...]` | OPTIONAL FLAGS | IPv4 addresses to be placed into maintenance mode. |
| `gcloud container bare-metal admin-clusters create` | `--max-pods-per-node=MAX_PODS_PER_NODE` | OPTIONAL FLAGS | Maximum number of pods a node can run. |
| `gcloud container bare-metal admin-clusters create` | `--validate-only` | OPTIONAL FLAGS | If set, only validate the request, but do not actually perform the operation. |
| `gcloud container bare-metal admin-clusters create` | `--uri=URI` | OPTIONAL FLAGS | Address of the proxy server. |
| `gcloud container bare-metal admin-clusters create` | `--no-proxy=[NO_PROXY,...]` | OPTIONAL FLAGS | List of IPs, hostnames, and domains that should skip the proxy. |
| `gcloud container bare-metal admin-clusters describe` | `ADMIN_CLUSTER` | POSITIONAL ARGUMENTS | ID of the admin\_cluster or fully qualified identifier for the admin\_cluster. |
| `gcloud container bare-metal admin-clusters describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the admin\_cluster. |
| `gcloud container bare-metal admin-clusters enroll` | `ADMIN_CLUSTER` | POSITIONAL ARGUMENTS | ID of the admin\_cluster or fully qualified identifier for the admin\_cluster. |
| `gcloud container bare-metal admin-clusters enroll` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the admin\_cluster. |
| `gcloud container bare-metal admin-clusters enroll` | `--admin-cluster-membership=ADMIN_CLUSTER_MEMBERSHIP` | REQUIRED FLAGS | ID of the admin\_cluster\_membership or fully qualified identifier for the admin\_cluster\_membership. |
| `gcloud container bare-metal admin-clusters enroll` | `--admin-cluster-membership-location=ADMIN_CLUSTER_MEMBERSHIP_LOCATION` | REQUIRED FLAGS | Google Cloud location for the admin\_cluster\_membership. Default: "global". |
| `gcloud container bare-metal admin-clusters enroll` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container bare-metal admin-clusters list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud container bare-metal admin-clusters list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container bare-metal admin-clusters list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud container bare-metal admin-clusters list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud container bare-metal admin-clusters list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container bare-metal admin-clusters list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud container bare-metal admin-clusters query-version-config` | `--admin-cluster=ADMIN_CLUSTER` | FLAGS | ID of the admin\_cluster or fully qualified identifier for the admin\_cluster. |
| `gcloud container bare-metal admin-clusters query-version-config` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud container bare-metal admin-clusters unenroll` | `ADMIN_CLUSTER` | POSITIONAL ARGUMENTS | ID of the admin\_cluster or fully qualified identifier for the admin\_cluster. |
| `gcloud container bare-metal admin-clusters unenroll` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the admin\_cluster. |
| `gcloud container bare-metal admin-clusters unenroll` | `--allow-missing` | FLAGS | If set, and the Bare Metal cluster is not found, the request will succeed but no action will be taken. |
| `gcloud container bare-metal admin-clusters unenroll` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container bare-metal admin-clusters unenroll` | `--ignore-errors` | FLAGS | If set, the unenrollment of a bare metal admin cluster resource will succeed even if errors occur during unenrollment. |
| `gcloud container bare-metal admin-clusters unenroll` | `--validate-only` | FLAGS | If set, only validate the request, but do not actually perform the operation. |
| `gcloud container bare-metal admin-clusters update` | `ADMIN_CLUSTER` | POSITIONAL ARGUMENTS | ID of the admin\_cluster or fully qualified identifier for the admin\_cluster. |
| `gcloud container bare-metal admin-clusters update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location for the admin\_cluster. |
| `gcloud container bare-metal admin-clusters update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container bare-metal admin-clusters update` | `--binauthz-evaluation-mode=BINAUTHZ_EVALUATION_MODE` | FLAGS | Set Binary Authorization evaluation mode for this cluster. |
| `gcloud container bare-metal admin-clusters update` | `--description=DESCRIPTION` | FLAGS | Description for the resource. |
| `gcloud container bare-metal admin-clusters update` | `--enable-application-logs` | FLAGS | Whether collection of application logs/metrics should be enabled (in addition to system logs/metrics). |
| `gcloud container bare-metal admin-clusters update` | `--island-mode-service-address-cidr-blocks=SERVICE_ADDRESS,[...]` | FLAGS | IPv4 address range for all services in the cluster. |
| `gcloud container bare-metal admin-clusters update` | `--login-user=LOGIN_USER` | FLAGS | User name used to access node machines. |
| `gcloud container bare-metal admin-clusters update` | `--maintenance-address-cidr-blocks=[MAINTENANCE_ADDRESS_CIDR_BLOCKS,...]` | FLAGS | IPv4 addresses to be placed into maintenance mode. |
| `gcloud container bare-metal admin-clusters update` | `--max-pods-per-node=MAX_PODS_PER_NODE` | FLAGS | Maximum number of pods a node can run. |
| `gcloud container bare-metal admin-clusters update` | `--validate-only` | FLAGS | If set, only validate the request, but do not actually perform the operation. |
| `gcloud container bare-metal admin-clusters update` | `--version=VERSION` | FLAGS | Anthos cluster on bare metal version for the admin cluster resource. |
| `gcloud container bare-metal admin-clusters update` | `--api-server-args=[KEY=VALUE,...]` | FLAGS | API Server argument configuration. |
| `gcloud container bare-metal admin-clusters update` | `--control-plane-node-configs=[labels=LABELS],[node-ip=NODE-IP]` | FLAGS | Control plane node configuration. |
| `gcloud container bare-metal admin-clusters update` | `--control-plane-node-labels=[KEY=VALUE,...]` | FLAGS | Labels assigned to nodes of a node pool. |
| `gcloud container bare-metal admin-clusters update` | `--control-plane-node-taints=[KEY=VALUE:EFFECT,...]` | FLAGS | Node taint applied to every Kubernetes node in a node pool. |
| `gcloud container bare-metal admin-clusters update` | `--no-proxy=[NO_PROXY,...]` | FLAGS | List of IPs, hostnames, and domains that should skip the proxy. |
| `gcloud container bare-metal admin-clusters update` | `--uri=URI` | FLAGS | Address of the proxy server. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `enroll` / `unenroll` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`ADMIN_CLUSTER_ID`, `MEMBERSHIP_ID`), also in their descriptions.
- Corrected from the official docs (update example): the `gcloud container bare-metal admin-clusters update` example in `gcloud help` names no field to change (it passes only the resource to change and its location); the example here adds `--description=DESCRIPTION`, the first update flag in the SYNOPSIS that takes a single value, and its description says it updates the description. Use the update flags on this page for other fields.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Incomplete example: the `create` example gives only the cluster name and `--location`; gcloud 593.0.0 rejects it ("Exactly one of --control-plane-node-configs must be specified"), because the SYNOPSIS requires `--version`, the control plane node configuration (`--control-plane-node-configs`), the control plane load balancer flags and the network flags. Use the SYNOPSIS and flags on this page to complete the command.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/bare-metal/admin-clusters (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
