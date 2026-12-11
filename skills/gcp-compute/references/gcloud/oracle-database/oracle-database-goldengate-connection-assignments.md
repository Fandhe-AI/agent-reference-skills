---
source: https://docs.cloud.google.com/sdk/gcloud/reference/oracle-database/goldengate-connection-assignments
---

# gcloud oracle-database goldengate-connection-assignments

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud oracle-database goldengate-connection-assignments create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GOLDENGATE_CONNECTION_ID`, `GOLDENGATE_DEPLOYMENT_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database goldengate-connection-assignments create - create a
        new GoldengateConnectionAssignment

SYNOPSIS
    gcloud oracle-database goldengate-connection-assignments create
        GOLDENGATE_CONNECTION_ASSIGNMENT
        (--properties-goldengate-connection=PROPERTIES_GOLDENGATE_CONNECTION
          --properties-goldengate-deployment=PROPERTIES_GOLDENGATE_DEPLOYMENT)
        [--async] [--display-name=DISPLAY_NAME] [--labels=[LABELS,...]]
        [--location=LOCATION] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new GoldengateConnectionAssignment.

EXAMPLES
    To create a GoldengateConnectionAssignment with id my-assignment in the
    location us-east4 assigning connection GOLDENGATE_CONNECTION_ID to deployment
    GOLDENGATE_DEPLOYMENT_ID, run:

        $ gcloud oracle-database goldengate-connection-assignments create \
            my-assignment --location=us-east4 \
            --properties-goldengate-connection=projects/PROJECT_ID/locations/us-east4/goldengateConnections/GOLDENGATE_CONNECTION_ID \
            --properties-goldengate-deployment=projects/PROJECT_ID/locations/us-east4/goldengateDeployments/GOLDENGATE_DEPLOYMENT_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     GoldengateConnectionAssignment resource - Identifier. The name of the
     GoldengateConnectionAssignment resource in the following format:
     projects/{project}/locations/{region}/goldengateConnectionAssignments/{goldengate_connection_assignment}
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument goldengate_connection_assignment on the command
        line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument goldengate_connection_assignment on the command
        line with a fully specified name;
      * provide the argument --location on the command line.

     This must be specified.

       GOLDENGATE_CONNECTION_ASSIGNMENT
          ID of the goldengateConnectionAssignment or fully qualified
          identifier for the goldengateConnectionAssignment.

          To set the goldengate_connection_assignment attribute:
          + provide the argument goldengate_connection_assignment on the
            command line.

REQUIRED FLAGS
     The properties of a GoldengateConnectionAssignment.

     This must be specified.

       GoldengateConnection resource - The GoldengateConnection resource to be
       assigned. Format:
       projects/{project}/locations/{location}/goldengateConnections/{goldengate_connection}
       This represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --properties-goldengate-connection on the
          command line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument --properties-goldengate-connection on the
          command line with a fully specified name;
        + provide the argument --location on the command line.

       This must be specified.

         --properties-goldengate-connection=PROPERTIES_GOLDENGATE_CONNECTION
            ID of the goldengateConnection or fully qualified identifier for
            the goldengateConnection.

            To set the goldengate-connection attribute:
            - provide the argument --properties-goldengate-connection on the
              command line.

       GoldengateDeployment resource - The GoldenGateDeployment to assign the
       connection to. Format:
       projects/{project}/locations/{location}/goldengateDeployments/{goldengate_deployment}
       This represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --properties-goldengate-deployment on the
          command line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument --properties-goldengate-deployment on the
          command line with a fully specified name;
        + provide the argument --location on the command line.

       This must be specified.

         --properties-goldengate-deployment=PROPERTIES_GOLDENGATE_DEPLOYMENT
            ID of the goldengateDeployment or fully qualified identifier for
            the goldengateDeployment.

            To set the goldengate-deployment attribute:
            - provide the argument --properties-goldengate-deployment on the
              command line.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --display-name=DISPLAY_NAME
        The display name for the GoldengateConnectionAssignment.

     --labels=[LABELS,...]
        The labels or tags associated with the GoldengateConnectionAssignment.

         KEY
            Keys must start with a lowercase character and contain only hyphens
            (-), underscores (_), lowercase characters, and numbers.

         VALUE
            Values must contain only hyphens (-), underscores (_), lowercase
            characters, and numbers.

        Shorthand Example:

            --labels=string=string

        JSON Example:

            --labels='{"string": "string"}'

        File Example:

            --labels=path_to_file.(yaml|json)

     --location=LOCATION
        For resources [goldengate_connection_assignment,
        properties-goldengate-connection, properties-goldengate-deployment],
        provides fallback value for resource location attribute. When the
        resource's full URI path is not provided, location will fallback to
        this flag value.

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes since the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database goldengate-connection-assignments delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GOLDENGATE_CONNECTION_ASSIGNMENT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database goldengate-connection-assignments delete - delete a
        GoldengateConnectionAssignment

