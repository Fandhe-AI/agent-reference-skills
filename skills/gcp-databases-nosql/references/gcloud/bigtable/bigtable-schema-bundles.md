---
source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/schema-bundles
---

# gcloud bigtable schema-bundles

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud bigtable schema-bundles add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes) and name the existing resources with placeholders (`INSTANCE_ID`, `SCHEMA_BUNDLE_ID`, `TABLE_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable schema-bundles add-iam-policy-binding - add an IAM policy
        binding to a Bigtable schema bundle

SYNOPSIS
    gcloud bigtable schema-bundles add-iam-policy-binding
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE) --member=PRINCIPAL
        --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add an IAM policy binding to a Bigtable schema bundle. One binding consists
    of a member, a role, and an optional condition.

EXAMPLES
    To add an IAM policy binding for the role of ROLE_ID for the user
    PRINCIPAL_EMAIL with schema bundle SCHEMA_BUNDLE_ID in instance
    INSTANCE_ID and table TABLE_ID, run:

        $ gcloud bigtable schema-bundles add-iam-policy-binding \
            SCHEMA_BUNDLE_ID --instance=`INSTANCE_ID` --table=`TABLE_ID` \
            --member=`user:PRINCIPAL_EMAIL` --role=`ROLE_ID` \
            --project=PROJECT_ID

    To add an IAM policy binding which expires at the end of the year 2025 for
    the role of roles/bigtable.admin and the user PRINCIPAL_EMAIL with
    schema bundle SCHEMA_BUNDLE_ID in instance INSTANCE_ID and table TABLE_ID,
    run:

        $ gcloud bigtable schema-bundles add-iam-policy-binding \
            SCHEMA_BUNDLE_ID --instance=`INSTANCE_ID` --table=`TABLE_ID` \
            --member=`user:PRINCIPAL_EMAIL` \
            --role=`roles/bigtable.admin` \
            --condition=`expression=request.time < \
            timestamp("2021-01-01T00:00:00Z"),title=expires_end_of_2020,description=Expires at midnight on 2020-12-31` \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Schema bundle resource - Bigtable schema bundle to add the IAM policy
     binding to. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument schema_bundle on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCHEMA_BUNDLE
          ID of the schema-bundle or fully qualified identifier for the
          schema-bundle.

          To set the schema_bundle attribute:
          + provide the argument schema_bundle on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          Name of the Bigtable instance.

          To set the instance attribute:
          + provide the argument schema_bundle on the command line with a
            fully specified name;
          + provide the argument --instance on the command line.

       --table=TABLE
          Name of the Bigtable table.

          To set the table attribute:
          + provide the argument schema_bundle on the command line with a
            fully specified name;
          + provide the argument --table on the command line.

REQUIRED FLAGS
     --member=PRINCIPAL
        The principal to add the binding for. Should be of the form
        user|group|serviceAccount:email or domain:domain.

        Examples: user:test-user@example.com, group:admins@example.com,
        serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com, or
        domain:example.com.

        Some resources also accept the following special values:
        * allUsers - Special identifier that represents anyone who is on the
          internet, with or without a Google account.
        * allAuthenticatedUsers - Special identifier that represents anyone
          who is authenticated with a Google account or a service account.

     --role=ROLE
        Role name to assign to the principal. The role name is the complete
        path of a predefined role, such as roles/logging.viewer, or the role ID
        for a custom role, such as
        organizations/{ORGANIZATION_ID}/roles/logging.viewer.

OPTIONAL FLAGS
     At most one of these can be specified:

       --condition=[KEY=VALUE,...]
          A condition to include in the binding. When the condition is
          explicitly specified as None (--condition=None), a binding without a
          condition is added. When the condition is specified and is not None,
          --role cannot be a basic role. Basic roles are roles/editor,
          roles/owner, and roles/viewer. For more on conditions, refer to the
          conditions overview guide:
          https://cloud.google.com/iam/docs/conditions-overview

          When using the --condition flag, include the following key-value
          pairs:

           expression
              (Required) Condition expression that evaluates to True or False.
              This uses a subset of Common Expression Language syntax.

              If the condition expression includes a comma, use a different
              delimiter to separate the key-value pairs. Specify the delimiter
              before listing the key-value pairs. For example, to specify a
              colon (:) as the delimiter, do the following:
              --condition=^:^title=TITLE:expression=EXPRESSION. For more
              information, see
              https://cloud.google.com/sdk/gcloud/reference/topic/escaping.

           title
              (Required) A short string describing the purpose of the
              expression.

           description
              (Optional) Additional description for the expression.

       --condition-from-file=PATH_TO_FILE
          Path to a local JSON or YAML file that defines the condition. To see
          available fields, see the help for --condition. Use a full or
          relative path to a local file containing the value of condition.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the bigtableadmin/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/bigtable/

NOTES
    These variants are also available:

        $ gcloud alpha bigtable schema-bundles add-iam-policy-binding

        $ gcloud beta bigtable schema-bundles add-iam-policy-binding
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud bigtable schema-bundles add-iam-policy-binding SCHEMA_BUNDLE_ID \
    --instance='INSTANCE_ID' \
    --table='TABLE_ID' \
    --member='user:PRINCIPAL_EMAIL' \
    --role='ROLE_ID' \
    --project=PROJECT_ID

gcloud bigtable schema-bundles add-iam-policy-binding SCHEMA_BUNDLE_ID \
    --instance='INSTANCE_ID' \
    --table='TABLE_ID' \
    --member='user:PRINCIPAL_EMAIL' \
    --role='roles/bigtable.admin' \
    --condition='expression=request.time < timestamp("2021-01-01T00:00:00Z"),title=expires_end_of_2020,description=Expires at midnight on 2020-12-31' \
    --project=PROJECT_ID
```

### gcloud bigtable schema-bundles create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `TABLE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable schema-bundles create - create a new Bigtable schema bundle

SYNOPSIS
    gcloud bigtable schema-bundles create
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE)
        (--avro-schema-path=AVRO_SCHEMA_PATH
          | --proto-descriptors-file=PROTO_DESCRIPTORS_FILE) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Bigtable schema bundle.

