---
source: https://docs.cloud.google.com/sdk/gcloud/reference/managed-kafka/connectors
---

# gcloud managed-kafka connectors

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud managed-kafka connectors create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the example sentences and commands are separated onto their own lines (the alternatives are separated by a line `OR`, and no prose stays on a command line); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud managed-kafka connectors create - create a Managed Service for
        Apache Kafka connector

SYNOPSIS
    gcloud managed-kafka connectors create
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        (--config-file=JSON|YAML|FILE | --configs=[KEY=VALUE,...])
        [--task-retry-disabled]
        [--task-restart-max-backoff=TASK_RESTART_MAX_BACKOFF
          --task-restart-min-backoff=TASK_RESTART_MIN_BACKOFF]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Managed Service for Apache Kafka connector.

EXAMPLES
    To create a connector, run the following:

        $ gcloud managed-kafka connectors create myconnector \
            --location=us-central1 --connect-cluster=mycluster \
            --configs=connector.class="com.google.pubsub.kafka.source.CloudPubSubSourceConnector",cps.subscription="my-subscription",... \
            [--task-restart-min-backoff=60s] \
            [--task-restart-max-backoff=30m] [--task-retry-disabled=true] \
            --project=PROJECT_ID

    OR

        $ gcloud managed-kafka connectors create myconnector \
            --location=us-central1 --connect-cluster=mycluster \
            --config-file=my-config-file.yaml \
            [--task-restart-min-backoff=60s] \
            [--task-restart-max-backoff=30m] [--task-retry-disabled=true] \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Connector resource - Identifies the connector for which the command runs.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument connector on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONNECTOR
          ID of the connector or fully qualified identifier for the connector.

          To set the connector attribute:
          + provide the argument connector on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --connect-cluster=CONNECT_CLUSTER
          The connect cluster name.

          To set the connect-cluster attribute:
          + provide the argument connector on the command line with a fully
            specified name;
          + provide the argument --connect-cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument connector on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --config-file=JSON|YAML|FILE
          The path to the JSON or YAML file containing the configuration that
          are overridden from the connector defaults. This also supports inline
          JSON or YAML. Sets config_file value.

          Input Example:

              --config-file=string

          File Example:

              --config-file=path_to_file.(yaml|json)

       --configs=[KEY=VALUE,...]
          Configuration for the connector that are overridden from the
          connector defaults. The key of the map is a Kafka topic property
          name, for example: cleanup.policy=compact,compression.type=producer.

OPTIONAL FLAGS
     --task-retry-disabled
        Disable default task retry policy.

     --task-restart-max-backoff=TASK_RESTART_MAX_BACKOFF
        The maximum amount of time to wait before retrying a failed task in
        seconds. This sets an upper bound for the backoff delay. The default
        value is 1800s (30 minutes). See $ gcloud topic datetimes for
        information on duration formats.

     --task-restart-min-backoff=TASK_RESTART_MIN_BACKOFF
        The minimum amount of time to wait before retrying a failed task in
        seconds. This sets a lower bound for the backoff delay. The default
        value is 60s. See $ gcloud topic datetimes for information on duration
        formats.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the managedkafka/v1 API. The full documentation for this
    API can be found at:
    https://cloud.google.com/managed-service-for-apache-kafka/docs

NOTES
    These variants are also available:

        $ gcloud alpha managed-kafka connectors create

        $ gcloud beta managed-kafka connectors create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud managed-kafka connectors create myconnector \
    --location=us-central1 \
    --connect-cluster=mycluster \
    --configs=connector.class="com.google.pubsub.kafka.source.CloudPubSubSourceConnector",cps.subscription="my-subscription" \
    --task-restart-min-backoff=60s \
    --task-restart-max-backoff=30m \
    --task-retry-disabled \
    --project=PROJECT_ID

gcloud managed-kafka connectors create myconnector \
    --location=us-central1 \
    --connect-cluster=mycluster \
    --config-file=my-config-file.yaml \
    --task-restart-min-backoff=60s \
    --task-restart-max-backoff=30m \
    --task-retry-disabled \
    --project=PROJECT_ID
