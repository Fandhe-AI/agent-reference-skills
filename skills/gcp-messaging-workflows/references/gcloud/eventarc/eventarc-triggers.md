---
source: https://docs.cloud.google.com/sdk/gcloud/reference/eventarc/triggers
---

# gcloud eventarc triggers

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud eventarc triggers create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud eventarc triggers create - create an Eventarc trigger

SYNOPSIS
    gcloud eventarc triggers create (TRIGGER : --location=LOCATION)
        ([--event-filters=[ATTRIBUTE=VALUE,...]
          : --event-filters-path-pattern=[ATTRIBUTE=PATH_PATTERN,...]])
        ([--destination-gke-cluster=DESTINATION_GKE_CLUSTER
          --destination-gke-service=DESTINATION_GKE_SERVICE
          : --destination-gke-location=DESTINATION_GKE_LOCATION
          --destination-gke-namespace=DESTINATION_GKE_NAMESPACE
          --destination-gke-path=DESTINATION_GKE_PATH]
          | [--destination-http-endpoint-uri=DESTINATION_HTTP_ENDPOINT_URI
          : --network-attachment=NETWORK_ATTACHMENT]
          | [--destination-run-service=DESTINATION_RUN_SERVICE
          : --destination-run-path=DESTINATION_RUN_PATH
          --destination-run-region=DESTINATION_RUN_REGION]
          | [--destination-workflow=DESTINATION_WORKFLOW
          : --destination-workflow-location=DESTINATION_WORKFLOW_LOCATION])
        [--async] [--channel=CHANNEL]
        [--event-data-content-type=EVENT_DATA_CONTENT_TYPE]
        [--labels=[KEY=VALUE,...]] [--max-retry-attempts=MAX_RETRY_ATTEMPTS]
        [--service-account=SERVICE_ACCOUNT] [--transport-topic=TRANSPORT_TOPIC]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an Eventarc trigger.

EXAMPLES
    To create a new trigger my-trigger for events of type
    google.cloud.pubsub.topic.v1.messagePublished with destination Cloud Run
    service my-service, run:

        $ gcloud eventarc triggers create my-trigger \
             --event-filters="type=google.cloud.pubsub.topic.v1.messagePublished" --destination-run-service=my-service \
             --project=PROJECT_ID \
             --location=LOCATION

POSITIONAL ARGUMENTS
     Trigger resource - The trigger to create. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument trigger on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TRIGGER
          ID of the trigger or fully qualified identifier for the trigger.

          To set the trigger attribute:
          + provide the argument trigger on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the Eventarc trigger, which should be either global
          or one of the supported regions. Alternatively, set the
          [eventarc/location] property.

          To set the location attribute:
          + provide the argument trigger on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property eventarc/location.