EXAMPLES
    To create a schema bundle my-schema-bundle in instance INSTANCE_ID and
    table TABLE_ID, using the descriptor file my-descriptor-file.pb:

        $ gcloud bigtable schema-bundles create my-schema-bundle \
            --instance=INSTANCE_ID --table=TABLE_ID \
            --proto-descriptors-file=my-descriptor-file.pb \
            --project=PROJECT_ID

    To create the same schema bundle using the Avro schema file
    my-schema-file.avsc:

        $ gcloud bigtable schema-bundles create my-schema-bundle \
            --instance=INSTANCE_ID --table=TABLE_ID \
            --avro-schema-path=my-schema-file.avsc \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Schema bundle resource - Bigtable schema bundle to create. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument schema_bundle on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCHEMA_BUNDLE
          ID of the schema-bundle or fully qualified identifier for the
          schema-bundle.

          To set the schema_bundle attribute:
          + provide the argument schema_bundle on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          Name of the Bigtable instance.

          To set the instance attribute:
          + provide the argument schema_bundle on the command line with a
            fully specified name;
          + provide the argument --instance on the command line.

       --table=TABLE
          Name of the Bigtable table.

          To set the table attribute:
          + provide the argument schema_bundle on the command line with a
            fully specified name;
          + provide the argument --table on the command line.

REQUIRED FLAGS
     The schema to include in the bundle.

     Exactly one of these must be specified:

       --avro-schema-path=AVRO_SCHEMA_PATH
          Path to a JSON-formatted Avro schema file (.avsc or .json), or to a
          directory that contains one or more of these files. If specified, the
          schema bundle contains the Avro schemas. Each file must contain a
          valid, self-contained Avro schema, as described in
          https://avro.apache.org/docs/1.8.1/spec.html.

       --proto-descriptors-file=PROTO_DESCRIPTORS_FILE
          Path of a file that contains a protobuf-serialized
          google.protobuf.FileDescriptorSet message. If specified, the schema
          bundle contains the protobuf schema. To generate the file, install
          and run protoc with the following command:

              protoc --proto_path=IMPORT_PATH --include_imports --descriptor_set_out=DESCRIPTOR_OUTPUT_LOCATION path/to/file.proto

          where the --proto_path option specifies where to look for .proto
          files when resolving import directives (the current directory is used
          if you do not provide a value), and the --descriptor_set_out option
          specifies where you want the generated FileDescriptorSet to be
          written.

OPTIONAL FLAGS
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
    This command uses the bigtableadmin/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/bigtable/

NOTES
    These variants are also available:

        $ gcloud alpha bigtable schema-bundles create

        $ gcloud beta bigtable schema-bundles create
```

### gcloud bigtable schema-bundles delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `SCHEMA_BUNDLE_ID`, `TABLE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable schema-bundles delete - delete a Bigtable schema bundle

SYNOPSIS
    gcloud bigtable schema-bundles delete
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Bigtable schema bundle.