SYNOPSIS
    gcloud oracle-database goldengate-connection-assignments delete
        (GOLDENGATE_CONNECTION_ASSIGNMENT : --location=LOCATION) [--async]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a GoldengateConnectionAssignment.

EXAMPLES
    To delete a GoldengateConnectionAssignment with id GOLDENGATE_CONNECTION_ASSIGNMENT_ID in the
    location us-east4, run:

        $ gcloud oracle-database goldengate-connection-assignments delete \
            GOLDENGATE_CONNECTION_ASSIGNMENT_ID --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     GoldengateConnectionAssignment resource - The name of the
     GoldengateConnectionAssignment to delete. Format:
     projects/{project}/locations/{location}/goldengateConnectionAssignments/{goldengate_connection_assignment}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument goldengate_connection_assignment on the command
        line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GOLDENGATE_CONNECTION_ASSIGNMENT
          ID of the goldengateConnectionAssignment or fully qualified
          identifier for the goldengateConnectionAssignment.

          To set the goldengate_connection_assignment attribute:
          + provide the argument goldengate_connection_assignment on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the goldengateConnectionAssignment resource.

          To set the location attribute:
          + provide the argument goldengate_connection_assignment on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes after the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database goldengate-connection-assignments describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GOLDENGATE_CONNECTION_ASSIGNMENT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database goldengate-connection-assignments describe - get
        details of a GoldengateConnectionAssignment