REQUIRED FLAGS
     Flags for specifying event filters.

     --event-filters=[ATTRIBUTE=VALUE,...]
        The trigger's list of filters that apply to CloudEvents attributes.
        This flag can be repeated to add more filters to the list. Only events
        that match all these filters will be sent to the destination. The
        filters must include the type attribute, as well as any other
        attributes that are expected for the chosen type.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --event-filters-path-pattern=[ATTRIBUTE=PATH_PATTERN,...]
        The trigger's list of filters in path pattern format that apply to
        CloudEvent attributes. This flag can be repeated to add more filters to
        the list. Only events that match all these filters will be sent to the
        destination. Currently, path pattern format is only available for the
        resourceName attribute for Cloud Audit Log events.

     Flags for specifying the destination to which events should be sent.

     Exactly one of these must be specified:

       Flags for specifying a GKE service destination.

       --destination-gke-cluster=DESTINATION_GKE_CLUSTER
          Name of the GKE cluster that the destination GKE service is running
          in. The cluster must be in the same project as the trigger.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --destination-gke-service=DESTINATION_GKE_SERVICE
          Name of the destination GKE service that receives the events for the
          trigger.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --destination-gke-location=DESTINATION_GKE_LOCATION
          Location of the GKE cluster that the destination GKE service is
          running in. If not specified, it is assumed that the cluster is a
          regional cluster and is in the same region as the trigger.

       --destination-gke-namespace=DESTINATION_GKE_NAMESPACE
          Namespace that the destination GKE service is running in. If not
          specified, the default namespace is used.

       --destination-gke-path=DESTINATION_GKE_PATH
          Relative path on the destination GKE service to which the events for
          the trigger should be sent. Examples: /route, route, route/subroute.

       Flags for specifying a HTTP Endpoint destination.

       --destination-http-endpoint-uri=DESTINATION_HTTP_ENDPOINT_URI
          URI that the destination HTTP Endpoint is connecting to.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Flags for specifying a Network Config for the destination.

       --network-attachment=NETWORK_ATTACHMENT
          The network attachment associated with the trigger that allows access
          to the destination VPC.

       Flags for specifying a Cloud Run fully-managed resource destination.

       --destination-run-service=DESTINATION_RUN_SERVICE
          Name of the Cloud Run fully-managed service that receives the events
          for the trigger. The service must be in the same project as the
          trigger.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --destination-run-path=DESTINATION_RUN_PATH
          Relative path on the destination Cloud Run service to which the
          events for the trigger should be sent. Examples: /route, route,
          route/subroute.

       --destination-run-region=DESTINATION_RUN_REGION
          Region in which the destination Cloud Run service can be found. If
          not specified, it is assumed that the service is in the same region
          as the trigger.

       Flags for specifying a Cloud Workflows destination.

       --destination-workflow=DESTINATION_WORKFLOW
          ID of the workflow that receives the events for the trigger. The
          workflow must be in the same project as the trigger.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --destination-workflow-location=DESTINATION_WORKFLOW_LOCATION
          Location that the destination workflow is running in. If not
          specified, it is assumed that the workflow is in the same location as
          the trigger.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     Flags for specifying the event source.

     Channel resource - The channel to use in the trigger. The channel is
     needed only if trigger is created for a third-party provider. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --channel on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --channel on the command line with a fully
        specified name;
      * provide the argument --location on the command line;
      * set the property eventarc/location.

     --channel=CHANNEL
        ID of the channel or fully qualified identifier for the channel.

        To set the channel attribute:
        * provide the argument --channel on the command line.

     --event-data-content-type=EVENT_DATA_CONTENT_TYPE
        Depending on the event provider, you can specify the encoding of the
        event data payload that will be delivered to your destination, to
        either be encoded in application/json or application/protobuf. The
        default encoding is application/json. Note that for custom sources or
        third-party providers, or for direct events from Cloud Pub/Sub, this
        formatting option is not supported.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     The retry policy configuration for the trigger. Can only be set for Cloud
     Run destinations.

     --max-retry-attempts=MAX_RETRY_ATTEMPTS
        The maximum number of delivery attempts. The only valid value is 1.

     --service-account=SERVICE_ACCOUNT
        The IAM service account email associated with the trigger.

     Pub/Sub topic resource - The Cloud Pub/Sub topic to use for the trigger's
     transport intermediary. This feature is currently only available for
     triggers of event type google.cloud.pubsub.topic.v1.messagePublished. The
     topic must be in the same project as the trigger. If not specified, a
     transport topic will be created. This represents a Cloud resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument --transport-topic on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --transport-topic=TRANSPORT_TOPIC
        ID of the Pub/Sub topic or fully qualified identifier for the Pub/Sub
        topic.

        To set the transport-topic attribute:
        * provide the argument --transport-topic on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud eventarc triggers delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TRIGGER_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud eventarc triggers delete - delete an Eventarc trigger