EXAMPLES
    To delete the schema bundle SCHEMA_BUNDLE_ID in instance INSTANCE_ID and
    table TABLE_ID:

        $ gcloud bigtable schema-bundles delete SCHEMA_BUNDLE_ID \
            --instance=INSTANCE_ID --table=TABLE_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Schema bundle resource - Bigtable schema bundle to delete. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument schema_bundle on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCHEMA_BUNDLE
          ID of the schema-bundle or fully qualified identifier for the
          schema-bundle.

          To set the schema_bundle attribute:
          + provide the argument schema_bundle on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          Name of the Bigtable instance.

          To set the instance attribute:
          + provide the argument schema_bundle on the command line with a
            fully specified name;
          + provide the argument --instance on the command line.

       --table=TABLE
          Name of the Bigtable table.

          To set the table attribute:
          + provide the argument schema_bundle on the command line with a
            fully specified name;
          + provide the argument --table on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the bigtableadmin/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/bigtable/

NOTES
    These variants are also available:

        $ gcloud alpha bigtable schema-bundles delete

        $ gcloud beta bigtable schema-bundles delete
```

### gcloud bigtable schema-bundles describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `SCHEMA_BUNDLE_ID`, `TABLE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable schema-bundles describe - describe a Bigtable schema bundle

SYNOPSIS
    gcloud bigtable schema-bundles describe
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Bigtable schema bundle.

EXAMPLES
    To describe the schema bundle SCHEMA_BUNDLE_ID in instance INSTANCE_ID and
    table TABLE_ID:

        $ gcloud bigtable schema-bundles describe SCHEMA_BUNDLE_ID \
            --instance=INSTANCE_ID --table=TABLE_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Schema bundle resource - Bigtable schema bundle to describe. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument schema_bundle on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCHEMA_BUNDLE
          ID of the schema-bundle or fully qualified identifier for the
          schema-bundle.

          To set the schema_bundle attribute:
          + provide the argument schema_bundle on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          Name of the Bigtable instance.

          To set the instance attribute:
          + provide the argument schema_bundle on the command line with a
            fully specified name;
          + provide the argument --instance on the command line.

       --table=TABLE
          Name of the Bigtable table.

          To set the table attribute:
          + provide the argument schema_bundle on the command line with a
            fully specified name;
          + provide the argument --table on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the bigtableadmin/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/bigtable/

NOTES
    These variants are also available:

        $ gcloud alpha bigtable schema-bundles describe

        $ gcloud beta bigtable schema-bundles describe
```

### gcloud bigtable schema-bundles get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `SCHEMA_BUNDLE_ID`, `TABLE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable schema-bundles get-iam-policy - get an IAM policy on a
        Bigtable schema bundle

SYNOPSIS
    gcloud bigtable schema-bundles get-iam-policy
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get an IAM policy on a Bigtable schema bundle.

EXAMPLES
    To get the IAM policy on the schema bundle SCHEMA_BUNDLE_ID in instance
    INSTANCE_ID and table TABLE_ID, run:

        $ gcloud bigtable schema-bundles get-iam-policy SCHEMA_BUNDLE_ID \
            --instance=`INSTANCE_ID` --table=`TABLE_ID` \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for more
    information.

POSITIONAL ARGUMENTS
     Schema bundle resource - Bigtable schema bundle to get the IAM policy for.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument schema_bundle on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCHEMA_BUNDLE
          ID of the schema-bundle or fully qualified identifier for the
          schema-bundle.

          To set the schema_bundle attribute:
          + provide the argument schema_bundle on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          Name of the Bigtable instance.

          To set the instance attribute:
          + provide the argument schema_bundle on the command line with a
            fully specified name;
          + provide the argument --instance on the command line.

       --table=TABLE
          Name of the Bigtable table.

          To set the table attribute:
          + provide the argument schema_bundle on the command line with a
            fully specified name;
          + provide the argument --table on the command line.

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
    This command uses the bigtableadmin/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/bigtable/

NOTES
    These variants are also available:

        $ gcloud alpha bigtable schema-bundles get-iam-policy

        $ gcloud beta bigtable schema-bundles get-iam-policy
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud bigtable schema-bundles get-iam-policy SCHEMA_BUNDLE_ID \
    --instance='INSTANCE_ID' \
    --table='TABLE_ID' \
    --project=PROJECT_ID
```

### gcloud bigtable schema-bundles list

Adapted (not in the official docs): in this help text, the `list` example names the existing resources with placeholders (`INSTANCE_ID`, `TABLE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable schema-bundles list - list all schema bundles of a Bigtable
        table

SYNOPSIS
    gcloud bigtable schema-bundles list (--table=TABLE : --instance=INSTANCE)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all schema bundles of a Bigtable table.

EXAMPLES
    To list the schema bundles in instance INSTANCE_ID and table TABLE_ID:

        $ gcloud bigtable schema-bundles list --instance=INSTANCE_ID \
            --table=TABLE_ID

    To list all schema bundles that match the given filter:

        $ gcloud bigtable schema-bundles list --instance=INSTANCE_ID \
            --table=TABLE_ID --filter="name=( `NAME` ... )"