```

### gcloud managed-kafka connectors delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud managed-kafka connectors delete - delete a Managed Service for
        Apache Kafka connector

SYNOPSIS
    gcloud managed-kafka connectors delete
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Managed Service for Apache Kafka connector.

EXAMPLES
    To delete a connector named myconnector located in us-central1, run the
    following:

        $ gcloud managed-kafka connectors delete myconnector \
            --location=us-central1 --connect-cluster=mycluster \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Connector resource - Identifies the cluster for deletion. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument connector on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONNECTOR
          ID of the connector or fully qualified identifier for the connector.

          To set the connector attribute:
          + provide the argument connector on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --connect-cluster=CONNECT_CLUSTER
          The connect cluster name.

          To set the connect-cluster attribute:
          + provide the argument connector on the command line with a fully
            specified name;
          + provide the argument --connect-cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument connector on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the managedkafka/v1 API. The full documentation for this
    API can be found at:
    https://cloud.google.com/managed-service-for-apache-kafka/docs

NOTES
    These variants are also available:

        $ gcloud alpha managed-kafka connectors delete

        $ gcloud beta managed-kafka connectors delete
```

### gcloud managed-kafka connectors describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud managed-kafka connectors describe - describe a Managed Service for
        Apache Kafka connector

SYNOPSIS
    gcloud managed-kafka connectors describe
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Managed Service for Apache Kafka connector.

EXAMPLES
    To describe a connector named myconnector located in us-central1, run the
    following:

        $ gcloud managed-kafka connectors describe myconnector \
            --location=us-central1 --connect-cluster=mycluster \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Connector resource - Identifies the connector for details to be displayed.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument connector on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONNECTOR
          ID of the connector or fully qualified identifier for the connector.

          To set the connector attribute:
          + provide the argument connector on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --connect-cluster=CONNECT_CLUSTER
          The connect cluster name.

          To set the connect-cluster attribute:
          + provide the argument connector on the command line with a fully
            specified name;
          + provide the argument --connect-cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument connector on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the managedkafka/v1 API. The full documentation for this
    API can be found at:
    https://cloud.google.com/managed-service-for-apache-kafka/docs

NOTES
    These variants are also available:

        $ gcloud alpha managed-kafka connectors describe

        $ gcloud beta managed-kafka connectors describe
```

### gcloud managed-kafka connectors list

```text
NAME
    gcloud managed-kafka connectors list - list all Managed Service for Apache
        Kafka connectors for a given connect cluster

