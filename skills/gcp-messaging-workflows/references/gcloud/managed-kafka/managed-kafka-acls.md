---
source: https://docs.cloud.google.com/sdk/gcloud/reference/managed-kafka/acls
---

# gcloud managed-kafka acls

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud managed-kafka acls add-acl-entry

Adapted (not in the official docs): in this help text, the `add-acl-entry` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud managed-kafka acls add-acl-entry - add an acl entry to a Managed
        Service for Apache Kafka acl

SYNOPSIS
    gcloud managed-kafka acls add-acl-entry
        (ACL : --cluster=CLUSTER --location=LOCATION) --operation=OPERATION
        --principal=PRINCIPAL [--host=HOST; default="*"]
        [--permission-type=PERMISSION_TYPE; default="ALLOW"]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add an acl entry to a Managed Service for Apache Kafka acl.

EXAMPLES
    To add an acl entry for the Kafka cluster resource pattern (acl ID =
    cluster), in a cluster named mycluster located in us-central1, run the
    following:

        $ gcloud managed-kafka acls add-acl-entry cluster \
            --cluster=mycluster --location=us-central1 \
            --principal='User:admin@project.iam.gserviceaccount.com' \
            --operation=ALL --permission-type=ALLOW --host='*' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Acl resource - Identifies the acl that this command updates.

     The structure of the acl ID defines the Resource Pattern for which the acl
     entries apply in the Kafka cluster. The acl ID must be structured like one
     of the following:

         For acls on the cluster:
           cluster

         For acls on a single resource within the cluster:
           topic/{resource_name}
           consumerGroup/{resource_name}
           transactionalId/{resource_name}

         For acls on all resources that match a prefix:
           topicPrefixed/{resource_name}
           consumerGroupPrefixed/{resource_name}
           transactionalIdPrefixed/{resource_name}

         For acls on all resources of a given type (i.e. the wildcard literal "*"):
           allTopics (represents topic/*)
           allConsumerGroups (represents consumerGroup/*)
           allTransactionalIds (represents transactionalId/*)
         The arguments in this group can be used to specify the attributes of this resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument acl on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ACL
          ID of the acl or fully qualified identifier for the acl.

          To set the acl attribute:
          + provide the argument acl on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The cluster name.

          To set the cluster attribute:
          + provide the argument acl on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument acl on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --operation=OPERATION
        The operation type. Allowed values are: ALL, READ, WRITE, CREATE,
        DELETE, ALTER, DESCRIBE, CLUSTER_ACTION, DESCRIBE_CONFIGS,
        ALTER_CONFIGS, IDEMPOTENT_WRITE.

        See
        https://kafka.apache.org/documentation/#operations_resources_and_protocols
        for the mapping of operations to Kafka protocols.

     --principal=PRINCIPAL
        The principal. Specified as Google Cloud account, with the Kafka
        StandardAuthorizer prefix "User:". For example:
        "User:admin@project.iam.gserviceaccount.com". Can be the wildcard
        "User:*" to refer to all users.

OPTIONAL FLAGS
     --host=HOST; default="*"
        The host. Must be set to "*" for Managed Service for Apache Kafka.

     --permission-type=PERMISSION_TYPE; default="ALLOW"
        The permission type. Allowed values are: ALLOW, DENY.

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

        $ gcloud alpha managed-kafka acls add-acl-entry

        $ gcloud beta managed-kafka acls add-acl-entry
```

### gcloud managed-kafka acls create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud managed-kafka acls create - create a Managed Service for Apache
        Kafka acl

SYNOPSIS
    gcloud managed-kafka acls create
        (ACL : --cluster=CLUSTER --location=LOCATION)
        (--acl-entries-from-file=PATH_TO_FILE
          | --acl-entry=[host=HOST],[operation=OPERATION],
          [permission-type=PERMISSION-TYPE],[principal=PRINCIPAL])
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Managed Service for Apache Kafka acl.

EXAMPLES
    To create an acl for the Kafka cluster resource pattern (acl ID = cluster),
    in a cluster named mycluster located in us-central1, run the following:

        $ gcloud managed-kafka acls create cluster --cluster=mycluster \
          --location=us-central1 \
          --acl-entry=principal='User:admin@project.iam.gserviceaccount.com',operation=ALL,permission-type=ALLOW,host='*' \
            --acl-entry=principal='User:reader@project.iam.gserviceaccount.com',operation=DESCRIBE,permission-type=ALLOW,host='*' \
            --acl-entry=principal='User:reader@project.iam.gserviceaccount.com',operation=DESCRIBE_CONFIGS,permission-type=ALLOW,host='*' \
            --project=PROJECT_ID

    This acl grants an "admin" service account access to ALL cluster-level
    operations, and grants a "reader" service account access to cluster-level
    DESCRIBE and DESCRIBE_CONFIGS operations.

POSITIONAL ARGUMENTS
     Acl resource - Identifies the name of the acl that this command creates.

     The structure of the acl ID defines the Resource Pattern for which the acl
     entries apply in the Kafka cluster. The acl ID must be structured like one
     of the following:

         For acls on the cluster:
           cluster

         For acls on a single resource within the cluster:
           topic/{resource_name}
           consumerGroup/{resource_name}
           transactionalId/{resource_name}

         For acls on all resources that match a prefix:
           topicPrefixed/{resource_name}
           consumerGroupPrefixed/{resource_name}
           transactionalIdPrefixed/{resource_name}

         For acls on all resources of a given type (i.e. the wildcard literal "*"):
           allTopics (represents topic/*)
           allConsumerGroups (represents consumerGroup/*)
           allTransactionalIds (represents transactionalId/*)
         The arguments in this group can be used to specify the attributes of this resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument acl on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ACL
          ID of the acl or fully qualified identifier for the acl.

          To set the acl attribute:
          + provide the argument acl on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The cluster name.

          To set the cluster attribute:
          + provide the argument acl on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument acl on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --acl-entries-from-file=PATH_TO_FILE
          Path to a JSON or YAML file containing the acl entries to use in the
          acl. Use a full or relative path to a local file containing the value
          of acl_entries.

       --acl-entry=[host=HOST],[operation=OPERATION],[permission-type=PERMISSION-TYPE],[principal=PRINCIPAL]
          An acl entry that configures access for a principal, for a specific
          operation on the acl's resource pattern. This flag can be repeated.

          PRINCIPAL is the principal. Specified as Google Cloud account, with
          the Kafka StandardAuthorizer prefix "User:". For example:
          "User:admin@project.iam.gserviceaccount.com". Can be the wildcard
          "User:*" to refer to all users.

          OPERATION is the operation type. Allowed values are: ALL, READ,
          WRITE, CREATE, DELETE, ALTER, DESCRIBE, CLUSTER_ACTION,
          DESCRIBE_CONFIGS, ALTER_CONFIGS, IDEMPOTENT_WRITE.

          PERMISSION-TYPE is the permission type. Allowed values are: ALLOW,
          DENY.

          HOST is the host. Must be set to "*" for Managed Service for Apache
          Kafka.

          Example acl-entry:
          "principal=User:admin@project.iam.gserviceaccount.com,operation=ALL,permission-type=ALLOW,host=*"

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

        $ gcloud alpha managed-kafka acls create

        $ gcloud beta managed-kafka acls create
```

### gcloud managed-kafka acls delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud managed-kafka acls delete - delete a Managed Service for Apache
        Kafka ACL

SYNOPSIS
    gcloud managed-kafka acls delete
        (ACL : --cluster=CLUSTER --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Managed Service for Apache Kafka ACL.

EXAMPLES
    To delete an acl for all topics, in a cluster named mycluster located in
    us-central1, run the following:

        $ gcloud managed-kafka acls delete allTopics --cluster=mycluster \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Acl resource - Identifies the acl for deletion.

     The structure of the acl ID defines the Resource Pattern for which the acl
     entries apply in the Kafka cluster. The acl ID must be structured like one
     of the following:

         For acls on the cluster:
           cluster

         For acls on a single resource within the cluster:
           topic/{resource_name}
           consumerGroup/{resource_name}
           transactionalId/{resource_name}

         For acls on all resources that match a prefix:
           topicPrefixed/{resource_name}
           consumerGroupPrefixed/{resource_name}
           transactionalIdPrefixed/{resource_name}

         For acls on all resources of a given type (i.e. the wildcard literal "*"):
           allTopics (represents topic/*)
           allConsumerGroups (represents consumerGroup/*)
           allTransactionalIds (represents transactionalId/*)
         The arguments in this group can be used to specify the attributes of this resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument acl on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ACL
          ID of the acl or fully qualified identifier for the acl.

          To set the acl attribute:
          + provide the argument acl on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The cluster name.

          To set the cluster attribute:
          + provide the argument acl on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument acl on the command line with a fully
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

        $ gcloud alpha managed-kafka acls delete

        $ gcloud beta managed-kafka acls delete
```

### gcloud managed-kafka acls describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud managed-kafka acls describe - describe a Managed Service for Apache
        Kafka acl

SYNOPSIS
    gcloud managed-kafka acls describe
        (ACL : --cluster=CLUSTER --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Managed Service for Apache Kafka acl.

EXAMPLES
    To describe an acl for the consumer group mygroup, in a cluster named
    mycluster located in us-central1, run the following:

        $ gcloud managed-kafka acls describe consumerGroup/mygroup \
            --cluster=mycluster --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Acl resource - The describe command displays properties of the acl
     specified by this parameter. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument acl on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ACL
          ID of the acl or fully qualified identifier for the acl.

          To set the acl attribute:
          + provide the argument acl on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The cluster name.

          To set the cluster attribute:
          + provide the argument acl on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument acl on the command line with a fully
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

        $ gcloud alpha managed-kafka acls describe

        $ gcloud beta managed-kafka acls describe
```

### gcloud managed-kafka acls list

```text
NAME
    gcloud managed-kafka acls list - list all Managed Service for Apache Kafka
        acls in a given cluster

SYNOPSIS
    gcloud managed-kafka acls list (CLUSTER : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Managed Service for Apache Kafka acls in a given cluster. To
    specify the maximum number of acls to list, use the --limit flag.

EXAMPLES
    To list acls in a cluster named mycluster located in us-central1, run the
    following:

        $ gcloud managed-kafka acls list mycluster --location=us-central1

POSITIONAL ARGUMENTS
     Cluster resource - Identifies the cluster which contains all the acls to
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

        $ gcloud alpha managed-kafka acls list

        $ gcloud beta managed-kafka acls list
```

### gcloud managed-kafka acls remove-acl-entry

Adapted (not in the official docs): in this help text, the `remove-acl-entry` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud managed-kafka acls remove-acl-entry - remove an acl entry from a
        Managed Service for Apache Kafka acl

SYNOPSIS
    gcloud managed-kafka acls remove-acl-entry
        (ACL : --cluster=CLUSTER --location=LOCATION) --operation=OPERATION
        --principal=PRINCIPAL [--host=HOST; default="*"]
        [--permission-type=PERMISSION_TYPE; default="ALLOW"]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an acl entry from a Managed Service for Apache Kafka acl.

EXAMPLES
    To remove an acl entry for the Kafka cluster resource pattern
    (acl_id=cluster), in a cluster named mycluster located in us-central1, run
    the following:

        $ gcloud managed-kafka acls remove-acl-entry cluster \
            --cluster=mycluster --location=us-central1 \
            --principal='User:admin@project.iam.gserviceaccount.com' \
            --operation=ALL --permission-type=ALLOW --host='*' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Acl resource - Identifies the name of the acl that this command updates.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument acl on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ACL
          ID of the acl or fully qualified identifier for the acl.

          To set the acl attribute:
          + provide the argument acl on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The cluster name.

          To set the cluster attribute:
          + provide the argument acl on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument acl on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --operation=OPERATION
        The operation type. Allowed values are: ALL, READ, WRITE, CREATE,
        DELETE, ALTER, DESCRIBE, CLUSTER_ACTION, DESCRIBE_CONFIGS,
        ALTER_CONFIGS, IDEMPOTENT_WRITE.

        See
        https://kafka.apache.org/documentation/#operations_resources_and_protocols
        for the mapping of operations to Kafka protocols.

     --principal=PRINCIPAL
        The principal. Specified as Google Cloud account, with the Kafka
        StandardAuthorizer prefix "User:". For example:
        "User:admin@project.iam.gserviceaccount.com". Can be the wildcard
        "User:*" to refer to all users.

OPTIONAL FLAGS
     --host=HOST; default="*"
        The host. Must be set to "*" for Managed Service for Apache Kafka.

     --permission-type=PERMISSION_TYPE; default="ALLOW"
        The permission type. Allowed values are: ALLOW, DENY.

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

        $ gcloud alpha managed-kafka acls remove-acl-entry

        $ gcloud beta managed-kafka acls remove-acl-entry
```

### gcloud managed-kafka acls update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud managed-kafka acls update - update a Managed Service for Apache
        Kafka acl

SYNOPSIS
    gcloud managed-kafka acls update
        (ACL : --cluster=CLUSTER --location=LOCATION) --etag=ETAG
        (--acl-entries-from-file=PATH_TO_FILE
          | --acl-entry=[host=HOST],[operation=OPERATION],
          [permission-type=PERMISSION-TYPE],[principal=PRINCIPAL])
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Managed Service for Apache Kafka acl.

    NOTE: update performs a FULL REPLACEMENT of acl entries. For incremental
    updates, use add-acl-entry and remove-acl-entry commands.

EXAMPLES
    To update an acl for the Kafka cluster resource pattern, with etag W/XYZ123
    returned from a previous create or describe command, in a cluster named
    mycluster located in us-central1, run the following:

        $ gcloud managed-kafka acls update cluster --cluster=mycluster \
            --location=us-central1 \
            --acl-entry=principal='User:admin@project.iam.gserviceaccount.com',operation=ALL,permission-type=ALLOW,host='*' --etag=W/XYZ123 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Acl resource - Identifies the name of the acl that this command updates.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument acl on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ACL
          ID of the acl or fully qualified identifier for the acl.

          To set the acl attribute:
          + provide the argument acl on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The cluster name.

          To set the cluster attribute:
          + provide the argument acl on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line.

       --location=LOCATION
          ID of the location of the Managed Service for Apache Kafka resource.
          See
          https://cloud.google.com/managed-service-for-apache-kafka/docs/locations
          for a list of supported locations.

          To set the location attribute:
          + provide the argument acl on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --etag=ETAG
        etag returned in the response to a previous create or describe command.
        The etag is used for concurrency control, to ensure that the client and
        server agree on the current set of acl entries in the Kafka cluster,
        before full replacement in the update command.

     Exactly one of these must be specified:

       --acl-entries-from-file=PATH_TO_FILE
          Path to a JSON or YAML file containing the acl entries to use in the
          acl. Use a full or relative path to a local file containing the value
          of acl_entries.

       --acl-entry=[host=HOST],[operation=OPERATION],[permission-type=PERMISSION-TYPE],[principal=PRINCIPAL]
          An acl entry that configures access for a principal, for a specific
          operation on the acl's resource pattern. This flag can be repeated.

          PRINCIPAL is the principal. Specified as Google Cloud account, with
          the Kafka StandardAuthorizer prefix "User:". For example:
          "User:admin@project.iam.gserviceaccount.com". Can be the wildcard
          "User:*" to refer to all users.

          OPERATION is the operation type. Allowed values are: ALL, READ,
          WRITE, CREATE, DELETE, ALTER, DESCRIBE, CLUSTER_ACTION,
          DESCRIBE_CONFIGS, ALTER_CONFIGS, IDEMPOTENT_WRITE.

          PERMISSION-TYPE is the permission type. Allowed values are: ALLOW,
          DENY.

          HOST is the host. Must be set to "*" for Managed Service for Apache
          Kafka.

          Example acl-entry:
          "principal=User:admin@project.iam.gserviceaccount.com,operation=ALL,permission-type=ALLOW,host=*"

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

        $ gcloud alpha managed-kafka acls update

        $ gcloud beta managed-kafka acls update
```

### gcloud beta managed-kafka acls add-acl-entry

```text
NAME
    gcloud beta managed-kafka acls add-acl-entry - add an acl entry to a
        Managed Service for Apache Kafka acl

SYNOPSIS
    gcloud beta managed-kafka acls add-acl-entry
        (ACL : --cluster=CLUSTER --location=LOCATION) --operation=OPERATION
        --principal=PRINCIPAL [--host=HOST; default="*"]
        [--permission-type=PERMISSION_TYPE; default="ALLOW"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka acls create

```text
NAME
    gcloud beta managed-kafka acls create - create a Managed Service for Apache
        Kafka acl

SYNOPSIS
    gcloud beta managed-kafka acls create
        (ACL : --cluster=CLUSTER --location=LOCATION)
        (--acl-entries-from-file=PATH_TO_FILE
          | --acl-entry=[host=HOST],[operation=OPERATION],
          [permission-type=PERMISSION-TYPE],[principal=PRINCIPAL])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka acls delete

```text
NAME
    gcloud beta managed-kafka acls delete - delete a Managed Service for Apache
        Kafka ACL

SYNOPSIS
    gcloud beta managed-kafka acls delete
        (ACL : --cluster=CLUSTER --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka acls describe

```text
NAME
    gcloud beta managed-kafka acls describe - describe a Managed Service for
        Apache Kafka acl

SYNOPSIS
    gcloud beta managed-kafka acls describe
        (ACL : --cluster=CLUSTER --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka acls list

```text
NAME
    gcloud beta managed-kafka acls list - list all Managed Service for Apache
        Kafka acls in a given cluster

SYNOPSIS
    gcloud beta managed-kafka acls list (CLUSTER : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka acls remove-acl-entry

```text
NAME
    gcloud beta managed-kafka acls remove-acl-entry - remove an acl entry from
        a Managed Service for Apache Kafka acl

SYNOPSIS
    gcloud beta managed-kafka acls remove-acl-entry
        (ACL : --cluster=CLUSTER --location=LOCATION) --operation=OPERATION
        --principal=PRINCIPAL [--host=HOST; default="*"]
        [--permission-type=PERMISSION_TYPE; default="ALLOW"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta managed-kafka acls update

```text
NAME
    gcloud beta managed-kafka acls update - update a Managed Service for Apache
        Kafka acl

SYNOPSIS
    gcloud beta managed-kafka acls update
        (ACL : --cluster=CLUSTER --location=LOCATION) --etag=ETAG
        (--acl-entries-from-file=PATH_TO_FILE
          | --acl-entry=[host=HOST],[operation=OPERATION],
          [permission-type=PERMISSION-TYPE],[principal=PRINCIPAL])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka acls add-acl-entry

```text
NAME
    gcloud alpha managed-kafka acls add-acl-entry - add an acl entry to a
        Managed Service for Apache Kafka acl

SYNOPSIS
    gcloud alpha managed-kafka acls add-acl-entry
        (ACL : --cluster=CLUSTER --location=LOCATION) --operation=OPERATION
        --principal=PRINCIPAL [--host=HOST; default="*"]
        [--permission-type=PERMISSION_TYPE; default="ALLOW"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka acls create

```text
NAME
    gcloud alpha managed-kafka acls create - create a Managed Service for
        Apache Kafka acl

SYNOPSIS
    gcloud alpha managed-kafka acls create
        (ACL : --cluster=CLUSTER --location=LOCATION)
        (--acl-entries-from-file=PATH_TO_FILE
          | --acl-entry=[host=HOST],[operation=OPERATION],
          [permission-type=PERMISSION-TYPE],[principal=PRINCIPAL])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka acls delete

```text
NAME
    gcloud alpha managed-kafka acls delete - delete a Managed Service for
        Apache Kafka ACL

SYNOPSIS
    gcloud alpha managed-kafka acls delete
        (ACL : --cluster=CLUSTER --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka acls describe

```text
NAME
    gcloud alpha managed-kafka acls describe - describe a Managed Service for
        Apache Kafka acl

SYNOPSIS
    gcloud alpha managed-kafka acls describe
        (ACL : --cluster=CLUSTER --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka acls list

```text
NAME
    gcloud alpha managed-kafka acls list - list all Managed Service for Apache
        Kafka acls in a given cluster

SYNOPSIS
    gcloud alpha managed-kafka acls list (CLUSTER : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka acls remove-acl-entry

```text
NAME
    gcloud alpha managed-kafka acls remove-acl-entry - remove an acl entry from
        a Managed Service for Apache Kafka acl

SYNOPSIS
    gcloud alpha managed-kafka acls remove-acl-entry
        (ACL : --cluster=CLUSTER --location=LOCATION) --operation=OPERATION
        --principal=PRINCIPAL [--host=HOST; default="*"]
        [--permission-type=PERMISSION_TYPE; default="ALLOW"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha managed-kafka acls update

```text
NAME
    gcloud alpha managed-kafka acls update - update a Managed Service for
        Apache Kafka acl

SYNOPSIS
    gcloud alpha managed-kafka acls update
        (ACL : --cluster=CLUSTER --location=LOCATION) --etag=ETAG
        (--acl-entries-from-file=PATH_TO_FILE
          | --acl-entry=[host=HOST],[operation=OPERATION],
          [permission-type=PERMISSION-TYPE],[principal=PRINCIPAL])
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud managed-kafka acls add-acl-entry` | `ACL` | POSITIONAL ARGUMENTS | ID of the acl or fully qualified identifier for the acl. |
| `gcloud managed-kafka acls add-acl-entry` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The cluster name. |
| `gcloud managed-kafka acls add-acl-entry` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka acls add-acl-entry` | `--operation=OPERATION` | REQUIRED FLAGS | The operation type. |
| `gcloud managed-kafka acls add-acl-entry` | `--principal=PRINCIPAL` | REQUIRED FLAGS | The principal. |
| `gcloud managed-kafka acls add-acl-entry` | `--host=HOST` | OPTIONAL FLAGS | The host. Default: "\*". |
| `gcloud managed-kafka acls add-acl-entry` | `--permission-type=PERMISSION_TYPE` | OPTIONAL FLAGS | The permission type. Default: "ALLOW". |
| `gcloud managed-kafka acls create` | `ACL` | POSITIONAL ARGUMENTS | ID of the acl or fully qualified identifier for the acl. |
| `gcloud managed-kafka acls create` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The cluster name. |
| `gcloud managed-kafka acls create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka acls create` | `--acl-entries-from-file=PATH_TO_FILE` | REQUIRED FLAGS | Path to a JSON or YAML file containing the acl entries to use in the acl. |
| `gcloud managed-kafka acls create` | `--acl-entry=[host=HOST],[operation=OPERATION],[permission-type=PERMISSION-TYPE],[principal=PRINCIPAL]` | REQUIRED FLAGS | An acl entry that configures access for a principal, for a specific operation on the acl's resource pattern. |
| `gcloud managed-kafka acls delete` | `ACL` | POSITIONAL ARGUMENTS | ID of the acl or fully qualified identifier for the acl. |
| `gcloud managed-kafka acls delete` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The cluster name. |
| `gcloud managed-kafka acls delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka acls describe` | `ACL` | POSITIONAL ARGUMENTS | ID of the acl or fully qualified identifier for the acl. |
| `gcloud managed-kafka acls describe` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The cluster name. |
| `gcloud managed-kafka acls describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka acls list` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud managed-kafka acls list` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka acls list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud managed-kafka acls list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud managed-kafka acls list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud managed-kafka acls list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud managed-kafka acls remove-acl-entry` | `ACL` | POSITIONAL ARGUMENTS | ID of the acl or fully qualified identifier for the acl. |
| `gcloud managed-kafka acls remove-acl-entry` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The cluster name. |
| `gcloud managed-kafka acls remove-acl-entry` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka acls remove-acl-entry` | `--operation=OPERATION` | REQUIRED FLAGS | The operation type. |
| `gcloud managed-kafka acls remove-acl-entry` | `--principal=PRINCIPAL` | REQUIRED FLAGS | The principal. |
| `gcloud managed-kafka acls remove-acl-entry` | `--host=HOST` | OPTIONAL FLAGS | The host. Default: "\*". |
| `gcloud managed-kafka acls remove-acl-entry` | `--permission-type=PERMISSION_TYPE` | OPTIONAL FLAGS | The permission type. Default: "ALLOW". |
| `gcloud managed-kafka acls update` | `ACL` | POSITIONAL ARGUMENTS | ID of the acl or fully qualified identifier for the acl. |
| `gcloud managed-kafka acls update` | `--cluster=CLUSTER` | POSITIONAL ARGUMENTS | The cluster name. |
| `gcloud managed-kafka acls update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Managed Service for Apache Kafka resource. |
| `gcloud managed-kafka acls update` | `--etag=ETAG` | REQUIRED FLAGS | etag returned in the response to a previous create or describe command. |
| `gcloud managed-kafka acls update` | `--acl-entries-from-file=PATH_TO_FILE` | REQUIRED FLAGS | Path to a JSON or YAML file containing the acl entries to use in the acl. |
| `gcloud managed-kafka acls update` | `--acl-entry=[host=HOST],[operation=OPERATION],[permission-type=PERMISSION-TYPE],[principal=PRINCIPAL]` | REQUIRED FLAGS | An acl entry that configures access for a principal, for a specific operation on the acl's resource pattern. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add-acl-entry` / `create` / `delete` / `remove-acl-entry` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/managed-kafka/acls (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