REQUIRED FLAGS
     Table resource - Bigtable table for which to list all schema bundles. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --table on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --table=TABLE
          ID of the table or fully qualified identifier for the table.

          To set the table attribute:
          + provide the argument --table on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --instance=INSTANCE
          Name of the Bigtable instance.

          To set the instance attribute:
          + provide the argument --table on the command line with a fully
            specified name;
          + provide the argument --instance on the command line.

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
    This command uses the bigtableadmin/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/bigtable/

NOTES
    These variants are also available:

        $ gcloud alpha bigtable schema-bundles list

        $ gcloud beta bigtable schema-bundles list
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud bigtable schema-bundles list \
    --instance=INSTANCE_ID \
    --table=TABLE_ID \
    --filter='name=( projects/PROJECT_ID/instances/INSTANCE_ID/tables/TABLE_ID/schemaBundles/my-schema-bundle )'
```

### gcloud bigtable schema-bundles remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes) and name the existing resources with placeholders (`INSTANCE_ID`, `SCHEMA_BUNDLE_ID`, `TABLE_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable schema-bundles remove-iam-policy-binding - remove an IAM
        policy binding from a Bigtable schema bundle

SYNOPSIS
    gcloud bigtable schema-bundles remove-iam-policy-binding
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE) --member=PRINCIPAL
        --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an IAM policy binding from a Bigtable schema bundle. One binding
    consists of a member, a role, and an optional condition.

EXAMPLES
    To remove an IAM policy binding for the role of ROLE_ID for the user
    PRINCIPAL_EMAIL with schema bundle SCHEMA_BUNDLE_ID in instance
    INSTANCE_ID and table TABLE_ID, run:

        $ gcloud bigtable schema-bundles remove-iam-policy-binding \
            SCHEMA_BUNDLE_ID --instance=`INSTANCE_ID` --table=`TABLE_ID` \
            --member=`user:PRINCIPAL_EMAIL` --role=`ROLE_ID` \
            --project=PROJECT_ID

    To remove an IAM policy binding which expires at the end of the year 2025
    for the role of roles/bigtable.admin and the user PRINCIPAL_EMAIL
    with schema bundle SCHEMA_BUNDLE_ID in instance INSTANCE_ID and table
    TABLE_ID, run:

        $ gcloud bigtable schema-bundles remove-iam-policy-binding \
            SCHEMA_BUNDLE_ID --instance=`INSTANCE_ID` --table=`TABLE_ID` \
            --member=`user:PRINCIPAL_EMAIL` \
            --role=`roles/bigtable.admin` \
            --condition=`expression=request.time < \
            timestamp("2021-01-01T00:00:00Z"),title=expires_end_of_2020,description=Expires at midnight on 2020-12-31` \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Schema bundle resource - Bigtable schema bundle to remove the IAM policy
     binding from. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument schema_bundle on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCHEMA_BUNDLE
          ID of the schema-bundle or fully qualified identifier for the
          schema-bundle.

          To set the schema_bundle attribute:
          + provide the argument schema_bundle on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          Name of the Bigtable instance.

          To set the instance attribute:
          + provide the argument schema_bundle on the command line with a
            fully specified name;
          + provide the argument --instance on the command line.

       --table=TABLE
          Name of the Bigtable table.

          To set the table attribute:
          + provide the argument schema_bundle on the command line with a
            fully specified name;
          + provide the argument --table on the command line.

REQUIRED FLAGS
     --member=PRINCIPAL
        The principal to remove the binding for. Should be of the form
        user|group|serviceAccount:email or domain:domain.

        Examples: user:test-user@example.com, group:admins@example.com,
        serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com, or
        domain:example.com.

        Deleted principals have an additional deleted: prefix and a ?uid=UID
        suffix, where UID is a unique identifier for the principal. Example:
        deleted:user:test-user@example.com?uid=123456789012345678901.

        Some resources also accept the following special values:
        * allUsers - Special identifier that represents anyone who is on the
          internet, with or without a Google account.
        * allAuthenticatedUsers - Special identifier that represents anyone
          who is authenticated with a Google account or a service account.

     --role=ROLE
        The role to remove the principal from.

