---
source: https://docs.cloud.google.com/sdk/gcloud/reference/eventarc/enrollments
---

# gcloud eventarc enrollments

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud eventarc enrollments create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DESTINATION_PIPELINE_ID`, `MESSAGE_BUS_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud eventarc enrollments create - create an Eventarc enrollment

SYNOPSIS
    gcloud eventarc enrollments create (ENROLLMENT : --location=LOCATION)
        --cel-match=CEL_MATCH --destination-pipeline=DESTINATION_PIPELINE
        (--message-bus=MESSAGE_BUS : --message-bus-project=MESSAGE_BUS_PROJECT)
        [--async] [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an Eventarc enrollment.

EXAMPLES
    To create a new enrollment my-enrollment in location us-central1 for
    message-bus MESSAGE_BUS_ID with cel matching expression message.type ==
    "google.cloud.pubsub.topic.v1.messagePublished" and destination pipeline
    DESTINATION_PIPELINE_ID, run:

        $ gcloud eventarc enrollments create my-enrollment \
             --location=us-central1 --message-bus=MESSAGE_BUS_ID \
             --cel-match="message.type == 'google.cloud.pubsub.topic.v1.messagePublished'" \
             --destination-pipeline=DESTINATION_PIPELINE_ID \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Enrollment resource - The enrollment to create. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument enrollment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENROLLMENT
          ID of the enrollment or fully qualified identifier for the
          enrollment.

          To set the enrollment attribute:
          + provide the argument enrollment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the Eventarc enrollment, which should be one of the
          supported regions. Alternatively, set the [eventarc/location]
          property.

          To set the location attribute:
          + provide the argument enrollment on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property eventarc/location.

REQUIRED FLAGS
     --cel-match=CEL_MATCH
        The cel match expression for the enrollment.

     --destination-pipeline=DESTINATION_PIPELINE
        ID of the destination pipeline or fully qualified identifier for the
        destination pipeline.

        To set the pipeline attribute:
        * provide the argument --destination-pipeline on the command line.

     Message bus resource - The message bus to which the enrollment attaches.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the location attribute:
      * provide the argument --message-bus on the command line with a fully
        specified name;
      * provide the argument --location on the command line;
      * set the property eventarc/location.

     This must be specified.

       --message-bus=MESSAGE_BUS
          ID of the message bus or fully qualified identifier for the message
          bus.

          To set the message-bus attribute:
          + provide the argument --message-bus on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --message-bus-project=MESSAGE_BUS_PROJECT
          Project ID of the Google Cloud project for the message bus.

          To set the project attribute:
          + provide the argument --message-bus on the command line with a
            fully specified name;
          + provide the argument --message-bus-project on the command line;
          + provide the argument --project on the command line;
          + set the property core/project.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta eventarc enrollments create
```

### gcloud eventarc enrollments delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENROLLMENT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud eventarc enrollments delete - delete an Eventarc enrollment

SYNOPSIS
    gcloud eventarc enrollments delete (ENROLLMENT : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an Eventarc enrollment.

EXAMPLES
    To delete the enrollment ENROLLMENT_ID in location us-central1, run:

        $ gcloud eventarc enrollments delete ENROLLMENT_ID \
             --location=us-central1 \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Enrollment resource - Enrollment to delete. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument enrollment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENROLLMENT
          ID of the enrollment or fully qualified identifier for the
          enrollment.

          To set the enrollment attribute:
          + provide the argument enrollment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the Eventarc enrollment, which should be one of the
          supported regions. Alternatively, set the [eventarc/location]
          property.

          To set the location attribute:
          + provide the argument enrollment on the command line with a fully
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

        $ gcloud beta eventarc enrollments delete
```

### gcloud eventarc enrollments describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENROLLMENT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud eventarc enrollments describe - describe an Eventarc enrollment

SYNOPSIS
    gcloud eventarc enrollments describe (ENROLLMENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an Eventarc enrollment.

EXAMPLES
    To describe the enrollment ENROLLMENT_ID in location us-central1, run:

        $ gcloud eventarc enrollments describe ENROLLMENT_ID \
             --location=us-central1 \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Enrollment resource - Enrollment to describe. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument enrollment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENROLLMENT
          ID of the enrollment or fully qualified identifier for the
          enrollment.

          To set the enrollment attribute:
          + provide the argument enrollment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the Eventarc enrollment, which should be one of the
          supported regions. Alternatively, set the [eventarc/location]
          property.

          To set the location attribute:
          + provide the argument enrollment on the command line with a fully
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

        $ gcloud beta eventarc enrollments describe
```

### gcloud eventarc enrollments list

```text
NAME
    gcloud eventarc enrollments list - list Eventarc enrollments

SYNOPSIS
    gcloud eventarc enrollments list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Eventarc enrollments.

EXAMPLES
    To list all enrollments in location us-central1, run:

        $ gcloud eventarc enrollments list --location=us-central1

    To list all enrollments in all locations, run:

        $ gcloud eventarc enrollments list --location=-

    or

        $ gcloud eventarc enrollments list

FLAGS
     Location resource - The location for which to list enrollments. This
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

        $ gcloud beta eventarc enrollments list
```

### gcloud eventarc enrollments update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`ENROLLMENT_ID --location=LOCATION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENROLLMENT_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud eventarc enrollments update - update an Eventarc enrollment

SYNOPSIS
    gcloud eventarc enrollments update (ENROLLMENT : --location=LOCATION)
        [--async] [--cel-match=CEL_MATCH]
        [--destination-pipeline=DESTINATION_PIPELINE]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an Eventarc enrollment.

EXAMPLES
    To update the enrollment ENROLLMENT_ID with a new CEL expression
    message.type == 'google.cloud.pubsub.topic.v1.messagePublished', run:

        $ gcloud eventarc enrollments update ENROLLMENT_ID \
             --location=us-central1 \
             --cel-match="message.type == 'google.cloud.pubsub.topic.v1.messagePublished'" \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Enrollment resource - The enrollment to update. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument enrollment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENROLLMENT
          ID of the enrollment or fully qualified identifier for the
          enrollment.

          To set the enrollment attribute:
          + provide the argument enrollment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the Eventarc enrollment, which should be one of the
          supported regions. Alternatively, set the [eventarc/location]
          property.

          To set the location attribute:
          + provide the argument enrollment on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property eventarc/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --cel-match=CEL_MATCH
        The cel match expression for the enrollment.

     --destination-pipeline=DESTINATION_PIPELINE
        ID of the pipeline or fully qualified identifier for the pipeline.

        To set the pipeline attribute:
        * provide the argument --destination-pipeline on the command line.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud eventarc enrollments update ENROLLMENT_ID --location=LOCATION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud eventarc enrollments update ENROLLMENT_ID --location=LOCATION --project=PROJECT_ID --clear-labels \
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

        $ gcloud beta eventarc enrollments update
```

### gcloud beta eventarc enrollments create

```text
NAME
    gcloud beta eventarc enrollments create - create an Eventarc enrollment

SYNOPSIS
    gcloud beta eventarc enrollments create (ENROLLMENT : --location=LOCATION)
        --cel-match=CEL_MATCH --destination-pipeline=DESTINATION_PIPELINE
        (--message-bus=MESSAGE_BUS : --message-bus-project=MESSAGE_BUS_PROJECT)
        [--async] [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta eventarc enrollments delete

```text
NAME
    gcloud beta eventarc enrollments delete - delete an Eventarc enrollment

SYNOPSIS
    gcloud beta eventarc enrollments delete (ENROLLMENT : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta eventarc enrollments describe

```text
NAME
    gcloud beta eventarc enrollments describe - describe an Eventarc enrollment

SYNOPSIS
    gcloud beta eventarc enrollments describe
        (ENROLLMENT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta eventarc enrollments list

```text
NAME
    gcloud beta eventarc enrollments list - list Eventarc enrollments

SYNOPSIS
    gcloud beta eventarc enrollments list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta eventarc enrollments update

```text
NAME
    gcloud beta eventarc enrollments update - update an Eventarc enrollment

SYNOPSIS
    gcloud beta eventarc enrollments update (ENROLLMENT : --location=LOCATION)
        [--async] [--cel-match=CEL_MATCH]
        [--destination-pipeline=DESTINATION_PIPELINE]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud eventarc enrollments create` | `ENROLLMENT` | POSITIONAL ARGUMENTS | ID of the enrollment or fully qualified identifier for the enrollment. |
| `gcloud eventarc enrollments create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the Eventarc enrollment, which should be one of the supported regions. |
| `gcloud eventarc enrollments create` | `--cel-match=CEL_MATCH` | REQUIRED FLAGS | The cel match expression for the enrollment. |
| `gcloud eventarc enrollments create` | `--destination-pipeline=DESTINATION_PIPELINE` | REQUIRED FLAGS | ID of the destination pipeline or fully qualified identifier for the destination pipeline. |
| `gcloud eventarc enrollments create` | `--message-bus=MESSAGE_BUS` | REQUIRED FLAGS | ID of the message bus or fully qualified identifier for the message bus. |
| `gcloud eventarc enrollments create` | `--message-bus-project=MESSAGE_BUS_PROJECT` | REQUIRED FLAGS | Project ID of the Google Cloud project for the message bus. |
| `gcloud eventarc enrollments create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud eventarc enrollments create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud eventarc enrollments delete` | `ENROLLMENT` | POSITIONAL ARGUMENTS | ID of the enrollment or fully qualified identifier for the enrollment. |
| `gcloud eventarc enrollments delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the Eventarc enrollment, which should be one of the supported regions. |
| `gcloud eventarc enrollments delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud eventarc enrollments describe` | `ENROLLMENT` | POSITIONAL ARGUMENTS | ID of the enrollment or fully qualified identifier for the enrollment. |
| `gcloud eventarc enrollments describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the Eventarc enrollment, which should be one of the supported regions. |
| `gcloud eventarc enrollments list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud eventarc enrollments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud eventarc enrollments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud eventarc enrollments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud eventarc enrollments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud eventarc enrollments list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud eventarc enrollments update` | `ENROLLMENT` | POSITIONAL ARGUMENTS | ID of the enrollment or fully qualified identifier for the enrollment. |
| `gcloud eventarc enrollments update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the Eventarc enrollment, which should be one of the supported regions. |
| `gcloud eventarc enrollments update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud eventarc enrollments update` | `--cel-match=CEL_MATCH` | FLAGS | The cel match expression for the enrollment. |
| `gcloud eventarc enrollments update` | `--destination-pipeline=DESTINATION_PIPELINE` | FLAGS | ID of the pipeline or fully qualified identifier for the pipeline. |
| `gcloud eventarc enrollments update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud eventarc enrollments update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud eventarc enrollments update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DESTINATION_PIPELINE_ID`, `ENROLLMENT_ID`, `MESSAGE_BUS_ID`), also in their descriptions.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud eventarc enrollments update` (added: `ENROLLMENT_ID --location=LOCATION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Corrected from the official docs (the help text above differs only where marked Adapted): the `create` and `update` examples match `message.type == 'google.cloud.pubsub.topic.v1.messagePublished'`, but Eventarc Advanced does not support direct events from Cloud Pub/Sub (https://docs.cloud.google.com/eventarc/docs/event-types, retrieved 2026-11-18), so an enrollment with this expression matches no Google-sourced Pub/Sub events; use an event type that Eventarc Advanced supports, for example `google.cloud.dataflow.job.v1beta3.statusChanged` (the example of https://docs.cloud.google.com/eventarc/advanced/docs/receive-events/create-enrollment), or a type that your own publisher sends to the bus.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/eventarc/enrollments (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
