---
source: https://docs.cloud.google.com/sdk/gcloud/reference/managed-kafka/topics
---

# gcloud managed-kafka topics

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud managed-kafka topics create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud managed-kafka topics create - create a Managed Service for Apache
        Kafka topic

SYNOPSIS
    gcloud managed-kafka topics create
        (TOPIC : --cluster=CLUSTER --location=LOCATION) --partitions=PARTITIONS
        --replication-factor=REPLICATION_FACTOR [--configs=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Managed Service for Apache Kafka topic.

EXAMPLES
    To create a topic in a cluster named mycluster located in us-central1, run
    the following:

        $ gcloud managed-kafka topics create mytopic --cluster=mycluster \
            --location=us-central1 --partitions=1 --replication-factor=3 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Topic resource - Identifies the name of the topic that this command
     creates. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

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

       --cluster=CLUSTER
          The cluster name.

          To set the cluster attribute:
          + provide the argument topic on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument topic on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --partitions=PARTITIONS
        The number of partitions in a topic. You can increase the partition
        count for a topic, but you cannot decrease it. Increasing partitions
        for a topic that uses a key might change how messages are distributed.

     --replication-factor=REPLICATION_FACTOR
        The number of replicas of each partition. A replication factor of 3 is
        recommended for high availability.

OPTIONAL FLAGS
     --configs=[KEY=VALUE,...]
        Configuration for the topic that are overridden from the cluster
        defaults. The key of the map is a Kafka topic property name, for
        example: cleanup.policy=compact,compression.type=producer. If you
        provide a map with a key that already exists, only that configuration
        is updated. If the map contains a key that does not exist, the entry is
        appended to the topic configuration.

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

        $ gcloud alpha managed-kafka topics create

        $ gcloud beta managed-kafka topics create
```

### gcloud managed-kafka topics delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud managed-kafka topics delete - delete a Managed Service for Apache
        Kafka topic

SYNOPSIS
    gcloud managed-kafka topics delete
        (TOPIC : --cluster=CLUSTER --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Managed Service for Apache Kafka topic.

EXAMPLES
    To delete a topic in a cluster named mycluster located in us-central1, run
    the following:

        $ gcloud managed-kafka topics delete mytopic --cluster=mycluster \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Topic resource - Identifies the topic for deletion. The arguments in this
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

       --cluster=CLUSTER
          The cluster name.

          To set the cluster attribute:
          + provide the argument topic on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument topic on the command line with a fully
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

        $ gcloud alpha managed-kafka topics delete

        $ gcloud beta managed-kafka topics delete
```

### gcloud managed-kafka topics describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud managed-kafka topics describe - describe a Managed Service for
        Apache Kafka topic

SYNOPSIS
    gcloud managed-kafka topics describe
        (TOPIC : --cluster=CLUSTER --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Managed Service for Apache Kafka topic.

EXAMPLES
    To describe a topic in a cluster named mycluster located in us-central1,
    run the following:

        $ gcloud managed-kafka topics describe mytopic --cluster=mycluster \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Topic resource - The describe command displays properties of the topic
     specified by this parameter. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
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

       --cluster=CLUSTER
          The cluster name.

          To set the cluster attribute:
          + provide the argument topic on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument topic on the command line with a fully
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

        $ gcloud alpha managed-kafka topics describe

        $ gcloud beta managed-kafka topics describe
```

### gcloud managed-kafka topics list

```text
NAME
    gcloud managed-kafka topics list - list all Managed Service for Apache
        Kafka topics in a given cluster

SYNOPSIS
    gcloud managed-kafka topics list (CLUSTER : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Managed Service for Apache Kafka topics in a given cluster. To
    specify the maximum number of topics to list, use the --limit flag.

EXAMPLES
    To list all topics in a cluster named mycluster located in us-central1, run
    the following:

        $ gcloud managed-kafka topics list mycluster --location=us-central1

POSITIONAL ARGUMENTS
     Cluster resource - Identifies the cluster which contains all the topics to
     be listed. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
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

        $ gcloud alpha managed-kafka topics list

        $ gcloud beta managed-kafka topics list
```

### gcloud managed-kafka topics update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud managed-kafka topics update - update a Managed Service for Apache
        Kafka topic

SYNOPSIS
    gcloud managed-kafka topics update
        (TOPIC : --cluster=CLUSTER --location=LOCATION)
        (--partitions=PARTITIONS --clear-configs | --configs=[KEY=VALUE,...])
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Managed Service for Apache Kafka topic.

EXAMPLES
    To update an attribute in a topic, such as the partitions, for a cluster
    named mycluster located in us-central1, run the following:

        $ gcloud managed-kafka topics update mytopic --cluster=mycluster \
            --location=us-central1 --partitions=3 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Topic resource - Identifies the topic to be updated. The arguments in this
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

       --cluster=CLUSTER
          The cluster name.

          To set the cluster attribute:
          + provide the argument topic on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument topic on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     At least one of these must be specified:

       --partitions=PARTITIONS
          The number of partitions in a topic. You can increase the partition
          count for a topic, but you cannot decrease it. Increasing partitions
          for a topic that uses a key might change how messages are
          distributed.

       At most one of these can be specified:

         --clear-configs
            Remove all the configurations for the topic.

         --configs=[KEY=VALUE,...]
            Configuration for the topic that are overridden from the cluster
            defaults. The key of the map is a Kafka topic property name, for
            example: cleanup.policy=compact,compression.type=producer. If you
            provide a map with a key that already exists, only that
            configuration is updated. If the map contains a key that does not
            exist, the entry is appended to the topic configuration.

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

        $ gcloud alpha managed-kafka topics update

        $ gcloud beta managed-kafka topics update
```

### gcloud beta managed-kafka topics create

```text
NAME
    gcloud beta managed-kafka topics create - create a Managed Service for
        Apache Kafka topic

SYNOPSIS
    gcloud beta managed-kafka topics create
        (TOPIC : --cluster=CLUSTER --location=LOCATION) --partitions=PARTITIONS
        --replication-factor=REPLICATION_FACTOR [--configs=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka topics delete

```text
NAME
    gcloud beta managed-kafka topics delete - delete a Managed Service for
        Apache Kafka topic

SYNOPSIS
    gcloud beta managed-kafka topics delete
        (TOPIC : --cluster=CLUSTER --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka topics describe

```text
NAME
    gcloud beta managed-kafka topics describe - describe a Managed Service for
        Apache Kafka topic

SYNOPSIS
    gcloud beta managed-kafka topics describe
        (TOPIC : --cluster=CLUSTER --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka topics list

```text
NAME
    gcloud beta managed-kafka topics list - list all Managed Service for Apache
        Kafka topics in a given cluster

SYNOPSIS
    gcloud beta managed-kafka topics list (CLUSTER : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka topics update

```text
NAME
    gcloud beta managed-kafka topics update - update a Managed Service for
        Apache Kafka topic

SYNOPSIS
    gcloud beta managed-kafka topics update
        (TOPIC : --cluster=CLUSTER --location=LOCATION)
        (--partitions=PARTITIONS --clear-configs | --configs=[KEY=VALUE,...])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka topics create

```text
NAME
    gcloud alpha managed-kafka topics create - create a Managed Service for
        Apache Kafka topic

SYNOPSIS
    gcloud alpha managed-kafka topics create
        (TOPIC : --cluster=CLUSTER --location=LOCATION) --partitions=PARTITIONS
        --replication-factor=REPLICATION_FACTOR [--configs=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka topics delete

```text
NAME
    gcloud alpha managed-kafka topics delete - delete a Managed Service for
        Apache Kafka topic

SYNOPSIS
    gcloud alpha managed-kafka topics delete
        (TOPIC : --cluster=CLUSTER --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka topics describe

```text
NAME
    gcloud alpha managed-kafka topics describe - describe a Managed Service for
        Apache Kafka topic

SYNOPSIS
    gcloud alpha managed-kafka topics describe
        (TOPIC : --cluster=CLUSTER --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka topics list

```text
NAME
    gcloud alpha managed-kafka topics list - list all Managed Service for
        Apache Kafka topics in a given cluster

SYNOPSIS
    gcloud alpha managed-kafka topics list (CLUSTER : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka topics update

```text
NAME
    gcloud alpha managed-kafka topics update - update a Managed Service for
        Apache Kafka topic

SYNOPSIS
    gcloud alpha managed-kafka topics update
        (TOPIC : --cluster=CLUSTER --location=LOCATION)
        (--partitions=PARTITIONS --clear-configs | --configs=[KEY=VALUE,...])
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud managed-kafka topics create` | `TOPIC` | POSITIONAL ARGUMENTS | ID of the topic or fully qualified identifier for the topic. |
| `gcloud managed-kafka topics create` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The cluster name. |
| `gcloud managed-kafka topics create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka topics create` | `--partitions=PARTITIONS` | REQUIRED FLAGS | The number of partitions in a topic. |
| `gcloud managed-kafka topics create` | `--replication-factor=REPLICATION_FACTOR` | REQUIRED FLAGS | The number of replicas of each partition. |
| `gcloud managed-kafka topics create` | `--configs=[KEY=VALUE,...]` | OPTIONAL FLAGS | Configuration for the topic that are overridden from the cluster defaults. |
| `gcloud managed-kafka topics delete` | `TOPIC` | POSITIONAL ARGUMENTS | ID of the topic or fully qualified identifier for the topic. |
| `gcloud managed-kafka topics delete` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The cluster name. |
| `gcloud managed-kafka topics delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka topics describe` | `TOPIC` | POSITIONAL ARGUMENTS | ID of the topic or fully qualified identifier for the topic. |
| `gcloud managed-kafka topics describe` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The cluster name. |
| `gcloud managed-kafka topics describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka topics list` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud managed-kafka topics list` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka topics list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud managed-kafka topics list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud managed-kafka topics list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud managed-kafka topics list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud managed-kafka topics update` | `TOPIC` | POSITIONAL ARGUMENTS | ID of the topic or fully qualified identifier for the topic. |
| `gcloud managed-kafka topics update` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The cluster name. |
| `gcloud managed-kafka topics update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka topics update` | `--partitions=PARTITIONS` | REQUIRED FLAGS | The number of partitions in a topic. |
| `gcloud managed-kafka topics update` | `--clear-configs` | REQUIRED FLAGS | Remove all the configurations for the topic. |
| `gcloud managed-kafka topics update` | `--configs=[KEY=VALUE,...]` | REQUIRED FLAGS | Configuration for the topic that are overridden from the cluster defaults. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/managed-kafka/topics (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