SYNOPSIS
    gcloud oracle-database goldengate-connection-assignments describe
        (GOLDENGATE_CONNECTION_ASSIGNMENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get details of a GoldengateConnectionAssignment.

EXAMPLES
    To get a GoldengateConnectionAssignment with id GOLDENGATE_CONNECTION_ASSIGNMENT_ID in the
    location us-east4, run:

        $ gcloud oracle-database goldengate-connection-assignments \
            describe GOLDENGATE_CONNECTION_ASSIGNMENT_ID --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     GoldengateConnectionAssignment resource - The name of the
     GoldengateConnectionAssignment to retrieve. Format:
     projects/{project}/locations/{location}/goldengateConnectionAssignments/{goldengate_connection_assignment}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument goldengate_connection_assignment on the command
        line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GOLDENGATE_CONNECTION_ASSIGNMENT
          ID of the goldengateConnectionAssignment or fully qualified
          identifier for the goldengateConnectionAssignment.

          To set the goldengate_connection_assignment attribute:
          + provide the argument goldengate_connection_assignment on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the goldengateConnectionAssignment resource.

          To set the location attribute:
          + provide the argument goldengate_connection_assignment on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database goldengate-connection-assignments list

```text
NAME
    gcloud oracle-database goldengate-connection-assignments list - list all
        GoldengateConnectionAssignments

SYNOPSIS
    gcloud oracle-database goldengate-connection-assignments list
        --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all GoldengateConnectionAssignments.

EXAMPLES
    To list all GoldengateConnectionAssignments in the location us-east4, run:

        $ gcloud oracle-database goldengate-connection-assignments list \
            --location=us-east4

REQUIRED FLAGS
     Location resource - The parent value for the
     GoldengateConnectionAssignments. Format:
     projects/{project}/locations/{location} This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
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
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database goldengate-connection-assignments test

Adapted (not in the official docs): in this help text, the `test` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GOLDENGATE_CONNECTION_ASSIGNMENT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database goldengate-connection-assignments test - test a
        GoldengateConnectionAssignment

SYNOPSIS
    gcloud oracle-database goldengate-connection-assignments test
        (GOLDENGATE_CONNECTION_ASSIGNMENT : --location=LOCATION) [--type=TYPE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Tests the connectivity of a GoldengateConnectionAssignment.

EXAMPLES
    To test a GoldengateConnectionAssignment with id GOLDENGATE_CONNECTION_ASSIGNMENT_ID in the
    location us-east4, run:

        $ gcloud oracle-database goldengate-connection-assignments test \
            GOLDENGATE_CONNECTION_ASSIGNMENT_ID --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     GoldengateConnectionAssignment resource - Name of the connection
     assignment for which to test connection.
     projects/{project}/locations/{region}/goldengateConnectionAssignments/{goldengate_connection_assignment}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument goldengate_connection_assignment on the command
        line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GOLDENGATE_CONNECTION_ASSIGNMENT
          ID of the goldengateConnectionAssignment or fully qualified
          identifier for the goldengateConnectionAssignment.

          To set the goldengate_connection_assignment attribute:
          + provide the argument goldengate_connection_assignment on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the goldengateConnectionAssignment resource.

          To set the location attribute:
          + provide the argument goldengate_connection_assignment on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --type=TYPE
        The type of the test of the assigned connection. The only type actually
        supported is DEFAULT. TYPE must be (only one value is supported):

         default
            The default connection test.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database goldengate-connection-assignments update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GOLDENGATE_CONNECTION_ASSIGNMENT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database goldengate-connection-assignments update - update
        labels of a GoldengateConnectionAssignment

SYNOPSIS
    gcloud oracle-database goldengate-connection-assignments update
        (GOLDENGATE_CONNECTION_ASSIGNMENT : --location=LOCATION) [--async]
        [--request-id=REQUEST_ID]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update labels of a GoldengateConnectionAssignment. Only labels can be
    updated on this resource; use --update-labels, --remove-labels or
    --clear-labels to manage them.

EXAMPLES
    To add or update labels on a GoldengateConnectionAssignment with id
    GOLDENGATE_CONNECTION_ASSIGNMENT_ID in the location us-east4, run:

        $ gcloud oracle-database goldengate-connection-assignments update \
            GOLDENGATE_CONNECTION_ASSIGNMENT_ID --location=us-east4 \
            --update-labels=env=prod,team=oasis \
            --project=PROJECT_ID

    To remove the label team from the GoldengateConnectionAssignment, run:

        $ gcloud oracle-database goldengate-connection-assignments update \
            GOLDENGATE_CONNECTION_ASSIGNMENT_ID --location=us-east4 --remove-labels=team \
            --project=PROJECT_ID

    To clear all labels from the GoldengateConnectionAssignment, run:

        $ gcloud oracle-database goldengate-connection-assignments update \
            GOLDENGATE_CONNECTION_ASSIGNMENT_ID --location=us-east4 --clear-labels \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     GoldengateConnectionAssignment resource - Identifier. The name of the
     GoldengateConnectionAssignment resource in the following format:
     projects/{project}/locations/{region}/goldengateConnectionAssignments/{goldengate_connection_assignment}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument goldengate_connection_assignment on the command
        line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GOLDENGATE_CONNECTION_ASSIGNMENT
          ID of the goldengateConnectionAssignment or fully qualified
          identifier for the goldengateConnectionAssignment.

          To set the goldengate_connection_assignment attribute:
          + provide the argument goldengate_connection_assignment on the
            command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the goldengateConnectionAssignment resource.

          To set the location attribute:
          + provide the argument goldengate_connection_assignment on the
            command line with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --request-id=REQUEST_ID
        An optional ID to identify the request. This value is used to identify
        duplicate requests. If you make a request with the same request ID and
        the original request is still in progress or completed, the server
        ignores the second request. This prevents clients from accidentally
        creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

     Update labels.

     At most one of these can be specified:

       --labels=[LABELS,...]
          Set labels to new value. The labels or tags associated with the
          GoldengateConnectionAssignment.

           KEY
              Keys must start with a lowercase character and contain only
              hyphens (-), underscores (_), lowercase characters, and numbers.

           VALUE
              Values must contain only hyphens (-), underscores (_), lowercase
              characters, and numbers.

          Shorthand Example:

              --labels=string=string

          JSON Example:

              --labels='{"string": "string"}'

          File Example:

              --labels=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-labels=[UPDATE_LABELS,...]
            Update labels value or add key value pair. The labels or tags
            associated with the GoldengateConnectionAssignment.

             KEY
                Keys must start with a lowercase character and contain only
                hyphens (-), underscores (_), lowercase characters, and
                numbers.

             VALUE
                Values must contain only hyphens (-), underscores (_),
                lowercase characters, and numbers.

            Shorthand Example:

                --update-labels=string=string

            JSON Example:

                --update-labels='{"string": "string"}'

            File Example:

                --update-labels=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-labels
              Clear labels value and set to empty map.

           --remove-labels=REMOVE_LABELS
              Remove existing value from map labels. Sets remove_labels value.

              Shorthand Example:

                  --remove-labels=string,string

              JSON Example:

                  --remove-labels=["string"]

              File Example:

                  --remove-labels=path_to_file.(yaml|json)

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud oracle-database goldengate-connection-assignments create` | `GOLDENGATE_CONNECTION_ASSIGNMENT` | POSITIONAL ARGUMENTS | ID of the goldengateConnectionAssignment or fully qualified identifier for the goldengateConnectionAssignment. |
| `gcloud oracle-database goldengate-connection-assignments create` | `--properties-goldengate-connection=PROPERTIES_GOLDENGATE_CONNECTION` | REQUIRED FLAGS | ID of the goldengateConnection or fully qualified identifier for the goldengateConnection. |
| `gcloud oracle-database goldengate-connection-assignments create` | `--properties-goldengate-deployment=PROPERTIES_GOLDENGATE_DEPLOYMENT` | REQUIRED FLAGS | ID of the goldengateDeployment or fully qualified identifier for the goldengateDeployment. |
| `gcloud oracle-database goldengate-connection-assignments create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database goldengate-connection-assignments create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | The display name for the GoldengateConnectionAssignment. |
| `gcloud oracle-database goldengate-connection-assignments create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | The labels or tags associated with the GoldengateConnectionAssignment. |
| `gcloud oracle-database goldengate-connection-assignments create` | `--location=LOCATION` | OPTIONAL FLAGS | For resources \[goldengate\_connection\_assignment, properties-goldengate-connection, properties-goldengate-deployment\], provides fallback value for resource location attribute. |
| `gcloud oracle-database goldengate-connection-assignments create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional request ID to identify requests. |
| `gcloud oracle-database goldengate-connection-assignments delete` | `GOLDENGATE_CONNECTION_ASSIGNMENT` | POSITIONAL ARGUMENTS | ID of the goldengateConnectionAssignment or fully qualified identifier for the goldengateConnectionAssignment. |
| `gcloud oracle-database goldengate-connection-assignments delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the goldengateConnectionAssignment resource. |
| `gcloud oracle-database goldengate-connection-assignments delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database goldengate-connection-assignments delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud oracle-database goldengate-connection-assignments describe` | `GOLDENGATE_CONNECTION_ASSIGNMENT` | POSITIONAL ARGUMENTS | ID of the goldengateConnectionAssignment or fully qualified identifier for the goldengateConnectionAssignment. |
| `gcloud oracle-database goldengate-connection-assignments describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the goldengateConnectionAssignment resource. |
| `gcloud oracle-database goldengate-connection-assignments list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud oracle-database goldengate-connection-assignments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud oracle-database goldengate-connection-assignments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud oracle-database goldengate-connection-assignments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud oracle-database goldengate-connection-assignments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud oracle-database goldengate-connection-assignments list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud oracle-database goldengate-connection-assignments test` | `GOLDENGATE_CONNECTION_ASSIGNMENT` | POSITIONAL ARGUMENTS | ID of the goldengateConnectionAssignment or fully qualified identifier for the goldengateConnectionAssignment. |
| `gcloud oracle-database goldengate-connection-assignments test` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the goldengateConnectionAssignment resource. |
| `gcloud oracle-database goldengate-connection-assignments test` | `--type=TYPE` | FLAGS | The type of the test of the assigned connection. |
| `gcloud oracle-database goldengate-connection-assignments update` | `GOLDENGATE_CONNECTION_ASSIGNMENT` | POSITIONAL ARGUMENTS | ID of the goldengateConnectionAssignment or fully qualified identifier for the goldengateConnectionAssignment. |
| `gcloud oracle-database goldengate-connection-assignments update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the goldengateConnectionAssignment resource. |
| `gcloud oracle-database goldengate-connection-assignments update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database goldengate-connection-assignments update` | `--request-id=REQUEST_ID` | FLAGS | An optional ID to identify the request. |
| `gcloud oracle-database goldengate-connection-assignments update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud oracle-database goldengate-connection-assignments update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud oracle-database goldengate-connection-assignments update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud oracle-database goldengate-connection-assignments update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `test` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`GOLDENGATE_CONNECTION_ASSIGNMENT_ID`, `GOLDENGATE_CONNECTION_ID`, `GOLDENGATE_DEPLOYMENT_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/oracle-database/goldengate-connection-assignments (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