OPTIONAL FLAGS
     At most one of these can be specified:

       --all
          Remove all bindings with this role and principal, irrespective of any
          conditions.

       --condition=[KEY=VALUE,...]
          The condition of the binding that you want to remove. When the
          condition is explicitly specified as None (--condition=None), a
          binding without a condition is removed. Otherwise, only a binding
          with a condition that exactly matches the specified condition
          (including the optional description) is removed. For more on
          conditions, refer to the conditions overview guide:
          https://cloud.google.com/iam/docs/conditions-overview

          When using the --condition flag, include the following key-value
          pairs:

           expression
              (Required) Condition expression that evaluates to True or False.
              This uses a subset of Common Expression Language syntax.

              If the condition expression includes a comma, use a different
              delimiter to separate the key-value pairs. Specify the delimiter
              before listing the key-value pairs. For example, to specify a
              colon (:) as the delimiter, do the following:
              --condition=^:^title=TITLE:expression=EXPRESSION. For more
              information, see
              https://cloud.google.com/sdk/gcloud/reference/topic/escaping.

           title
              (Required) A short string describing the purpose of the
              expression.

           description
              (Optional) Additional description for the expression.

       --condition-from-file=PATH_TO_FILE
          Path to a local JSON or YAML file that defines the condition. To see
          available fields, see the help for --condition. Use a full or
          relative path to a local file containing the value of condition.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the bigtableadmin/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/bigtable/

NOTES
    These variants are also available:

        $ gcloud alpha bigtable schema-bundles remove-iam-policy-binding

        $ gcloud beta bigtable schema-bundles remove-iam-policy-binding
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud bigtable schema-bundles remove-iam-policy-binding SCHEMA_BUNDLE_ID \
    --instance='INSTANCE_ID' \
    --table='TABLE_ID' \
    --member='user:PRINCIPAL_EMAIL' \
    --role='ROLE_ID' \
    --project=PROJECT_ID

gcloud bigtable schema-bundles remove-iam-policy-binding SCHEMA_BUNDLE_ID \
    --instance='INSTANCE_ID' \
    --table='TABLE_ID' \
    --member='user:PRINCIPAL_EMAIL' \
    --role='roles/bigtable.admin' \
    --condition='expression=request.time < timestamp("2021-01-01T00:00:00Z"),title=expires_end_of_2020,description=Expires at midnight on 2020-12-31' \
    --project=PROJECT_ID
```

### gcloud bigtable schema-bundles set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable schema-bundles set-iam-policy - set an IAM policy on a
        Bigtable schema bundle

SYNOPSIS
    gcloud bigtable schema-bundles set-iam-policy
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Set an IAM policy on a Bigtable schema bundle.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for more
    information.

POSITIONAL ARGUMENTS
     Schema bundle resource - Bigtable schema bundle to set the IAM policy on.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument schema_bundle on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCHEMA_BUNDLE
          ID of the schema-bundle or fully qualified identifier for the
          schema-bundle.

          To set the schema_bundle attribute:
          + provide the argument schema_bundle on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          Name of the Bigtable instance.

          To set the instance attribute:
          + provide the argument schema_bundle on the command line with a
            fully specified name;
          + provide the argument --instance on the command line.

       --table=TABLE
          Name of the Bigtable table.

          To set the table attribute:
          + provide the argument schema_bundle on the command line with a
            fully specified name;
          + provide the argument --table on the command line.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the bigtableadmin/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/bigtable/

NOTES
    These variants are also available:

        $ gcloud alpha bigtable schema-bundles set-iam-policy

        $ gcloud beta bigtable schema-bundles set-iam-policy
```

### gcloud bigtable schema-bundles update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `SCHEMA_BUNDLE_ID`, `TABLE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable schema-bundles update - update an existing Bigtable schema
        bundle

SYNOPSIS
    gcloud bigtable schema-bundles update
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE)
        (--avro-schema-path=AVRO_SCHEMA_PATH
          | --proto-descriptors-file=PROTO_DESCRIPTORS_FILE) [--async]
        [--ignore-warnings] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an existing Bigtable schema bundle.

EXAMPLES
    To update a schema bundle SCHEMA_BUNDLE_ID in instance INSTANCE_ID and
    table TABLE_ID, using the descriptor file my-descriptor-file.pb:

        $ gcloud bigtable schema-bundles update SCHEMA_BUNDLE_ID \
            --instance=INSTANCE_ID --table=TABLE_ID \
            --proto-descriptors-file=my-descriptor-file.pb \
            --project=PROJECT_ID

    To update the same schema bundle using the Avro schema file
    my-schema-file.avsc:

        $ gcloud bigtable schema-bundles update SCHEMA_BUNDLE_ID \
            --instance=INSTANCE_ID --table=TABLE_ID \
            --avro-schema-path=my-schema-file.avsc \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Schema bundle resource - Bigtable schema bundle to update. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument schema_bundle on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SCHEMA_BUNDLE
          ID of the schema-bundle or fully qualified identifier for the
          schema-bundle.

          To set the schema_bundle attribute:
          + provide the argument schema_bundle on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          Name of the Bigtable instance.

          To set the instance attribute:
          + provide the argument schema_bundle on the command line with a
            fully specified name;
          + provide the argument --instance on the command line.

       --table=TABLE
          Name of the Bigtable table.

          To set the table attribute:
          + provide the argument schema_bundle on the command line with a
            fully specified name;
          + provide the argument --table on the command line.

