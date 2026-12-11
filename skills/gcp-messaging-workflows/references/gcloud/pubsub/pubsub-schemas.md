---
source: https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/schemas
---

# gcloud pubsub schemas

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud pubsub schemas commit

Adapted (not in the official docs): in this help text, the `commit` example names the target project with the `PROJECT_ID` placeholder, and the sentence that `gcloud help` runs into the first command ("To commit an equivalent AVRO schema revision, run:") is set apart as its own paragraph with `--project=PROJECT_ID` moved to the end of that command; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pubsub schemas commit - commit a Pub/Sub schema revision

SYNOPSIS
    gcloud pubsub schemas commit SCHEMA --type=TYPE
        (--definition=DEFINITION | --definition-file=PATH_TO_FILE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Commit a Pub/Sub schema revision.

EXAMPLES
    To commit a PROTOCOL_BUFFER schema revision called "key-schema" that
    requires exactly one-string field named "key", run:

        $ gcloud pubsub schemas commit key-schema \
            --definition="syntax = 'proto3'; message Message { optional string key = 1; }" --type=protocol-buffer \
            --project=PROJECT_ID

    To commit an equivalent AVRO schema revision, run:

        $ gcloud pubsub schemas commit key-schema \
            --definition="{ 'type': 'record', 'namespace': 'my.ns', 'name': 'KeyMsg', 'fields': [ { 'name': 'key', 'type': 'string' } ] }" \
            --type=avro \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Schema resource - Name of the schema to revise. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument schema on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCHEMA
          ID of the schema or fully qualified identifier for the schema.

          To set the schema attribute:
          + provide the argument schema on the command line.

REQUIRED FLAGS
     --type=TYPE
        The type of the schema.

     Schema definition

     Exactly one of these must be specified:

       --definition=DEFINITION
          The new definition of the schema.

       --definition-file=PATH_TO_FILE
          File containing the new schema definition. Use a full or relative
          path to a local file containing the value of definition_file.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha pubsub schemas commit

        $ gcloud beta pubsub schemas commit
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud pubsub schemas commit key-schema \
    --definition="syntax = 'proto3'; message Message { optional string key = 1; }" \
    --type=protocol-buffer \
    --project=PROJECT_ID

gcloud pubsub schemas commit key-schema \
    --definition='{ "type": "record", "namespace": "my.ns", "name": "KeyMsg", "fields": [ { "name": "key", "type": "string" } ] }' \
    --type=avro \
    --project=PROJECT_ID
```

### gcloud pubsub schemas create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the example starts on its own line instead of after "run:" (Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pubsub schemas create - create a Pub/Sub schema

SYNOPSIS
    gcloud pubsub schemas create SCHEMA --type=TYPE
        (--definition=DEFINITION | --definition-file=PATH_TO_FILE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Pub/Sub schema.

EXAMPLES
    To create a PROTOCOL_BUFFER schema called "key-schema" that requires
    exactly one string field named "key", run:

        $ gcloud pubsub schemas create key-schema \
            --definition="syntax = 'proto3'; message Message { optional string key = 1; }" --type=PROTOCOL_BUFFER \
            --project=PROJECT_ID

    To create an equivalent AVRO schema, run:

        $ gcloud pubsub schemas create key-schema \
            --definition='{ "type": "record", "namespace": "my.ns", "name":
         "KeyMsg", "fields": [ { "name": "key", "type": "string" } ] }' \
            --type=AVRO \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Schema resource - Pub/Sub schema to create. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument schema on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCHEMA
          ID of the schema or fully qualified identifier for the schema.

          To set the schema attribute:
          + provide the argument schema on the command line.

REQUIRED FLAGS
     --type=TYPE
        Type of the schema. TYPE must be one of: avro, protocol-buffer.

     Schema definition.

     Exactly one of these must be specified:

       --definition=DEFINITION
          Inline schema definition.

       --definition-file=PATH_TO_FILE
          File containing schema definition. Use a full or relative path to a
          local file containing the value of definition_file.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the pubsub/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/pubsub/docs

NOTES
    These variants are also available:

        $ gcloud alpha pubsub schemas create

        $ gcloud beta pubsub schemas create
```

### gcloud pubsub schemas delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SCHEMA_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pubsub schemas delete - delete a Pub/Sub schema

SYNOPSIS
    gcloud pubsub schemas delete SCHEMA [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Pub/Sub schema.

EXAMPLES
    To delete a schema called SCHEMA_ID, run:

        $ gcloud pubsub schemas delete SCHEMA_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Schema resource - Pub/Sub schema to delete. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument schema on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCHEMA
          ID of the schema or fully qualified identifier for the schema.

          To set the schema attribute:
          + provide the argument schema on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the pubsub/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/pubsub/docs

NOTES
    These variants are also available:

        $ gcloud alpha pubsub schemas delete

        $ gcloud beta pubsub schemas delete
```

### gcloud pubsub schemas delete-revision

Adapted (not in the official docs): in this help text, the `delete-revision` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pubsub schemas delete-revision - delete a Pub/Sub schema revision

SYNOPSIS
    gcloud pubsub schemas delete-revision SCHEMA [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Pub/Sub schema revision.

EXAMPLES
    To roll back to an existing schema revision called "key-schema" with
    revision_id: "0a0b0c0d", run:

        $ gcloud pubsub schemas delete-revision key-schema@0a0b0c0d \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Schema resource - Name of the schema revision to delete. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument schema on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCHEMA
          ID of the schema or fully qualified identifier for the schema.

          To set the schema attribute:
          + provide the argument schema on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha pubsub schemas delete-revision

        $ gcloud beta pubsub schemas delete-revision
```

### gcloud pubsub schemas describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SCHEMA_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pubsub schemas describe - show details of a Pub/Sub schema

SYNOPSIS
    gcloud pubsub schemas describe SCHEMA [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details of a Pub/Sub schema.

EXAMPLES
    To show details about a schema named SCHEMA_ID, run:

        $ gcloud pubsub schemas describe SCHEMA_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Schema resource - The schema you want to describe. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument schema on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCHEMA
          ID of the schema or fully qualified identifier for the schema.

          To set the schema attribute:
          + provide the argument schema on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the pubsub/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/pubsub/docs

NOTES
    These variants are also available:

        $ gcloud alpha pubsub schemas describe

        $ gcloud beta pubsub schemas describe
```

### gcloud pubsub schemas list

```text
NAME
    gcloud pubsub schemas list - list Pub/Sub schemas

SYNOPSIS
    gcloud pubsub schemas list [--view=VIEW; default="basic"]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Pub/Sub schemas.

EXAMPLES
    To list the schemas, run:

        $ gcloud pubsub schemas list

FLAGS
     --view=VIEW; default="basic"
        There are two possible views, 'basic' and 'full', default is 'basic'.
        VIEW must be one of:

         basic
            Include the name and type of the schema, but not the definition.

         full
            Include all Schema object fields.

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
    This command uses the pubsub/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/pubsub/docs

NOTES
    These variants are also available:

        $ gcloud alpha pubsub schemas list

        $ gcloud beta pubsub schemas list
```

### gcloud pubsub schemas list-revisions

```text
NAME
    gcloud pubsub schemas list-revisions - list revisions of a Pub/Sub schema

SYNOPSIS
    gcloud pubsub schemas list-revisions SCHEMA [--view=VIEW; default="basic"]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List revisions of a Pub/Sub schema.

EXAMPLES
    To list the revisions for a schema, run:

        $ gcloud pubsub schemas list-revisions my-schema

POSITIONAL ARGUMENTS
     Schema resource - Parent Pub/Sub schema to list all contained revisions.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument schema on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCHEMA
          ID of the schema or fully qualified identifier for the schema.

          To set the schema attribute:
          + provide the argument schema on the command line.

FLAGS
     --view=VIEW; default="basic"
        There are two possible views, 'basic' and 'full', default is 'basic'.
        VIEW must be one of:

         basic
            Include the name and type of the schema, but not the definition.

         full
            Include all Schema object fields.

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
    This command uses the pubsub/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/pubsub/docs

NOTES
    These variants are also available:

        $ gcloud alpha pubsub schemas list-revisions

        $ gcloud beta pubsub schemas list-revisions
```

### gcloud pubsub schemas rollback

Adapted (not in the official docs): in this help text, the `rollback` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pubsub schemas rollback - roll back a Pub/Sub schema to a specified
        revision

SYNOPSIS
    gcloud pubsub schemas rollback SCHEMA --revision-id=REVISION_ID
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Roll back a Pub/Sub schema to a specified revision.

EXAMPLES
    To roll back to an existing schema revision called "key-schema" with
    revision_id: "0a0b0c0d", run:

        $ gcloud pubsub schemas rollback key-schema --revision-id=0a0b0c0d \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Schema resource - Name of the schema to rollback. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument schema on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCHEMA
          ID of the schema or fully qualified identifier for the schema.

          To set the schema attribute:
          + provide the argument schema on the command line.

REQUIRED FLAGS
     --revision-id=REVISION_ID
        The revision to roll back to.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha pubsub schemas rollback

        $ gcloud beta pubsub schemas rollback
```

### gcloud pubsub schemas validate-message

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pubsub schemas validate-message - validate a message against a
        Pub/Sub schema

SYNOPSIS
    gcloud pubsub schemas validate-message --message=MESSAGE
        --message-encoding=MESSAGE_ENCODING
        (--schema-name=SCHEMA_NAME | --type=TYPE (--definition=DEFINITION
          | --definition-file=PATH_TO_FILE)) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Validate a message against a Pub/Sub schema.

EXAMPLES
    To validate message against provided PROTOCOL_BUFFER schema, run:

        $ gcloud pubsub schemas validate-message --message="{\"key\": \"my-key\"}" --message-encoding=JSON --definition="syntax = 'proto3'; message Message { optional string key = 1; }" --type=PROTOCOL_BUFFER

    To validate an equivalent AVRO schema, run:

        $ gcloud pubsub schemas validate-message \
            --definition='{ "type": "record", "namespace": "my.ns", "name":
         "KeyMsg", "fields": [ { "name": "key", "type": "string" } ] }' \
            --type=AVRO

REQUIRED FLAGS
     --message=MESSAGE
        The message to validate against the schema.

     --message-encoding=MESSAGE_ENCODING
        The encoding of the message. MESSAGE_ENCODING must be one of: binary,
        json.

     Schema definition.

     Exactly one of these must be specified:

       --schema-name=SCHEMA_NAME
          Name or full path of an existing schema.

       Or at least one of these can be specified:

         --type=TYPE
            Type of the schema. TYPE must be one of: avro, protocol-buffer.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         Schema specification.

         Exactly one of these must be specified:

           --definition=DEFINITION
              Inline schema definition.

           --definition-file=PATH_TO_FILE
              File containing schema definition. Use a full or relative path to
              a local file containing the value of definition_file.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the pubsub/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/pubsub/docs

NOTES
    These variants are also available:

        $ gcloud alpha pubsub schemas validate-message

        $ gcloud beta pubsub schemas validate-message
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud pubsub schemas validate-message \
    --message='{"key": "my-key"}' \
    --message-encoding=JSON \
    --definition='{ "type": "record", "namespace": "my.ns", "name": "KeyMsg", "fields": [ { "name": "key", "type": "string" } ] }' \
    --type=AVRO
```

### gcloud pubsub schemas validate-schema

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud pubsub schemas validate-schema - validate a Pub/Sub schema

SYNOPSIS
    gcloud pubsub schemas validate-schema --type=TYPE
        (--definition=DEFINITION | --definition-file=PATH_TO_FILE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Validate a new Pub/Sub schema.

EXAMPLES
    To validate a PROTOCOL_BUFFER schema, run:

        $ gcloud pubsub schemas validate-schema \
            --definition="syntax = 'proto3'; message Message { optional string key = 1; }" --type=PROTOCOL_BUFFER

    To validate an equivalent AVRO schema, run:

        $ gcloud pubsub schemas validate-schema \
            --definition='{ "type": "record", "namespace": "my.ns", "name":
         "KeyMsg", "fields": [ { "name": "key", "type": "string" } ] }' \
            --type=AVRO

REQUIRED FLAGS
     --type=TYPE
        Type of the schema. TYPE must be one of: avro, protocol-buffer.

     Schema definition.

     Exactly one of these must be specified:

       --definition=DEFINITION
          Inline schema definition.

       --definition-file=PATH_TO_FILE
          File containing schema definition. Use a full or relative path to a
          local file containing the value of definition_file.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the pubsub/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/pubsub/docs

NOTES
    These variants are also available:

        $ gcloud alpha pubsub schemas validate-schema

        $ gcloud beta pubsub schemas validate-schema
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined.

```bash
gcloud pubsub schemas validate-schema \
    --definition='{ "type": "record", "namespace": "my.ns", "name": "KeyMsg", "fields": [ { "name": "key", "type": "string" } ] }' \
    --type=AVRO
```

### gcloud beta pubsub schemas commit

```text
NAME
    gcloud beta pubsub schemas commit - commit a Pub/Sub schema revision

SYNOPSIS
    gcloud beta pubsub schemas commit SCHEMA --type=TYPE
        (--definition=DEFINITION | --definition-file=PATH_TO_FILE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pubsub schemas create

```text
NAME
    gcloud beta pubsub schemas create - create a Pub/Sub schema

SYNOPSIS
    gcloud beta pubsub schemas create SCHEMA --type=TYPE
        (--definition=DEFINITION | --definition-file=PATH_TO_FILE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pubsub schemas delete

```text
NAME
    gcloud beta pubsub schemas delete - delete a Pub/Sub schema

SYNOPSIS
    gcloud beta pubsub schemas delete SCHEMA [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pubsub schemas delete-revision

```text
NAME
    gcloud beta pubsub schemas delete-revision - delete a Pub/Sub schema
        revision

SYNOPSIS
    gcloud beta pubsub schemas delete-revision SCHEMA [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pubsub schemas describe

```text
NAME
    gcloud beta pubsub schemas describe - show details of a Pub/Sub schema

SYNOPSIS
    gcloud beta pubsub schemas describe SCHEMA [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pubsub schemas list

```text
NAME
    gcloud beta pubsub schemas list - list Pub/Sub schemas

SYNOPSIS
    gcloud beta pubsub schemas list [--view=VIEW; default="basic"]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pubsub schemas list-revisions

```text
NAME
    gcloud beta pubsub schemas list-revisions - list revisions of a Pub/Sub
        schema

SYNOPSIS
    gcloud beta pubsub schemas list-revisions SCHEMA
        [--view=VIEW; default="basic"] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pubsub schemas rollback

```text
NAME
    gcloud beta pubsub schemas rollback - roll back a Pub/Sub schema to a
        specified revision

SYNOPSIS
    gcloud beta pubsub schemas rollback SCHEMA --revision-id=REVISION_ID
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pubsub schemas validate-message

```text
NAME
    gcloud beta pubsub schemas validate-message - validate a message against a
        Pub/Sub schema

SYNOPSIS
    gcloud beta pubsub schemas validate-message --message=MESSAGE
        --message-encoding=MESSAGE_ENCODING
        (--schema-name=SCHEMA_NAME | --type=TYPE (--definition=DEFINITION
          | --definition-file=PATH_TO_FILE)) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta pubsub schemas validate-schema

```text
NAME
    gcloud beta pubsub schemas validate-schema - validate a Pub/Sub schema

SYNOPSIS
    gcloud beta pubsub schemas validate-schema --type=TYPE
        (--definition=DEFINITION | --definition-file=PATH_TO_FILE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub schemas commit

```text
NAME
    gcloud alpha pubsub schemas commit - commit a Pub/Sub schema revision

SYNOPSIS
    gcloud alpha pubsub schemas commit SCHEMA --type=TYPE
        (--definition=DEFINITION | --definition-file=PATH_TO_FILE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub schemas create

```text
NAME
    gcloud alpha pubsub schemas create - create a Pub/Sub schema

SYNOPSIS
    gcloud alpha pubsub schemas create SCHEMA --type=TYPE
        (--definition=DEFINITION | --definition-file=PATH_TO_FILE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub schemas delete

```text
NAME
    gcloud alpha pubsub schemas delete - delete a Pub/Sub schema

SYNOPSIS
    gcloud alpha pubsub schemas delete SCHEMA [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub schemas delete-revision

```text
NAME
    gcloud alpha pubsub schemas delete-revision - delete a Pub/Sub schema
        revision

SYNOPSIS
    gcloud alpha pubsub schemas delete-revision SCHEMA [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub schemas describe

```text
NAME
    gcloud alpha pubsub schemas describe - show details of a Pub/Sub schema

SYNOPSIS
    gcloud alpha pubsub schemas describe SCHEMA [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub schemas list

```text
NAME
    gcloud alpha pubsub schemas list - list Pub/Sub schemas

SYNOPSIS
    gcloud alpha pubsub schemas list [--view=VIEW; default="basic"]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub schemas list-revisions

```text
NAME
    gcloud alpha pubsub schemas list-revisions - list revisions of a Pub/Sub
        schema

SYNOPSIS
    gcloud alpha pubsub schemas list-revisions SCHEMA
        [--view=VIEW; default="basic"] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub schemas rollback

```text
NAME
    gcloud alpha pubsub schemas rollback - roll back a Pub/Sub schema to a
        specified revision

SYNOPSIS
    gcloud alpha pubsub schemas rollback SCHEMA --revision-id=REVISION_ID
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub schemas validate-message

```text
NAME
    gcloud alpha pubsub schemas validate-message - validate a message against a
        Pub/Sub schema

SYNOPSIS
    gcloud alpha pubsub schemas validate-message --message=MESSAGE
        --message-encoding=MESSAGE_ENCODING
        (--schema-name=SCHEMA_NAME | --type=TYPE (--definition=DEFINITION
          | --definition-file=PATH_TO_FILE)) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha pubsub schemas validate-schema

```text
NAME
    gcloud alpha pubsub schemas validate-schema - validate a Pub/Sub schema

SYNOPSIS
    gcloud alpha pubsub schemas validate-schema --type=TYPE
        (--definition=DEFINITION | --definition-file=PATH_TO_FILE)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud pubsub schemas commit` | `SCHEMA` | POSITIONAL ARGUMENTS | ID of the schema or fully qualified identifier for the schema. |
| `gcloud pubsub schemas commit` | `--type=TYPE` | REQUIRED FLAGS | The type of the schema. |
| `gcloud pubsub schemas commit` | `--definition=DEFINITION` | REQUIRED FLAGS | The new definition of the schema. |
| `gcloud pubsub schemas commit` | `--definition-file=PATH_TO_FILE` | REQUIRED FLAGS | File containing the new schema definition. |
| `gcloud pubsub schemas create` | `SCHEMA` | POSITIONAL ARGUMENTS | ID of the schema or fully qualified identifier for the schema. |
| `gcloud pubsub schemas create` | `--type=TYPE` | REQUIRED FLAGS | Type of the schema. |
| `gcloud pubsub schemas create` | `--definition=DEFINITION` | REQUIRED FLAGS | Inline schema definition. |
| `gcloud pubsub schemas create` | `--definition-file=PATH_TO_FILE` | REQUIRED FLAGS | File containing schema definition. |
| `gcloud pubsub schemas delete` | `SCHEMA` | POSITIONAL ARGUMENTS | ID of the schema or fully qualified identifier for the schema. |
| `gcloud pubsub schemas delete-revision` | `SCHEMA` | POSITIONAL ARGUMENTS | ID of the schema or fully qualified identifier for the schema. |
| `gcloud pubsub schemas describe` | `SCHEMA` | POSITIONAL ARGUMENTS | ID of the schema or fully qualified identifier for the schema. |
| `gcloud pubsub schemas list` | `--view=VIEW` | FLAGS | There are two possible views, 'basic' and 'full', default is 'basic'. Default: "basic". |
| `gcloud pubsub schemas list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud pubsub schemas list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud pubsub schemas list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud pubsub schemas list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud pubsub schemas list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud pubsub schemas list-revisions` | `SCHEMA` | POSITIONAL ARGUMENTS | ID of the schema or fully qualified identifier for the schema. |
| `gcloud pubsub schemas list-revisions` | `--view=VIEW` | FLAGS | There are two possible views, 'basic' and 'full', default is 'basic'. Default: "basic". |
| `gcloud pubsub schemas list-revisions` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud pubsub schemas list-revisions` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud pubsub schemas list-revisions` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud pubsub schemas list-revisions` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud pubsub schemas list-revisions` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud pubsub schemas rollback` | `SCHEMA` | POSITIONAL ARGUMENTS | ID of the schema or fully qualified identifier for the schema. |
| `gcloud pubsub schemas rollback` | `--revision-id=REVISION_ID` | REQUIRED FLAGS | The revision to roll back to. |
| `gcloud pubsub schemas validate-message` | `--message=MESSAGE` | REQUIRED FLAGS | The message to validate against the schema. |
| `gcloud pubsub schemas validate-message` | `--message-encoding=MESSAGE_ENCODING` | REQUIRED FLAGS | The encoding of the message. |
| `gcloud pubsub schemas validate-message` | `--schema-name=SCHEMA_NAME` | REQUIRED FLAGS | Name or full path of an existing schema. |
| `gcloud pubsub schemas validate-message` | `--type=TYPE` | REQUIRED FLAGS | Type of the schema. |
| `gcloud pubsub schemas validate-message` | `--definition=DEFINITION` | REQUIRED FLAGS | Inline schema definition. |
| `gcloud pubsub schemas validate-message` | `--definition-file=PATH_TO_FILE` | REQUIRED FLAGS | File containing schema definition. |
| `gcloud pubsub schemas validate-schema` | `--type=TYPE` | REQUIRED FLAGS | Type of the schema. |
| `gcloud pubsub schemas validate-schema` | `--definition=DEFINITION` | REQUIRED FLAGS | Inline schema definition. |
| `gcloud pubsub schemas validate-schema` | `--definition-file=PATH_TO_FILE` | REQUIRED FLAGS | File containing schema definition. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `commit` / `create` / `delete` / `delete-revision` / `rollback` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SCHEMA_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the help puts the `gcloud pubsub schemas create` example on the same line as the sentence before it ("... run:        $ gcloud pubsub schemas create ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (the help text above is verbatim): the `delete-revision` example says `To roll back to an existing schema revision called "key-schema" with revision_id: "0a0b0c0d", run:`, but `gcloud pubsub schemas delete-revision key-schema@0a0b0c0d` deletes that revision ("delete a Pub/Sub schema revision"); to roll back to the revision, run `gcloud pubsub schemas rollback key-schema --revision-id=0a0b0c0d` (the `rollback` example on this page).
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): in the `commit` examples `gcloud help` runs the sentence "To commit an equivalent AVRO schema revision, run:" into the first command, so it would be passed as arguments; the help text above sets the sentence apart as its own paragraph, and the runnable form ends the command at `--type=protocol-buffer`.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the AVRO `commit` example quotes the keys and strings of `--definition` with single quotes (`{ 'type': 'record', ... }`), which is not valid JSON; the runnable form uses the double-quoted JSON of the AVRO `validate-schema` example on this page, inside single shell quotes.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the AVRO `validate-message` example omits `--message` and `--message-encoding`, which the SYNOPSIS requires (`--message=MESSAGE --message-encoding=MESSAGE_ENCODING`; gcloud 593.0.0: "Must be specified"); the runnable form adds the same message and encoding as the PROTOCOL_BUFFER example above it (`--message="{\"key\": \"my-key\"}" --message-encoding=JSON`).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/schemas (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
