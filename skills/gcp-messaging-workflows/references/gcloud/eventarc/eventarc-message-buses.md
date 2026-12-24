---
source: https://docs.cloud.google.com/sdk/gcloud/reference/eventarc/message-buses
---

# gcloud eventarc message-buses

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud eventarc message-buses create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder (the message bus that it creates keeps a fixed name); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud eventarc message-buses create - create an Eventarc message bus

SYNOPSIS
    gcloud eventarc message-buses create (MESSAGE_BUS : --location=LOCATION)
        [--async] [--crypto-key=CRYPTO_KEY] [--labels=[KEY=VALUE,...]]
        [--logging-config=LOGGING_CONFIG] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an Eventarc message bus.

EXAMPLES
    To create a new message bus my-message-bus in location us-central1, run:

        $ gcloud eventarc message-buses create my-message-bus \
             --location=us-central1 \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Message bus resource - The message bus to create. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument message_bus on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MESSAGE_BUS
          ID of the message bus or fully qualified identifier for the message
          bus.

          To set the message-bus attribute:
          + provide the argument message_bus on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the Eventarc message bus, which should be one of the
          supported regions. Alternatively, set the [eventarc/location]
          property.

          To set the location attribute:
          + provide the argument message_bus on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property eventarc/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --crypto-key=CRYPTO_KEY
        Fully qualified name of the crypto key to use for customer-managed
        encryption. If this is unspecified, Google-managed keys will be used
        for encryption.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --logging-config=LOGGING_CONFIG
        The logging config of the message bus. LOGGING_CONFIG must be one of:
        NONE, DEBUG, INFO, NOTICE, WARNING, ERROR, CRITICAL, ALERT, EMERGENCY.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta eventarc message-buses create
```

### gcloud eventarc message-buses delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MESSAGE_BUS_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud eventarc message-buses delete - delete an Eventarc message bus

SYNOPSIS
    gcloud eventarc message-buses delete (MESSAGE_BUS : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an Eventarc message bus.

EXAMPLES
    To delete the message bus MESSAGE_BUS_ID in location us-central1, run:

        $ gcloud eventarc message-buses delete MESSAGE_BUS_ID \
             --location=us-central1 \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Message bus resource - Message bus to delete. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument message_bus on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MESSAGE_BUS
          ID of the message bus or fully qualified identifier for the message
          bus.

          To set the message-bus attribute:
          + provide the argument message_bus on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the Eventarc message bus, which should be one of the
          supported regions. Alternatively, set the [eventarc/location]
          property.

          To set the location attribute:
          + provide the argument message_bus on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property eventarc/location.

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

NOTES
    This variant is also available:

        $ gcloud beta eventarc message-buses delete
```

### gcloud eventarc message-buses describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MESSAGE_BUS_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud eventarc message-buses describe - describe an Eventarc message bus

