---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-services/service-lb-policies
---

# gcloud network-services service-lb-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-services service-lb-policies create

```text
NAME
    gcloud network-services service-lb-policies create - create a service LB
        policy

SYNOPSIS
    gcloud network-services service-lb-policies create
        (SERVICE_LB_POLICY : --location=LOCATION) [--async]
        [--auto-capacity-drain] [--description=DESCRIPTION]
        [--failover-health-threshold=FAILOVER_HEALTH_THRESHOLD]
        [--isolation-config-granularity=ISOLATION_CONFIG_GRANULARITY;
          default="unspecified"]
        [--isolation-config-mode=ISOLATION_CONFIG_MODE; default="unspecified"]
        [--load-balancing-algorithm=LOAD_BALANCING_ALGORITHM;
          default="waterfall-by-region"] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new service LB policy with the given name.

EXAMPLES
    Create a service LB policy with the name 'my-service-lb-policy', load
    balancing algorithm 'waterfall-by-region', and location 'global'.

        $ gcloud network-services service-lb-policies create \
            my-service-lb-policy \
            --load-balancing-algorithm=waterfall-by-region \
            --location="global"

POSITIONAL ARGUMENTS
     Service lb policy resource - Name of the service LB policy to be created.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument service_lb_policy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_LB_POLICY
          ID of the service lb policy or fully qualified identifier for the
          service lb policy.

          To set the service_lb_policy attribute:
          + provide the argument service_lb_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument service_lb_policy on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --auto-capacity-drain
        If specified, an unhealthy MIG/NEG will be removed from Global load
        balancing and traffic routing for the service. A MIG/NEG is considered
        to be unhealthy if less than 25% of the instance/endpoints in the
        MIG/NEG are healthy. autoCapacityDrain will never drain more than 50%
        of the configured MIGs/NEGs of a Backend Service.

     --description=DESCRIPTION
        The description for the service LB policy.

     --failover-health-threshold=FAILOVER_HEALTH_THRESHOLD
        The percentage threshold that a load balancer will begin to send
        traffic to failover backends. If the percentage of endpoints in a
        MIG/NEG is smaller than this value, traffic would be sent to failover
        backends if possible. This field should be set to a value between 1 and
        99. The default value is 50 for Proxyless service mesh, and 70 for
        others.

     --isolation-config-granularity=ISOLATION_CONFIG_GRANULARITY; default="unspecified"
        The granularity of the isolation. ISOLATION_CONFIG_GRANULARITY must be
        one of:

         region
            Traffic for this service will be isolated at the nearest cloud
            region.

         unspecified
            No isolation is configured for the backend service. Traffic can
            overflow based on the load balancing algorithm.

     --isolation-config-mode=ISOLATION_CONFIG_MODE; default="unspecified"
        The granularity of the isolation. ISOLATION_CONFIG_MODE must be one of:

         nearest
            Traffic will be sent to the nearest location.

         strict
            Traffic will fail if no serving backends are available in the same
            region as the load balancer.

         unspecified
            No isolation mode is configured for the backend service.

     --load-balancing-algorithm=LOAD_BALANCING_ALGORITHM; default="waterfall-by-region"
        The global load balancing algorithm to be used.
        LOAD_BALANCING_ALGORITHM must be one of:

         spray-to-region
            Spread the traffic from each client to all the MIGs/NEGs in a
            region.

         spray-to-world
            Balance traffic across all backends across the world proportionally
            based on capacity.

         waterfall-by-region
            Direct traffic to the nearest region with endpoints and capacity
            before spilling over to other regions.

         waterfall-by-zone
            Attempt to keep traffic in a single zone closest to the client,
            before spilling over to other zones.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-services service-lb-policies create

        $ gcloud beta network-services service-lb-policies create
```

### gcloud network-services service-lb-policies delete

```text
NAME
    gcloud network-services service-lb-policies delete - delete service LB
        policy

SYNOPSIS
    gcloud network-services service-lb-policies delete
        (SERVICE_LB_POLICY : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete the specified service LB policy.

EXAMPLES
    To delete a service LB policy named my-service-lb-policy, run:

        $ gcloud network-services service-lb-policies delete \
            my-service-lb-policy --location=global

POSITIONAL ARGUMENTS
     Service lb policy resource - Name of the service LB policy you want to
     delete. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument service_lb_policy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_LB_POLICY
          ID of the service lb policy or fully qualified identifier for the
          service lb policy.

          To set the service_lb_policy attribute:
          + provide the argument service_lb_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument service_lb_policy on the command line with a
            fully specified name;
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
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-services service-lb-policies delete

        $ gcloud beta network-services service-lb-policies delete
```

