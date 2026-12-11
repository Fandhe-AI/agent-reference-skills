---
source: https://docs.cloud.google.com/sdk/gcloud/reference/managed-kafka/consumer-groups
---

# gcloud managed-kafka consumer-groups

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud managed-kafka consumer-groups delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud managed-kafka consumer-groups delete - delete a Managed Service for
        Apache Kafka consumer group

SYNOPSIS
    gcloud managed-kafka consumer-groups delete
        (CONSUMER_GROUP : --cluster=CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Managed Service for Apache Kafka consumer group.

EXAMPLES
    To delete a consumer group in a cluster named mycluster located in
    us-central1, run the following:

        $ gcloud managed-kafka consumer-groups delete myconsumergroup \
            --cluster=mycluster --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Consumer group resource - Identifies the consumer group for deletion. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument consumer_group on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONSUMER_GROUP
          ID of the consumer_group or fully qualified identifier for the
          consumer_group.

          To set the consumer_group attribute:
          + provide the argument consumer_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The cluster name.

          To set the cluster attribute:
          + provide the argument consumer_group on the command line with a
            fully specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument consumer_group on the command line with a
            fully specified name;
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

        $ gcloud alpha managed-kafka consumer-groups delete

        $ gcloud beta managed-kafka consumer-groups delete
```

### gcloud managed-kafka consumer-groups describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud managed-kafka consumer-groups describe - describe a Managed Service
        for Apache Kafka consumer group

SYNOPSIS
    gcloud managed-kafka consumer-groups describe
        (CONSUMER_GROUP : --cluster=CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Managed Service for Apache Kafka consumer group.

EXAMPLES
    To describe a consumer group in a cluster named mycluster located in
    us-central1, run the following:

        $ gcloud managed-kafka consumer-groups describe myconsumergroup \
            --cluster=mycluster --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Consumer group resource - Identifies the consumer group for details to be
     displayed. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument consumer_group on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONSUMER_GROUP
          ID of the consumer_group or fully qualified identifier for the
          consumer_group.

          To set the consumer_group attribute:
          + provide the argument consumer_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The cluster name.

          To set the cluster attribute:
          + provide the argument consumer_group on the command line with a
            fully specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument consumer_group on the command line with a
            fully specified name;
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

        $ gcloud alpha managed-kafka consumer-groups describe

        $ gcloud beta managed-kafka consumer-groups describe
```

### gcloud managed-kafka consumer-groups list

```text
NAME
    gcloud managed-kafka consumer-groups list - list all Managed Service for
        Apache Kafka consumer groups in a given cluster and location

SYNOPSIS
    gcloud managed-kafka consumer-groups list (CLUSTER : --location=LOCATION)
        [--view=VIEW] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Managed Service for Apache Kafka consumer groups in a given
    cluster and location. To specify the maximum number of consumer groups to
    list, use the --limit flag.

EXAMPLES
    To list all consumer groups in a cluster named mycluster located in
    us-central1, run the following:

        $ gcloud managed-kafka consumer-groups list mycluster \
            --location=us-central1

POSITIONAL ARGUMENTS
     Cluster resource - Identifies the cluster which contains all the consumer
     groups to be listed. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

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
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --view=VIEW
        The level of detail to return for consumer groups. VIEW must be one of:

         basic
            Include only the names of consumer groups.
         full
            Include all available fields (topics, partitions).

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

        $ gcloud alpha managed-kafka consumer-groups list

        $ gcloud beta managed-kafka consumer-groups list
```

### gcloud managed-kafka consumer-groups update

```text
NAME
    gcloud managed-kafka consumer-groups update - update a Managed Service for
        Apache Kafka consumer group

SYNOPSIS
    gcloud managed-kafka consumer-groups update
        (CONSUMER_GROUP : --cluster=CLUSTER --location=LOCATION)
        --topics-file=JSON|YAML|FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Managed Service for Apache Kafka consumer group.

EXAMPLES
    To specify a file for updating the topics of a consumer group, run the
    following:

        $gcloud managed-kafka consumer-groups update myconsumergroup |
            --cluster=mycluster \
            --location=us-central1 \
            --topics-file=topics.json

    To update the topics of a consumer group with inline JSON, run the
    following:

        $gcloud managed-kafka consumer-groups update myconsumergroup |
            --cluster=mycluster \
            --location=us-central1 \
            --topics-file='{"topic":{"partitions":{"0":{"offset":1,"metadata":"metadata"}}}}'

POSITIONAL ARGUMENTS
     Consumer group resource - Identifies the consumer group to be updated. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument consumer_group on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CONSUMER_GROUP
          ID of the consumer_group or fully qualified identifier for the
          consumer_group.

          To set the consumer_group attribute:
          + provide the argument consumer_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The cluster name.

          To set the cluster attribute:
          + provide the argument consumer_group on the command line with a
            fully specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument consumer_group on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --topics-file=JSON|YAML|FILE
        The path to the JSON or YAML file containing the configuration of the
        topics to be updated for the consumer group. This also supports inline
        JSON or YAML. Required, sets topics_file value.

        Input Example:

            --topics-file=string

        File Example:

            --topics-file=path_to_file.(yaml|json)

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

        $ gcloud alpha managed-kafka consumer-groups update

        $ gcloud beta managed-kafka consumer-groups update
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud managed-kafka consumer-groups update myconsumergroup \
    --cluster=mycluster \
    --location=us-central1 \
    --topics-file=topics.json \
    --project=PROJECT_ID

gcloud managed-kafka consumer-groups update myconsumergroup \
    --cluster=mycluster \
    --location=us-central1 \
    --topics-file='{"topic":{"partitions":{"0":{"offset":1,"metadata":"metadata"}}}}' \
    --project=PROJECT_ID
```

### gcloud beta managed-kafka consumer-groups delete

```text
NAME
    gcloud beta managed-kafka consumer-groups delete - delete a Managed Service
        for Apache Kafka consumer group

SYNOPSIS
    gcloud beta managed-kafka consumer-groups delete
        (CONSUMER_GROUP : --cluster=CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka consumer-groups describe

```text
NAME
    gcloud beta managed-kafka consumer-groups describe - describe a Managed
        Service for Apache Kafka consumer group

SYNOPSIS
    gcloud beta managed-kafka consumer-groups describe
        (CONSUMER_GROUP : --cluster=CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka consumer-groups list

```text
NAME
    gcloud beta managed-kafka consumer-groups list - list all Managed Service
        for Apache Kafka consumer groups in a given cluster and location

SYNOPSIS
    gcloud beta managed-kafka consumer-groups list
        (CLUSTER : --location=LOCATION) [--view=VIEW] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka consumer-groups update

```text
NAME
    gcloud beta managed-kafka consumer-groups update - update a Managed Service
        for Apache Kafka consumer group

SYNOPSIS
    gcloud beta managed-kafka consumer-groups update
        (CONSUMER_GROUP : --cluster=CLUSTER --location=LOCATION)
        --topics-file=JSON|YAML|FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka consumer-groups delete

```text
NAME
    gcloud alpha managed-kafka consumer-groups delete - delete a Managed
        Service for Apache Kafka consumer group

SYNOPSIS
    gcloud alpha managed-kafka consumer-groups delete
        (CONSUMER_GROUP : --cluster=CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka consumer-groups describe

```text
NAME
    gcloud alpha managed-kafka consumer-groups describe - describe a Managed
        Service for Apache Kafka consumer group

SYNOPSIS
    gcloud alpha managed-kafka consumer-groups describe
        (CONSUMER_GROUP : --cluster=CLUSTER --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka consumer-groups list

```text
NAME
    gcloud alpha managed-kafka consumer-groups list - list all Managed Service
        for Apache Kafka consumer groups in a given cluster and location

SYNOPSIS
    gcloud alpha managed-kafka consumer-groups list
        (CLUSTER : --location=LOCATION) [--view=VIEW] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka consumer-groups update

```text
NAME
    gcloud alpha managed-kafka consumer-groups update - update a Managed
        Service for Apache Kafka consumer group

SYNOPSIS
    gcloud alpha managed-kafka consumer-groups update
        (CONSUMER_GROUP : --cluster=CLUSTER --location=LOCATION)
        --topics-file=JSON|YAML|FILE [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud managed-kafka consumer-groups delete` | `CONSUMER_GROUP` | POSITIONAL ARGUMENTS | ID of the consumer\_group or fully qualified identifier for the consumer\_group. |
| `gcloud managed-kafka consumer-groups delete` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The cluster name. |
| `gcloud managed-kafka consumer-groups delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka consumer-groups describe` | `CONSUMER_GROUP` | POSITIONAL ARGUMENTS | ID of the consumer\_group or fully qualified identifier for the consumer\_group. |
| `gcloud managed-kafka consumer-groups describe` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The cluster name. |
| `gcloud managed-kafka consumer-groups describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka consumer-groups list` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud managed-kafka consumer-groups list` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka consumer-groups list` | `--view=VIEW` | FLAGS | The level of detail to return for consumer groups. |
| `gcloud managed-kafka consumer-groups list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud managed-kafka consumer-groups list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud managed-kafka consumer-groups list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud managed-kafka consumer-groups list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud managed-kafka consumer-groups update` | `CONSUMER_GROUP` | POSITIONAL ARGUMENTS | ID of the consumer\_group or fully qualified identifier for the consumer\_group. |
| `gcloud managed-kafka consumer-groups update` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The cluster name. |
| `gcloud managed-kafka consumer-groups update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka consumer-groups update` | `--topics-file=JSON\|YAML\|FILE` | REQUIRED FLAGS | The path to the JSON or YAML file containing the configuration of the topics to be updated for the consumer group. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the two `update` examples start with `$gcloud` (no space after the prompt) and end their first line with `|` instead of the continuation `\`, so a shell pipes `gcloud managed-kafka consumer-groups update myconsumergroup` into a separate `--cluster=mycluster ...` command and the update gets none of the required flags; the runnable form drops the prompt and joins the lines.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/managed-kafka/consumer-groups (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