REQUIRED FLAGS
     The schema to include in the bundle.

     Exactly one of these must be specified:

       --avro-schema-path=AVRO_SCHEMA_PATH
          Path to a JSON-formatted Avro schema file (.avsc or .json), or to a
          directory that contains one or more of these files. If specified, the
          schema bundle contains the Avro schemas. Each file must contain a
          valid, self-contained Avro schema, as described in
          https://avro.apache.org/docs/1.8.1/spec.html. You can't modify an
          existing Avro schema. You can only add new Avro schemas to the schema
          bundle.

       --proto-descriptors-file=PROTO_DESCRIPTORS_FILE
          Path of a file that contains a protobuf-serialized
          google.protobuf.FileDescriptorSet message. If specified, the schema
          bundle contains the protobuf schema. To generate the file, install
          and run protoc with the following command:

              protoc --proto_path=IMPORT_PATH --include_imports --descriptor_set_out=DESCRIPTOR_OUTPUT_LOCATION path/to/file.proto

          where the --proto_path option specifies where to look for .proto
          files when resolving import directives (the current directory is used
          if you do not provide a value), and the --descriptor_set_out option
          specifies where you want the generated FileDescriptorSet to be
          written.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --ignore-warnings
        If true, backwards incompatible changes will be allowed.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the bigtableadmin/v2 API. The full documentation for this
    API can be found at: https://cloud.google.com/bigtable/

NOTES
    These variants are also available:

        $ gcloud alpha bigtable schema-bundles update

        $ gcloud beta bigtable schema-bundles update
```

### gcloud beta bigtable schema-bundles add-iam-policy-binding

```text
NAME
    gcloud beta bigtable schema-bundles add-iam-policy-binding - add an IAM
        policy binding to a Bigtable schema bundle

SYNOPSIS
    gcloud beta bigtable schema-bundles add-iam-policy-binding
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE) --member=PRINCIPAL
        --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta bigtable schema-bundles create

```text
NAME
    gcloud beta bigtable schema-bundles create - create a new Bigtable schema
        bundle

SYNOPSIS
    gcloud beta bigtable schema-bundles create
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE)
        (--avro-schema-path=AVRO_SCHEMA_PATH
          | --proto-descriptors-file=PROTO_DESCRIPTORS_FILE) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta bigtable schema-bundles delete

```text
NAME
    gcloud beta bigtable schema-bundles delete - delete a Bigtable schema
        bundle

SYNOPSIS
    gcloud beta bigtable schema-bundles delete
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta bigtable schema-bundles describe

```text
NAME
    gcloud beta bigtable schema-bundles describe - describe a Bigtable schema
        bundle

SYNOPSIS
    gcloud beta bigtable schema-bundles describe
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta bigtable schema-bundles get-iam-policy

```text
NAME
    gcloud beta bigtable schema-bundles get-iam-policy - get an IAM policy on a
        Bigtable schema bundle

SYNOPSIS
    gcloud beta bigtable schema-bundles get-iam-policy
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta bigtable schema-bundles list

```text
NAME
    gcloud beta bigtable schema-bundles list - list all schema bundles of a
        Bigtable table

SYNOPSIS
    gcloud beta bigtable schema-bundles list
        (--table=TABLE : --instance=INSTANCE) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta bigtable schema-bundles remove-iam-policy-binding

```text
NAME
    gcloud beta bigtable schema-bundles remove-iam-policy-binding - remove an
        IAM policy binding from a Bigtable schema bundle

SYNOPSIS
    gcloud beta bigtable schema-bundles remove-iam-policy-binding
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE) --member=PRINCIPAL
        --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta bigtable schema-bundles set-iam-policy

```text
NAME
    gcloud beta bigtable schema-bundles set-iam-policy - set an IAM policy on a
        Bigtable schema bundle

SYNOPSIS
    gcloud beta bigtable schema-bundles set-iam-policy
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta bigtable schema-bundles update

```text
NAME
    gcloud beta bigtable schema-bundles update - update an existing Bigtable
        schema bundle

SYNOPSIS
    gcloud beta bigtable schema-bundles update
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE)
        (--avro-schema-path=AVRO_SCHEMA_PATH
          | --proto-descriptors-file=PROTO_DESCRIPTORS_FILE) [--async]
        [--ignore-warnings] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable schema-bundles add-iam-policy-binding

```text
NAME
    gcloud alpha bigtable schema-bundles add-iam-policy-binding - add an IAM
        policy binding to a Bigtable schema bundle

SYNOPSIS
    gcloud alpha bigtable schema-bundles add-iam-policy-binding
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE) --member=PRINCIPAL
        --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable schema-bundles create

```text
NAME
    gcloud alpha bigtable schema-bundles create - create a new Bigtable schema
        bundle