SYNOPSIS
    gcloud eventarc message-buses describe (MESSAGE_BUS : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an Eventarc message bus.

EXAMPLES
    To describe the message bus MESSAGE_BUS_ID in location us-central1, run:

        $ gcloud eventarc message-buses describe MESSAGE_BUS_ID \
             --location=us-central1 \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Message bus resource - Message bus to describe. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument message_bus on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MESSAGE_BUS
          ID of the message bus or fully qualified identifier for the message
          bus.

          To set the message-bus attribute:
          + provide the argument message_bus on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the Eventarc message bus, which should be one of the
          supported regions. Alternatively, set the [eventarc/location]
          property.

          To set the location attribute:
          + provide the argument message_bus on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property eventarc/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta eventarc message-buses describe
```

### gcloud eventarc message-buses list

```text
NAME
    gcloud eventarc message-buses list - list Eventarc message buses

SYNOPSIS
    gcloud eventarc message-buses list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Eventarc message buses.

EXAMPLES
    To list all message buses in location us-central1, run:

        $ gcloud eventarc message-buses list --location=us-central1

    To list all message buses in all locations, run:

        $ gcloud eventarc message-buses list --location=-

    or

        $ gcloud eventarc message-buses list

FLAGS
     Location resource - The location for which to list message buses. This
     should be one of the supported regions. This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property eventarc/location with a fully specified name;
      * use '-' location to aggregate results for all Eventarc locations with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property eventarc/location;
        * use '-' location to aggregate results for all Eventarc locations.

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

        $ gcloud beta eventarc message-buses list
```

### gcloud eventarc message-buses list-enrollments

```text
NAME
    gcloud eventarc message-buses list-enrollments - list Eventarc enrollments
        attached to an Eventarc message bus

SYNOPSIS
    gcloud eventarc message-buses list-enrollments
        (MESSAGE_BUS : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Eventarc enrollments attached to an Eventarc message bus.

EXAMPLES
    To list all enrollments in message-bus my-message-bus in us-central1, run:

        $ gcloud eventarc message-buses list-enrollments my-message-bus \
            --location=us-central1

POSITIONAL ARGUMENTS
     Message bus resource - The message bus on which to list enrollments. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument message_bus on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MESSAGE_BUS
          ID of the message bus or fully qualified identifier for the message
          bus.

          To set the message-bus attribute:
          + provide the argument message_bus on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the Eventarc message bus, which should be one of the
          supported regions. Alternatively, set the [eventarc/location]
          property.

          To set the location attribute:
          + provide the argument message_bus on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property eventarc/location.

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

        $ gcloud beta eventarc message-buses list-enrollments
```

### gcloud eventarc message-buses publish

Adapted (not in the official docs): in this help text, the `publish` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MESSAGE_BUS_ID`), also in its description; the ID of the event to publish (`1234` in `gcloud help`) is written as `EVENT_ID` in the first example and its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line, except the `--json-message` value, which stays wrapped here and is joined in the runnable form below (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud eventarc message-buses publish - publish to an Eventarc message bus

SYNOPSIS
    gcloud eventarc message-buses publish (MESSAGE_BUS : --location=LOCATION)
        (--avro-message=AVRO_MESSAGE | --json-message=JSON_MESSAGE
          | [--event-data=EVENT_DATA --event-id=EVENT_ID
          --event-source=EVENT_SOURCE --event-type=EVENT_TYPE
          : --event-attributes=[ATTRIBUTE=VALUE,...]]) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Publish to an Eventarc message bus.

EXAMPLES
    To publish an event to the message bus MESSAGE_BUS_ID with event id EVENT_ID,
    event type event-provider.event.v1.eventType, event source
    //event-provider/event/source, event data { "key": "value" } and event
    attributes of attribute1=value, run:

        $ gcloud eventarc message-buses publish MESSAGE_BUS_ID \
            --location=us-central1 --event-id=EVENT_ID \
            --event-type=event-provider.event.v1.eventType \
            --event-source="//event-provider/event/source" \
            --event-data='{"key": "value"}' \
            --event-attributes=attribute1=value \
            --project=PROJECT_ID

    To publish an event to the message bus MESSAGE_BUS_ID with a json message,
    run:

        $ gcloud eventarc message-buses publish MESSAGE_BUS_ID \
            --location=us-central1 \
            --json-message='{"id": 1234, "type":
         "event-provider.event.v1.eventType", "source":
         "//event-provider/event/source", "specversion": "1.0", "data":
         {"key": "value"}}' \
            --project=PROJECT_ID

    To publish a base64-encoded Avro message to the message bus MESSAGE_BUS_ID,
    run:

        $ gcloud eventarc message-buses publish MESSAGE_BUS_ID \
            --location=us-central1 \
            --avro-message="CARpZAYIMTIzNAxzb3VyY2UGKC8vZXhhbXBsZS5jb20vc291cmNlFnNwZWN2ZXJzaW9uBgYxLjAIdHlwZQYiY29tLmV4YW1wbGUuZXZlbnQADB57ImtleSI6InZhbHVlIn0=" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Message bus resource - Message bus to publish to. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument message_bus on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MESSAGE_BUS
          ID of the message bus or fully qualified identifier for the message
          bus.

          To set the message-bus attribute:
          + provide the argument message_bus on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the Eventarc message bus, which should be one of the
          supported regions. Alternatively, set the [eventarc/location]
          property.

          To set the location attribute:
          + provide the argument message_bus on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property eventarc/location.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --avro-message=AVRO_MESSAGE
          Base64-encoded Avro message to publish to the message bus.

       --json-message=JSON_MESSAGE
          JSON message to publish to the message bus.

       Or at least one of these can be specified:

         --event-data=EVENT_DATA
            Event data of the published event.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --event-id=EVENT_ID
            ID of the published event.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --event-source=EVENT_SOURCE
            Event source of the published event.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --event-type=EVENT_TYPE
            Event type of the published event.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --event-attributes=[ATTRIBUTE=VALUE,...]
            Event attributes of the published event. This flag can be repeated
            to add more attributes.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta eventarc message-buses publish
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud eventarc message-buses publish MESSAGE_BUS_ID \
    --location=us-central1 \
    --json-message='{"id": 1234, "type": "event-provider.event.v1.eventType", "source": "//event-provider/event/source", "specversion": "1.0", "data": {"key": "value"}}' \
    --project=PROJECT_ID

gcloud eventarc message-buses publish MESSAGE_BUS_ID \
    --location=us-central1 \
    --avro-message="CARpZAYIMTIzNAxzb3VyY2UGKC8vZXhhbXBsZS5jb20vc291cmNlFnNwZWN2ZXJzaW9uBgYxLjAIdHlwZQYiY29tLmV4YW1wbGUuZXZlbnQADB57ImtleSI6InZhbHVlIn0=" \
    --project=PROJECT_ID
```

### gcloud eventarc message-buses update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`MESSAGE_BUS_ID --location=LOCATION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MESSAGE_BUS_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud eventarc message-buses update - update an Eventarc message bus

SYNOPSIS
    gcloud eventarc message-buses update (MESSAGE_BUS : --location=LOCATION)
        [--async] [--logging-config=LOGGING_CONFIG]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-crypto-key | --crypto-key=CRYPTO_KEY]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an Eventarc message bus.

