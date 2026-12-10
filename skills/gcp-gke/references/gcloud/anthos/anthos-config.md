---
source: https://docs.cloud.google.com/sdk/gcloud/reference/anthos/config
---

# gcloud anthos config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud anthos config controller create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud anthos config controller create - create Anthos Config Controller
        instances

SYNOPSIS
    gcloud anthos config controller create (NAME : --location=LOCATION)
        [--async] [--cluster-ipv4-cidr-block=CLUSTER_IPV4_CIDR_BLOCK]
        [--cluster-named-range=CLUSTER_NAMED_RANGE] [--full-management]
        [--man-block=MAN_BLOCK] [--man-blocks=[BLOCK,...]]
        [--master-ipv4-cidr-block=MASTER_IPV4_CIDR_BLOCK] [--network=NETWORK]
        [--services-ipv4-cidr-block=SERVICES_IPV4_CIDR_BLOCK]
        [--services-named-range=SERVICES_NAMED_RANGE] [--subnet=SUBNET]
        [--use-private-endpoint] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an Anthos Config Controller instance.

EXAMPLES
    To create an Anthos Config Controller instance with the name acc-default,
    run:

        $ gcloud anthos config controller create acc-default \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - The identifier for a Config Controller instance. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument name on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NAME
          ID of the instance or fully qualified identifier for the instance.

          To set the name attribute:
          + provide the argument name on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the Config Controller instance location. Currently, only
          us-central1, us-east1, us-east4, us-east5, us-west2,
          northamerica-northeast1, northamerica-northeast2, europe-north1,
          europe-west1, europe-west3, europe-west6, australia-southeast1,
          australia-southeast2, asia-northeast1, asia-northeast2 and
          asia-southeast1 are supported.

          To set the location attribute:
          + provide the argument name on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --cluster-ipv4-cidr-block=CLUSTER_IPV4_CIDR_BLOCK
        The IP address range for the cluster pod IPs. Can be specified as a
        netmask size (e.g. '/14') or as in CIDR notation (e.g.
        '10.100.0.0/20'). Defaults to '/20' if flag is not provided.

     --cluster-named-range=CLUSTER_NAMED_RANGE
        The name of the existing secondary range in the clusters subnetwork to
        use for pod IP addresses. Alternatively, --cluster_cidr_block can be
        used to automatically create a GKE-managed one.

     --full-management
        Enable full cluster management type.

     --man-block=MAN_BLOCK
        (DEPRECATED) Master Authorized Network. Allows access to the Kubernetes
        control plane from this block. Defaults to 0.0.0.0/0 if flag is not
        provided.

        The --man-block option is deprecated; use --man-blocks instead.

     --man-blocks=[BLOCK,...]
        Master Authorized Network. Allows users to specify multiple blocks to
        access the Kubernetescontrol plane from this block. Defaults to
        0.0.0.0/0 if flag is not provided.

     --master-ipv4-cidr-block=MASTER_IPV4_CIDR_BLOCK
        The /28 network that the control plane will use. Defaults to
        '172.16.0.128/28' if flag is not provided.

     --network=NETWORK
        Existing VPC Network to put the GKE cluster and nodes in. Defaults to
        'default' if flag is not provided. If --subnet=SUBNET is also
        specified, subnet must be a subnetwork of the network specified by this
        --network=NETWORK flag.

     --services-ipv4-cidr-block=SERVICES_IPV4_CIDR_BLOCK
        The IP address range for the cluster service IPs. Can be specified as a
        netmask size (e.g. '/14') or as in CIDR notation (e.g.
        '10.100.0.0/20'). Defaults to '/24' if flag is not provided.

     --services-named-range=SERVICES_NAMED_RANGE
        The name of the existing secondary range in the clusters subnetwork to
        use for service ClusterIPs. Alternatively, --services_cidr_block can be
        used to automatically create a GKE-managed one.

     --subnet=SUBNET
        Specifies the subnet that the VM instances are a part of.
        --network=NETWORK must also be specified, subnet must be a subnetwork
        of the network specified by the --network=NETWORK flag.

     --use-private-endpoint
        Only allow access to the master's private endpoint IP.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha anthos config controller create
