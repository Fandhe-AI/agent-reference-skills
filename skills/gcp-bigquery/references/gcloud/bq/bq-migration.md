---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/bq/migration
---

# gcloud bq migration

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha bq migration lineage describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq migration lineage describe - get the details or status of a
        lineage job

SYNOPSIS
    gcloud alpha bq migration lineage describe LINEAGE_ID --location=LOCATION
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the details of a lineage job with ID
    12345678-1234-1234-1234-1234567890ab in location us-central1, run:

        $ gcloud alpha bq migration lineage describe \
            12345678-1234-1234-1234-1234567890ab --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud alpha bq migration lineage trace

Adapted (not in the official docs): in this help text, the `trace` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq migration lineage trace - trace the data lineage of a
        source data warehouse

SYNOPSIS
    gcloud alpha bq migration lineage trace --location=LOCATION
        (--source-gcs-uris=[URI,...]
          --source-local-dirs=[LOCAL_DIR=CLOUD_STORAGE_URI,...]) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To trace the lineage of the query logs and metadata in a Cloud Storage
    folder in location us-central1, run:

        $ gcloud alpha bq migration lineage trace --location=us-central1 \
            --source-gcs-uris=gs://my-bucket/extracted-logs/ \
            --project=PROJECT_ID

    To upload extracted metadata and query log archives from a local directory
    and trace their lineage without waiting for the job to finish, run:

        $ gcloud alpha bq migration lineage trace --location=us-central1 \
            --source-local-dirs=./extracted-logs=gs://my-bucket/extracted-logs/ --async \
            --project=PROJECT_ID
```

### gcloud alpha bq migration metadata extract

Adapted (not in the official docs): in this help text, the `extract` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq migration metadata extract - extract metadata from a source
        data warehouse

SYNOPSIS
    gcloud alpha bq migration metadata extract --connector=CONNECTOR
        --output=OUTPUT [--endpoint-mode=ENDPOINT_MODE]
        [--expected-owner=EXPECTED_OWNER]
        [--run-mode=RUN_MODE; default="local"]
        [--no-address --gce-instance=GCE_INSTANCE
          --gce-service-account=GCE_SERVICE_ACCOUNT
          --gce-startup-script-url=GCE_STARTUP_SCRIPT_URL --network=NETWORK
          --service-account-user=SERVICE_ACCOUNT_USER --subnet=SUBNET
          --zone=ZONE --password-secret-version=PASSWORD_SECRET_VERSION
          | --prompt-for-password] [GCLOUD_WIDE_FLAG ...]
        [-- EXTRACTOR_ARGS ...]

EXAMPLES
    To extract Snowflake metadata to gs://my-bucket/snowflake/ using the
    extractor on this machine (which prompts for the password), run:

        $ gcloud alpha bq migration metadata extract --connector=snowflake \
            --output=gs://my-bucket/snowflake/ --project=PROJECT_ID -- \
            --host=my-account.snowflakecomputing.com --user=my-user \
            --database=MY_DB --warehouse=MY_WH

    To run the same extraction interactively on a Compute Engine instance in
    zone us-central1-a (prompting for the password), run:

        $ gcloud alpha bq migration metadata extract --connector=snowflake \
            --output=gs://my-bucket/snowflake/ --run-mode=cloud \
            --zone=us-central1-a --prompt-for-password --project=PROJECT_ID -- \
            --host=my-account.snowflakecomputing.com --user=my-user \
            --database=MY_DB --warehouse=MY_WH

    To run an automated extraction on a Compute Engine instance using a
    database password stored in Secret Manager, run:

        $ gcloud alpha bq migration metadata extract --connector=snowflake \
            --output=gs://my-bucket/snowflake/ --run-mode=cloud \
            --zone=us-central1-a \
            --password-secret-version=projects/PROJECT_ID/secrets/db-password/versions/latest --project=PROJECT_ID -- \
            --host=my-account.snowflakecomputing.com --user=my-user \
            --database=MY_DB --warehouse=MY_WH
```

### gcloud alpha bq migration query-logs extract

Adapted (not in the official docs): in this help text, the `extract` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq migration query-logs extract - extract query logs from a
        source data warehouse

