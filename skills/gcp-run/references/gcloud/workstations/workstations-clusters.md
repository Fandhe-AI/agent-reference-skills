---
source: https://docs.cloud.google.com/sdk/gcloud/reference/workstations/clusters
---

# gcloud workstations clusters

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud workstations clusters create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workstations clusters create - create a workstation cluster

SYNOPSIS
    gcloud workstations clusters create (CLUSTER : --region=REGION) [--async]
        [--console-base-url=CONSOLE_BASE_URL] [--domain=DOMAIN]
        [--enable-http2] [--enable-private-endpoint]
        [--endpoint-mode=ENDPOINT_MODE] [--labels=[KEY=VALUE,...]]
        [--network=NETWORK] [--subnetwork=SUBNETWORK] [--tags=[KEY=VALUE,...]]
        [--workstation-authorization-url=WORKSTATION_AUTHORIZATION_URL]
        [--workstation-launch-url=WORKSTATION_LAUNCH_URL]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a workstation cluster.

EXAMPLES
    To create a public cluster my-cluster in region us-central1, run:

        $ gcloud workstations clusters create my-cluster --region=us-central1 \
            --project=PROJECT_ID

    To create a private cluster 'my-private-cluster' associated with network
    'my-network' and subnetwork 'my-subnetwork'. run:

        $ gcloud workstations clusters create my-private-cluster \
            --region=us-central1 --enable-private-endpoint \
            --network='my-network' --subnetwork='my-subnetwork' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Cluster resource - Arguments and flags that specify the cluster to create.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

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

       --region=REGION
          The name of the region of the cluster.

          To set the region attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property workstations/region.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --console-base-url=CONSOLE_BASE_URL
        Cloud Console Base URL to be used for workstations in this cluster.

     --domain=DOMAIN
        Domain used by Workstations for HTTP ingress.

     --enable-http2
        Whether HTTP/2 is enabled for the workstation cluster.

     --enable-private-endpoint
        Default is false. If specified, the cluster will be assigned an
        internal IP address to the Cluster Gateway. This isolates the cluster's
        workstations from public networks, but requires additional
        configuration. Learn more: https://cloud.google.com/workstations/docs.

     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     --labels=[KEY=VALUE,...]
        Labels that are applied to the cluster and propagated to the underlying
        Compute Engine resources.

     --network=NETWORK
        Fully specified network path for instances created in this cluster.

     --subnetwork=SUBNETWORK
        Fully specified subnetwork path for instances created in this cluster.

     --tags=[KEY=VALUE,...]
        Resource manager tags to be bound to this cluster. For example:
        "123/environment=production" "123/costCenter=marketing"

     --workstation-authorization-url=WORKSTATION_AUTHORIZATION_URL
        The redirect URL for unauthorized requests. Redirects to this endpoint
        send a base64 encoded 'state' query param with the workstation name and
        original request hostname.

     --workstation-launch-url=WORKSTATION_LAUNCH_URL
        The launch URL for workstations. Requests sent to unstarted
        workstations will be redirected to this URL with 'workstation' and
        'project' query params.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the workstations/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/workstations

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha workstations clusters create

        $ gcloud beta workstations clusters create
```

### gcloud workstations clusters delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, and adds `--region=REGION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workstations clusters delete - delete a workstation cluster

SYNOPSIS
    gcloud workstations clusters delete (CLUSTER : --region=REGION) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a workstation cluster.

EXAMPLES
    To delete a cluster, run:

        $ gcloud workstations clusters delete WORKSTATION \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Cluster resource - The name of the cluster to delete. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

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

       --region=REGION
          The name of the region of the cluster.

          To set the region attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property workstations/region.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the workstations/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/workstations

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha workstations clusters delete

        $ gcloud beta workstations clusters delete
```

### gcloud workstations clusters describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, and adds `--region=REGION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workstations clusters describe - describe a cluster