EXAMPLES
    To update the message bus MESSAGE_BUS_ID in location us-central1, run:

        $ gcloud eventarc message-buses update MESSAGE_BUS_ID \
            --location=us-central1 \
            --project=PROJECT_ID

    To configure the message bus MESSAGE_BUS_ID in location us-central1 with a
    Cloud KMS CryptoKey, run:

        $ gcloud eventarc message-buses update MESSAGE_BUS_ID \
            --location=us-central1 \
            --crypto-key=projects/PROJECT_ID/locations/KMS_LOCATION/keyRings/KEYRING/cryptoKeys/KEY \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Message bus resource - Message bus to update. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument message_bus on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MESSAGE_BUS
          ID of the message bus or fully qualified identifier for the message
          bus.

          To set the message-bus attribute:
          + provide the argument message_bus on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the Eventarc message bus, which should be one of the
          supported regions. Alternatively, set the [eventarc/location]
          property.

          To set the location attribute:
          + provide the argument message_bus on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property eventarc/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --logging-config=LOGGING_CONFIG
        The logging config of the message bus. LOGGING_CONFIG must be one of:
        NONE, DEBUG, INFO, NOTICE, WARNING, ERROR, CRITICAL, ALERT, EMERGENCY.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-crypto-key
          Remove the previously configured crypto key. The channel will
          continue to be encrypted using Google-managed keys.

       --crypto-key=CRYPTO_KEY
          Fully qualified name of the crypto key to use for customer-managed
          encryption. If this is unspecified, Google-managed keys will be used
          for encryption.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud eventarc message-buses update MESSAGE_BUS_ID --location=LOCATION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud eventarc message-buses update MESSAGE_BUS_ID --location=LOCATION --project=PROJECT_ID --clear-labels \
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

NOTES
    This variant is also available:

        $ gcloud beta eventarc message-buses update
```

### gcloud beta eventarc message-buses create

```text
NAME
    gcloud beta eventarc message-buses create - create an Eventarc message bus

SYNOPSIS
    gcloud beta eventarc message-buses create
        (MESSAGE_BUS : --location=LOCATION) [--async] [--crypto-key=CRYPTO_KEY]
        [--labels=[KEY=VALUE,...]] [--logging-config=LOGGING_CONFIG]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta eventarc message-buses delete

```text
NAME
    gcloud beta eventarc message-buses delete - delete an Eventarc message bus

SYNOPSIS
    gcloud beta eventarc message-buses delete
        (MESSAGE_BUS : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta eventarc message-buses describe

```text
NAME
    gcloud beta eventarc message-buses describe - describe an Eventarc message
        bus