SYNOPSIS
    gcloud eventarc triggers delete (TRIGGER : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an Eventarc trigger.

EXAMPLES
    To delete the trigger TRIGGER_ID, run:

        $ gcloud eventarc triggers delete TRIGGER_ID \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Trigger resource - The trigger to delete. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument trigger on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TRIGGER
          ID of the trigger or fully qualified identifier for the trigger.

          To set the trigger attribute:
          + provide the argument trigger on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the Eventarc trigger, which should be either global
          or one of the supported regions. Alternatively, set the
          [eventarc/location] property.

          To set the location attribute:
          + provide the argument trigger on the command line with a fully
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
```

### gcloud eventarc triggers describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TRIGGER_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud eventarc triggers describe - describe an Eventarc trigger

SYNOPSIS
    gcloud eventarc triggers describe (TRIGGER : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an Eventarc trigger.

EXAMPLES
    To describe the trigger TRIGGER_ID, run:

        $ gcloud eventarc triggers describe TRIGGER_ID \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Trigger resource - The trigger to describe. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument trigger on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TRIGGER
          ID of the trigger or fully qualified identifier for the trigger.

          To set the trigger attribute:
          + provide the argument trigger on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the Eventarc trigger, which should be either global
          or one of the supported regions. Alternatively, set the
          [eventarc/location] property.

          To set the location attribute:
          + provide the argument trigger on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property eventarc/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud eventarc triggers list

```text
NAME
    gcloud eventarc triggers list - list Eventarc triggers

SYNOPSIS
    gcloud eventarc triggers list [--location=LOCATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Eventarc triggers.

EXAMPLES
    To list all triggers in location us-central1, run:

        $ gcloud eventarc triggers list --location=us-central1

    To list all triggers in all locations, run:

        $ gcloud eventarc triggers list --location=-

    or

        $ gcloud eventarc triggers list

FLAGS
     Location resource - The location for which to list triggers. This should
     be either global or one of the supported regions. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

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
```

### gcloud eventarc triggers update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`TRIGGER_ID --location=LOCATION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TRIGGER_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud eventarc triggers update - update an Eventarc trigger

SYNOPSIS
    gcloud eventarc triggers update (TRIGGER : --location=LOCATION) [--async]
        [--event-data-content-type=EVENT_DATA_CONTENT_TYPE]
        [--update-labels=[KEY=VALUE,...]]
        [--event-filters=[ATTRIBUTE=VALUE,...]
          --event-filters-path-pattern=[ATTRIBUTE=PATH_PATTERN,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--clear-max-retry-attempts | --max-retry-attempts=MAX_RETRY_ATTEMPTS]
        [--clear-service-account | --service-account=SERVICE_ACCOUNT]
        [--destination-gke-namespace=DESTINATION_GKE_NAMESPACE
          --destination-gke-service=DESTINATION_GKE_SERVICE
          --clear-destination-gke-path
          | --destination-gke-path=DESTINATION_GKE_PATH
          | --destination-run-region=DESTINATION_RUN_REGION
          --destination-run-service=DESTINATION_RUN_SERVICE
          --clear-destination-run-path
          | --destination-run-path=DESTINATION_RUN_PATH
          | --destination-workflow=DESTINATION_WORKFLOW
          --destination-workflow-location=DESTINATION_WORKFLOW_LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an Eventarc trigger.

EXAMPLES
    To update the trigger TRIGGER_ID by setting its destination Cloud Run
    service to my-service, run:

        $ gcloud eventarc triggers update TRIGGER_ID \
             --destination-run-service=my-service \
             --project=PROJECT_ID \
             --location=LOCATION

POSITIONAL ARGUMENTS
     Trigger resource - The trigger to update. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument trigger on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TRIGGER
          ID of the trigger or fully qualified identifier for the trigger.

          To set the trigger attribute:
          + provide the argument trigger on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the Eventarc trigger, which should be either global
          or one of the supported regions. Alternatively, set the
          [eventarc/location] property.

          To set the location attribute:
          + provide the argument trigger on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property eventarc/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --event-data-content-type=EVENT_DATA_CONTENT_TYPE
        Depending on the event provider, you can specify the encoding of the
        event data payload that will be delivered to your destination, to
        either be encoded in application/json or application/protobuf. The
        default encoding is application/json. Note that for custom sources or
        third-party providers, or for direct events from Cloud Pub/Sub, this
        formatting option is not supported.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --event-filters=[ATTRIBUTE=VALUE,...]
        The trigger's list of filters that apply to CloudEvents attributes.
        This flag can be repeated to add more filters to the list. Only events
        that match all these filters will be sent to the destination. The
        filters must include the type attribute, as well as any other
        attributes that are expected for the chosen type.

     --event-filters-path-pattern=[ATTRIBUTE=PATH_PATTERN,...]
        The trigger's list of filters in path pattern format that apply to
        CloudEvent attributes. This flag can be repeated to add more filters to
        the list. Only events that match all these filters will be sent to the
        destination. Currently, path pattern format is only available for the
        resourceName attribute for Cloud Audit Log events.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud eventarc triggers update TRIGGER_ID --location=LOCATION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud eventarc triggers update TRIGGER_ID --location=LOCATION --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     The retry policy configuration for the trigger. Can only be set for Cloud
     Run destinations.

     At most one of these can be specified:

       --clear-max-retry-attempts
          Clear the maximum number of delivery attempts for the trigger.

       --max-retry-attempts=MAX_RETRY_ATTEMPTS
          The maximum number of delivery attempts. The only valid value is 1.

     At most one of these can be specified:

       --clear-service-account
          Clear the IAM service account associated with the trigger.

       --service-account=SERVICE_ACCOUNT
          The IAM service account email associated with the trigger.

     Flags for updating the destination to which events should be sent.

     At most one of these can be specified:

       Flags for updating a GKE service destination.

       --destination-gke-namespace=DESTINATION_GKE_NAMESPACE
          Namespace that the destination GKE service is running in. If not
          specified, the default namespace is used.

       --destination-gke-service=DESTINATION_GKE_SERVICE
          Name of the destination GKE service that receives the events for the
          trigger.

       At most one of these can be specified:

         --clear-destination-gke-path
            Clear the relative path on the destination GKE service to which the
            events for the trigger should be sent.

         --destination-gke-path=DESTINATION_GKE_PATH
            Relative path on the destination GKE service to which the events
            for the trigger should be sent. Examples: /route, route,
            route/subroute.

       Flags for updating a Cloud Run fully-managed resource destination.

       --destination-run-region=DESTINATION_RUN_REGION
          Region in which the destination Cloud Run service can be found. If
          not specified, it is assumed that the service is in the same region
          as the trigger.

       --destination-run-service=DESTINATION_RUN_SERVICE
          Name of the Cloud Run fully-managed service that receives the events
          for the trigger. The service must be in the same project as the
          trigger.

       At most one of these can be specified:

         --clear-destination-run-path
            Clear the relative path on the destination Cloud Run service to
            which the events for the trigger should be sent.

         --destination-run-path=DESTINATION_RUN_PATH
            Relative path on the destination Cloud Run service to which the
            events for the trigger should be sent. Examples: /route, route,
            route/subroute.

       Flags for updating a Cloud Workflows destination.

       --destination-workflow=DESTINATION_WORKFLOW
          ID of the workflow that receives the events for the trigger. The
          workflow must be in the same project as the trigger.

       --destination-workflow-location=DESTINATION_WORKFLOW_LOCATION
          Location that the destination workflow is running in. If not
          specified, it is assumed that the workflow is in the same location as
          the trigger.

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
| `gcloud eventarc triggers create` | `TRIGGER` | POSITIONAL ARGUMENTS | ID of the trigger or fully qualified identifier for the trigger. |
| `gcloud eventarc triggers create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the Eventarc trigger, which should be either global or one of the supported regions. |
| `gcloud eventarc triggers create` | `--event-filters=[ATTRIBUTE=VALUE,...]` | REQUIRED FLAGS | The trigger's list of filters that apply to CloudEvents attributes. |
| `gcloud eventarc triggers create` | `--event-filters-path-pattern=[ATTRIBUTE=PATH_PATTERN,...]` | REQUIRED FLAGS | The trigger's list of filters in path pattern format that apply to CloudEvent attributes. |
| `gcloud eventarc triggers create` | `--destination-gke-cluster=DESTINATION_GKE_CLUSTER` | REQUIRED FLAGS | Name of the GKE cluster that the destination GKE service is running in. |
| `gcloud eventarc triggers create` | `--destination-gke-service=DESTINATION_GKE_SERVICE` | REQUIRED FLAGS | Name of the destination GKE service that receives the events for the trigger. |
| `gcloud eventarc triggers create` | `--destination-gke-location=DESTINATION_GKE_LOCATION` | REQUIRED FLAGS | Location of the GKE cluster that the destination GKE service is running in. |
| `gcloud eventarc triggers create` | `--destination-gke-namespace=DESTINATION_GKE_NAMESPACE` | REQUIRED FLAGS | Namespace that the destination GKE service is running in. |
| `gcloud eventarc triggers create` | `--destination-gke-path=DESTINATION_GKE_PATH` | REQUIRED FLAGS | Relative path on the destination GKE service to which the events for the trigger should be sent. |
| `gcloud eventarc triggers create` | `--destination-http-endpoint-uri=DESTINATION_HTTP_ENDPOINT_URI` | REQUIRED FLAGS | URI that the destination HTTP Endpoint is connecting to. |
| `gcloud eventarc triggers create` | `--network-attachment=NETWORK_ATTACHMENT` | REQUIRED FLAGS | The network attachment associated with the trigger that allows access to the destination VPC. |
| `gcloud eventarc triggers create` | `--destination-run-service=DESTINATION_RUN_SERVICE` | REQUIRED FLAGS | Name of the Cloud Run fully-managed service that receives the events for the trigger. |
| `gcloud eventarc triggers create` | `--destination-run-path=DESTINATION_RUN_PATH` | REQUIRED FLAGS | Relative path on the destination Cloud Run service to which the events for the trigger should be sent. |
| `gcloud eventarc triggers create` | `--destination-run-region=DESTINATION_RUN_REGION` | REQUIRED FLAGS | Region in which the destination Cloud Run service can be found. |
| `gcloud eventarc triggers create` | `--destination-workflow=DESTINATION_WORKFLOW` | REQUIRED FLAGS | ID of the workflow that receives the events for the trigger. |
| `gcloud eventarc triggers create` | `--destination-workflow-location=DESTINATION_WORKFLOW_LOCATION` | REQUIRED FLAGS | Location that the destination workflow is running in. |
| `gcloud eventarc triggers create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud eventarc triggers create` | `--channel=CHANNEL` | OPTIONAL FLAGS | ID of the channel or fully qualified identifier for the channel. |
| `gcloud eventarc triggers create` | `--event-data-content-type=EVENT_DATA_CONTENT_TYPE` | OPTIONAL FLAGS | Depending on the event provider, you can specify the encoding of the event data payload that will be delivered to your destination, to either be encoded in application/json or application/protobuf. |
| `gcloud eventarc triggers create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud eventarc triggers create` | `--max-retry-attempts=MAX_RETRY_ATTEMPTS` | OPTIONAL FLAGS | The maximum number of delivery attempts. |
| `gcloud eventarc triggers create` | `--service-account=SERVICE_ACCOUNT` | OPTIONAL FLAGS | The IAM service account email associated with the trigger. |
| `gcloud eventarc triggers create` | `--transport-topic=TRANSPORT_TOPIC` | OPTIONAL FLAGS | ID of the Pub/Sub topic or fully qualified identifier for the Pub/Sub topic. |
| `gcloud eventarc triggers delete` | `TRIGGER` | POSITIONAL ARGUMENTS | ID of the trigger or fully qualified identifier for the trigger. |
| `gcloud eventarc triggers delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the Eventarc trigger, which should be either global or one of the supported regions. |
| `gcloud eventarc triggers delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud eventarc triggers describe` | `TRIGGER` | POSITIONAL ARGUMENTS | ID of the trigger or fully qualified identifier for the trigger. |
| `gcloud eventarc triggers describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the Eventarc trigger, which should be either global or one of the supported regions. |
| `gcloud eventarc triggers list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud eventarc triggers list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud eventarc triggers list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud eventarc triggers list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud eventarc triggers list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud eventarc triggers list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud eventarc triggers update` | `TRIGGER` | POSITIONAL ARGUMENTS | ID of the trigger or fully qualified identifier for the trigger. |
| `gcloud eventarc triggers update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the Eventarc trigger, which should be either global or one of the supported regions. |
| `gcloud eventarc triggers update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud eventarc triggers update` | `--event-data-content-type=EVENT_DATA_CONTENT_TYPE` | FLAGS | Depending on the event provider, you can specify the encoding of the event data payload that will be delivered to your destination, to either be encoded in application/json or application/protobuf. |
| `gcloud eventarc triggers update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud eventarc triggers update` | `--event-filters=[ATTRIBUTE=VALUE,...]` | FLAGS | The trigger's list of filters that apply to CloudEvents attributes. |
| `gcloud eventarc triggers update` | `--event-filters-path-pattern=[ATTRIBUTE=PATH_PATTERN,...]` | FLAGS | The trigger's list of filters in path pattern format that apply to CloudEvent attributes. |
| `gcloud eventarc triggers update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud eventarc triggers update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud eventarc triggers update` | `--clear-max-retry-attempts` | FLAGS | Clear the maximum number of delivery attempts for the trigger. |
| `gcloud eventarc triggers update` | `--max-retry-attempts=MAX_RETRY_ATTEMPTS` | FLAGS | The maximum number of delivery attempts. |
| `gcloud eventarc triggers update` | `--clear-service-account` | FLAGS | Clear the IAM service account associated with the trigger. |
| `gcloud eventarc triggers update` | `--service-account=SERVICE_ACCOUNT` | FLAGS | The IAM service account email associated with the trigger. |
| `gcloud eventarc triggers update` | `--destination-gke-namespace=DESTINATION_GKE_NAMESPACE` | FLAGS | Namespace that the destination GKE service is running in. |
| `gcloud eventarc triggers update` | `--destination-gke-service=DESTINATION_GKE_SERVICE` | FLAGS | Name of the destination GKE service that receives the events for the trigger. |
| `gcloud eventarc triggers update` | `--clear-destination-gke-path` | FLAGS | Clear the relative path on the destination GKE service to which the events for the trigger should be sent. |
| `gcloud eventarc triggers update` | `--destination-gke-path=DESTINATION_GKE_PATH` | FLAGS | Relative path on the destination GKE service to which the events for the trigger should be sent. |
| `gcloud eventarc triggers update` | `--destination-run-region=DESTINATION_RUN_REGION` | FLAGS | Region in which the destination Cloud Run service can be found. |
| `gcloud eventarc triggers update` | `--destination-run-service=DESTINATION_RUN_SERVICE` | FLAGS | Name of the Cloud Run fully-managed service that receives the events for the trigger. |
| `gcloud eventarc triggers update` | `--clear-destination-run-path` | FLAGS | Clear the relative path on the destination Cloud Run service to which the events for the trigger should be sent. |
| `gcloud eventarc triggers update` | `--destination-run-path=DESTINATION_RUN_PATH` | FLAGS | Relative path on the destination Cloud Run service to which the events for the trigger should be sent. |
| `gcloud eventarc triggers update` | `--destination-workflow=DESTINATION_WORKFLOW` | FLAGS | ID of the workflow that receives the events for the trigger. |
| `gcloud eventarc triggers update` | `--destination-workflow-location=DESTINATION_WORKFLOW_LOCATION` | FLAGS | Location that the destination workflow is running in. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`TRIGGER_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud eventarc triggers update` (added: `TRIGGER_ID --location=LOCATION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it. Those that omit the `--location` that the SYNOPSIS requires with the short ID (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/eventarc/triggers (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