### gcloud network-services service-lb-policies describe

```text
NAME
    gcloud network-services service-lb-policies describe - describe a service
        LB policy

SYNOPSIS
    gcloud network-services service-lb-policies describe
        (SERVICE_LB_POLICY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details of a service LB policy.

EXAMPLES
    Show details about a service LB policy named 'my-service-lb-policy'.

        $ gcloud network-services service-lb-policies describe \
            my-service-lb-policy --location=global

POSITIONAL ARGUMENTS
     Service lb policy resource - Name of the service LB policy to be
     described. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument service_lb_policy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_LB_POLICY
          ID of the service lb policy or fully qualified identifier for the
          service lb policy.

          To set the service_lb_policy attribute:
          + provide the argument service_lb_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument service_lb_policy on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-services service-lb-policies describe

        $ gcloud beta network-services service-lb-policies describe
```

### gcloud network-services service-lb-policies export

```text
NAME
    gcloud network-services service-lb-policies export - export service LB
        policy

SYNOPSIS
    gcloud network-services service-lb-policies export
        (SERVICE_LB_POLICY : --location=LOCATION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Export a service LB policy.

EXAMPLES
    To export a service LB policy named my-service-lb-policy to a YAML file,
    run:

        $ gcloud network-services service-lb-policies export \
            my-service-lb-policy --destination=my-service-lb-policy.yaml \
            --location=global

POSITIONAL ARGUMENTS
     Service lb policy resource - Name of the service LB policy to export. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument service_lb_policy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_LB_POLICY
          ID of the service lb policy or fully qualified identifier for the
          service lb policy.

          To set the service_lb_policy attribute:
          + provide the argument service_lb_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument service_lb_policy on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --destination=DESTINATION
        Path to a YAML file where the configuration will be exported. The
        exported data will not contain any output-only fields. Alternatively,
        you may omit this flag to write to standard output. For a schema
        describing the export/import format, see
        $CLOUDSDKROOT/lib/googlecloudsdk/schemas/...

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-services service-lb-policies export

        $ gcloud beta network-services service-lb-policies export
```

### gcloud network-services service-lb-policies import

```text
NAME
    gcloud network-services service-lb-policies import - import service LB
        policy

SYNOPSIS
    gcloud network-services service-lb-policies import
        (SERVICE_LB_POLICY : --location=LOCATION) [--async] [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Import a service LB policy.

EXAMPLES
    To import a service LB policy named my-service-lb-policy from a YAML file,
    run:

        $ gcloud network-services service-lb-policies import \
            my-service-lb-policy --source=my-service-lb-policy.yaml \
            --location=global

POSITIONAL ARGUMENTS
     Service lb policy resource - Name of the service LB policy to import. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument service_lb_policy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_LB_POLICY
          ID of the service lb policy or fully qualified identifier for the
          service lb policy.

          To set the service_lb_policy attribute:
          + provide the argument service_lb_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument service_lb_policy on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --source=SOURCE
        Path to a YAML file containing the configuration export data. The YAML
        file must not contain any output-only fields. Alternatively, you may
        omit this flag to read from standard input. For a schema describing the
        export/import format, see: $CLOUDSDKROOT/lib/googlecloudsdk/schemas/...

        $CLOUDSDKROOT is can be obtained with the following command:

            $ gcloud info --format='value(installation.sdk_root)'

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-services service-lb-policies import

        $ gcloud beta network-services service-lb-policies import
```

### gcloud network-services service-lb-policies list

```text
NAME
    gcloud network-services service-lb-policies list - list ServiceLbPolicies

SYNOPSIS
    gcloud network-services service-lb-policies list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all ServiceLbPolicies in the specified location of the current
    project.

EXAMPLES
    To list service lb policies in the current project, run:

        $ gcloud network-services service-lb-policies list --location=global

REQUIRED FLAGS
     Location resource - The project of the service LB policies to display.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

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

API REFERENCE
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-services service-lb-policies list

        $ gcloud beta network-services service-lb-policies list
```

### gcloud network-services service-lb-policies update