SYNOPSIS
    gcloud workstations clusters describe (CLUSTER : --region=REGION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a cluster.

EXAMPLES
    To describe a cluster, run:

        $ gcloud workstations clusters describe CLUSTER \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Cluster resource - The name of the cluster to display. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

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

       --region=REGION
          The name of the region of the cluster.

          To set the region attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property workstations/region.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the workstations/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/workstations

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha workstations clusters describe

        $ gcloud beta workstations clusters describe
```

### gcloud workstations clusters list

```text
NAME
    gcloud workstations clusters list - list workstation clusters

SYNOPSIS
    gcloud workstations clusters list [--endpoint-mode=ENDPOINT_MODE]
        [--region=REGION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all workstation clusters under the specified project and region.

EXAMPLES
    To list workstation clusters, run:

        $ gcloud workstations clusters list

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     Region resource - The region of the clusters to display. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property workstations/region with a fully specified name;
      * default is all regions with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property workstations/region;
        * default is all regions .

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
    This command uses the workstations/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/workstations

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha workstations clusters list

        $ gcloud beta workstations clusters list
```

### gcloud workstations clusters update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`CLUSTER_ID --region=REGION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workstations clusters update - update a workstation cluster

SYNOPSIS
    gcloud workstations clusters update (CLUSTER : --region=REGION) [--async]
        [--console-base-url=CONSOLE_BASE_URL] [--display-name=DISPLAY_NAME]
        [--enable-http2] [--endpoint-mode=ENDPOINT_MODE]
        [--update-labels=[KEY=VALUE,...]]
        [--workstation-authorization-url=WORKSTATION_AUTHORIZATION_URL]
        [--workstation-launch-url=WORKSTATION_LAUNCH_URL]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a workstation cluster.

EXAMPLES
    To update the display name of workstation cluster CLUSTER_ID in region
    us-central1, run:

        $ gcloud workstations clusters update CLUSTER_ID \
            --region=us-central1 --display-name='My New Cluster Name' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Cluster resource - Arguments and flags that specify the cluster to update.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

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

       --region=REGION
          The name of the region of the cluster.

          To set the region attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property workstations/region.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --console-base-url=CONSOLE_BASE_URL
        Cloud Console Base URL to be used for workstations in this cluster.

     --display-name=DISPLAY_NAME
        Human-readable name for this workstation cluster.

     --enable-http2
        Enable or disable HTTP/2 for the workstation cluster.

     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --workstation-authorization-url=WORKSTATION_AUTHORIZATION_URL
        The redirect URL for unauthorized requests.

     --workstation-launch-url=WORKSTATION_LAUNCH_URL
        The launch URL for workstations.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud workstations clusters update CLUSTER_ID --region=REGION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud workstations clusters update CLUSTER_ID --region=REGION --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the workstations/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/workstations

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha workstations clusters update

        $ gcloud beta workstations clusters update
```

### gcloud beta workstations clusters create

```text
NAME
    gcloud beta workstations clusters create - create a workstation cluster

SYNOPSIS
    gcloud beta workstations clusters create (CLUSTER : --region=REGION)
        [--async] [--console-base-url=CONSOLE_BASE_URL]
        [--direct-access-ports=[DIRECT_ACCESS_PORTS,...]] [--domain=DOMAIN]
        [--enable-http2] [--enable-private-endpoint]
        [--endpoint-mode=ENDPOINT_MODE] [--labels=[KEY=VALUE,...]]
        [--network=NETWORK] [--subnetwork=SUBNETWORK] [--tags=[KEY=VALUE,...]]
        [--workstation-authorization-url=WORKSTATION_AUTHORIZATION_URL]
        [--workstation-launch-url=WORKSTATION_LAUNCH_URL]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta workstations clusters delete

```text
NAME
    gcloud beta workstations clusters delete - delete a workstation cluster

SYNOPSIS
    gcloud beta workstations clusters delete (CLUSTER : --region=REGION)
        [--async] [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta workstations clusters describe

```text
NAME
    gcloud beta workstations clusters describe - describe a cluster

SYNOPSIS
    gcloud beta workstations clusters describe (CLUSTER : --region=REGION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta workstations clusters list

```text
NAME
    gcloud beta workstations clusters list - list workstation clusters

SYNOPSIS
    gcloud beta workstations clusters list [--endpoint-mode=ENDPOINT_MODE]
        [--region=REGION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta workstations clusters update

```text
NAME
    gcloud beta workstations clusters update - update a workstation cluster

SYNOPSIS
    gcloud beta workstations clusters update (CLUSTER : --region=REGION)
        [--async] [--console-base-url=CONSOLE_BASE_URL]
        [--direct-access-ports=[DIRECT_ACCESS_PORTS,...]]
        [--display-name=DISPLAY_NAME] [--enable-http2]
        [--endpoint-mode=ENDPOINT_MODE] [--update-labels=[KEY=VALUE,...]]
        [--workstation-authorization-url=WORKSTATION_AUTHORIZATION_URL]
        [--workstation-launch-url=WORKSTATION_LAUNCH_URL]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha workstations clusters create

```text
NAME
    gcloud alpha workstations clusters create - create a workstation cluster

SYNOPSIS
    gcloud alpha workstations clusters create (CLUSTER : --region=REGION)
        [--async] [--console-base-url=CONSOLE_BASE_URL]
        [--direct-access-ports=[DIRECT_ACCESS_PORTS,...]] [--domain=DOMAIN]
        [--enable-http2] [--enable-private-endpoint]
        [--endpoint-mode=ENDPOINT_MODE] [--labels=[KEY=VALUE,...]]
        [--network=NETWORK] [--subnetwork=SUBNETWORK] [--tags=[KEY=VALUE,...]]
        [--workstation-authorization-url=WORKSTATION_AUTHORIZATION_URL]
        [--workstation-launch-url=WORKSTATION_LAUNCH_URL]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha workstations clusters delete

```text
NAME
    gcloud alpha workstations clusters delete - delete a workstation cluster

SYNOPSIS
    gcloud alpha workstations clusters delete (CLUSTER : --region=REGION)
        [--async] [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha workstations clusters describe

```text
NAME
    gcloud alpha workstations clusters describe - describe a cluster

SYNOPSIS
    gcloud alpha workstations clusters describe (CLUSTER : --region=REGION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha workstations clusters list

```text
NAME
    gcloud alpha workstations clusters list - list workstation clusters

SYNOPSIS
    gcloud alpha workstations clusters list [--endpoint-mode=ENDPOINT_MODE]
        [--region=REGION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha workstations clusters update

```text
NAME
    gcloud alpha workstations clusters update - update a workstation cluster

SYNOPSIS
    gcloud alpha workstations clusters update (CLUSTER : --region=REGION)
        [--async] [--console-base-url=CONSOLE_BASE_URL]
        [--direct-access-ports=[DIRECT_ACCESS_PORTS,...]]
        [--display-name=DISPLAY_NAME] [--enable-http2]
        [--endpoint-mode=ENDPOINT_MODE] [--update-labels=[KEY=VALUE,...]]
        [--workstation-authorization-url=WORKSTATION_AUTHORIZATION_URL]
        [--workstation-launch-url=WORKSTATION_LAUNCH_URL]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud workstations clusters create` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud workstations clusters create` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the region of the cluster. |
| `gcloud workstations clusters create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud workstations clusters create` | `--console-base-url=CONSOLE_BASE_URL` | FLAGS | Cloud Console Base URL to be used for workstations in this cluster. |
| `gcloud workstations clusters create` | `--domain=DOMAIN` | FLAGS | Domain used by Workstations for HTTP ingress. |
| `gcloud workstations clusters create` | `--enable-http2` | FLAGS | Whether HTTP/2 is enabled for the workstation cluster. |
| `gcloud workstations clusters create` | `--enable-private-endpoint` | FLAGS | Default is false. |
| `gcloud workstations clusters create` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud workstations clusters create` | `--labels=[KEY=VALUE,...]` | FLAGS | Labels that are applied to the cluster and propagated to the underlying Compute Engine resources. |
| `gcloud workstations clusters create` | `--network=NETWORK` | FLAGS | Fully specified network path for instances created in this cluster. |
| `gcloud workstations clusters create` | `--subnetwork=SUBNETWORK` | FLAGS | Fully specified subnetwork path for instances created in this cluster. |
| `gcloud workstations clusters create` | `--tags=[KEY=VALUE,...]` | FLAGS | Resource manager tags to be bound to this cluster. |
| `gcloud workstations clusters create` | `--workstation-authorization-url=WORKSTATION_AUTHORIZATION_URL` | FLAGS | The redirect URL for unauthorized requests. |
| `gcloud workstations clusters create` | `--workstation-launch-url=WORKSTATION_LAUNCH_URL` | FLAGS | The launch URL for workstations. |
| `gcloud workstations clusters delete` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud workstations clusters delete` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the region of the cluster. |
| `gcloud workstations clusters delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud workstations clusters delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud workstations clusters describe` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud workstations clusters describe` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the region of the cluster. |
| `gcloud workstations clusters describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud workstations clusters list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud workstations clusters list` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud workstations clusters list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud workstations clusters list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud workstations clusters list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud workstations clusters list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud workstations clusters update` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud workstations clusters update` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the region of the cluster. |
| `gcloud workstations clusters update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud workstations clusters update` | `--console-base-url=CONSOLE_BASE_URL` | FLAGS | Cloud Console Base URL to be used for workstations in this cluster. |
| `gcloud workstations clusters update` | `--display-name=DISPLAY_NAME` | FLAGS | Human-readable name for this workstation cluster. |
| `gcloud workstations clusters update` | `--enable-http2` | FLAGS | Enable or disable HTTP/2 for the workstation cluster. |
| `gcloud workstations clusters update` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud workstations clusters update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud workstations clusters update` | `--workstation-authorization-url=WORKSTATION_AUTHORIZATION_URL` | FLAGS | The redirect URL for unauthorized requests. |
| `gcloud workstations clusters update` | `--workstation-launch-url=WORKSTATION_LAUNCH_URL` | FLAGS | The launch URL for workstations. |
| `gcloud workstations clusters update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud workstations clusters update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CLUSTER_ID`), also in their descriptions. Examples that omit the `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION`.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud workstations clusters update` (added: `CLUSTER_ID --region=REGION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--region` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/workstations/clusters (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