SYNOPSIS
    gcloud managed-kafka connectors list
        (CONNECT_CLUSTER : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Managed Service for Apache Kafka connectors for a given connect
    cluster. To specify the maximum number of connectors to list, use the
    --limit flag.

EXAMPLES
    To list all Managed Service for Apache Kafka connectors belonging to the
    "mycluster" connect cluster in us-central1, run the following:

        $ gcloud managed-kafka connectors list mycluster \
            --location=us-central1

POSITIONAL ARGUMENTS
     Connect cluster resource - Identifies the cluster which contains all the
     connectors to be listed. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument connect_cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONNECT_CLUSTER
          ID of the connect_cluster or fully qualified identifier for the
          connect_cluster.

          To set the connect_cluster attribute:
          + provide the argument connect_cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument connect_cluster on the command line with a
            fully specified name;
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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the managedkafka/v1 API. The full documentation for this
    API can be found at:
    https://cloud.google.com/managed-service-for-apache-kafka/docs

NOTES
    These variants are also available:

        $ gcloud alpha managed-kafka connectors list

        $ gcloud beta managed-kafka connectors list
```

### gcloud managed-kafka connectors pause

Adapted (not in the official docs): in this help text, the `pause` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud managed-kafka connectors pause - pauses operation of a Managed
        Service for Apache Kafka connector

SYNOPSIS
    gcloud managed-kafka connectors pause
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Pauses operation of a Managed Service for Apache Kafka connector.

EXAMPLES
    To pause a connector named myconnector located in us-central1, run the
    following:

        $ gcloud managed-kafka connectors pause myconnector \
            --location=us-central1 --connect-cluster=mycluster \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Connector resource - Identifies the connector to pause. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument connector on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONNECTOR
          ID of the connector or fully qualified identifier for the connector.

          To set the connector attribute:
          + provide the argument connector on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --connect-cluster=CONNECT_CLUSTER
          The connect cluster name.

          To set the connect-cluster attribute:
          + provide the argument connector on the command line with a fully
            specified name;
          + provide the argument --connect-cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument connector on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the managedkafka/v1 API. The full documentation for this
    API can be found at:
    https://cloud.google.com/managed-service-for-apache-kafka/docs

NOTES
    These variants are also available:

        $ gcloud alpha managed-kafka connectors pause

        $ gcloud beta managed-kafka connectors pause
```

### gcloud managed-kafka connectors restart

Adapted (not in the official docs): in this help text, the `restart` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud managed-kafka connectors restart - restarts a Managed Service for
        Apache Kafka connector

SYNOPSIS
    gcloud managed-kafka connectors restart
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Restarts a Managed Service for Apache Kafka connector.

EXAMPLES
    To restart a connector named myconnector located in us-central1, run the
    following:

        $ gcloud managed-kafka connectors restart myconnector \
            --location=us-central1 --connect-cluster=mycluster \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Connector resource - Identifies the connector to restart. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument connector on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONNECTOR
          ID of the connector or fully qualified identifier for the connector.

          To set the connector attribute:
          + provide the argument connector on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --connect-cluster=CONNECT_CLUSTER
          The connect cluster name.

          To set the connect-cluster attribute:
          + provide the argument connector on the command line with a fully
            specified name;
          + provide the argument --connect-cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument connector on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the managedkafka/v1 API. The full documentation for this
    API can be found at:
    https://cloud.google.com/managed-service-for-apache-kafka/docs

NOTES
    These variants are also available:

        $ gcloud alpha managed-kafka connectors restart

        $ gcloud beta managed-kafka connectors restart
```

### gcloud managed-kafka connectors resume

Adapted (not in the official docs): in this help text, the `resume` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud managed-kafka connectors resume - resumes operation of a stopped
        Managed Service for Apache Kafka connector

SYNOPSIS
    gcloud managed-kafka connectors resume
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Resumes operation of a stopped Managed Service for Apache Kafka connector.

EXAMPLES
    To resume a connector named myconnector located in us-central1, run the
    following:

        $ gcloud managed-kafka connectors resume myconnector \
            --location=us-central1 --connect-cluster=mycluster \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Connector resource - Identifies the connector to resume. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument connector on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONNECTOR
          ID of the connector or fully qualified identifier for the connector.

          To set the connector attribute:
          + provide the argument connector on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --connect-cluster=CONNECT_CLUSTER
          The connect cluster name.

          To set the connect-cluster attribute:
          + provide the argument connector on the command line with a fully
            specified name;
          + provide the argument --connect-cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument connector on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the managedkafka/v1 API. The full documentation for this
    API can be found at:
    https://cloud.google.com/managed-service-for-apache-kafka/docs

NOTES
    These variants are also available:

        $ gcloud alpha managed-kafka connectors resume

        $ gcloud beta managed-kafka connectors resume
```

### gcloud managed-kafka connectors stop

Adapted (not in the official docs): in this help text, the `stop` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud managed-kafka connectors stop - stops operation of a Managed Service
        for Apache Kafka connector

SYNOPSIS
    gcloud managed-kafka connectors stop
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Stops operation of a Managed Service for Apache Kafka connector.

EXAMPLES
    To stop a connector named myconnector located in us-central1, run the
    following:

        $ gcloud managed-kafka connectors stop myconnector \
            --location=us-central1 --connect-cluster=mycluster \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Connector resource - Identifies the connector to resume. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument connector on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONNECTOR
          ID of the connector or fully qualified identifier for the connector.

          To set the connector attribute:
          + provide the argument connector on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --connect-cluster=CONNECT_CLUSTER
          The connect cluster name.

          To set the connect-cluster attribute:
          + provide the argument connector on the command line with a fully
            specified name;
          + provide the argument --connect-cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument connector on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the managedkafka/v1 API. The full documentation for this
    API can be found at:
    https://cloud.google.com/managed-service-for-apache-kafka/docs

NOTES
    These variants are also available:

        $ gcloud alpha managed-kafka connectors stop

        $ gcloud beta managed-kafka connectors stop
```

### gcloud managed-kafka connectors update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the example sentences and commands are separated onto their own lines (the alternatives are separated by a line `OR`, and no prose stays on a command line); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud managed-kafka connectors update - update a Managed Service for
        Apache Kafka connector

SYNOPSIS
    gcloud managed-kafka connectors update
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [--task-retry-disabled]
        [--config-file=JSON|YAML|FILE | --configs=[KEY=VALUE,...]]
        [--task-restart-max-backoff=TASK_RESTART_MAX_BACKOFF
          --task-restart-min-backoff=TASK_RESTART_MIN_BACKOFF]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Managed Service for Apache Kafka connector.

EXAMPLES
    To update a connector name myconnector, run the following:

        $ gcloud managed-kafka connectors update myconnector \
            --location=us-central1 --configs=KEY1=VALUE1,KEY2=VALUE2... \
            --connect-cluster=mycluster [--task-restart-min-backoff=60s] \
            [--task-restart-max-backoff=30m] [--task-retry-disabled=true] \
            --project=PROJECT_ID

    OR

        $ gcloud managed-kafka connectors update myconnector \
            --location=us-central1 --config-file=my-config-file.yaml \
            --connect-cluster=mycluster [--task-restart-min-backoff=60s] \
            [--task-restart-max-backoff=30m] [--task-retry-disabled=true] \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Connector resource - Identifies the connector for which the command runs.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument connector on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONNECTOR
          ID of the connector or fully qualified identifier for the connector.

          To set the connector attribute:
          + provide the argument connector on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --connect-cluster=CONNECT_CLUSTER
          The connect cluster name.

          To set the connect-cluster attribute:
          + provide the argument connector on the command line with a fully
            specified name;
          + provide the argument --connect-cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument connector on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --task-retry-disabled
        Disable default task retry policy.

     At most one of these can be specified:

       --config-file=JSON|YAML|FILE
          The path to the JSON or YAML file containing the configuration that
          are overridden from the connector defaults. This also supports inline
          JSON or YAML. Sets config_file value.

          Input Example:

              --config-file=string

          File Example:

              --config-file=path_to_file.(yaml|json)

       --configs=[KEY=VALUE,...]
          Configuration for the connector that are overridden from the
          connector defaults. The key of the map is a Kafka topic property
          name, for example: cleanup.policy=compact,compression.type=producer.

     --task-restart-max-backoff=TASK_RESTART_MAX_BACKOFF
        The maximum amount of time to wait before retrying a failed task in
        seconds. This sets an upper bound for the backoff delay. The default
        value is 1800s (30 minutes). See $ gcloud topic datetimes for
        information on duration formats.

     --task-restart-min-backoff=TASK_RESTART_MIN_BACKOFF
        The minimum amount of time to wait before retrying a failed task in
        seconds. This sets a lower bound for the backoff delay. The default
        value is 60s. See $ gcloud topic datetimes for information on duration
        formats.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the managedkafka/v1 API. The full documentation for this
    API can be found at:
    https://cloud.google.com/managed-service-for-apache-kafka/docs

NOTES
    These variants are also available:

        $ gcloud alpha managed-kafka connectors update

        $ gcloud beta managed-kafka connectors update
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud managed-kafka connectors update myconnector \
    --location=us-central1 \
    --configs=KEY1=VALUE1,KEY2=VALUE2 \
    --connect-cluster=mycluster \
    --task-restart-min-backoff=60s \
    --task-restart-max-backoff=30m \
    --task-retry-disabled \
    --project=PROJECT_ID

gcloud managed-kafka connectors update myconnector \
    --location=us-central1 \
    --config-file=my-config-file.yaml \
    --connect-cluster=mycluster \
    --task-restart-min-backoff=60s \
    --task-restart-max-backoff=30m \
    --task-retry-disabled \
    --project=PROJECT_ID
```

### gcloud beta managed-kafka connectors create

```text
NAME
    gcloud beta managed-kafka connectors create - create a Managed Service for
        Apache Kafka connector

SYNOPSIS
    gcloud beta managed-kafka connectors create
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        (--config-file=JSON|YAML|FILE | --configs=[KEY=VALUE,...])
        [--task-retry-disabled]
        [--task-restart-max-backoff=TASK_RESTART_MAX_BACKOFF
          --task-restart-min-backoff=TASK_RESTART_MIN_BACKOFF]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka connectors delete

```text
NAME
    gcloud beta managed-kafka connectors delete - delete a Managed Service for
        Apache Kafka connector

SYNOPSIS
    gcloud beta managed-kafka connectors delete
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka connectors describe

```text
NAME
    gcloud beta managed-kafka connectors describe - describe a Managed Service
        for Apache Kafka connector

SYNOPSIS
    gcloud beta managed-kafka connectors describe
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka connectors list

```text
NAME
    gcloud beta managed-kafka connectors list - list all Managed Service for
        Apache Kafka connectors for a given connect cluster

SYNOPSIS
    gcloud beta managed-kafka connectors list
        (CONNECT_CLUSTER : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka connectors pause

```text
NAME
    gcloud beta managed-kafka connectors pause - pauses operation of a Managed
        Service for Apache Kafka connector

SYNOPSIS
    gcloud beta managed-kafka connectors pause
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka connectors restart

```text
NAME
    gcloud beta managed-kafka connectors restart - restarts a Managed Service
        for Apache Kafka connector

SYNOPSIS
    gcloud beta managed-kafka connectors restart
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka connectors resume

```text
NAME
    gcloud beta managed-kafka connectors resume - resumes operation of a
        stopped Managed Service for Apache Kafka connector

SYNOPSIS
    gcloud beta managed-kafka connectors resume
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka connectors stop

```text
NAME
    gcloud beta managed-kafka connectors stop - stops operation of a Managed
        Service for Apache Kafka connector

SYNOPSIS
    gcloud beta managed-kafka connectors stop
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka connectors update

```text
NAME
    gcloud beta managed-kafka connectors update - update a Managed Service for
        Apache Kafka connector

SYNOPSIS
    gcloud beta managed-kafka connectors update
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [--task-retry-disabled]
        [--config-file=JSON|YAML|FILE | --configs=[KEY=VALUE,...]]
        [--task-restart-max-backoff=TASK_RESTART_MAX_BACKOFF
          --task-restart-min-backoff=TASK_RESTART_MIN_BACKOFF]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka connectors create

```text
NAME
    gcloud alpha managed-kafka connectors create - create a Managed Service for
        Apache Kafka connector

SYNOPSIS
    gcloud alpha managed-kafka connectors create
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        (--config-file=JSON|YAML|FILE | --configs=[KEY=VALUE,...])
        [--task-retry-disabled]
        [--task-restart-max-backoff=TASK_RESTART_MAX_BACKOFF
          --task-restart-min-backoff=TASK_RESTART_MIN_BACKOFF]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka connectors delete

```text
NAME
    gcloud alpha managed-kafka connectors delete - delete a Managed Service for
        Apache Kafka connector

SYNOPSIS
    gcloud alpha managed-kafka connectors delete
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka connectors describe

```text
NAME
    gcloud alpha managed-kafka connectors describe - describe a Managed Service
        for Apache Kafka connector

SYNOPSIS
    gcloud alpha managed-kafka connectors describe
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka connectors list

```text
NAME
    gcloud alpha managed-kafka connectors list - list all Managed Service for
        Apache Kafka connectors for a given connect cluster

SYNOPSIS
    gcloud alpha managed-kafka connectors list
        (CONNECT_CLUSTER : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka connectors pause

```text
NAME
    gcloud alpha managed-kafka connectors pause - pauses operation of a Managed
        Service for Apache Kafka connector

SYNOPSIS
    gcloud alpha managed-kafka connectors pause
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka connectors restart

```text
NAME
    gcloud alpha managed-kafka connectors restart - restarts a Managed Service
        for Apache Kafka connector

SYNOPSIS
    gcloud alpha managed-kafka connectors restart
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka connectors resume

```text
NAME
    gcloud alpha managed-kafka connectors resume - resumes operation of a
        stopped Managed Service for Apache Kafka connector

SYNOPSIS
    gcloud alpha managed-kafka connectors resume
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka connectors stop

```text
NAME
    gcloud alpha managed-kafka connectors stop - stops operation of a Managed
        Service for Apache Kafka connector

SYNOPSIS
    gcloud alpha managed-kafka connectors stop
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka connectors update

```text
NAME
    gcloud alpha managed-kafka connectors update - update a Managed Service for
        Apache Kafka connector

SYNOPSIS
    gcloud alpha managed-kafka connectors update
        (CONNECTOR : --connect-cluster=CONNECT_CLUSTER --location=LOCATION)
        [--task-retry-disabled]
        [--config-file=JSON|YAML|FILE | --configs=[KEY=VALUE,...]]
        [--task-restart-max-backoff=TASK_RESTART_MAX_BACKOFF
          --task-restart-min-backoff=TASK_RESTART_MIN_BACKOFF]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud managed-kafka connectors create` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud managed-kafka connectors create` | `--connect-cluster=CONNECT_CLUSTER` | POSITIONAL ARGUMENTS | The connect cluster name. |
| `gcloud managed-kafka connectors create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka connectors create` | `--config-file=JSON\|YAML\|FILE` | REQUIRED FLAGS | The path to the JSON or YAML file containing the configuration that are overridden from the connector defaults. |
| `gcloud managed-kafka connectors create` | `--configs=[KEY=VALUE,...]` | REQUIRED FLAGS | Configuration for the connector that are overridden from the connector defaults. |
| `gcloud managed-kafka connectors create` | `--task-retry-disabled` | OPTIONAL FLAGS | Disable default task retry policy. |
| `gcloud managed-kafka connectors create` | `--task-restart-max-backoff=TASK_RESTART_MAX_BACKOFF` | OPTIONAL FLAGS | The maximum amount of time to wait before retrying a failed task in seconds. |
| `gcloud managed-kafka connectors create` | `--task-restart-min-backoff=TASK_RESTART_MIN_BACKOFF` | OPTIONAL FLAGS | The minimum amount of time to wait before retrying a failed task in seconds. |
| `gcloud managed-kafka connectors delete` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud managed-kafka connectors delete` | `--connect-cluster=CONNECT_CLUSTER` | POSITIONAL ARGUMENTS | The connect cluster name. |
| `gcloud managed-kafka connectors delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka connectors describe` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud managed-kafka connectors describe` | `--connect-cluster=CONNECT_CLUSTER` | POSITIONAL ARGUMENTS | The connect cluster name. |
| `gcloud managed-kafka connectors describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka connectors list` | `CONNECT_CLUSTER` | POSITIONAL ARGUMENTS | ID of the connect\_cluster or fully qualified identifier for the connect\_cluster. |
| `gcloud managed-kafka connectors list` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka connectors list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud managed-kafka connectors list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud managed-kafka connectors list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud managed-kafka connectors list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud managed-kafka connectors pause` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud managed-kafka connectors pause` | `--connect-cluster=CONNECT_CLUSTER` | POSITIONAL ARGUMENTS | The connect cluster name. |
| `gcloud managed-kafka connectors pause` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka connectors restart` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud managed-kafka connectors restart` | `--connect-cluster=CONNECT_CLUSTER` | POSITIONAL ARGUMENTS | The connect cluster name. |
| `gcloud managed-kafka connectors restart` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka connectors resume` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud managed-kafka connectors resume` | `--connect-cluster=CONNECT_CLUSTER` | POSITIONAL ARGUMENTS | The connect cluster name. |
| `gcloud managed-kafka connectors resume` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka connectors stop` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud managed-kafka connectors stop` | `--connect-cluster=CONNECT_CLUSTER` | POSITIONAL ARGUMENTS | The connect cluster name. |
| `gcloud managed-kafka connectors stop` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka connectors update` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud managed-kafka connectors update` | `--connect-cluster=CONNECT_CLUSTER` | POSITIONAL ARGUMENTS | The connect cluster name. |
| `gcloud managed-kafka connectors update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka connectors update` | `--task-retry-disabled` | FLAGS | Disable default task retry policy. |
| `gcloud managed-kafka connectors update` | `--config-file=JSON\|YAML\|FILE` | FLAGS | The path to the JSON or YAML file containing the configuration that are overridden from the connector defaults. |
| `gcloud managed-kafka connectors update` | `--configs=[KEY=VALUE,...]` | FLAGS | Configuration for the connector that are overridden from the connector defaults. |
| `gcloud managed-kafka connectors update` | `--task-restart-max-backoff=TASK_RESTART_MAX_BACKOFF` | FLAGS | The maximum amount of time to wait before retrying a failed task in seconds. |
| `gcloud managed-kafka connectors update` | `--task-restart-min-backoff=TASK_RESTART_MIN_BACKOFF` | FLAGS | The minimum amount of time to wait before retrying a failed task in seconds. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `pause` / `restart` / `resume` / `stop` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the help of the `gcloud managed-kafka connectors create`, `gcloud managed-kafka connectors update` commands puts an example command on the same line as the sentence before it, or joins the alternatives with a prose `OR` (or a sentence such as "To list ...") on a command line; this page puts the sentences, the `OR` separators and each command on separate lines, so a copied command does not carry prose as extra arguments (Adapted).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): optional flags shown in square brackets in the example are written without the brackets.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `--configs` values end with `...` (`cps.subscription="my-subscription",...` and `KEY1=VALUE1,KEY2=VALUE2...`) to mean "more keys"; gcloud 593.0.0 rejects `...` ("Bad syntax for dict arg"), so the runnable forms drop it.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `create` and `update` examples end the `--configs` form with `OR` before the `--config-file` form; the runnable forms show the two alternatives as separate commands without `OR`.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the examples pass `--task-retry-disabled=true`, but `--task-retry-disabled` is a boolean flag that takes no value (gcloud 593.0.0: "argument --task-retry-disabled: ignored explicit argument 'true'"); the runnable forms pass `--task-retry-disabled`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/managed-kafka/connectors (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