SYNOPSIS
    gcloud alpha bq migration query-logs extract --connector=CONNECTOR
        --output=OUTPUT [--endpoint-mode=ENDPOINT_MODE]
        [--expected-owner=EXPECTED_OWNER]
        [--run-mode=RUN_MODE; default="local"]
        [--no-address --gce-instance=GCE_INSTANCE
          --gce-service-account=GCE_SERVICE_ACCOUNT
          --gce-startup-script-url=GCE_STARTUP_SCRIPT_URL --network=NETWORK
          --service-account-user=SERVICE_ACCOUNT_USER --subnet=SUBNET
          --zone=ZONE --password-secret-version=PASSWORD_SECRET_VERSION
          | --prompt-for-password] [GCLOUD_WIDE_FLAG ...]
        [-- EXTRACTOR_ARGS ...]

EXAMPLES
    To extract the last seven days (the default range) of Snowflake query logs
    to gs://my-bucket/snowflake-logs/ using the extractor on this machine
    (which prompts for the password), run:

        $ gcloud alpha bq migration query-logs extract \
            --connector=snowflake-logs \
            --output=gs://my-bucket/snowflake-logs/ --project=PROJECT_ID -- \
            --host=my-account.snowflakecomputing.com --user=my-user \
            --database=MY_DB --warehouse=MY_WH

    To run the same extraction interactively on a Compute Engine instance in
    zone us-central1-a (prompting for the password), run:

        $ gcloud alpha bq migration query-logs extract \
            --connector=snowflake-logs \
            --output=gs://my-bucket/snowflake-logs/ --run-mode=cloud \
            --zone=us-central1-a --prompt-for-password --project=PROJECT_ID -- \
            --host=my-account.snowflakecomputing.com --user=my-user \
            --database=MY_DB --warehouse=MY_WH

    To run an automated extraction on a Compute Engine instance using a
    database password stored in Secret Manager, run:

        $ gcloud alpha bq migration query-logs extract \
            --connector=snowflake-logs \
            --output=gs://my-bucket/snowflake-logs/ --run-mode=cloud \
            --zone=us-central1-a \
            --password-secret-version=projects/PROJECT_ID/secrets/db-password/versions/latest --project=PROJECT_ID -- \
            --host=my-account.snowflakecomputing.com --user=my-user \
            --database=MY_DB --warehouse=MY_WH
```

### gcloud alpha bq migration translate

Adapted (not in the official docs): in this help text, the `translate` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq migration translate - translate a SQL query from a source
        dialect to BigQuery

SYNOPSIS
    gcloud alpha bq migration translate --location=LOCATION
        --source-dialect=SOURCE_DIALECT --target-dialect=TARGET_DIALECT
        [--endpoint-mode=ENDPOINT_MODE]
        [--explanation-output-file=EXPLANATION_OUTPUT_FILE]
        [--input-file=INPUT_FILE] [--metadata-gcs-uri=METADATA_GCS_URI]
        [--output-file=OUTPUT_FILE]
        [--source-ddl-output-file=SOURCE_DDL_OUTPUT_FILE]
        [--source-sql-suggestion-output-file=SOURCE_SQL_SUGGESTION_OUTPUT_FILE]
        [--target-sql-suggestion-output-file=TARGET_SQL_SUGGESTION_OUTPUT_FILE]
        [--translation-config-files=[CONFIG_FILE,...]]
        [--translation-log-file=TRANSLATION_LOG_FILE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To translate a Snowflake query from stdin, run:

        $ echo 'SELECT * FROM test.my_table;' | gcloud alpha bq migration \
            translate --source-dialect=SNOWFLAKE --target-dialect=BIGQUERY \
            --location=us --project=PROJECT_ID

    To translate a Snowflake query from a file and save the output and logs to
    files, run:

        $ gcloud alpha bq migration translate --source-dialect=SNOWFLAKE \
            --target-dialect=BIGQUERY --location=us --project=PROJECT_ID \
            --input-file=input.sql --output-file=output.sql \
            --translation-log-file=translation_logs.yaml
```

### gcloud alpha bq migration translate-batch

Adapted (not in the official docs): in this help text, the `translate-batch` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq migration translate-batch - translates a batch of SQL
        queries