SYNOPSIS
    gcloud alpha bigtable schema-bundles create
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE)
        (--avro-schema-path=AVRO_SCHEMA_PATH
          | --proto-descriptors-file=PROTO_DESCRIPTORS_FILE) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable schema-bundles delete

```text
NAME
    gcloud alpha bigtable schema-bundles delete - delete a Bigtable schema
        bundle

SYNOPSIS
    gcloud alpha bigtable schema-bundles delete
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable schema-bundles describe

```text
NAME
    gcloud alpha bigtable schema-bundles describe - describe a Bigtable schema
        bundle

SYNOPSIS
    gcloud alpha bigtable schema-bundles describe
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable schema-bundles get-iam-policy

```text
NAME
    gcloud alpha bigtable schema-bundles get-iam-policy - get an IAM policy on
        a Bigtable schema bundle

SYNOPSIS
    gcloud alpha bigtable schema-bundles get-iam-policy
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable schema-bundles list

```text
NAME
    gcloud alpha bigtable schema-bundles list - list all schema bundles of a
        Bigtable table

SYNOPSIS
    gcloud alpha bigtable schema-bundles list
        (--table=TABLE : --instance=INSTANCE) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable schema-bundles remove-iam-policy-binding

```text
NAME
    gcloud alpha bigtable schema-bundles remove-iam-policy-binding - remove an
        IAM policy binding from a Bigtable schema bundle

SYNOPSIS
    gcloud alpha bigtable schema-bundles remove-iam-policy-binding
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE) --member=PRINCIPAL
        --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable schema-bundles set-iam-policy

```text
NAME
    gcloud alpha bigtable schema-bundles set-iam-policy - set an IAM policy on
        a Bigtable schema bundle

SYNOPSIS
    gcloud alpha bigtable schema-bundles set-iam-policy
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable schema-bundles update

```text
NAME
    gcloud alpha bigtable schema-bundles update - update an existing Bigtable
        schema bundle

SYNOPSIS
    gcloud alpha bigtable schema-bundles update
        (SCHEMA_BUNDLE : --instance=INSTANCE --table=TABLE)
        (--avro-schema-path=AVRO_SCHEMA_PATH
          | --proto-descriptors-file=PROTO_DESCRIPTORS_FILE) [--async]
        [--ignore-warnings] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud bigtable schema-bundles add-iam-policy-binding` | `SCHEMA_BUNDLE` | POSITIONAL ARGUMENTS | ID of the schema-bundle or fully qualified identifier for the schema-bundle. |