```

### gcloud anthos config controller delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud anthos config controller delete - delete Anthos Config Controller
        instances

SYNOPSIS
    gcloud anthos config controller delete (NAME : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an Anthos Config Controller instance.

EXAMPLES
    To delete an Anthos Config Controller instance, run:

        $ gcloud anthos config controller delete NAME --location=LOCATION \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - The identifier for an Anthos Config Controller
     instance. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument name on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NAME
          ID of the instance or fully qualified identifier for the instance.

          To set the name attribute:
          + provide the argument name on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the Anthos Config Controller instance location.
          Currently, only us-central1, us-east1, us-east4, us-east5, us-west2,
          northamerica-northeast1, northamerica-northeast2, europe-north1,
          europe-west1, europe-west3, europe-west6, australia-southeast1,
          australia-southeast2, asia-northeast1, asia-northeast2 and
          asia-southeast1 are supported.

          To set the location attribute:
          + provide the argument name on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the krmapihosting/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/

NOTES
    This variant is also available:

        $ gcloud alpha anthos config controller delete
```

### gcloud anthos config controller describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud anthos config controller describe - describe Anthos Config
        Controller instances

SYNOPSIS
    gcloud anthos config controller describe (NAME : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an Anthos Config Controller instance.

EXAMPLES
    To describe an Anthos Config Controller instance named default in the
    location us-central1, run:

        $ gcloud anthos config controller describe default \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - The identifier for an Anthos Config Controller
     instance. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument name on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NAME
          ID of the instance or fully qualified identifier for the instance.

          To set the name attribute:
          + provide the argument name on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the Anthos Config Controller instance location.
          Currently, only us-central1, us-east1, us-east4, us-east5, us-west2,
          northamerica-northeast1, northamerica-northeast2, europe-north1,
          europe-west1, europe-west3, europe-west6, australia-southeast1,
          australia-southeast2, asia-northeast1, asia-northeast2 and
          asia-southeast1 are supported.

          To set the location attribute:
          + provide the argument name on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the krmapihosting/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/

NOTES
    This variant is also available:

        $ gcloud alpha anthos config controller describe
```

### gcloud anthos config controller get-config-connector-identity

```text
NAME
    gcloud anthos config controller get-config-connector-identity - fetch
        default Config Connector identity

SYNOPSIS
    gcloud anthos config controller get-config-connector-identity NAME
        --location=LOCATION [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud anthos config controller get-config-connector-identity prints the
    default Config Connector Google Service Account in a specific Anthos Config
    Controller.

EXAMPLES
    To print the default Config Connector identity used by your Config
    Controller 'main' in the location 'us-central1', run:

        $ gcloud anthos config controller get-config-connector-identity \
            main --location=us-central1

POSITIONAL ARGUMENTS
     NAME
        Name of the Anthos Config Controller.

REQUIRED FLAGS
     --location=LOCATION
        The location (region) of the Anthos Config Controller.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha anthos config controller get-config-connector-identity
```

### gcloud anthos config controller get-credentials

```text
NAME
    gcloud anthos config controller get-credentials - fetch credentials for a
        running Anthos Config Controller

SYNOPSIS
    gcloud anthos config controller get-credentials NAME --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud anthos config controller get-credentials updates a kubeconfig file
    with appropriate credentials and endpoint information to point kubectl at a
    specific Anthos Config Controller.

EXAMPLES
    To switch to working on your Config Controller 'main', run:

        $ gcloud anthos config controller get-credentials main \
            --location=us-central1

POSITIONAL ARGUMENTS
     NAME
        Name of the Anthos Config Controller.

REQUIRED FLAGS
     --location=LOCATION
        The location (region) of the Anthos Config Controller.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha anthos config controller get-credentials
```

### gcloud anthos config controller list

```text
NAME
    gcloud anthos config controller list - list Anthos Config Controller
        instances

SYNOPSIS
    gcloud anthos config controller list [--full-name] [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Anthos Config Controller instances.

EXAMPLES
    To list all Anthos Config Controller instances in the region 'us-central1',
    run:

        $ gcloud anthos config controller list --location=us-central1

    To list all Anthos Config Controller instances in all regions with their
    fully specified name, run:

        $ gcloud anthos config controller list --full-name

    To list all Anthos Config Controller instances in all regions, run:

        $ gcloud anthos config controller list

FLAGS
     --full-name
        Print the fully specified name of the instance.

     Instance list resource - List of Anthos Config Controller instances. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * use global location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the instance-list or fully qualified identifier for the
        instance-list.

        To set the location attribute:
        * provide the argument --location on the command line;
        * use global location.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the krmapihosting/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/

NOTES
    This variant is also available:

        $ gcloud alpha anthos config controller list
```

### gcloud anthos config operations describe

```text
NAME
    gcloud anthos config operations describe - describe Anthos Config
        Controller operations

SYNOPSIS
    gcloud anthos config operations describe (OPERATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an Anthos Config Controller operation.

EXAMPLES
    To describe an Anthos Config Controller operation named my-operation in the
    location us-central1, run:

        $ gcloud anthos config operations describe my-operation \
            --location=us-central1

POSITIONAL ARGUMENTS
     Operation resource - The identifier for an Anthos Config Controller
     operation. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The name of the Anthos Config Controller instance location.
          Currently, only us-central1, us-east1, us-east4, us-east5, us-west2,
          northamerica-northeast1, northamerica-northeast2, europe-north1,
          europe-west1, europe-west3, europe-west6, australia-southeast1,
          australia-southeast2, asia-northeast1, asia-northeast2 and
          asia-southeast1 are supported.

          To set the location attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the krmapihosting/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/

NOTES
    This variant is also available:

        $ gcloud alpha anthos config operations describe
```

### gcloud anthos config operations list

```text
NAME
    gcloud anthos config operations list - list Anthos Config Controller
        operations

SYNOPSIS
    gcloud anthos config operations list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Anthos Config Controller operations.

EXAMPLES
    To list all Anthos Config Controller operations in the region
    'us-central1', run:

        $ gcloud anthos config operations list --location=us-central1

    To list all Anthos Config Controller operations in all regions, run:

        $ gcloud anthos config operations list

FLAGS
     Operation list resource - List of Anthos Config Controller operations.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * use global location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the operation-list or fully qualified identifier for the
        operation-list.

        To set the location attribute:
        * provide the argument --location on the command line;
        * use global location.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the krmapihosting/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/

NOTES
    This variant is also available:

        $ gcloud alpha anthos config operations list
```

### gcloud alpha anthos config controller create

```text
NAME
    gcloud alpha anthos config controller create - create Anthos Config
        Controller instances

SYNOPSIS
    gcloud alpha anthos config controller create (NAME : --location=LOCATION)
        [--async] [--cluster-ipv4-cidr-block=CLUSTER_IPV4_CIDR_BLOCK]
        [--cluster-named-range=CLUSTER_NAMED_RANGE]
        [--experimental-features=[FEATURE,...]] [--full-management]
        [--man-block=MAN_BLOCK] [--man-blocks=[BLOCK,...]]
        [--master-ipv4-cidr-block=MASTER_IPV4_CIDR_BLOCK] [--network=NETWORK]
        [--services-ipv4-cidr-block=SERVICES_IPV4_CIDR_BLOCK]
        [--services-named-range=SERVICES_NAMED_RANGE] [--subnet=SUBNET]
        [--use-private-endpoint] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha anthos config controller delete

```text
NAME
    gcloud alpha anthos config controller delete - delete Anthos Config
        Controller instances

SYNOPSIS
    gcloud alpha anthos config controller delete (NAME : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha anthos config controller describe

```text
NAME
    gcloud alpha anthos config controller describe - describe Anthos Config
        Controller instances

SYNOPSIS
    gcloud alpha anthos config controller describe (NAME : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha anthos config controller get-config-connector-identity

```text
NAME
    gcloud alpha anthos config controller get-config-connector-identity - fetch
        default Config Connector identity

SYNOPSIS
    gcloud alpha anthos config controller get-config-connector-identity NAME
        --location=LOCATION [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha anthos config controller get-credentials

```text
NAME
    gcloud alpha anthos config controller get-credentials - fetch credentials
        for a running Anthos Config Controller

SYNOPSIS
    gcloud alpha anthos config controller get-credentials NAME
        --location=LOCATION [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha anthos config controller list

```text
NAME
    gcloud alpha anthos config controller list - list Anthos Config Controller
        instances

SYNOPSIS
    gcloud alpha anthos config controller list [--full-name]
        [--location=LOCATION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha anthos config controller update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha anthos config controller update - update an Anthos Config
        Controller instance

SYNOPSIS
    gcloud alpha anthos config controller update (NAME : --location=LOCATION)
        [--async] [--experimental-features=[FEATURE,...]]
        [--man-block=MAN_BLOCK] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the master authorized network for an existing Anthos Config
    Controller instance, run:

        $ gcloud alpha anthos config controller update sample-instance \
            --man-block=MAN_BLOCK \
            --project=PROJECT_ID \
            --location=LOCATION
```

### gcloud alpha anthos config operations describe

```text
NAME
    gcloud alpha anthos config operations describe - describe Anthos Config
        Controller operations

SYNOPSIS
    gcloud alpha anthos config operations describe
        (OPERATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha anthos config operations list

```text
NAME
    gcloud alpha anthos config operations list - list Anthos Config Controller
        operations

SYNOPSIS
    gcloud alpha anthos config operations list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud anthos config controller create` | `NAME` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud anthos config controller create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the Config Controller instance location. |
| `gcloud anthos config controller create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud anthos config controller create` | `--cluster-ipv4-cidr-block=CLUSTER_IPV4_CIDR_BLOCK` | FLAGS | The IP address range for the cluster pod IPs. |
| `gcloud anthos config controller create` | `--cluster-named-range=CLUSTER_NAMED_RANGE` | FLAGS | The name of the existing secondary range in the clusters subnetwork to use for pod IP addresses. |
| `gcloud anthos config controller create` | `--full-management` | FLAGS | Enable full cluster management type. |
| `gcloud anthos config controller create` | `--man-block=MAN_BLOCK` | FLAGS | (DEPRECATED) Master Authorized Network. |
| `gcloud anthos config controller create` | `--man-blocks=[BLOCK,...]` | FLAGS | Master Authorized Network. |
| `gcloud anthos config controller create` | `--master-ipv4-cidr-block=MASTER_IPV4_CIDR_BLOCK` | FLAGS | The /28 network that the control plane will use. |
| `gcloud anthos config controller create` | `--network=NETWORK` | FLAGS | Existing VPC Network to put the GKE cluster and nodes in. |
| `gcloud anthos config controller create` | `--services-ipv4-cidr-block=SERVICES_IPV4_CIDR_BLOCK` | FLAGS | The IP address range for the cluster service IPs. |
| `gcloud anthos config controller create` | `--services-named-range=SERVICES_NAMED_RANGE` | FLAGS | The name of the existing secondary range in the clusters subnetwork to use for service ClusterIPs. |
| `gcloud anthos config controller create` | `--subnet=SUBNET` | FLAGS | Specifies the subnet that the VM instances are a part of. --network=NETWORK must also be specified, subnet must be a subnetwork of the network specified by the --network=NETWORK flag. |
| `gcloud anthos config controller create` | `--use-private-endpoint` | FLAGS | Only allow access to the master's private endpoint IP. |
| `gcloud anthos config controller delete` | `NAME` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud anthos config controller delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the Anthos Config Controller instance location. |
| `gcloud anthos config controller delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud anthos config controller describe` | `NAME` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud anthos config controller describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the Anthos Config Controller instance location. |
| `gcloud anthos config controller get-config-connector-identity` | `NAME` | POSITIONAL ARGUMENTS | Name of the Anthos Config Controller. |
| `gcloud anthos config controller get-config-connector-identity` | `--location=LOCATION` | REQUIRED FLAGS | The location (region) of the Anthos Config Controller. |
| `gcloud anthos config controller get-credentials` | `NAME` | POSITIONAL ARGUMENTS | Name of the Anthos Config Controller. |
| `gcloud anthos config controller get-credentials` | `--location=LOCATION` | REQUIRED FLAGS | The location (region) of the Anthos Config Controller. |
| `gcloud anthos config controller list` | `--full-name` | FLAGS | Print the fully specified name of the instance. |
| `gcloud anthos config controller list` | `--location=LOCATION` | FLAGS | ID of the instance-list or fully qualified identifier for the instance-list. |
| `gcloud anthos config controller list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud anthos config controller list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud anthos config controller list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud anthos config controller list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud anthos config operations describe` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud anthos config operations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the Anthos Config Controller instance location. |
| `gcloud anthos config operations list` | `--location=LOCATION` | FLAGS | ID of the operation-list or fully qualified identifier for the operation-list. |
| `gcloud anthos config operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud anthos config operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud anthos config operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud anthos config operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha anthos config controller update` | `NAME` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud alpha anthos config controller update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The name of the Config Controller instance location. |
| `gcloud alpha anthos config controller update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha anthos config controller update` | `--experimental-features=[FEATURE,...]` | FLAGS | Enable experimental features. |
| `gcloud alpha anthos config controller update` | `--man-block=MAN_BLOCK` | FLAGS | Master Authorized Network. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud anthos config controller create --man-block`: "The --man-block option is deprecated; use --man-blocks instead.".
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/anthos/config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