```text
NAME
    gcloud network-services service-lb-policies update - update a service LB
        policy

SYNOPSIS
    gcloud network-services service-lb-policies update
        (SERVICE_LB_POLICY : --location=LOCATION) [--async]
        [--auto-capacity-drain] [--description=DESCRIPTION]
        [--failover-health-threshold=FAILOVER_HEALTH_THRESHOLD]
        [--isolation-config-granularity=ISOLATION_CONFIG_GRANULARITY;
          default="unspecified"]
        [--isolation-config-mode=ISOLATION_CONFIG_MODE; default="unspecified"]
        [--load-balancing-algorithm=LOAD_BALANCING_ALGORITHM;
          default="waterfall-by-region"] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the detail of a service LB Policy.

EXAMPLES
    Update load-balancing-algorithm of a service LB policy named
    my-service-lb-policy:

        $ gcloud network-services service-lb-policies update \
            my-service-lb-policy \
            --load-balancing-algorithm=waterfall-by-zone

POSITIONAL ARGUMENTS
     Service lb policy resource - Name of the service LB policy to be updated.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument service_lb_policy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE_LB_POLICY
          ID of the service lb policy or fully qualified identifier for the
          service lb policy.

          To set the service_lb_policy attribute:
          + provide the argument service_lb_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument service_lb_policy on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --auto-capacity-drain
        If specified, an unhealthy MIG/NEG will be removed from Global load
        balancing and traffic routing for the service. A MIG/NEG is considered
        to be unhealthy if less than 25% of the instance/endpoints in the
        MIG/NEG are healthy. autoCapacityDrain will never drain more than 50%
        of the configured MIGs/NEGs of a Backend Service.

     --description=DESCRIPTION
        The description for the service LB policy.

     --failover-health-threshold=FAILOVER_HEALTH_THRESHOLD
        The percentage threshold that a load balancer will begin to send
        traffic to failover backends. If the percentage of endpoints in a
        MIG/NEG is smaller than this value, traffic would be sent to failover
        backends if possible. This field should be set to a value between 1 and
        99. The default value is 50 for Proxyless service mesh, and 70 for
        others.

     --isolation-config-granularity=ISOLATION_CONFIG_GRANULARITY; default="unspecified"
        The granularity of the isolation. ISOLATION_CONFIG_GRANULARITY must be
        one of:

         region
            Traffic for this service will be isolated at the nearest cloud
            region.

         unspecified
            No isolation is configured for the backend service. Traffic can
            overflow based on the load balancing algorithm.

     --isolation-config-mode=ISOLATION_CONFIG_MODE; default="unspecified"
        The granularity of the isolation. ISOLATION_CONFIG_MODE must be one of:

         nearest
            Traffic will be sent to the nearest location.

         strict
            Traffic will fail if no serving backends are available in the same
            region as the load balancer.

         unspecified
            No isolation mode is configured for the backend service.

     --load-balancing-algorithm=LOAD_BALANCING_ALGORITHM; default="waterfall-by-region"
        The global load balancing algorithm to be used.
        LOAD_BALANCING_ALGORITHM must be one of:

         spray-to-region
            Spread the traffic from each client to all the MIGs/NEGs in a
            region.

         spray-to-world
            Balance traffic across all backends across the world proportionally
            based on capacity.

         waterfall-by-region
            Direct traffic to the nearest region with endpoints and capacity
            before spilling over to other regions.

         waterfall-by-zone
            Attempt to keep traffic in a single zone closest to the client,
            before spilling over to other zones.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkservices/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-services service-lb-policies update

        $ gcloud beta network-services service-lb-policies update
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud network-services service-lb-policies update SERVICE_LB_POLICY_ID \
    --location=global \
    --load-balancing-algorithm=waterfall-by-zone
```

### gcloud beta network-services service-lb-policies create

```text
NAME
    gcloud beta network-services service-lb-policies create - create a service
        LB policy

SYNOPSIS
    gcloud beta network-services service-lb-policies create
        (SERVICE_LB_POLICY : --location=LOCATION) [--async]
        [--auto-capacity-drain] [--description=DESCRIPTION]
        [--failover-health-threshold=FAILOVER_HEALTH_THRESHOLD]
        [--isolation-config-granularity=ISOLATION_CONFIG_GRANULARITY;
          default="unspecified"]
        [--isolation-config-mode=ISOLATION_CONFIG_MODE; default="unspecified"]
        [--load-balancing-algorithm=LOAD_BALANCING_ALGORITHM;
          default="waterfall-by-region"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services service-lb-policies delete

```text
NAME
    gcloud beta network-services service-lb-policies delete - delete service LB
        policy