SYNOPSIS
    gcloud alpha bq migration translate-batch --location=LOCATION
        --source-dialect=SOURCE_DIALECT --target-dialect=TARGET_DIALECT
        --target-gcs-path=TARGET_GCS_PATH [--async] [--enable-ai-suggestion]
        [--endpoint-mode=ENDPOINT_MODE] [--source-gcs-files=[FILE_URI,...]]
        [--source-gcs-uris=[URI,...]]
        [--source-local-dirs=[LOCAL_DIR=CLOUD_STORAGE_URI,...]]
        [--source-local-files=[LOCAL_FILE=CLOUD_STORAGE_FILE_URI,...]]
        [--target-types=[TARGET_TYPE,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To translate a batch of Teradata queries in Cloud Storage in location
    us-central1, run:

        $ gcloud alpha bq migration translate-batch \
            --source-dialect=teradata --target-dialect=bigquery \
            --location=us-central1 \
            --source-gcs-uris=gs://my-bucket/queries/ \
            --target-gcs-path=gs://my-bucket/output/ \
            --project=PROJECT_ID

    To upload queries from a local directory and translate them, run:

        $ gcloud alpha bq migration translate-batch \
            --source-dialect=teradata --target-dialect=bigquery \
            --location=us-central1 \
            --source-local-dirs=./queries=gs://my-bucket/queries/ \
            --target-gcs-path=gs://my-bucket/output/ \
            --project=PROJECT_ID
```

### gcloud alpha bq migration translate-metadata

Adapted (not in the official docs): in this help text, the `translate-metadata` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq migration translate-metadata - translates metadata from zip
        files into DDL statements and table mappings

SYNOPSIS
    gcloud alpha bq migration translate-metadata --location=LOCATION
        --source-dialect=SOURCE_DIALECT --target-dialect=TARGET_DIALECT
        --target-gcs-path=TARGET_GCS_PATH [--async]
        [--endpoint-mode=ENDPOINT_MODE] [--source-gcs-files=[FILE_URI,...]]
        [--source-gcs-uris=[URI,...]]
        [--source-local-dirs=[LOCAL_DIR=CLOUD_STORAGE_URI,...]]
        [--source-local-files=[LOCAL_FILE=CLOUD_STORAGE_FILE_URI,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To translate Teradata metadata in Cloud Storage in location us-central1,
    run:

        $ gcloud alpha bq migration translate-metadata \
            --source-dialect=teradata --target-dialect=bigquery \
            --location=us-central1 \
            --source-gcs-uris=gs://my-bucket/metadata/ \
            --target-gcs-path=gs://my-bucket/ddl_output/ \
            --project=PROJECT_ID

    To upload metadata from a local directory and translate it, run:

        $ gcloud alpha bq migration translate-metadata \
            --source-dialect=teradata --target-dialect=bigquery \
            --location=us-central1 \
            --source-local-dirs=./metadata=gs://my-bucket/metadata/ \
            --target-gcs-path=gs://my-bucket/ddl_output/ \
            --project=PROJECT_ID
```

### gcloud alpha bq migration translation describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq migration translation describe - get the details or status
        of a submitted translation

SYNOPSIS
    gcloud alpha bq migration translation describe TRANSLATION_ID
        --location=LOCATION [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the details of a translation with ID
    12345678-1234-1234-1234-1234567890ab in location us-central1, run:

        $ gcloud alpha bq migration translation describe \
            12345678-1234-1234-1234-1234567890ab --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud alpha bq migration translation generate-source-ddl

Adapted (not in the official docs): in this help text, the `generate-source-ddl` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq migration translation generate-source-ddl - generates
        source DDL schemas from a batch of SQL queries using AI

SYNOPSIS
    gcloud alpha bq migration translation generate-source-ddl
        --location=LOCATION --source-dialect=SOURCE_DIALECT
        --target-dialect=TARGET_DIALECT --target-gcs-path=TARGET_GCS_PATH
        [--async] [--endpoint-mode=ENDPOINT_MODE]
        [--source-gcs-files=[FILE_URI,...]] [--source-gcs-uris=[URI,...]]
        [--source-local-dirs=[LOCAL_DIR=CLOUD_STORAGE_URI,...]]
        [--source-local-files=[LOCAL_FILE=CLOUD_STORAGE_FILE_URI,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To generate source DDL schemas for Teradata queries in Cloud Storage in
    location us-central1, run:

        $ gcloud alpha bq migration translation generate-source-ddl \
            --source-dialect=teradata --target-dialect=bigquery \
            --location=us-central1 \
            --source-gcs-uris=gs://my-bucket/queries/ \
            --target-gcs-path=gs://my-bucket/ddl/ \
            --project=PROJECT_ID

    To upload queries from a local directory and generate source DDL schemas,
    run:

        $ gcloud alpha bq migration translation generate-source-ddl \
            --source-dialect=teradata --target-dialect=bigquery \
            --location=us-central1 \
            --source-local-dirs=./queries=gs://my-bucket/queries/ \
            --target-gcs-path=gs://my-bucket/ddl/ \
            --project=PROJECT_ID
```

### gcloud alpha bq migration validation configure

Adapted (not in the official docs): in this help text, the `configure` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq migration validation configure - generate the configuration
        for validating migrated data

SYNOPSIS
    gcloud alpha bq migration validation configure --output=DIRECTORY
        (--metadata=PATH --tables-yaml=[PATH,...])
        [--endpoint-mode=ENDPOINT_MODE] [--force] [--schemas=[SCHEMA,...]]
        [--tables=[TABLE,...]] [--target-dataset=TARGET_DATASET]
        [GCLOUD_WIDE_FLAG ...] [-- CLIENT_ARGS ...]

EXAMPLES
    To generate configuration files under ./validation_config for the tables in
    the Teradata metadata archive dwh-migration-teradata-metadata.zip, migrated
    to the BigQuery dataset my_dataset, run:

        $ gcloud alpha bq migration validation configure \
            --metadata=dwh-migration-teradata-metadata.zip \
            --target-dataset=my_dataset --output=validation_config \
            --project=PROJECT_ID

    To generate configuration files for the tables of the sales schema from the
    tables.yaml mapping files under ./translation_output, overwriting any
    existing files under ./validation_config, run:

        $ gcloud alpha bq migration validation configure \
            --tables-yaml=translation_output --schemas=sales \
            --output=validation_config --force \
            --project=PROJECT_ID
```

### gcloud alpha bq migration validation run

Adapted (not in the official docs): in this help text, the `run` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha bq migration validation run - validate data migrated to
        BigQuery against its source

SYNOPSIS
    gcloud alpha bq migration validation run CONFIG_PATH [CONFIG_PATH ...]
        --location=LOCATION [--endpoint-mode=ENDPOINT_MODE]
        [--gcs-path=GCS_PATH] [--labels=[KEY=VALUE,...]] [--tables=[TABLE,...]]
        [--validation-types=[TYPE,...]] [GCLOUD_WIDE_FLAG ...]
        [-- CLIENT_ARGS ...]

EXAMPLES
    To validate the tables configured under ./validation_config with validation
    workflows in location eu, run:

        $ gcloud alpha bq migration validation run validation_config \
            --location=eu \
            --project=PROJECT_ID

    To validate only the tables sales.orders and sales.customers, staging the
    source samples under gs://my-bucket/validation/, run:

        $ gcloud alpha bq migration validation run validation_config \
            --location=eu --tables=sales.orders,sales.customers \
            --gcs-path=gs://my-bucket/validation/ \
            --project=PROJECT_ID

    To only compare the schemas and aggregates of the configured tables, run:

        $ gcloud alpha bq migration validation run validation_config \
            --location=eu --validation-types=schema,aggregate \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha bq migration lineage describe` | `LINEAGE_ID` | POSITIONAL ARGUMENTS | The ID of the lineage job to describe. |
| `gcloud alpha bq migration lineage describe` | `--location=LOCATION` | REQUIRED FLAGS | The location of the lineage job. |
| `gcloud alpha bq migration lineage describe` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha bq migration lineage trace` | `--location=LOCATION` | REQUIRED FLAGS | The location to run the lineage job in. |
| `gcloud alpha bq migration lineage trace` | `--source-gcs-uris=[URI,...]` | REQUIRED FLAGS | List of Cloud Storage folder URIs containing the extracted metadata and query log ZIP archives. |
| `gcloud alpha bq migration lineage trace` | `--source-local-dirs=[LOCAL_DIR=CLOUD_STORAGE_URI,...]` | REQUIRED FLAGS | Map of local directories to their corresponding Cloud Storage URIs (e.g., local\_dir=gs://bucket/path). |
| `gcloud alpha bq migration lineage trace` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha bq migration lineage trace` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha bq migration metadata extract` | `[-- EXTRACTOR_ARGS ...]` | POSITIONAL ARGUMENTS | Arguments forwarded to the extractor. |
| `gcloud alpha bq migration metadata extract` | `--connector=CONNECTOR` | REQUIRED FLAGS | Metadata connector to use for extraction (for example, snowflake, teradata, or redshift). |
| `gcloud alpha bq migration metadata extract` | `--output=OUTPUT` | REQUIRED FLAGS | Target path for the extracted archive: a Cloud Storage URI (gs://bucket/path) or, with --run-mode=local, a local file or directory path. |
| `gcloud alpha bq migration metadata extract` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha bq migration metadata extract` | `--expected-owner=EXPECTED_OWNER` | OPTIONAL FLAGS | Expected owner project ID of the --output Cloud Storage bucket. |
| `gcloud alpha bq migration metadata extract` | `--run-mode=RUN_MODE` | OPTIONAL FLAGS | Run mode for the extractor. Default: "local". |
| `gcloud alpha bq migration metadata extract` | `--no-address` | OPTIONAL FLAGS | Do not assign external IP to Compute Engine instance. |
| `gcloud alpha bq migration metadata extract` | `--gce-instance=GCE_INSTANCE` | OPTIONAL FLAGS | Name of the Compute Engine instance. |
| `gcloud alpha bq migration metadata extract` | `--gce-service-account=GCE_SERVICE_ACCOUNT` | OPTIONAL FLAGS | Service account for Compute Engine instance. |
| `gcloud alpha bq migration metadata extract` | `--gce-startup-script-url=GCE_STARTUP_SCRIPT_URL` | OPTIONAL FLAGS | URL to startup script. |
| `gcloud alpha bq migration metadata extract` | `--network=NETWORK` | OPTIONAL FLAGS | Network for Compute Engine instance. |
| `gcloud alpha bq migration metadata extract` | `--service-account-user=SERVICE_ACCOUNT_USER` | OPTIONAL FLAGS | User to grant serviceAccountUser role. |
| `gcloud alpha bq migration metadata extract` | `--subnet=SUBNET` | OPTIONAL FLAGS | Subnet for Compute Engine instance. |
| `gcloud alpha bq migration metadata extract` | `--zone=ZONE` | OPTIONAL FLAGS | Zone to launch Compute Engine instance. |
| `gcloud alpha bq migration metadata extract` | `--password-secret-version=PASSWORD_SECRET_VERSION` | OPTIONAL FLAGS | Resource name of an existing Secret Manager secret version (projects/PROJECT/secrets/SECRET/versions/VERSION) containing only the database password. |
| `gcloud alpha bq migration metadata extract` | `--prompt-for-password` | OPTIONAL FLAGS | Prompt interactively for the database password before launching the Compute Engine instance. |
| `gcloud alpha bq migration query-logs extract` | `[-- EXTRACTOR_ARGS ...]` | POSITIONAL ARGUMENTS | Arguments forwarded to the extractor. |
| `gcloud alpha bq migration query-logs extract` | `--connector=CONNECTOR` | REQUIRED FLAGS | Query logs connector to use for extraction (for example, snowflake-logs, teradata-logs, redshift-raw-logs, or redshift-serverless-logs). |
| `gcloud alpha bq migration query-logs extract` | `--output=OUTPUT` | REQUIRED FLAGS | Target path for the extracted archive: a Cloud Storage URI (gs://bucket/path) or, with --run-mode=local, a local file or directory path. |
| `gcloud alpha bq migration query-logs extract` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha bq migration query-logs extract` | `--expected-owner=EXPECTED_OWNER` | OPTIONAL FLAGS | Expected owner project ID of the --output Cloud Storage bucket. |
| `gcloud alpha bq migration query-logs extract` | `--run-mode=RUN_MODE` | OPTIONAL FLAGS | Run mode for the extractor. Default: "local". |
| `gcloud alpha bq migration query-logs extract` | `--no-address` | OPTIONAL FLAGS | Do not assign external IP to Compute Engine instance. |
| `gcloud alpha bq migration query-logs extract` | `--gce-instance=GCE_INSTANCE` | OPTIONAL FLAGS | Name of the Compute Engine instance. |
| `gcloud alpha bq migration query-logs extract` | `--gce-service-account=GCE_SERVICE_ACCOUNT` | OPTIONAL FLAGS | Service account for Compute Engine instance. |
| `gcloud alpha bq migration query-logs extract` | `--gce-startup-script-url=GCE_STARTUP_SCRIPT_URL` | OPTIONAL FLAGS | URL to startup script. |
| `gcloud alpha bq migration query-logs extract` | `--network=NETWORK` | OPTIONAL FLAGS | Network for Compute Engine instance. |
| `gcloud alpha bq migration query-logs extract` | `--service-account-user=SERVICE_ACCOUNT_USER` | OPTIONAL FLAGS | User to grant serviceAccountUser role. |
| `gcloud alpha bq migration query-logs extract` | `--subnet=SUBNET` | OPTIONAL FLAGS | Subnet for Compute Engine instance. |
| `gcloud alpha bq migration query-logs extract` | `--zone=ZONE` | OPTIONAL FLAGS | Zone to launch Compute Engine instance. |
| `gcloud alpha bq migration query-logs extract` | `--password-secret-version=PASSWORD_SECRET_VERSION` | OPTIONAL FLAGS | Resource name of an existing Secret Manager secret version (projects/PROJECT/secrets/SECRET/versions/VERSION) containing only the database password. |
| `gcloud alpha bq migration query-logs extract` | `--prompt-for-password` | OPTIONAL FLAGS | Prompt interactively for the database password before launching the Compute Engine instance. |
| `gcloud alpha bq migration translate` | `--location=LOCATION` | REQUIRED FLAGS | Google Cloud Storage location to use for the translation. |
| `gcloud alpha bq migration translate` | `--source-dialect=SOURCE_DIALECT` | REQUIRED FLAGS | Source dialect of the query. |
| `gcloud alpha bq migration translate` | `--target-dialect=TARGET_DIALECT` | REQUIRED FLAGS | Target dialect of the query. |
| `gcloud alpha bq migration translate` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha bq migration translate` | `--explanation-output-file=EXPLANATION_OUTPUT_FILE` | OPTIONAL FLAGS | File to which to write the translation explanation. |
| `gcloud alpha bq migration translate` | `--input-file=INPUT_FILE` | OPTIONAL FLAGS | File from which to read the SQL query to translate. |
| `gcloud alpha bq migration translate` | `--metadata-gcs-uri=METADATA_GCS_URI` | OPTIONAL FLAGS | Cloud Storage URI for the metadata zip file. |
| `gcloud alpha bq migration translate` | `--output-file=OUTPUT_FILE` | OPTIONAL FLAGS | File to which to write the translated SQL. |
| `gcloud alpha bq migration translate` | `--source-ddl-output-file=SOURCE_DDL_OUTPUT_FILE` | OPTIONAL FLAGS | File to which to write the generated source DDL. |
| `gcloud alpha bq migration translate` | `--source-sql-suggestion-output-file=SOURCE_SQL_SUGGESTION_OUTPUT_FILE` | OPTIONAL FLAGS | File to which to write the AI-customized source SQL generated by SOURCE\_SQL rules in an .ai\_config.yaml file before the query is processed by the translation engine. |
| `gcloud alpha bq migration translate` | `--target-sql-suggestion-output-file=TARGET_SQL_SUGGESTION_OUTPUT_FILE` | OPTIONAL FLAGS | File to which to write the AI-customized target SQL generated by applying TARGET\_SQL rules in an .ai\_config.yaml file to the engine-translated SQL. |
| `gcloud alpha bq migration translate` | `--translation-config-files=[CONFIG_FILE,...]` | OPTIONAL FLAGS | A comma-separated list of paths to YAML configuration files. |
| `gcloud alpha bq migration translate` | `--translation-log-file=TRANSLATION_LOG_FILE` | OPTIONAL FLAGS | File to which to write the translation logs. |
| `gcloud alpha bq migration translate-batch` | `--location=LOCATION` | REQUIRED FLAGS | The location to execute the migration workflow. |
| `gcloud alpha bq migration translate-batch` | `--source-dialect=SOURCE_DIALECT` | REQUIRED FLAGS | The dialect of the source SQL files. |
| `gcloud alpha bq migration translate-batch` | `--target-dialect=TARGET_DIALECT` | REQUIRED FLAGS | The dialect of the target SQL files. |
| `gcloud alpha bq migration translate-batch` | `--target-gcs-path=TARGET_GCS_PATH` | REQUIRED FLAGS | The Cloud Storage directory URI where the translated output will be written. |
| `gcloud alpha bq migration translate-batch` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha bq migration translate-batch` | `--enable-ai-suggestion` | OPTIONAL FLAGS | Enable AI suggestion to improve translation quality. |
| `gcloud alpha bq migration translate-batch` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha bq migration translate-batch` | `--source-gcs-files=[FILE_URI,...]` | OPTIONAL FLAGS | List of Cloud Storage URIs pointing to individual source files or additional files. |
| `gcloud alpha bq migration translate-batch` | `--source-gcs-uris=[URI,...]` | OPTIONAL FLAGS | List of Cloud Storage URI prefixes containing multiple source SQL files. |
| `gcloud alpha bq migration translate-batch` | `--source-local-dirs=[LOCAL_DIR=CLOUD_STORAGE_URI,...]` | OPTIONAL FLAGS | Map of local directories to their corresponding Cloud Storage URIs (e.g., local\_dir=gs://bucket/path). |
| `gcloud alpha bq migration translate-batch` | `--source-local-files=[LOCAL_FILE=CLOUD_STORAGE_FILE_URI,...]` | OPTIONAL FLAGS | Map of local files to their corresponding Cloud Storage URIs (e.g., local\_file=gs://bucket/path/file.sql). |
| `gcloud alpha bq migration translate-batch` | `--target-types=[TARGET_TYPE,...]` | OPTIONAL FLAGS | List of output types to generate. |
| `gcloud alpha bq migration translate-metadata` | `--location=LOCATION` | REQUIRED FLAGS | The location to execute the translation. |
| `gcloud alpha bq migration translate-metadata` | `--source-dialect=SOURCE_DIALECT` | REQUIRED FLAGS | The dialect of the source metadata. |
| `gcloud alpha bq migration translate-metadata` | `--target-dialect=TARGET_DIALECT` | REQUIRED FLAGS | The dialect of the target tables. |
| `gcloud alpha bq migration translate-metadata` | `--target-gcs-path=TARGET_GCS_PATH` | REQUIRED FLAGS | The Cloud Storage base URI where translated DDL outputs will be written. |
| `gcloud alpha bq migration translate-metadata` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha bq migration translate-metadata` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha bq migration translate-metadata` | `--source-gcs-files=[FILE_URI,...]` | OPTIONAL FLAGS | List of Cloud Storage URIs pointing to individual metadata zip files. |
| `gcloud alpha bq migration translate-metadata` | `--source-gcs-uris=[URI,...]` | OPTIONAL FLAGS | List of Cloud Storage URI prefixes containing metadata zip files. |
| `gcloud alpha bq migration translate-metadata` | `--source-local-dirs=[LOCAL_DIR=CLOUD_STORAGE_URI,...]` | OPTIONAL FLAGS | Map of local directories to their corresponding Cloud Storage URIs (e.g., local\_dir=gs://bucket/path). |
| `gcloud alpha bq migration translate-metadata` | `--source-local-files=[LOCAL_FILE=CLOUD_STORAGE_FILE_URI,...]` | OPTIONAL FLAGS | Map of local files to their corresponding Cloud Storage URIs (e.g., local\_file=gs://bucket/path/file.zip). |
| `gcloud alpha bq migration translation describe` | `TRANSLATION_ID` | POSITIONAL ARGUMENTS | The translation ID to describe. |
| `gcloud alpha bq migration translation describe` | `--location=LOCATION` | REQUIRED FLAGS | The location of the translation. |
| `gcloud alpha bq migration translation describe` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha bq migration translation generate-source-ddl` | `--location=LOCATION` | REQUIRED FLAGS | The location to execute the migration workflow. |
| `gcloud alpha bq migration translation generate-source-ddl` | `--source-dialect=SOURCE_DIALECT` | REQUIRED FLAGS | The dialect of the source SQL files. |
| `gcloud alpha bq migration translation generate-source-ddl` | `--target-dialect=TARGET_DIALECT` | REQUIRED FLAGS | The dialect of the target SQL files. |
| `gcloud alpha bq migration translation generate-source-ddl` | `--target-gcs-path=TARGET_GCS_PATH` | REQUIRED FLAGS | The Cloud Storage base URI where generated outputs will be written. |
| `gcloud alpha bq migration translation generate-source-ddl` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha bq migration translation generate-source-ddl` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha bq migration translation generate-source-ddl` | `--source-gcs-files=[FILE_URI,...]` | OPTIONAL FLAGS | List of Cloud Storage URIs pointing to individual source files or additional files. |
| `gcloud alpha bq migration translation generate-source-ddl` | `--source-gcs-uris=[URI,...]` | OPTIONAL FLAGS | List of Cloud Storage URI prefixes containing multiple source SQL files. |
| `gcloud alpha bq migration translation generate-source-ddl` | `--source-local-dirs=[LOCAL_DIR=CLOUD_STORAGE_URI,...]` | OPTIONAL FLAGS | Map of local directories to their corresponding Cloud Storage URIs (e.g., local\_dir=gs://bucket/path). |
| `gcloud alpha bq migration translation generate-source-ddl` | `--source-local-files=[LOCAL_FILE=CLOUD_STORAGE_FILE_URI,...]` | OPTIONAL FLAGS | Map of local files to their corresponding Cloud Storage URIs (e.g., local\_file=gs://bucket/path/file.sql). |
| `gcloud alpha bq migration validation configure` | `[-- CLIENT_ARGS ...]` | POSITIONAL ARGUMENTS | Arguments forwarded to the validation client. |
| `gcloud alpha bq migration validation configure` | `--output=DIRECTORY` | REQUIRED FLAGS | Directory to write the configuration files to. |
| `gcloud alpha bq migration validation configure` | `--metadata=PATH` | REQUIRED FLAGS | Path to a source metadata archive (a .zip file produced by gcloud alpha bq migration metadata extract), or to a directory containing such archives and tables.yaml translation mapping files. |
| `gcloud alpha bq migration validation configure` | `--tables-yaml=[PATH,...]` | REQUIRED FLAGS | Paths to tables.yaml mapping files produced by BigQuery Migration Service SQL translation, or to directories containing them. |
| `gcloud alpha bq migration validation configure` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha bq migration validation configure` | `--force` | OPTIONAL FLAGS | Overwrite existing configuration files in --output. |
| `gcloud alpha bq migration validation configure` | `--schemas=[SCHEMA,...]` | OPTIONAL FLAGS | Only generate configuration for tables in these source schemas. |
| `gcloud alpha bq migration validation configure` | `--tables=[TABLE,...]` | OPTIONAL FLAGS | Only generate configuration for these source tables. |
| `gcloud alpha bq migration validation configure` | `--target-dataset=TARGET_DATASET` | OPTIONAL FLAGS | BigQuery dataset that contains the migrated tables. |
| `gcloud alpha bq migration validation run` | `CONFIG_PATH [CONFIG_PATH ...]` | POSITIONAL ARGUMENTS | Paths or glob patterns of the configuration files or directories generated by gcloud alpha bq migration validation configure. |
| `gcloud alpha bq migration validation run` | `[-- CLIENT_ARGS ...]` | POSITIONAL ARGUMENTS | Arguments forwarded to the validation client. |
| `gcloud alpha bq migration validation run` | `--location=LOCATION` | REQUIRED FLAGS | Location of the BigQuery Migration Service validation workflows (for example, eu or us-central1). |
| `gcloud alpha bq migration validation run` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha bq migration validation run` | `--gcs-path=GCS_PATH` | OPTIONAL FLAGS | Cloud Storage path (gs://bucket/path) where the source samples are staged. |
| `gcloud alpha bq migration validation run` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | Labels to attach to the validation run. |
| `gcloud alpha bq migration validation run` | `--tables=[TABLE,...]` | OPTIONAL FLAGS | Only validate these tables. |
| `gcloud alpha bq migration validation run` | `--validation-types=[TYPE,...]` | OPTIONAL FLAGS | Validations to run: schema compares the table schemas, aggregate compares column aggregates, and data compares sampled rows. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `configure` / `extract` / `generate-source-ddl` / `run` / `trace` / `translate` / `translate-batch` / `translate-metadata` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/bq/migration (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