| `gcloud bigtable schema-bundles add-iam-policy-binding` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Name of the Bigtable instance. |
| `gcloud bigtable schema-bundles add-iam-policy-binding` | `--table=TABLE` | POSITIONAL ARGUMENTS | Name of the Bigtable table. |
| `gcloud bigtable schema-bundles add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud bigtable schema-bundles add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud bigtable schema-bundles add-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | A condition to include in the binding. |
| `gcloud bigtable schema-bundles add-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud bigtable schema-bundles create` | `SCHEMA_BUNDLE` | POSITIONAL ARGUMENTS | ID of the schema-bundle or fully qualified identifier for the schema-bundle. |
| `gcloud bigtable schema-bundles create` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Name of the Bigtable instance. |
| `gcloud bigtable schema-bundles create` | `--table=TABLE` | POSITIONAL ARGUMENTS | Name of the Bigtable table. |
| `gcloud bigtable schema-bundles create` | `--avro-schema-path=AVRO_SCHEMA_PATH` | REQUIRED FLAGS | Path to a JSON-formatted Avro schema file (.avsc or .json), or to a directory that contains one or more of these files. |
| `gcloud bigtable schema-bundles create` | `--proto-descriptors-file=PROTO_DESCRIPTORS_FILE` | REQUIRED FLAGS | Path of a file that contains a protobuf-serialized google.protobuf.FileDescriptorSet message. |
| `gcloud bigtable schema-bundles create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud bigtable schema-bundles delete` | `SCHEMA_BUNDLE` | POSITIONAL ARGUMENTS | ID of the schema-bundle or fully qualified identifier for the schema-bundle. |
| `gcloud bigtable schema-bundles delete` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Name of the Bigtable instance. |
| `gcloud bigtable schema-bundles delete` | `--table=TABLE` | POSITIONAL ARGUMENTS | Name of the Bigtable table. |
| `gcloud bigtable schema-bundles describe` | `SCHEMA_BUNDLE` | POSITIONAL ARGUMENTS | ID of the schema-bundle or fully qualified identifier for the schema-bundle. |
| `gcloud bigtable schema-bundles describe` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Name of the Bigtable instance. |
| `gcloud bigtable schema-bundles describe` | `--table=TABLE` | POSITIONAL ARGUMENTS | Name of the Bigtable table. |
| `gcloud bigtable schema-bundles get-iam-policy` | `SCHEMA_BUNDLE` | POSITIONAL ARGUMENTS | ID of the schema-bundle or fully qualified identifier for the schema-bundle. |
| `gcloud bigtable schema-bundles get-iam-policy` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Name of the Bigtable instance. |
| `gcloud bigtable schema-bundles get-iam-policy` | `--table=TABLE` | POSITIONAL ARGUMENTS | Name of the Bigtable table. |
| `gcloud bigtable schema-bundles get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud bigtable schema-bundles get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud bigtable schema-bundles get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud bigtable schema-bundles get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud bigtable schema-bundles list` | `--table=TABLE` | REQUIRED FLAGS | ID of the table or fully qualified identifier for the table. |
| `gcloud bigtable schema-bundles list` | `--instance=INSTANCE` | REQUIRED FLAGS | Name of the Bigtable instance. |
| `gcloud bigtable schema-bundles list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud bigtable schema-bundles list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud bigtable schema-bundles list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud bigtable schema-bundles list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud bigtable schema-bundles list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud bigtable schema-bundles remove-iam-policy-binding` | `SCHEMA_BUNDLE` | POSITIONAL ARGUMENTS | ID of the schema-bundle or fully qualified identifier for the schema-bundle. |
| `gcloud bigtable schema-bundles remove-iam-policy-binding` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Name of the Bigtable instance. |
| `gcloud bigtable schema-bundles remove-iam-policy-binding` | `--table=TABLE` | POSITIONAL ARGUMENTS | Name of the Bigtable table. |
| `gcloud bigtable schema-bundles remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud bigtable schema-bundles remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud bigtable schema-bundles remove-iam-policy-binding` | `--all` | OPTIONAL FLAGS | Remove all bindings with this role and principal, irrespective of any conditions. |
| `gcloud bigtable schema-bundles remove-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | The condition of the binding that you want to remove. |
| `gcloud bigtable schema-bundles remove-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud bigtable schema-bundles set-iam-policy` | `SCHEMA_BUNDLE` | POSITIONAL ARGUMENTS | ID of the schema-bundle or fully qualified identifier for the schema-bundle. |
| `gcloud bigtable schema-bundles set-iam-policy` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Name of the Bigtable instance. |
| `gcloud bigtable schema-bundles set-iam-policy` | `--table=TABLE` | POSITIONAL ARGUMENTS | Name of the Bigtable table. |
| `gcloud bigtable schema-bundles set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud bigtable schema-bundles update` | `SCHEMA_BUNDLE` | POSITIONAL ARGUMENTS | ID of the schema-bundle or fully qualified identifier for the schema-bundle. |
| `gcloud bigtable schema-bundles update` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Name of the Bigtable instance. |
| `gcloud bigtable schema-bundles update` | `--table=TABLE` | POSITIONAL ARGUMENTS | Name of the Bigtable table. |
| `gcloud bigtable schema-bundles update` | `--avro-schema-path=AVRO_SCHEMA_PATH` | REQUIRED FLAGS | Path to a JSON-formatted Avro schema file (.avsc or .json), or to a directory that contains one or more of these files. |
| `gcloud bigtable schema-bundles update` | `--proto-descriptors-file=PROTO_DESCRIPTORS_FILE` | REQUIRED FLAGS | Path of a file that contains a protobuf-serialized google.protobuf.FileDescriptorSet message. |
| `gcloud bigtable schema-bundles update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud bigtable schema-bundles update` | `--ignore-warnings` | OPTIONAL FLAGS | If true, backwards incompatible changes will be allowed. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`INSTANCE_ID`, `SCHEMA_BUNDLE_ID`, `TABLE_ID`), also in their descriptions.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`.
- Role ID: `gcloud help` writes `roles/editor` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`, `SCHEMA_BUNDLE_ID`, `TABLE_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `222larabrown@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `222larabrown@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example wraps flag values in backticks (for example `` --instance=`INSTANCE_ID` ``), which the shell runs as command substitutions; the runnable form passes the values in single quotes.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the filter example `` --filter="name=( `NAME` ... )" `` puts backticks inside double quotes, so the shell runs `NAME` as a command substitution and passes its output instead of a name; the runnable form single-quotes the filter and uses a full schema bundle name with placeholder IDs (`PROJECT_ID`, `INSTANCE_ID`, `TABLE_ID`, `my-schema-bundle`).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/schema-bundles (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