SYNOPSIS
    gcloud beta eventarc message-buses describe
        (MESSAGE_BUS : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta eventarc message-buses list

```text
NAME
    gcloud beta eventarc message-buses list - list Eventarc message buses

SYNOPSIS
    gcloud beta eventarc message-buses list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta eventarc message-buses list-enrollments

```text
NAME
    gcloud beta eventarc message-buses list-enrollments - list Eventarc
        enrollments attached to an Eventarc message bus

SYNOPSIS
    gcloud beta eventarc message-buses list-enrollments
        (MESSAGE_BUS : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta eventarc message-buses publish

```text
NAME
    gcloud beta eventarc message-buses publish - publish to an Eventarc message
        bus

SYNOPSIS
    gcloud beta eventarc message-buses publish
        (MESSAGE_BUS : --location=LOCATION)
        (--avro-message=AVRO_MESSAGE | --json-message=JSON_MESSAGE
          | [--event-data=EVENT_DATA --event-id=EVENT_ID
          --event-source=EVENT_SOURCE --event-type=EVENT_TYPE
          : --event-attributes=[ATTRIBUTE=VALUE,...]]) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta eventarc message-buses update

```text
NAME
    gcloud beta eventarc message-buses update - update an Eventarc message bus

SYNOPSIS
    gcloud beta eventarc message-buses update
        (MESSAGE_BUS : --location=LOCATION) [--async]
        [--logging-config=LOGGING_CONFIG] [--update-labels=[KEY=VALUE,...]]
        [--clear-crypto-key | --crypto-key=CRYPTO_KEY]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud eventarc message-buses create` | `MESSAGE_BUS` | POSITIONAL ARGUMENTS | ID of the message bus or fully qualified identifier for the message bus. |
| `gcloud eventarc message-buses create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the Eventarc message bus, which should be one of the supported regions. |
| `gcloud eventarc message-buses create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud eventarc message-buses create` | `--crypto-key=CRYPTO_KEY` | FLAGS | Fully qualified name of the crypto key to use for customer-managed encryption. |
| `gcloud eventarc message-buses create` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud eventarc message-buses create` | `--logging-config=LOGGING_CONFIG` | FLAGS | The logging config of the message bus. |
| `gcloud eventarc message-buses delete` | `MESSAGE_BUS` | POSITIONAL ARGUMENTS | ID of the message bus or fully qualified identifier for the message bus. |
| `gcloud eventarc message-buses delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the Eventarc message bus, which should be one of the supported regions. |
| `gcloud eventarc message-buses delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud eventarc message-buses describe` | `MESSAGE_BUS` | POSITIONAL ARGUMENTS | ID of the message bus or fully qualified identifier for the message bus. |
| `gcloud eventarc message-buses describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the Eventarc message bus, which should be one of the supported regions. |
| `gcloud eventarc message-buses list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud eventarc message-buses list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud eventarc message-buses list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud eventarc message-buses list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud eventarc message-buses list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud eventarc message-buses list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud eventarc message-buses list-enrollments` | `MESSAGE_BUS` | POSITIONAL ARGUMENTS | ID of the message bus or fully qualified identifier for the message bus. |
| `gcloud eventarc message-buses list-enrollments` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the Eventarc message bus, which should be one of the supported regions. |
| `gcloud eventarc message-buses list-enrollments` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud eventarc message-buses list-enrollments` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud eventarc message-buses list-enrollments` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud eventarc message-buses list-enrollments` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud eventarc message-buses list-enrollments` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud eventarc message-buses publish` | `MESSAGE_BUS` | POSITIONAL ARGUMENTS | ID of the message bus or fully qualified identifier for the message bus. |
| `gcloud eventarc message-buses publish` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the Eventarc message bus, which should be one of the supported regions. |
| `gcloud eventarc message-buses publish` | `--avro-message=AVRO_MESSAGE` | REQUIRED FLAGS | Base64-encoded Avro message to publish to the message bus. |
| `gcloud eventarc message-buses publish` | `--json-message=JSON_MESSAGE` | REQUIRED FLAGS | JSON message to publish to the message bus. |
| `gcloud eventarc message-buses publish` | `--event-data=EVENT_DATA` | REQUIRED FLAGS | Event data of the published event. |
| `gcloud eventarc message-buses publish` | `--event-id=EVENT_ID` | REQUIRED FLAGS | ID of the published event. |
| `gcloud eventarc message-buses publish` | `--event-source=EVENT_SOURCE` | REQUIRED FLAGS | Event source of the published event. |
| `gcloud eventarc message-buses publish` | `--event-type=EVENT_TYPE` | REQUIRED FLAGS | Event type of the published event. |
| `gcloud eventarc message-buses publish` | `--event-attributes=[ATTRIBUTE=VALUE,...]` | REQUIRED FLAGS | Event attributes of the published event. |
| `gcloud eventarc message-buses update` | `MESSAGE_BUS` | POSITIONAL ARGUMENTS | ID of the message bus or fully qualified identifier for the message bus. |
| `gcloud eventarc message-buses update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the Eventarc message bus, which should be one of the supported regions. |
| `gcloud eventarc message-buses update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud eventarc message-buses update` | `--logging-config=LOGGING_CONFIG` | FLAGS | The logging config of the message bus. |
| `gcloud eventarc message-buses update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud eventarc message-buses update` | `--clear-crypto-key` | FLAGS | Remove the previously configured crypto key. |
| `gcloud eventarc message-buses update` | `--crypto-key=CRYPTO_KEY` | FLAGS | Fully qualified name of the crypto key to use for customer-managed encryption. |
| `gcloud eventarc message-buses update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud eventarc message-buses update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `publish` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`MESSAGE_BUS_ID`), also in their descriptions. `EVENT_ID` in the first `publish` example is not an existing resource: it is the ID that you give to the event that the command publishes (`1234` in `gcloud help`).
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud eventarc message-buses update` (added: `MESSAGE_BUS_ID --location=LOCATION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- The `gcloud eventarc message-buses update` example in `gcloud help` names no field to change (it passes only the resource to change and its location); it is kept as in the help, with the placeholders above. Use the update flags on this page to change a field.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/eventarc/message-buses (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
