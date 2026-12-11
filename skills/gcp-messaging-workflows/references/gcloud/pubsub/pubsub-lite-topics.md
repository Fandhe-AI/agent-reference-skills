---
source: https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/lite-topics
---

# gcloud pubsub lite-topics

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud pubsub lite-topics create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pubsub lite-topics create - create a Pub/Sub Lite topic

SYNOPSIS
    gcloud pubsub lite-topics create TOPIC --partitions=PARTITIONS
        --per-partition-bytes=PER_PARTITION_BYTES [--location=LOCATION]
        [--message-retention-period=MESSAGE_RETENTION_PERIOD]
        [--per-partition-publish-mib=PER_PARTITION_PUBLISH_MIB]
        [--per-partition-subscribe-mib=PER_PARTITION_SUBSCRIBE_MIB]
        [--throughput-reservation=THROUGHPUT_RESERVATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Pub/Sub Lite topic.

EXAMPLES
    To create a Pub/Sub lite-topic, run:

        $ gcloud pubsub lite-topics create mytopic \
          --location=us-central1-a --partitions=1 \
          --per-partition-bytes=30GiB --message-retention-period=2w \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     TOPIC
        Topic ID.

REQUIRED FLAGS
     --partitions=PARTITIONS
        Number of partitions in the topic.

     --per-partition-bytes=PER_PARTITION_BYTES
        Provisioned storage, in bytes, per partition. If the number of bytes
        stored in any of the topic's partitions exceeds this value, older
        messages will be dropped to make room for newer ones, regardless of the
        value of message-retention-period. A valid example value of this flag
        would be per-partition-bytes=30GiB.

OPTIONAL FLAGS
     Location resource - Identifies the Cloud zone this command will be
     executed on. This represents a Cloud resource. (NOTE) Some attributes are
     not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --zone on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * provide the argument --zone on the command line.

     --message-retention-period=MESSAGE_RETENTION_PERIOD
        How long a published message is retained. If unset, messages will only
        be dropped to make space for new ones once the per-partition-bytes
        limit is reached. A valid example value of this flag would be
        message-retention-period="2w".

     --per-partition-publish-mib=PER_PARTITION_PUBLISH_MIB
        Topic partition publish throughput capacity in MiB/s. Must be between 4
        and 16.

     --per-partition-subscribe-mib=PER_PARTITION_SUBSCRIBE_MIB
        Topic partition subscribe throughput capacity in MiB/s. Must be between
        4 and 32.

     --throughput-reservation=THROUGHPUT_RESERVATION
        Reservation ID to use for topic throughput.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the pubsublite/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/pubsub/lite/docs

NOTES
    These variants are also available:

        $ gcloud alpha pubsub lite-topics create

        $ gcloud beta pubsub lite-topics create
```

### gcloud pubsub lite-topics delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pubsub lite-topics delete - delete a Pub/Sub Lite topic

SYNOPSIS
    gcloud pubsub lite-topics delete (TOPIC : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Pub/Sub Lite topic.

EXAMPLES
    To delete a Pub/Sub Lite topic, run:

        $ gcloud pubsub lite-topics delete mytopic --location=us-central1-a \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Topic resource - Topic to delete. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument topic on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TOPIC
          ID of the topic or fully qualified identifier for the topic.

          To set the topic attribute:
          + provide the argument topic on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          ID of the location of the Pub/Sub Lite resource.

          To set the location attribute:
          + provide the argument topic on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + provide the argument --zone on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the pubsublite/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/pubsub/lite/docs

NOTES
    These variants are also available:

        $ gcloud alpha pubsub lite-topics delete

        $ gcloud beta pubsub lite-topics delete
```

### gcloud pubsub lite-topics describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pubsub lite-topics describe - describe a Pub/Sub Lite topic

SYNOPSIS
    gcloud pubsub lite-topics describe (TOPIC : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Pub/Sub Lite topic.

EXAMPLES
    To describe a Pub/Sub Lite topic, run:

        $ gcloud pubsub lite-topics describe mytopic --location=us-central1-a \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Topic resource - Topic to describe. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument topic on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TOPIC
          ID of the topic or fully qualified identifier for the topic.

          To set the topic attribute:
          + provide the argument topic on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          ID of the location of the Pub/Sub Lite resource.

          To set the location attribute:
          + provide the argument topic on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + provide the argument --zone on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the pubsublite/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/pubsub/lite/docs

NOTES
    These variants are also available:

        $ gcloud alpha pubsub lite-topics describe

        $ gcloud beta pubsub lite-topics describe
```

### gcloud pubsub lite-topics list

```text
NAME
    gcloud pubsub lite-topics list - list Pub/Sub Lite topics

SYNOPSIS
    gcloud pubsub lite-topics list [--location=LOCATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Pub/Sub Lite topics.

EXAMPLES
    To list Pub/Sub Lite topics, run:

        $ gcloud pubsub lite-topics list --location=us-central1-a --limit=5

FLAGS
     Location resource - Zone to list topics for. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --zone on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * provide the argument --zone on the command line.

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
    This command uses the pubsublite/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/pubsub/lite/docs

NOTES
    These variants are also available:

        $ gcloud alpha pubsub lite-topics list

        $ gcloud beta pubsub lite-topics list
```

### gcloud pubsub lite-topics list-subscriptions

```text
NAME
    gcloud pubsub lite-topics list-subscriptions - list Pub/Sub Lite
        subscriptions for a given Lite topic

SYNOPSIS
    gcloud pubsub lite-topics list-subscriptions (TOPIC : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Pub/Sub Lite subscriptions for a given Lite topic.

EXAMPLES
    To list Pub/Sub Lite subscriptions for a given Lite topic, run:

        $ gcloud pubsub lite-topics list-subscriptions mytopic \
          --location=us-central1-a

POSITIONAL ARGUMENTS
     Topic resource - Topic to list subscriptions for. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument topic on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TOPIC
          ID of the topic or fully qualified identifier for the topic.

          To set the topic attribute:
          + provide the argument topic on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          ID of the location of the Pub/Sub Lite resource.

          To set the location attribute:
          + provide the argument topic on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + provide the argument --zone on the command line.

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
    This command uses the pubsublite/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/pubsub/lite/docs

NOTES
    These variants are also available:

        $ gcloud alpha pubsub lite-topics list-subscriptions

        $ gcloud beta pubsub lite-topics list-subscriptions
```

### gcloud pubsub lite-topics publish

Adapted (not in the official docs): in this help text, the `publish` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pubsub lite-topics publish - publish Pub/Sub Lite messages

SYNOPSIS
    gcloud pubsub lite-topics publish (TOPIC : --location=LOCATION)
        [--attributes=[KEY=VALUE,...]] [--event-time=DATETIME]
        [--message=MESSAGE] [--ordering-key=ORDERING_KEY]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Publishes a message to the specified Pub/Sub Lite topic. This command
    requires Python 3.6 or greater, and requires the grpcio Python package to
    be installed.

    For MacOS, Linux, and Cloud Shell users, to install the gRPC client
    libraries, run:

        $ sudo pip3 install grpcio
        $ export CLOUDSDK_PYTHON_SITEPACKAGES=1

EXAMPLES
    To publish a message to a Pub/Sub Lite topic, run:

        $ gcloud pubsub lite-topics publish mytopic \
            --location=us-central1-a --message="Hello World!" \
            --project=PROJECT_ID

    To publish a message to a Pub/Sub Lite topic with an ordering key and
    attributes, run:

        $ gcloud pubsub lite-topics publish mytopic \
            --location=us-central1-a --message="Hello World!" \
            --ordering-key="key" --attributes=KEY1=VAL1,KEY2=VAL2 \
            --project=PROJECT_ID

    To publish a message to a Pub/Sub Lite topic with an event time, run:

        $ gcloud pubsub lite-topics publish mytopic \
            --location=us-central1-a --message="Hello World!" \
            --event-time="2021-01-01T12:00:00Z" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Topic resource - The pubsub lite topic to publish to. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument topic on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TOPIC
          ID of the topic or fully qualified identifier for the topic.

          To set the topic attribute:
          + provide the argument topic on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          ID of the location of the Pub/Sub Lite resource.

          To set the location attribute:
          + provide the argument topic on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --attributes=[KEY=VALUE,...]
        Comma-separated list of attributes. Each ATTRIBUTE has the form
        name="value". You can specify up to 100 attributes.

     --event-time=DATETIME
        A user-specified event time. Run gcloud topic datetimes for information
        on time formats.

     --message=MESSAGE
        The body of the message to publish to the given topic name.

     --ordering-key=ORDERING_KEY
        A string key, used for ordering delivery to subscribers. All messages
        with the same ordering key will be assigned to the same partition for
        ordered delivery.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha pubsub lite-topics publish

        $ gcloud beta pubsub lite-topics publish
```

Adapted (not in the official docs): runnable form of the example(s) above: the commands are rewritten so that they run as described (see Notes).

```bash
GCLOUD_PY="$(gcloud info --format='value(basic.python_location)')"
"$GCLOUD_PY" -m venv "$HOME/.venvs/gcloud-grpc"
"$HOME/.venvs/gcloud-grpc/bin/python" -m pip install grpcio 'setuptools<81'
export CLOUDSDK_PYTHON="$HOME/.venvs/gcloud-grpc/bin/python"
export CLOUDSDK_PYTHON_SITEPACKAGES=1
```

### gcloud pubsub lite-topics update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pubsub lite-topics update - update a Pub/Sub Lite topic

SYNOPSIS
    gcloud pubsub lite-topics update (TOPIC : --location=LOCATION)
        (--message-retention-period=MESSAGE_RETENTION_PERIOD
          --partitions=PARTITIONS --per-partition-bytes=PER_PARTITION_BYTES
          --per-partition-publish-mib=PER_PARTITION_PUBLISH_MIB
          --per-partition-subscribe-mib=PER_PARTITION_SUBSCRIBE_MIB
          --throughput-reservation=THROUGHPUT_RESERVATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Pub/Sub Lite topic.

EXAMPLES
    To update a Pub/Sub Lite topic, run:

        $ gcloud pubsub lite-topics update mytopic \
          --location=us-central1-a --per-partition-publish-mib=10 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Topic resource - Topic to update. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument topic on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TOPIC
          ID of the topic or fully qualified identifier for the topic.

          To set the topic attribute:
          + provide the argument topic on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          ID of the location of the Pub/Sub Lite resource.

          To set the location attribute:
          + provide the argument topic on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + provide the argument --zone on the command line.

REQUIRED FLAGS
     At least one of these must be specified:

       --message-retention-period=MESSAGE_RETENTION_PERIOD
          How long a published message is retained. If unset, messages will
          only be dropped to make space for new ones once the
          per-partition-bytes limit is reached. A valid example value of this
          flag would be message-retention-period="2w".

       --partitions=PARTITIONS
          Number of partitions in the topic.

       --per-partition-bytes=PER_PARTITION_BYTES
          Provisioned storage, in bytes, per partition. If the number of bytes
          stored in any of the topic's partitions exceeds this value, older
          messages will be dropped to make room for newer ones, regardless of
          the value of message-retention-period. A valid example value of this
          flag would be per-partition-bytes=30GiB.

       --per-partition-publish-mib=PER_PARTITION_PUBLISH_MIB
          Topic partition publish throughput capacity in MiB/s. Must be between
          4 and 16.

       --per-partition-subscribe-mib=PER_PARTITION_SUBSCRIBE_MIB
          Topic partition subscribe throughput capacity in MiB/s. Must be
          between 4 and 32.

       --throughput-reservation=THROUGHPUT_RESERVATION
          Reservation ID to use for topic throughput.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the pubsublite/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/pubsub/lite/docs

NOTES
    These variants are also available:

        $ gcloud alpha pubsub lite-topics update

        $ gcloud beta pubsub lite-topics update
```

### gcloud beta pubsub lite-topics create

```text
NAME
    gcloud beta pubsub lite-topics create - create a Pub/Sub Lite topic

SYNOPSIS
    gcloud beta pubsub lite-topics create TOPIC --partitions=PARTITIONS
        --per-partition-bytes=PER_PARTITION_BYTES [--location=LOCATION]
        [--message-retention-period=MESSAGE_RETENTION_PERIOD]
        [--per-partition-publish-mib=PER_PARTITION_PUBLISH_MIB]
        [--per-partition-subscribe-mib=PER_PARTITION_SUBSCRIBE_MIB]
        [--throughput-reservation=THROUGHPUT_RESERVATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pubsub lite-topics delete

```text
NAME
    gcloud beta pubsub lite-topics delete - delete a Pub/Sub Lite topic

SYNOPSIS
    gcloud beta pubsub lite-topics delete (TOPIC : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pubsub lite-topics describe

```text
NAME
    gcloud beta pubsub lite-topics describe - describe a Pub/Sub Lite topic

SYNOPSIS
    gcloud beta pubsub lite-topics describe (TOPIC : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pubsub lite-topics list

```text
NAME
    gcloud beta pubsub lite-topics list - list Pub/Sub Lite topics

SYNOPSIS
    gcloud beta pubsub lite-topics list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pubsub lite-topics list-subscriptions

```text
NAME
    gcloud beta pubsub lite-topics list-subscriptions - list Pub/Sub Lite
        subscriptions for a given Lite topic

SYNOPSIS
    gcloud beta pubsub lite-topics list-subscriptions
        (TOPIC : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pubsub lite-topics publish

```text
NAME
    gcloud beta pubsub lite-topics publish - publish Pub/Sub Lite messages

SYNOPSIS
    gcloud beta pubsub lite-topics publish (TOPIC : --location=LOCATION)
        [--attributes=[KEY=VALUE,...]] [--event-time=DATETIME]
        [--message=MESSAGE] [--ordering-key=ORDERING_KEY]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pubsub lite-topics update

```text
NAME
    gcloud beta pubsub lite-topics update - update a Pub/Sub Lite topic

SYNOPSIS
    gcloud beta pubsub lite-topics update (TOPIC : --location=LOCATION)
        (--message-retention-period=MESSAGE_RETENTION_PERIOD
          --partitions=PARTITIONS --per-partition-bytes=PER_PARTITION_BYTES
          --per-partition-publish-mib=PER_PARTITION_PUBLISH_MIB
          --per-partition-subscribe-mib=PER_PARTITION_SUBSCRIBE_MIB
          --throughput-reservation=THROUGHPUT_RESERVATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub lite-topics create

```text
NAME
    gcloud alpha pubsub lite-topics create - create a Pub/Sub Lite topic

SYNOPSIS
    gcloud alpha pubsub lite-topics create TOPIC --partitions=PARTITIONS
        --per-partition-bytes=PER_PARTITION_BYTES [--location=LOCATION]
        [--message-retention-period=MESSAGE_RETENTION_PERIOD]
        [--per-partition-publish-mib=PER_PARTITION_PUBLISH_MIB]
        [--per-partition-subscribe-mib=PER_PARTITION_SUBSCRIBE_MIB]
        [--throughput-reservation=THROUGHPUT_RESERVATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub lite-topics delete

```text
NAME
    gcloud alpha pubsub lite-topics delete - delete a Pub/Sub Lite topic

SYNOPSIS
    gcloud alpha pubsub lite-topics delete (TOPIC : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub lite-topics describe

```text
NAME
    gcloud alpha pubsub lite-topics describe - describe a Pub/Sub Lite topic

SYNOPSIS
    gcloud alpha pubsub lite-topics describe (TOPIC : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub lite-topics list

```text
NAME
    gcloud alpha pubsub lite-topics list - list Pub/Sub Lite topics

SYNOPSIS
    gcloud alpha pubsub lite-topics list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub lite-topics list-subscriptions

```text
NAME
    gcloud alpha pubsub lite-topics list-subscriptions - list Pub/Sub Lite
        subscriptions for a given Lite topic

SYNOPSIS
    gcloud alpha pubsub lite-topics list-subscriptions
        (TOPIC : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub lite-topics publish

```text
NAME
    gcloud alpha pubsub lite-topics publish - publish Pub/Sub Lite messages

SYNOPSIS
    gcloud alpha pubsub lite-topics publish (TOPIC : --location=LOCATION)
        [--attributes=[KEY=VALUE,...]] [--event-time=DATETIME]
        [--message=MESSAGE] [--ordering-key=ORDERING_KEY]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub lite-topics update

```text
NAME
    gcloud alpha pubsub lite-topics update - update a Pub/Sub Lite topic

SYNOPSIS
    gcloud alpha pubsub lite-topics update (TOPIC : --location=LOCATION)
        (--message-retention-period=MESSAGE_RETENTION_PERIOD
          --partitions=PARTITIONS --per-partition-bytes=PER_PARTITION_BYTES
          --per-partition-publish-mib=PER_PARTITION_PUBLISH_MIB
          --per-partition-subscribe-mib=PER_PARTITION_SUBSCRIBE_MIB
          --throughput-reservation=THROUGHPUT_RESERVATION)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud pubsub lite-topics create` | `TOPIC` | POSITIONAL ARGUMENTS | Topic ID. |
| `gcloud pubsub lite-topics create` | `--partitions=PARTITIONS` | REQUIRED FLAGS | Number of partitions in the topic. |
| `gcloud pubsub lite-topics create` | `--per-partition-bytes=PER_PARTITION_BYTES` | REQUIRED FLAGS | Provisioned storage, in bytes, per partition. |
| `gcloud pubsub lite-topics create` | `--location=LOCATION` | OPTIONAL FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud pubsub lite-topics create` | `--message-retention-period=MESSAGE_RETENTION_PERIOD` | OPTIONAL FLAGS | How long a published message is retained. |
| `gcloud pubsub lite-topics create` | `--per-partition-publish-mib=PER_PARTITION_PUBLISH_MIB` | OPTIONAL FLAGS | Topic partition publish throughput capacity in MiB/s. |
| `gcloud pubsub lite-topics create` | `--per-partition-subscribe-mib=PER_PARTITION_SUBSCRIBE_MIB` | OPTIONAL FLAGS | Topic partition subscribe throughput capacity in MiB/s. |
| `gcloud pubsub lite-topics create` | `--throughput-reservation=THROUGHPUT_RESERVATION` | OPTIONAL FLAGS | Reservation ID to use for topic throughput. |
| `gcloud pubsub lite-topics delete` | `TOPIC` | POSITIONAL ARGUMENTS | ID of the topic or fully qualified identifier for the topic. |
| `gcloud pubsub lite-topics delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Pub/Sub Lite resource. |
| `gcloud pubsub lite-topics describe` | `TOPIC` | POSITIONAL ARGUMENTS | ID of the topic or fully qualified identifier for the topic. |
| `gcloud pubsub lite-topics describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Pub/Sub Lite resource. |
| `gcloud pubsub lite-topics list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud pubsub lite-topics list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud pubsub lite-topics list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud pubsub lite-topics list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud pubsub lite-topics list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud pubsub lite-topics list-subscriptions` | `TOPIC` | POSITIONAL ARGUMENTS | ID of the topic or fully qualified identifier for the topic. |
| `gcloud pubsub lite-topics list-subscriptions` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Pub/Sub Lite resource. |
| `gcloud pubsub lite-topics list-subscriptions` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud pubsub lite-topics list-subscriptions` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud pubsub lite-topics list-subscriptions` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud pubsub lite-topics list-subscriptions` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud pubsub lite-topics publish` | `TOPIC` | POSITIONAL ARGUMENTS | ID of the topic or fully qualified identifier for the topic. |
| `gcloud pubsub lite-topics publish` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Pub/Sub Lite resource. |
| `gcloud pubsub lite-topics publish` | `--attributes=[KEY=VALUE,...]` | FLAGS | Comma-separated list of attributes. |
| `gcloud pubsub lite-topics publish` | `--event-time=DATETIME` | FLAGS | A user-specified event time. |
| `gcloud pubsub lite-topics publish` | `--message=MESSAGE` | FLAGS | The body of the message to publish to the given topic name. |
| `gcloud pubsub lite-topics publish` | `--ordering-key=ORDERING_KEY` | FLAGS | A string key, used for ordering delivery to subscribers. |
| `gcloud pubsub lite-topics update` | `TOPIC` | POSITIONAL ARGUMENTS | ID of the topic or fully qualified identifier for the topic. |
| `gcloud pubsub lite-topics update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Pub/Sub Lite resource. |
| `gcloud pubsub lite-topics update` | `--message-retention-period=MESSAGE_RETENTION_PERIOD` | REQUIRED FLAGS | How long a published message is retained. |
| `gcloud pubsub lite-topics update` | `--partitions=PARTITIONS` | REQUIRED FLAGS | Number of partitions in the topic. |
| `gcloud pubsub lite-topics update` | `--per-partition-bytes=PER_PARTITION_BYTES` | REQUIRED FLAGS | Provisioned storage, in bytes, per partition. |
| `gcloud pubsub lite-topics update` | `--per-partition-publish-mib=PER_PARTITION_PUBLISH_MIB` | REQUIRED FLAGS | Topic partition publish throughput capacity in MiB/s. |
| `gcloud pubsub lite-topics update` | `--per-partition-subscribe-mib=PER_PARTITION_SUBSCRIBE_MIB` | REQUIRED FLAGS | Topic partition subscribe throughput capacity in MiB/s. |
| `gcloud pubsub lite-topics update` | `--throughput-reservation=THROUGHPUT_RESERVATION` | REQUIRED FLAGS | Reservation ID to use for topic throughput. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `publish` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Deprecated: the Pub/Sub Lite documentation says "Pub/Sub Lite is deprecated. Effective January 31, 2027, Pub/Sub Lite will be turned down.", "Pub/Sub Lite is no longer available for new customers after September 24, 2024." and that projects that did not use Pub/Sub Lite between April 15, 2025 and July 15, 2025 cannot access it starting on July 15, 2025; it recommends migrating to Google Cloud Managed Service for Apache Kafka (https://docs.cloud.google.com/pubsub/lite/docs/migrate-pubsub-lite-to-managed-service-for-apache-kafka) or Pub/Sub (https://docs.cloud.google.com/pubsub/lite/docs/migrate-pubsub-lite-to-pubsub) (https://docs.cloud.google.com/pubsub/lite/docs, retrieved 2026-11-18). The `gcloud pubsub lite-*` commands are still in the gcloud 593.0.0 help.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the DESCRIPTION of `gcloud pubsub lite-topics publish` installs the gRPC client library with `sudo pip3 install grpcio`, which installs a third-party package into the system Python as root; the runnable form installs it into a virtual environment created from the interpreter that gcloud already uses (`gcloud info --format='value(basic.python_location)'`, so the Python version matches, as `gcloud topic startup` requires for `CLOUDSDK_PYTHON` on macOS archived installs) and points gcloud at it with `CLOUDSDK_PYTHON`. Tested with gcloud 593.0.0 on macOS (Python 3.14): `grpcio` alone was not enough, because the bundled Pub/Sub Lite library imports `pkg_resources`, which setuptools 81 and later no longer provide (its warning says "Refrain from using this package or pin to Setuptools<81"), so the runnable form also installs `setuptools<81`. `gcloud topic startup` says that configuring the interpreter is only supported in specific scenarios; on installs where gcloud manages its own Python, follow that topic.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/lite-topics (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
