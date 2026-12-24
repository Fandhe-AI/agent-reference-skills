---
source: https://docs.cloud.google.com/sdk/gcloud/reference/oracle-database/database-connections
---

# gcloud oracle-database database-connections

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud oracle-database database-connections create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ODB_NETWORK_ID`, `SECRET_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database database-connections create - create a new
        DatabaseConnection

SYNOPSIS
    gcloud oracle-database database-connections create DATABASE_CONNECTION
        --connection-string=CONNECTION_STRING [--async]
        [--display-name=DISPLAY_NAME] [--labels=[LABELS,...]]
        [--location=LOCATION] [--odb-network=ODB_NETWORK]
        [--password-secret-version=PASSWORD_SECRET_VERSION]
        [--request-id=REQUEST_ID] [--secret=SECRET] [--username=USERNAME]
        [--wallet-secret-version=WALLET_SECRET_VERSION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new DatabaseConnection.

EXAMPLES
    To create a DatabaseConnection with id my-connection in the location
    us-east4 with display-name my connection, connection-string
    my-db-host.example.com:1521/my-service, username admin,
    password-secret-version projects/PROJECT_ID/secrets/SECRET_ID/versions/1,
    and odb-network
    projects/PROJECT_ID/locations/us-east4/odbNetworks/ODB_NETWORK_ID, run:

        $ gcloud oracle-database database-connections create my-connection \
            --location=us-east4 --display-name="my connection" \
            --connection-string="my-db-host.example.com:1521/my-service" \
            --username="admin" \
            --password-secret-version=projects/PROJECT_ID/secrets/SECRET_ID/versions/1 \
            --odb-network=projects/PROJECT_ID/locations/us-east4/odbNetworks/ODB_NETWORK_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DatabaseConnection resource - Identifier. The resource name of the
     DatabaseConnection. Format:
     projects/{project}/locations/{location}/databaseConnections/{database_connection}
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument database_connection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument database_connection on the command line with a
        fully specified name;
      * provide the argument --location on the command line.

     This must be specified.

       DATABASE_CONNECTION
          ID of the databaseConnection or fully qualified identifier for the
          databaseConnection.

          To set the database_connection attribute:
          + provide the argument database_connection on the command line.

REQUIRED FLAGS
     --connection-string=CONNECTION_STRING
        Oracle Easy Connect or TNS connection string. Example:
        "your-db-host.example.com:1521/YOUR_SERVICE_NAME"

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --display-name=DISPLAY_NAME
        User-friendly display name for the connection.

     --labels=[LABELS,...]
        Optional: Labels as key-value pairs to organize the resource.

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
        For resources [database_connection, odb-network], provides fallback
        value for resource location attribute. When the resource's full URI
        path is not provided, location will fallback to this flag value.

     Arguments for the network configuration.

     OdbNetwork resource - For Oracle Database@Google cloud resources. Format:
     projects/{project}/locations/{location}/odbNetworks/{odbNetwork} This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --odb-network on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --odb-network on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     --odb-network=ODB_NETWORK
        ID of the odbNetwork or fully qualified identifier for the odbNetwork.

        To set the odb-network attribute:
        * provide the argument --odb-network on the command line.

     SecretVersion resource - The resource name of the GCP Secret Manager
     secret version containing the password for the specified username. Format:
     projects/{project}/secrets/{secret_id}/versions/{version_id} The service's
     Per-Product Per-Project Service Account (P4SA) must have the
     'secretmanager.secretAccessor' permission on this secret. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --password-secret-version on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the secret attribute:
      * provide the argument --password-secret-version on the command line
        with a fully specified name;
      * provide the argument --secret on the command line.

     --password-secret-version=PASSWORD_SECRET_VERSION
        ID of the secretVersion or fully qualified identifier for the
        secretVersion.

        To set the secret-version attribute:
        * provide the argument --password-secret-version on the command line.

     --request-id=REQUEST_ID
        An optional ID to identify the request. This value is used to identify
        duplicate requests. If you make a request with the same request ID and
        the original request is still in progress or completed, the server
        ignores the second request. This prevents clients from accidentally
        creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

     --secret=SECRET
        For resources [password-secret-version, wallet-secret-version],
        provides fallback value for resource secret attribute. When the
        resource's full URI path is not provided, secret will fallback to this
        flag value.

     --username=USERNAME
        The default database username to use for connections.

     Arguments for the wallet source.

     SecretVersion resource - Optional: The resource name of the GCP Secret
     Manager secret version containing base64 encoded content of the Oracle
     Wallet ZIP file required for mTLS/TLS connections. Format:
     projects/{project}/secrets/{secret_id}/versions/{version_id} The service's
     Per-Product Per-Project Service Account (P4SA) must have the
     'secretmanager.secretAccessor' permission on this secret. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --wallet-secret-version on the command line with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the secret attribute:
      * provide the argument --wallet-secret-version on the command line with
        a fully specified name;
      * provide the argument --secret on the command line.

     --wallet-secret-version=WALLET_SECRET_VERSION
        ID of the secretVersion or fully qualified identifier for the
        secretVersion.

        To set the secret-version attribute:
        * provide the argument --wallet-secret-version on the command line.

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

### gcloud oracle-database database-connections delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATABASE_CONNECTION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database database-connections delete - delete a
        DatabaseConnection

SYNOPSIS
    gcloud oracle-database database-connections delete
        (DATABASE_CONNECTION : --location=LOCATION) [--async]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a DatabaseConnection.

EXAMPLES
    To delete a DatabaseConnection with id DATABASE_CONNECTION_ID in the location
    us-east4, run:

        $ gcloud oracle-database database-connections delete DATABASE_CONNECTION_ID \
            --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DatabaseConnection resource - The name of the resource in the following
     format:
     projects/{project}/locations/{location}/databaseConnections/{database_connection}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument database_connection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATABASE_CONNECTION
          ID of the databaseConnection or fully qualified identifier for the
          databaseConnection.

          To set the database_connection attribute:
          + provide the argument database_connection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the databaseConnection resource.

          To set the location attribute:
          + provide the argument database_connection on the command line with
            a fully specified name;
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

### gcloud oracle-database database-connections describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATABASE_CONNECTION_ID`), also in its description, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database database-connections describe - get details of a
        DatabaseConnection

SYNOPSIS
    gcloud oracle-database database-connections describe
        (DATABASE_CONNECTION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get details of a DatabaseConnection.

EXAMPLES
    To get a DatabaseConnection with id DATABASE_CONNECTION_ID in the location us-east4,
    run:

        $ gcloud oracle-database database-connections describe \
            DATABASE_CONNECTION_ID --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DatabaseConnection resource - The name of the DatabaseConnection in the
     following format:
     projects/{project}/locations/{location}/databaseConnections/{database_connection}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument database_connection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATABASE_CONNECTION
          ID of the databaseConnection or fully qualified identifier for the
          databaseConnection.

          To set the database_connection attribute:
          + provide the argument database_connection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the databaseConnection resource.

          To set the location attribute:
          + provide the argument database_connection on the command line with
            a fully specified name;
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

### gcloud oracle-database database-connections execute-sql

Adapted (not in the official docs): in this help text, the `execute-sql` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATABASE_CONNECTION_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database database-connections execute-sql - execute a SQL
        statement on a DatabaseConnection

SYNOPSIS
    gcloud oracle-database database-connections execute-sql
        (DATABASE_CONNECTION : --location=LOCATION)
        --sql-statement=SQL_STATEMENT
        [--params=[name=NAME],[typeName=TYPENAME],[value=VALUE]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Executes a SQL statement on a DatabaseConnection. Supports SELECT queries
    as well as DML and DDL statements, which are autocommitted.

EXAMPLES
    To execute a SQL statement on a DatabaseConnection with id DATABASE_CONNECTION_ID in
    the location us-east4, run:

        $ gcloud oracle-database database-connections execute-sql \
            DATABASE_CONNECTION_ID --location=us-east4 \
            --sql-statement="SELECT 1 FROM DUAL" \
            --project=PROJECT_ID

    To execute a parameterized SQL statement with bind variables (where value
    takes JSON) on a DatabaseConnection with id DATABASE_CONNECTION_ID in the location
    us-east4, run:

        $ gcloud oracle-database database-connections execute-sql \
            DATABASE_CONNECTION_ID --location=us-east4 \
            --sql-statement="SELECT * FROM employees WHERE department_id = :dept_id AND status = :status" --params='name=dept_id,value=10' \
            --params='name=status,value="ACTIVE"' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DatabaseConnection resource - The name of the DatabaseConnection in the
     following format:
     projects/{project}/locations/{location}/databaseConnections/{database_connection}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument database_connection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATABASE_CONNECTION
          ID of the databaseConnection or fully qualified identifier for the
          databaseConnection.

          To set the database_connection attribute:
          + provide the argument database_connection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the databaseConnection resource.

          To set the location attribute:
          + provide the argument database_connection on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --sql-statement=SQL_STATEMENT
        The SQL statement to execute.

OPTIONAL FLAGS
     --params=[name=NAME],[typeName=TYPENAME],[value=VALUE]
        Optional: Bind variables (parameters) to be used with the SQL
        statement. Supports named bind variables (e.g., :dept_id, :status in
        Oracle SQL) or positional parameters (:1, :2).

         name
            The name of the SQL bind parameter (excluding the leading colon,
            e.g. "id"). If omitted, parameters bind positionally based on their
            order in the list.

         typeName
            Optional: Datatype hint for the parameter (e.g., "VARCHAR2",
            "NUMBER", "DATE", "TIMESTAMP"). If omitted, the Oracle driver will
            infer the type from the value string.

         value
            Use protobuf.Value so clients can pass ints, bools, and strings
            natively.

        Shorthand Example:

            --params=name=string,typeName=string,value={...} --params=name=string,typeName=string,value={...}

        JSON Example:

            --params='[{"name": "string", "typeName": "string", "value": {...}}]'

        File Example:

            --params=path_to_file.(yaml|json)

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

### gcloud oracle-database database-connections list

```text
NAME
    gcloud oracle-database database-connections list - list all
        DatabaseConnections

SYNOPSIS
    gcloud oracle-database database-connections list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all DatabaseConnections.

EXAMPLES
    To list all DatabaseConnections in the location us-east4, run:

        $ gcloud oracle-database database-connections list \
            --location=us-east4

REQUIRED FLAGS
     Location resource - The parent value for the DatabaseConnection in the
     following format: projects/{project}/locations/{location}. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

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

### gcloud oracle-database database-connections test

Adapted (not in the official docs): in this help text, the `test` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATABASE_CONNECTION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database database-connections test - test connectivity of a
        DatabaseConnection

SYNOPSIS
    gcloud oracle-database database-connections test
        (DATABASE_CONNECTION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Tests connectivity of a DatabaseConnection.

EXAMPLES
    To test connectivity of a DatabaseConnection with id DATABASE_CONNECTION_ID in the
    location us-east4, run:

        $ gcloud oracle-database database-connections test DATABASE_CONNECTION_ID \
            --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DatabaseConnection resource - The name of the DatabaseConnection to test.
     Format:
     projects/{project}/locations/{location}/databaseConnections/{database_connection}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument database_connection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATABASE_CONNECTION
          ID of the databaseConnection or fully qualified identifier for the
          databaseConnection.

          To set the database_connection attribute:
          + provide the argument database_connection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the databaseConnection resource.

          To set the location attribute:
          + provide the argument database_connection on the command line with
            a fully specified name;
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

### gcloud oracle-database database-connections update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATABASE_CONNECTION_ID`, `SECRET_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database database-connections update - update a
        DatabaseConnection

SYNOPSIS
    gcloud oracle-database database-connections update
        (DATABASE_CONNECTION : --location=LOCATION) [--async]
        [--request-id=REQUEST_ID] [--secret=SECRET]
        [--clear-password-secret-version
          | --password-secret-version=PASSWORD_SECRET_VERSION]
        [--clear-wallet-secret-version
          | --wallet-secret-version=WALLET_SECRET_VERSION]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a DatabaseConnection.

EXAMPLES
    To update the password secret version of a DatabaseConnection with id
    DATABASE_CONNECTION_ID in the location us-east4, run:

        $ gcloud oracle-database database-connections update DATABASE_CONNECTION_ID \
            --location=us-east4 \
            --password-secret-version=projects/PROJECT_ID/secrets/SECRET_ID/versions/2 \
            --project=PROJECT_ID

    To add or update labels on a DatabaseConnection with id DATABASE_CONNECTION_ID in
    the location us-east4, run:

        $ gcloud oracle-database database-connections update DATABASE_CONNECTION_ID \
            --location=us-east4 --update-labels=env=prod,team=oasis \
            --project=PROJECT_ID

    To remove the label team from the DatabaseConnection, run:

        $ gcloud oracle-database database-connections update DATABASE_CONNECTION_ID \
            --location=us-east4 --remove-labels=team \
            --project=PROJECT_ID

    To clear all labels from the DatabaseConnection, run:

        $ gcloud oracle-database database-connections update DATABASE_CONNECTION_ID \
            --location=us-east4 --clear-labels \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DatabaseConnection resource - Identifier. The resource name of the
     DatabaseConnection. Format:
     projects/{project}/locations/{location}/databaseConnections/{database_connection}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument database_connection on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATABASE_CONNECTION
          ID of the databaseConnection or fully qualified identifier for the
          databaseConnection.

          To set the database_connection attribute:
          + provide the argument database_connection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the databaseConnection resource.

          To set the location attribute:
          + provide the argument database_connection on the command line with
            a fully specified name;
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

     --secret=SECRET
        For resources [password-secret-version, wallet-secret-version],
        provides fallback value for resource secret attribute. When the
        resource's full URI path is not provided, secret will fallback to this
        flag value.

     Update password_secret_version.

     At most one of these can be specified:

       --clear-password-secret-version
          Clear password_secret_version value and set to null.

       SecretVersion resource - Set password_secret_version to new value.

       The resource name of the GCP Secret Manager secret version containing
       the password for the specified username. Format:
       projects/{project}/secrets/{secret_id}/versions/{version_id} The
       service's Per-Product Per-Project Service Account (P4SA) must have the
       'secretmanager.secretAccessor' permission on this secret. This
       represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --password-secret-version on the command line
          with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the secret attribute:
        + provide the argument --password-secret-version on the command line
          with a fully specified name;
        + provide the argument --secret on the command line.

       --password-secret-version=PASSWORD_SECRET_VERSION
          ID of the secretVersion or fully qualified identifier for the
          secretVersion.

          To set the secret-version attribute:
          + provide the argument --password-secret-version on the command
            line.

     Arguments for the wallet source.

     Update wallet_secret_version.

     At most one of these can be specified:

       --clear-wallet-secret-version
          Clear wallet_secret_version value and set to null.

       SecretVersion resource - Set wallet_secret_version to new value.

       Optional: The resource name of the GCP Secret Manager secret version
       containing base64 encoded content of the Oracle Wallet ZIP file required
       for mTLS/TLS connections. Format:
       projects/{project}/secrets/{secret_id}/versions/{version_id} The
       service's Per-Product Per-Project Service Account (P4SA) must have the
       'secretmanager.secretAccessor' permission on this secret. This
       represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --wallet-secret-version on the command line
          with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the secret attribute:
        + provide the argument --wallet-secret-version on the command line
          with a fully specified name;
        + provide the argument --secret on the command line.

       --wallet-secret-version=WALLET_SECRET_VERSION
          ID of the secretVersion or fully qualified identifier for the
          secretVersion.

          To set the secret-version attribute:
          + provide the argument --wallet-secret-version on the command line.

     Update labels.

     At most one of these can be specified:

       --labels=[LABELS,...]
          Set labels to new value. Optional: Labels as key-value pairs to
          organize the resource.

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
            Update labels value or add key value pair. Optional: Labels as
            key-value pairs to organize the resource.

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
| `gcloud oracle-database database-connections create` | `DATABASE_CONNECTION` | POSITIONAL ARGUMENTS | ID of the databaseConnection or fully qualified identifier for the databaseConnection. |
| `gcloud oracle-database database-connections create` | `--connection-string=CONNECTION_STRING` | REQUIRED FLAGS | Oracle Easy Connect or TNS connection string. |
| `gcloud oracle-database database-connections create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database database-connections create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | User-friendly display name for the connection. |
| `gcloud oracle-database database-connections create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Optional: Labels as key-value pairs to organize the resource. |
| `gcloud oracle-database database-connections create` | `--location=LOCATION` | OPTIONAL FLAGS | For resources \[database\_connection, odb-network\], provides fallback value for resource location attribute. |
| `gcloud oracle-database database-connections create` | `--odb-network=ODB_NETWORK` | OPTIONAL FLAGS | ID of the odbNetwork or fully qualified identifier for the odbNetwork. |
| `gcloud oracle-database database-connections create` | `--password-secret-version=PASSWORD_SECRET_VERSION` | OPTIONAL FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud oracle-database database-connections create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional ID to identify the request. |
| `gcloud oracle-database database-connections create` | `--secret=SECRET` | OPTIONAL FLAGS | For resources \[password-secret-version, wallet-secret-version\], provides fallback value for resource secret attribute. |
| `gcloud oracle-database database-connections create` | `--username=USERNAME` | OPTIONAL FLAGS | The default database username to use for connections. |
| `gcloud oracle-database database-connections create` | `--wallet-secret-version=WALLET_SECRET_VERSION` | OPTIONAL FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud oracle-database database-connections delete` | `DATABASE_CONNECTION` | POSITIONAL ARGUMENTS | ID of the databaseConnection or fully qualified identifier for the databaseConnection. |
| `gcloud oracle-database database-connections delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the databaseConnection resource. |
| `gcloud oracle-database database-connections delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database database-connections delete` | `--request-id=REQUEST_ID` | FLAGS | An optional ID to identify the request. |
| `gcloud oracle-database database-connections describe` | `DATABASE_CONNECTION` | POSITIONAL ARGUMENTS | ID of the databaseConnection or fully qualified identifier for the databaseConnection. |
| `gcloud oracle-database database-connections describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the databaseConnection resource. |
| `gcloud oracle-database database-connections execute-sql` | `DATABASE_CONNECTION` | POSITIONAL ARGUMENTS | ID of the databaseConnection or fully qualified identifier for the databaseConnection. |
| `gcloud oracle-database database-connections execute-sql` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the databaseConnection resource. |
| `gcloud oracle-database database-connections execute-sql` | `--sql-statement=SQL_STATEMENT` | REQUIRED FLAGS | The SQL statement to execute. |
| `gcloud oracle-database database-connections execute-sql` | `--params=[name=NAME],[typeName=TYPENAME],[value=VALUE]` | OPTIONAL FLAGS | Optional: Bind variables (parameters) to be used with the SQL statement. |
| `gcloud oracle-database database-connections list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud oracle-database database-connections list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud oracle-database database-connections list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud oracle-database database-connections list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud oracle-database database-connections list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud oracle-database database-connections list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud oracle-database database-connections test` | `DATABASE_CONNECTION` | POSITIONAL ARGUMENTS | ID of the databaseConnection or fully qualified identifier for the databaseConnection. |
| `gcloud oracle-database database-connections test` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the databaseConnection resource. |
| `gcloud oracle-database database-connections update` | `DATABASE_CONNECTION` | POSITIONAL ARGUMENTS | ID of the databaseConnection or fully qualified identifier for the databaseConnection. |
| `gcloud oracle-database database-connections update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the databaseConnection resource. |
| `gcloud oracle-database database-connections update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database database-connections update` | `--request-id=REQUEST_ID` | FLAGS | An optional ID to identify the request. |
| `gcloud oracle-database database-connections update` | `--secret=SECRET` | FLAGS | For resources \[password-secret-version, wallet-secret-version\], provides fallback value for resource secret attribute. |
| `gcloud oracle-database database-connections update` | `--clear-password-secret-version` | FLAGS | Clear password\_secret\_version value and set to null. |
| `gcloud oracle-database database-connections update` | `--password-secret-version=PASSWORD_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud oracle-database database-connections update` | `--clear-wallet-secret-version` | FLAGS | Clear wallet\_secret\_version value and set to null. |
| `gcloud oracle-database database-connections update` | `--wallet-secret-version=WALLET_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud oracle-database database-connections update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud oracle-database database-connections update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud oracle-database database-connections update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud oracle-database database-connections update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `execute-sql` / `test` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DATABASE_CONNECTION_ID`, `ODB_NETWORK_ID`, `SECRET_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/oracle-database/database-connections (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