SYNOPSIS
    gcloud beta network-services service-lb-policies delete
        (SERVICE_LB_POLICY : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services service-lb-policies describe

```text
NAME
    gcloud beta network-services service-lb-policies describe - describe a
        service LB policy

SYNOPSIS
    gcloud beta network-services service-lb-policies describe
        (SERVICE_LB_POLICY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services service-lb-policies export

```text
NAME
    gcloud beta network-services service-lb-policies export - export service LB
        policy

SYNOPSIS
    gcloud beta network-services service-lb-policies export
        (SERVICE_LB_POLICY : --location=LOCATION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services service-lb-policies import

```text
NAME
    gcloud beta network-services service-lb-policies import - import service LB
        policy

SYNOPSIS
    gcloud beta network-services service-lb-policies import
        (SERVICE_LB_POLICY : --location=LOCATION) [--async] [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services service-lb-policies list

```text
NAME
    gcloud beta network-services service-lb-policies list - list
        ServiceLbPolicies

SYNOPSIS
    gcloud beta network-services service-lb-policies list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-services service-lb-policies update

```text
NAME
    gcloud beta network-services service-lb-policies update - update a service
        LB policy

SYNOPSIS
    gcloud beta network-services service-lb-policies update
        (SERVICE_LB_POLICY : --location=LOCATION) [--async]
        [--auto-capacity-drain] [--description=DESCRIPTION]
        [--failover-health-threshold=FAILOVER_HEALTH_THRESHOLD]
        [--isolation-config-granularity=ISOLATION_CONFIG_GRANULARITY;
          default="unspecified"]
        [--isolation-config-mode=ISOLATION_CONFIG_MODE; default="unspecified"]
        [--load-balancing-algorithm=LOAD_BALANCING_ALGORITHM;
          default="waterfall-by-region"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services service-lb-policies create

```text
NAME
    gcloud alpha network-services service-lb-policies create - create a service
        LB policy

SYNOPSIS
    gcloud alpha network-services service-lb-policies create
        (SERVICE_LB_POLICY : --location=LOCATION) [--async]
        [--auto-capacity-drain] [--description=DESCRIPTION]
        [--failover-health-threshold=FAILOVER_HEALTH_THRESHOLD]
        [--isolation-config-granularity=ISOLATION_CONFIG_GRANULARITY;
          default="unspecified"]
        [--isolation-config-mode=ISOLATION_CONFIG_MODE; default="unspecified"]
        [--load-balancing-algorithm=LOAD_BALANCING_ALGORITHM;
          default="waterfall-by-region"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services service-lb-policies delete

```text
NAME
    gcloud alpha network-services service-lb-policies delete - delete service
        LB policy

SYNOPSIS
    gcloud alpha network-services service-lb-policies delete
        (SERVICE_LB_POLICY : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services service-lb-policies describe

```text
NAME
    gcloud alpha network-services service-lb-policies describe - describe a
        service LB policy

SYNOPSIS
    gcloud alpha network-services service-lb-policies describe
        (SERVICE_LB_POLICY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services service-lb-policies export

```text
NAME
    gcloud alpha network-services service-lb-policies export - export service
        LB policy

SYNOPSIS
    gcloud alpha network-services service-lb-policies export
        (SERVICE_LB_POLICY : --location=LOCATION) [--destination=DESTINATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services service-lb-policies import

```text
NAME
    gcloud alpha network-services service-lb-policies import - import service
        LB policy

SYNOPSIS
    gcloud alpha network-services service-lb-policies import
        (SERVICE_LB_POLICY : --location=LOCATION) [--async] [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services service-lb-policies list

```text
NAME
    gcloud alpha network-services service-lb-policies list - list
        ServiceLbPolicies

SYNOPSIS
    gcloud alpha network-services service-lb-policies list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-services service-lb-policies update

```text
NAME
    gcloud alpha network-services service-lb-policies update - update a service
        LB policy

SYNOPSIS
    gcloud alpha network-services service-lb-policies update
        (SERVICE_LB_POLICY : --location=LOCATION) [--async]
        [--auto-capacity-drain] [--description=DESCRIPTION]
        [--failover-health-threshold=FAILOVER_HEALTH_THRESHOLD]
        [--isolation-config-granularity=ISOLATION_CONFIG_GRANULARITY;
          default="unspecified"]
        [--isolation-config-mode=ISOLATION_CONFIG_MODE; default="unspecified"]
        [--load-balancing-algorithm=LOAD_BALANCING_ALGORITHM;
          default="waterfall-by-region"] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-services service-lb-policies create` | `SERVICE_LB_POLICY` | POSITIONAL ARGUMENTS | ID of the service lb policy or fully qualified identifier for the service lb policy. |
| `gcloud network-services service-lb-policies create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services service-lb-policies create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-services service-lb-policies create` | `--auto-capacity-drain` | FLAGS | If specified, an unhealthy MIG/NEG will be removed from Global load balancing and traffic routing for the service. |
| `gcloud network-services service-lb-policies create` | `--description=DESCRIPTION` | FLAGS | The description for the service LB policy. |
| `gcloud network-services service-lb-policies create` | `--failover-health-threshold=FAILOVER_HEALTH_THRESHOLD` | FLAGS | The percentage threshold that a load balancer will begin to send traffic to failover backends. |
| `gcloud network-services service-lb-policies create` | `--isolation-config-granularity=ISOLATION_CONFIG_GRANULARITY` | FLAGS | The granularity of the isolation. Default: "unspecified". |
| `gcloud network-services service-lb-policies create` | `--isolation-config-mode=ISOLATION_CONFIG_MODE` | FLAGS | The granularity of the isolation. Default: "unspecified". |
| `gcloud network-services service-lb-policies create` | `--load-balancing-algorithm=LOAD_BALANCING_ALGORITHM` | FLAGS | The global load balancing algorithm to be used. Default: "waterfall-by-region". |
| `gcloud network-services service-lb-policies delete` | `SERVICE_LB_POLICY` | POSITIONAL ARGUMENTS | ID of the service lb policy or fully qualified identifier for the service lb policy. |
| `gcloud network-services service-lb-policies delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services service-lb-policies delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-services service-lb-policies describe` | `SERVICE_LB_POLICY` | POSITIONAL ARGUMENTS | ID of the service lb policy or fully qualified identifier for the service lb policy. |
| `gcloud network-services service-lb-policies describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services service-lb-policies export` | `SERVICE_LB_POLICY` | POSITIONAL ARGUMENTS | ID of the service lb policy or fully qualified identifier for the service lb policy. |
| `gcloud network-services service-lb-policies export` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services service-lb-policies export` | `--destination=DESTINATION` | FLAGS | Path to a YAML file where the configuration will be exported. |
| `gcloud network-services service-lb-policies import` | `SERVICE_LB_POLICY` | POSITIONAL ARGUMENTS | ID of the service lb policy or fully qualified identifier for the service lb policy. |
| `gcloud network-services service-lb-policies import` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services service-lb-policies import` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-services service-lb-policies import` | `--source=SOURCE` | FLAGS | Path to a YAML file containing the configuration export data. |
| `gcloud network-services service-lb-policies list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud network-services service-lb-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-services service-lb-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-services service-lb-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-services service-lb-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-services service-lb-policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud network-services service-lb-policies update` | `SERVICE_LB_POLICY` | POSITIONAL ARGUMENTS | ID of the service lb policy or fully qualified identifier for the service lb policy. |
| `gcloud network-services service-lb-policies update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-services service-lb-policies update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-services service-lb-policies update` | `--auto-capacity-drain` | FLAGS | If specified, an unhealthy MIG/NEG will be removed from Global load balancing and traffic routing for the service. |
| `gcloud network-services service-lb-policies update` | `--description=DESCRIPTION` | FLAGS | The description for the service LB policy. |
| `gcloud network-services service-lb-policies update` | `--failover-health-threshold=FAILOVER_HEALTH_THRESHOLD` | FLAGS | The percentage threshold that a load balancer will begin to send traffic to failover backends. |
| `gcloud network-services service-lb-policies update` | `--isolation-config-granularity=ISOLATION_CONFIG_GRANULARITY` | FLAGS | The granularity of the isolation. Default: "unspecified". |
| `gcloud network-services service-lb-policies update` | `--isolation-config-mode=ISOLATION_CONFIG_MODE` | FLAGS | The granularity of the isolation. Default: "unspecified". |
| `gcloud network-services service-lb-policies update` | `--load-balancing-algorithm=LOAD_BALANCING_ALGORITHM` | FLAGS | The global load balancing algorithm to be used. Default: "waterfall-by-region". |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SERVICE_LB_POLICY_ID`) in the runnable form only (the `update` example); the help text above keeps the names of the official examples verbatim. Replace them with your values.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above is verbatim): the `update` example omits `--location`, which the SYNOPSIS requires for the resource (no property sets it); gcloud 593.0.0 fails with "Failed to find attribute [location]" without it, so the runnable form adds `--location=global`, the location of the other examples on this page.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-services/service-lb-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
