---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/datascans/create
---

# gcloud dataplex datascans create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataplex datascans create data-discovery

Adapted (not in the official docs): in this help text, the `data-discovery` example names the target project with the `PROJECT_ID` placeholder, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex datascans create data-discovery - create a Dataplex data
        discovery scan job

SYNOPSIS
    gcloud dataplex datascans create data-discovery
        (DATASCAN : --location=LOCATION)
        --data-source-resource=DATA_SOURCE_RESOURCE [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--labels=[KEY=VALUE,...]]
        [--async | --validate-only]
        [--bigquery-publishing-connection=BIGQUERY_PUBLISHING_CONNECTION
          --bigquery-publishing-dataset-location=BIGQUERY_PUBLISHING_DATASET_LOCATION --bigquery-publishing-dataset-project=BIGQUERY_PUBLISHING_DATASET_PROJECT --bigquery-publishing-table-type=BIGQUERY_PUBLISHING_TABLE_TYPE --storage-exclude-patterns=[PATTERN,
          ...] --storage-include-patterns=[PATTERN,...]
          --csv-delimiter=CSV_DELIMITER
          --csv-disable-type-inference=CSV_DISABLE_TYPE_INFERENCE
          --csv-encoding=CSV_ENCODING
          --csv-header-row-count=CSV_HEADER_ROW_COUNT
          --csv-quote-character=CSV_QUOTE_CHARACTER
          --json-disable-type-inference=JSON_DISABLE_TYPE_INFERENCE
          --json-encoding=JSON_ENCODING]
        [--on-demand=ON_DEMAND | --schedule=SCHEDULE
          | --one-time --ttl-after-scan-completion=TTL_AFTER_SCAN_COMPLETION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Allows users to auto discover BigQuery External and BigLake tables from
    underlying Cloud Storage buckets.

EXAMPLES
    To create a data discovery scan data-discovery-datascan in project
    PROJECT_ID located in us-central1 on Cloud Storage bucket test-bucket,
    run:

        $ gcloud dataplex datascans create data-discovery \
            data-discovery-datascan --project=PROJECT_ID \
            --location=us-central1 \
            --data-source-resource="//storage.googleapis.com/projects/PROJECT_ID/buckets/test-bucket"

POSITIONAL ARGUMENTS
     Datascan resource - Arguments and flags that define the Dataplex datascan
     you want to create a data discovery scan for. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument datascan on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATASCAN
          ID of the datascan or fully qualified identifier for the datascan.

          To set the dataScans attribute:
          + provide the argument datascan on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataplex resource.

          To set the location attribute:
          + provide the argument datascan on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

REQUIRED FLAGS
     --data-source-resource=DATA_SOURCE_RESOURCE
        Fully-qualified service resource name of the cloud resource bucket that
        contains the data for the data discovery scan, of the form:
        //storage.googleapis.com/projects/{project_id_or_number}/buckets/{bucket_id}.

OPTIONAL FLAGS
     --description=DESCRIPTION
        Description of the data discovery scan.

     --display-name=DISPLAY_NAME
        Display name of the data discovery scan.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of --async | --validate-only can be specified.

     At most one of these can be specified:

       --async
          Return immediately, without waiting for the operation in progress to
          complete.

       --validate-only
          Validate the create action, but don't actually perform it.

     Data spec for the data discovery scan.

     BigQuery publishing config arguments for the data discovery scan.

     --bigquery-publishing-connection=BIGQUERY_PUBLISHING_CONNECTION
        BigQuery connection to use for auto discovering cloud resource bucket
        to BigLake tables in format
        projects/{project_id}/locations/{location_id}/connections/{connection_id}.
        Connection is required for BIGLAKE BigQuery publishing table type.

     --bigquery-publishing-dataset-location=BIGQUERY_PUBLISHING_DATASET_LOCATION
        The location of the BigQuery dataset to publish BigLake external or
        non-BigLake external tables to. If not specified, the dataset location
        will be set to the location of the data source resource. Refer to
        https://cloud.google.com/bigquery/docs/locations#supportedLocations for
        supported locations.

     --bigquery-publishing-dataset-project=BIGQUERY_PUBLISHING_DATASET_PROJECT
        The project of the BigQuery dataset to publish BigLake external or
        non-BigLake external tables to. If not specified, the cloud resource
        bucket project will be used to create the dataset. The format is
        "projects/{project_id_or_number}.

     --bigquery-publishing-table-type=BIGQUERY_PUBLISHING_TABLE_TYPE
        BigQuery table type to discover the cloud resource bucket. Can be
        either EXTERNAL or BIGLAKE. If not specified, the table type will be
        set to EXTERNAL. BIGQUERY_PUBLISHING_TABLE_TYPE must be one of:

         BIGLAKE
            Cloud Storage bucket is discovered to BigQuery BigLake tables.
         EXTERNAL
            Default value. Cloud Storage bucket is discovered to BigQuery
            External tables.

     Storage config arguments for the data discovery scan.

     --storage-exclude-patterns=[PATTERN,...]
        List of patterns that identify the data to exclude during discovery.
        These patterns are interpreted as glob patterns used to match object
        names in the Cloud Storage bucket. Exclude patterns will be applied
        before include patterns.

     --storage-include-patterns=[PATTERN,...]
        List of patterns that identify the data to include during discovery
        when only a subset of the data should be considered. These patterns are
        interpreted as glob patterns used to match object names in the Cloud
        Storage bucket.

     CSV options arguments for the data discovery scan.

     --csv-delimiter=CSV_DELIMITER
        Delimiter used to separate values in the CSV file. If not specified,
        the delimiter will be set to comma (",").

     --csv-disable-type-inference=CSV_DISABLE_TYPE_INFERENCE
        Whether to disable the inference of data types for CSV data. If true,
        all columns are registered as strings.

     --csv-encoding=CSV_ENCODING
        Character encoding of the CSV file. If not specified, the encoding will
        be set to UTF-8.

     --csv-header-row-count=CSV_HEADER_ROW_COUNT
        The number of rows to interpret as header rows that should be skipped
        when reading data rows. The default value is 1.

     --csv-quote-character=CSV_QUOTE_CHARACTER
        The character used to quote column values. Accepts " (double quotation
        mark) or ' (single quotation mark). If unspecified, defaults to "
        (double quotation mark).

     JSON options arguments for the data discovery scan.

     --json-disable-type-inference=JSON_DISABLE_TYPE_INFERENCE
        Whether to disable the inference of data types for JSON data. If true,
        all columns are registered as strings.

     --json-encoding=JSON_ENCODING
        Character encoding of the JSON file. If not specified, the encoding
        will be set to UTF-8.

     Data discovery scan execution settings.

     Data discovery scan scheduling and trigger settings.

     At most one of these can be specified:

       --on-demand=ON_DEMAND
          If set, the scan runs one-time shortly after data discovery scan
          creation.

       --schedule=SCHEDULE
          Cron schedule (https://en.wikipedia.org/wiki/Cron) for running scans
          periodically. To explicitly set a timezone to the cron tab, apply a
          prefix in the cron tab: "CRON_TZ=${IANA_TIME_ZONE}" or
          "TZ=${IANA_TIME_ZONE}". The ${IANA_TIME_ZONE} may only be a valid
          string from IANA time zone database. For example,
          CRON_TZ=America/New_York 1 * * * * or TZ=America/New_York 1 * * * *.
          This field is required for RECURRING scans.

       Or at least one of these can be specified:

         Data discovery scan one-time trigger settings.

         --one-time
            If set, the data discovery scan runs once, and auto deleted once
            the ttl_after_scan_completion expires.

         --ttl-after-scan-completion=TTL_AFTER_SCAN_COMPLETION
            The time to live for one-time scans. Default value is 24 hours,
            minimum value is 0 seconds, and maximum value is 365 days. The time
            is calculated from the data scan job completion time. If value is
            set as 0 seconds, the scan will be immediately deleted upon job
            completion, regardless of whether the job succeeded or failed. The
            value should be a number followed by a unit suffix "s". Example:
            "100s" for 100 seconds.The argument is only valid when --one-time
            is set.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataplex datascans create data-discovery
```

### gcloud dataplex datascans create data-documentation

Adapted (not in the official docs): in this help text, the `data-documentation` example names the target project with the `PROJECT_ID` placeholder, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex datascans create data-documentation - create a Dataplex
        data documentation scan job

SYNOPSIS
    gcloud dataplex datascans create data-documentation
        (DATASCAN : --location=LOCATION)
        (--data-source-entity=DATA_SOURCE_ENTITY
          | --data-source-resource=DATA_SOURCE_RESOURCE)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--labels=[KEY=VALUE,...]] [--async | --validate-only]
        [--custom-instructions=CUSTOM_INSTRUCTIONS
          --enable-catalog-publishing --sql-dialect=SQL_DIALECT]
        [--on-demand=ON_DEMAND | --schedule=SCHEDULE
          | --one-time --ttl-after-scan-completion=TTL_AFTER_SCAN_COMPLETION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Allows users to generate documentation for Dataplex BigQuery tables.

EXAMPLES
    To create a data documentation scan data-documentation-datascan in project
    PROJECT_ID located in us-central1 on entity test-entity, run:

        $ gcloud dataplex datascans create data-documentation \
            data-documentation-datascan --project=PROJECT_ID \
            --location=us-central1 \
            --data-source-resource="//bigquery.{universe_domain}/projects/PROJECT_ID/datasets/test-dataset/tables/test-table"

POSITIONAL ARGUMENTS
     Datascan resource - Arguments and flags that define the Dataplex datascan
     you want to create a data documentation scan for. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument datascan on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATASCAN
          ID of the datascan or fully qualified identifier for the datascan.

          To set the dataScans attribute:
          + provide the argument datascan on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataplex resource.

          To set the location attribute:
          + provide the argument datascan on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

REQUIRED FLAGS
     Data source for the data documentation scan.

     Exactly one of these must be specified:

       --data-source-entity=DATA_SOURCE_ENTITY
          The Dataplex entity that contains the data for the data documentation
          scan, of the form:
          projects/{project_id_or_number}/locations/{location_id}/lakes/{lake_id}/zones/{zone_id}/entities/{entity_id}.
          Currently only BigQuery table is supported.

       --data-source-resource=DATA_SOURCE_RESOURCE
          Fully-qualified service resource name of the cloud resource that
          contains the data for the data documentation scan, of the form:
          //bigquery.{universe_domain}/projects/{project_id_or_number}/datasets/{dataset_id}/tables/{table_id}.

OPTIONAL FLAGS
     --description=DESCRIPTION
        Description of the data documentation scan.

     --display-name=DISPLAY_NAME
        Display name of the data documentation scan.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of --async | --validate-only can be specified.

     At most one of these can be specified:

       --async
          Return immediately, without waiting for the operation in progress to
          complete.

       --validate-only
          Validate the create action, but don't actually perform it.

     Data documentation scan settings.

     --custom-instructions=CUSTOM_INSTRUCTIONS
        Custom instructions to guide the data documentation generation.

     --enable-catalog-publishing
        Publish data documentation results to Knowledge Catalog.

     --sql-dialect=SQL_DIALECT
        SQL dialect to use in the generated SQL queries. SQL_DIALECT must be
        one of: GOOGLE_SQL, SPARK_SQL.

     Data documentation scan execution settings.

     Data documentation scan trigger settings.

     At most one of these can be specified:

       --on-demand=ON_DEMAND
          If set, the scan runs one-time shortly after data documentation scan
          creation.

       --schedule=SCHEDULE
          Cron schedule (https://en.wikipedia.org/wiki/Cron) for running scans
          periodically. To explicitly set a timezone to the cron tab, apply a
          prefix in the cron tab: "CRON_TZ=${IANA_TIME_ZONE}" or
          "TZ=${IANA_TIME_ZONE}". The ${IANA_TIME_ZONE} may only be a valid
          string from IANA time zone database. For example,
          CRON_TZ=America/New_York 1 * * * * or TZ=America/New_York 1 * * * *.
          This field is required for RECURRING scans. The argument is only
          valid when --on-demand is not set.

       Or at least one of these can be specified:

         Data documentation scan one-time trigger settings.

         --one-time
            If set, the data documentation scan runs once, and is auto-deleted
            once the ttl_after_scan_completion expires.

         --ttl-after-scan-completion=TTL_AFTER_SCAN_COMPLETION
            The time to live for one-time scans. Default value is 24 hours,
            minimum value is 0 seconds, and maximum value is 365 days. The time
            is calculated from the data scan job completion time. If value is
            set as 0 seconds, the scan will be immediately deleted upon job
            completion, regardless of whether the job succeeded or failed. The
            value should be a number followed by a unit suffix "s". Example:
            "100s" for 100 seconds. The argument is only valid when --one-time
            is set.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataplex datascans create data-documentation
```

### gcloud dataplex datascans create data-profile

Adapted (not in the official docs): in this help text, the `data-profile` example names the target project with the `PROJECT_ID` placeholder, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex datascans create data-profile - create a Dataplex data
        profile scan job

SYNOPSIS
    gcloud dataplex datascans create data-profile
        (DATASCAN : --location=LOCATION)
        (--data-source-entity=DATA_SOURCE_ENTITY
          | --data-source-resource=DATA_SOURCE_RESOURCE)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--labels=[KEY=VALUE,...]] [--async | --validate-only]
        [--data-profile-spec-file=DATA_PROFILE_SPEC_FILE
          | --enable-catalog-publishing
          --exclude-field-names=EXCLUDE_FIELD_NAMES
          --export-results-table=EXPORT_RESULTS_TABLE
          --include-field-names=INCLUDE_FIELD_NAMES --mode=MODE
          --row-filter=ROW_FILTER --sampling-percent=SAMPLING_PERCENT]
        [--incremental-field=INCREMENTAL_FIELD --on-demand=ON_DEMAND
          | --schedule=SCHEDULE | --one-time
          --ttl-after-scan-completion=TTL_AFTER_SCAN_COMPLETION
          --service-account=SERVICE_ACCOUNT | --use-user-credential]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Represents a user-visible job which provides the insights for the related
    data source about the structure, content and relationships (such as null
    percent, cardinality, min/max/mean, etc).

EXAMPLES
    To create a data profile scan data-profile-datascan in project PROJECT_ID
    located in us-central1 on bigquery resource table test-table in dataset
    test-dataset, run:

        $ gcloud dataplex datascans create data-profile \
            data-profile-datascan --project=PROJECT_ID \
            --location=us-central1 \
            --data-source-resource="//bigquery.googleapis.com/projects/PROJECT_ID/datasets/test-dataset/tables/test-table"

POSITIONAL ARGUMENTS
     Datascan resource - Arguments and flags that define the Dataplex datascan
     you want to create a data profile scan for. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument datascan on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATASCAN
          ID of the datascan or fully qualified identifier for the datascan.

          To set the dataScans attribute:
          + provide the argument datascan on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataplex resource.

          To set the location attribute:
          + provide the argument datascan on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

REQUIRED FLAGS
     Data source for the data profile scan.

     Exactly one of these must be specified:

       --data-source-entity=DATA_SOURCE_ENTITY
          Dataplex entity that contains the data for the data profile scan, of
          the form:
          projects/{project_number}/locations/{location_id}/lakes/{lake_id}/zones/{zone_id}/entities/{entity_id}.

       --data-source-resource=DATA_SOURCE_RESOURCE
          Fully-qualified service resource name of the cloud resource that
          contains the data for the data profile scan, of the form:
          //bigquery.googleapis.com/projects/{project_number}/datasets/{dataset_id}/tables/{table_id}.

OPTIONAL FLAGS
     --description=DESCRIPTION
        Description of the data profile scan.

     --display-name=DISPLAY_NAME
        Display name of the data profile scan.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of --async | --validate-only can be specified.

     At most one of these can be specified:

       --async
          Return immediately, without waiting for the operation in progress to
          complete.

       --validate-only
          Validate the create action, but don't actually perform it.

     Data spec for the data profile scan.

     At most one of these can be specified:

       --data-profile-spec-file=DATA_PROFILE_SPEC_FILE
          path to the JSON/YAML file containing the spec for the data profile
          scan. The JSON representation reference:
          https://cloud.google.com/dataplex/docs/reference/rest/v1/DataProfileSpec

       Or at least one of these can be specified:

         Command line spec arguments for the data profile scan.

         --enable-catalog-publishing
            Publish data profile results to Dataplex catalog.

         --exclude-field-names=EXCLUDE_FIELD_NAMES
            Names of the fields to exclude from data profile. If specified, the
            respective fields will be excluded from data profile, regardless of
            the fields specified in the --include-field-names flag.

         --export-results-table=EXPORT_RESULTS_TABLE
            path to the resource table to export data profile scan results, of
            the form:
            //bigquery.googleapis.com/projects/{project_number}/datasets/{dataset_id}/tables/{table_id}.
            The table will be created if not present.

         --include-field-names=INCLUDE_FIELD_NAMES
            Names of the fields to include in data profile. If not specified,
            all fields at the time of profile scan job execution are included.
            The fields listed in the --exclude-field-names flag are excluded.

         --mode=MODE
            The execution mode for the profile scan. MODE must be one of:

             LIGHTWEIGHT
                Get quick insights with a low-latency, low-fidelity scan.
             STANDARD
                Profile your data with customizable scan settings.

         --row-filter=ROW_FILTER
            A filter applied to all rows in a single data profile scan job.

         --sampling-percent=SAMPLING_PERCENT
            The percentage of the records to be selected from the dataset for
            data profile scan.

     Data profile scan execution settings.

     --incremental-field=INCREMENTAL_FIELD
        Field that contains values that monotonically increase over time (e.g.
        timestamp).

     Data profile scan scheduling and trigger settings.

     At most one of these can be specified:

       --on-demand=ON_DEMAND
          If set, the scan runs one-time shortly after data profile scan
          creation.

       --schedule=SCHEDULE
          Cron schedule (https://en.wikipedia.org/wiki/Cron) for running scans
          periodically. To explicitly set a timezone to the cron tab, apply a
          prefix in the cron tab: "CRON_TZ=${IANA_TIME_ZONE}" or
          "TZ=${IANA_TIME_ZONE}". The ${IANA_TIME_ZONE} may only be a valid
          string from IANA time zone database. For example,
          CRON_TZ=America/New_York 1 * * * * or TZ=America/New_York 1 * * * *.
          This field is required for RECURRING scans.

       Or at least one of these can be specified:

         Data profile scan one-time trigger settings.

         --one-time
            If set, the data profile scan runs once, and auto deleted once the
            ttl_after_scan_completion expires.

         --ttl-after-scan-completion=TTL_AFTER_SCAN_COMPLETION
            The time to live for one-time scans. Default value is 24 hours,
            minimum value is 0 seconds, and maximum value is 365 days. The time
            is calculated from the data scan job completion time. If value is
            set as 0 seconds, the scan will be immediately deleted upon job
            completion, regardless of whether the job succeeded or failed. The
            value should be a number followed by a unit suffix "s". Example:
            "100s" for 100 seconds.The argument is only valid when --one-time
            is set.

     Identity to run the datascan.

     At most one of these can be specified:

       --service-account=SERVICE_ACCOUNT
          Service account email to run the scan as.

       --use-user-credential
          If set, the scan runs with the caller's credential.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataplex datascans create data-profile
```

### gcloud dataplex datascans create data-quality

Adapted (not in the official docs): in this help text, the `data-quality` example names the target project with the `PROJECT_ID` placeholder, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex datascans create data-quality - create a Dataplex data
        quality scan job

SYNOPSIS
    gcloud dataplex datascans create data-quality
        (DATASCAN : --location=LOCATION)
        --data-quality-spec-file=DATA_QUALITY_SPEC_FILE
        (--data-source-entity=DATA_SOURCE_ENTITY
          | --data-source-resource=DATA_SOURCE_RESOURCE)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--labels=[KEY=VALUE,...]] [--async | --validate-only]
        [--incremental-field=INCREMENTAL_FIELD --on-demand=ON_DEMAND
          | --schedule=SCHEDULE | --one-time
          --ttl-after-scan-completion=TTL_AFTER_SCAN_COMPLETION
          --service-account=SERVICE_ACCOUNT | --use-user-credential]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Represents a user-visible job which provides the insights for the related
    data source and generates queries based on the rules and runs against the
    data to get data quality check results.

EXAMPLES
    To create a data quality scan data-quality-datascan in project PROJECT_ID
    located in us-central1 on bigquery resource table test-table in dataset
    test-dataset with data spec file data-quality-spec.json, run:

        $ gcloud dataplex datascans create data-quality \
            data-quality-datascan --project=PROJECT_ID \
            --location=us-central1 \
            --data-source-resource="//bigquery.googleapis.com/projects/PROJECT_ID/datasets/test-dataset/tables/test-table" \
            --data-quality-spec-file="data-quality-spec.json"

POSITIONAL ARGUMENTS
     Datascan resource - Arguments and flags that define the Dataplex datascan
     you want to create a data quality scan for. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument datascan on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATASCAN
          ID of the datascan or fully qualified identifier for the datascan.

          To set the dataScans attribute:
          + provide the argument datascan on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataplex resource.

          To set the location attribute:
          + provide the argument datascan on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

REQUIRED FLAGS
     --data-quality-spec-file=DATA_QUALITY_SPEC_FILE
        Path to the JSON/YAML file containing the spec for the data quality
        scan. The JSON representation reference:
        https://cloud.google.com/dataplex/docs/reference/rest/v1/DataQualitySpec
        The YAML representation reference:
        https://cloud.google.com/dataplex/docs/use-auto-data-quality#create-scan-using-gcloud

     Data source for the data quality scan.

     Exactly one of these must be specified:

       --data-source-entity=DATA_SOURCE_ENTITY
          Dataplex entity that contains the data for the data quality scan, of
          the form:
          projects/{project_number}/locations/{location_id}/lakes/{lake_id}/zones/{zone_id}/entities/{entity_id}.

       --data-source-resource=DATA_SOURCE_RESOURCE
          Fully-qualified service resource name of the cloud resource that
          contains the data for the data quality scan, of the form:
          //bigquery.googleapis.com/projects/{project_number}/datasets/{dataset_id}/tables/{table_id}.

OPTIONAL FLAGS
     --description=DESCRIPTION
        Description of the data quality scan.

     --display-name=DISPLAY_NAME
        Display name of the data quality scan.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of --async | --validate-only can be specified.

     At most one of these can be specified:

       --async
          Return immediately, without waiting for the operation in progress to
          complete.

       --validate-only
          Validate the create action, but don't actually perform it.

     Data quality scan execution settings.

     --incremental-field=INCREMENTAL_FIELD
        Field that contains values that monotonically increase over time (e.g.
        timestamp).

     Data quality scan scheduling and trigger settings

     At most one of these can be specified:

       --on-demand=ON_DEMAND
          If set, the scan runs one-time shortly after data quality scan
          creation.

       --schedule=SCHEDULE
          Cron schedule (https://en.wikipedia.org/wiki/Cron) for running scans
          periodically. To explicitly set a timezone to the cron tab, apply a
          prefix in the cron tab: "CRON_TZ=${IANA_TIME_ZONE}" or
          "TZ=${IANA_TIME_ZONE}". The ${IANA_TIME_ZONE} may only be a valid
          string from IANA time zone database. For example,
          CRON_TZ=America/New_York 1 * * * * or TZ=America/New_York 1 * * * *.
          This field is required for RECURRING scans.

       Or at least one of these can be specified:

         Data quality scan one-time trigger settings.

         --one-time
            If set, the data quality scan runs once, and auto deleted once the
            ttl_after_scan_completion expires.

         --ttl-after-scan-completion=TTL_AFTER_SCAN_COMPLETION
            The time to live for one-time scans. Default value is 24 hours,
            minimum value is 0 seconds, and maximum value is 365 days. The time
            is calculated from the data scan job completion time. If value is
            set as 0 seconds, the scan will be immediately deleted upon job
            completion, regardless of whether the job succeeded or failed. The
            value should be a number followed by a unit suffix "s". Example:
            "100s" for 100 seconds.The argument is only valid when --one-time
            is set.

     Identity to run the datascan.

     At most one of these can be specified:

       --service-account=SERVICE_ACCOUNT
          Service account email to run the scan as.

       --use-user-credential
          If set, the scan runs with the caller's credential.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataplex datascans create data-quality
```

### gcloud alpha dataplex datascans create data-discovery

```text
NAME
    gcloud alpha dataplex datascans create data-discovery - create a Dataplex
        data discovery scan job

SYNOPSIS
    gcloud alpha dataplex datascans create data-discovery
        (DATASCAN : --location=LOCATION)
        --data-source-resource=DATA_SOURCE_RESOURCE [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--labels=[KEY=VALUE,...]]
        [--async | --validate-only]
        [--bigquery-publishing-connection=BIGQUERY_PUBLISHING_CONNECTION
          --bigquery-publishing-dataset-location=BIGQUERY_PUBLISHING_DATASET_LOCATION --bigquery-publishing-dataset-project=BIGQUERY_PUBLISHING_DATASET_PROJECT --bigquery-publishing-table-type=BIGQUERY_PUBLISHING_TABLE_TYPE --storage-exclude-patterns=[PATTERN,
          ...] --storage-include-patterns=[PATTERN,...]
          --csv-delimiter=CSV_DELIMITER
          --csv-disable-type-inference=CSV_DISABLE_TYPE_INFERENCE
          --csv-encoding=CSV_ENCODING
          --csv-header-row-count=CSV_HEADER_ROW_COUNT
          --csv-quote-character=CSV_QUOTE_CHARACTER
          --json-disable-type-inference=JSON_DISABLE_TYPE_INFERENCE
          --json-encoding=JSON_ENCODING]
        [--on-demand=ON_DEMAND | --schedule=SCHEDULE
          | --one-time --ttl-after-scan-completion=TTL_AFTER_SCAN_COMPLETION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex datascans create data-documentation

```text
NAME
    gcloud alpha dataplex datascans create data-documentation - create a
        Dataplex data documentation scan job

SYNOPSIS
    gcloud alpha dataplex datascans create data-documentation
        (DATASCAN : --location=LOCATION)
        (--data-source-entity=DATA_SOURCE_ENTITY
          | --data-source-resource=DATA_SOURCE_RESOURCE)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--labels=[KEY=VALUE,...]] [--async | --validate-only]
        [--custom-instructions=CUSTOM_INSTRUCTIONS
          --enable-catalog-publishing --sql-dialect=SQL_DIALECT]
        [--on-demand=ON_DEMAND | --schedule=SCHEDULE
          | --one-time --ttl-after-scan-completion=TTL_AFTER_SCAN_COMPLETION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex datascans create data-profile

```text
NAME
    gcloud alpha dataplex datascans create data-profile - create a Dataplex
        data profile scan job

SYNOPSIS
    gcloud alpha dataplex datascans create data-profile
        (DATASCAN : --location=LOCATION)
        (--data-source-entity=DATA_SOURCE_ENTITY
          | --data-source-resource=DATA_SOURCE_RESOURCE)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--labels=[KEY=VALUE,...]] [--async | --validate-only]
        [--data-profile-spec-file=DATA_PROFILE_SPEC_FILE
          | --enable-catalog-publishing
          --exclude-field-names=EXCLUDE_FIELD_NAMES
          --export-results-table=EXPORT_RESULTS_TABLE
          --include-field-names=INCLUDE_FIELD_NAMES --mode=MODE
          --row-filter=ROW_FILTER --sampling-percent=SAMPLING_PERCENT]
        [--incremental-field=INCREMENTAL_FIELD --on-demand=ON_DEMAND
          | --schedule=SCHEDULE | --one-time
          --ttl-after-scan-completion=TTL_AFTER_SCAN_COMPLETION
          --service-account=SERVICE_ACCOUNT | --use-user-credential]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex datascans create data-quality

```text
NAME
    gcloud alpha dataplex datascans create data-quality - create a Dataplex
        data quality scan job

SYNOPSIS
    gcloud alpha dataplex datascans create data-quality
        (DATASCAN : --location=LOCATION)
        --data-quality-spec-file=DATA_QUALITY_SPEC_FILE
        (--data-source-entity=DATA_SOURCE_ENTITY
          | --data-source-resource=DATA_SOURCE_RESOURCE)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--labels=[KEY=VALUE,...]] [--async | --validate-only]
        [--incremental-field=INCREMENTAL_FIELD --on-demand=ON_DEMAND
          | --schedule=SCHEDULE | --one-time
          --ttl-after-scan-completion=TTL_AFTER_SCAN_COMPLETION
          --service-account=SERVICE_ACCOUNT | --use-user-credential]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataplex datascans create data-discovery` | `DATASCAN` | POSITIONAL ARGUMENTS | ID of the datascan or fully qualified identifier for the datascan. |
| `gcloud dataplex datascans create data-discovery` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud dataplex datascans create data-discovery` | `--data-source-resource=DATA_SOURCE_RESOURCE` | REQUIRED FLAGS | Fully-qualified service resource name of the cloud resource bucket that contains the data for the data discovery scan, of the form: //storage.googleapis.com/projects/{project\_id\_or\_number}/buckets/{bucket\_id}. |
| `gcloud dataplex datascans create data-discovery` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the data discovery scan. |
| `gcloud dataplex datascans create data-discovery` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Display name of the data discovery scan. |
| `gcloud dataplex datascans create data-discovery` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataplex datascans create data-discovery` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataplex datascans create data-discovery` | `--validate-only` | OPTIONAL FLAGS | Validate the create action, but don't actually perform it. |
| `gcloud dataplex datascans create data-discovery` | `--bigquery-publishing-connection=BIGQUERY_PUBLISHING_CONNECTION` | OPTIONAL FLAGS | BigQuery connection to use for auto discovering cloud resource bucket to BigLake tables in format projects/{project\_id}/locations/{location\_id}/connections/{connection\_id}. |
| `gcloud dataplex datascans create data-discovery` | `--bigquery-publishing-dataset-location=BIGQUERY_PUBLISHING_DATASET_LOCATION` | OPTIONAL FLAGS | The location of the BigQuery dataset to publish BigLake external or non-BigLake external tables to. |
| `gcloud dataplex datascans create data-discovery` | `--bigquery-publishing-dataset-project=BIGQUERY_PUBLISHING_DATASET_PROJECT` | OPTIONAL FLAGS | The project of the BigQuery dataset to publish BigLake external or non-BigLake external tables to. |
| `gcloud dataplex datascans create data-discovery` | `--bigquery-publishing-table-type=BIGQUERY_PUBLISHING_TABLE_TYPE` | OPTIONAL FLAGS | BigQuery table type to discover the cloud resource bucket. |
| `gcloud dataplex datascans create data-discovery` | `--storage-exclude-patterns=[PATTERN,...]` | OPTIONAL FLAGS | List of patterns that identify the data to exclude during discovery. |
| `gcloud dataplex datascans create data-discovery` | `--storage-include-patterns=[PATTERN,...]` | OPTIONAL FLAGS | List of patterns that identify the data to include during discovery when only a subset of the data should be considered. |
| `gcloud dataplex datascans create data-discovery` | `--csv-delimiter=CSV_DELIMITER` | OPTIONAL FLAGS | Delimiter used to separate values in the CSV file. |
| `gcloud dataplex datascans create data-discovery` | `--csv-disable-type-inference=CSV_DISABLE_TYPE_INFERENCE` | OPTIONAL FLAGS | Whether to disable the inference of data types for CSV data. |
| `gcloud dataplex datascans create data-discovery` | `--csv-encoding=CSV_ENCODING` | OPTIONAL FLAGS | Character encoding of the CSV file. |
| `gcloud dataplex datascans create data-discovery` | `--csv-header-row-count=CSV_HEADER_ROW_COUNT` | OPTIONAL FLAGS | The number of rows to interpret as header rows that should be skipped when reading data rows. |
| `gcloud dataplex datascans create data-discovery` | `--csv-quote-character=CSV_QUOTE_CHARACTER` | OPTIONAL FLAGS | The character used to quote column values. |
| `gcloud dataplex datascans create data-discovery` | `--json-disable-type-inference=JSON_DISABLE_TYPE_INFERENCE` | OPTIONAL FLAGS | Whether to disable the inference of data types for JSON data. |
| `gcloud dataplex datascans create data-discovery` | `--json-encoding=JSON_ENCODING` | OPTIONAL FLAGS | Character encoding of the JSON file. |
| `gcloud dataplex datascans create data-discovery` | `--on-demand=ON_DEMAND` | OPTIONAL FLAGS | If set, the scan runs one-time shortly after data discovery scan creation. |
| `gcloud dataplex datascans create data-discovery` | `--schedule=SCHEDULE` | OPTIONAL FLAGS | Cron schedule (https://en.wikipedia.org/wiki/Cron) for running scans periodically. |
| `gcloud dataplex datascans create data-discovery` | `--one-time` | OPTIONAL FLAGS | If set, the data discovery scan runs once, and auto deleted once the ttl\_after\_scan\_completion expires. |
| `gcloud dataplex datascans create data-discovery` | `--ttl-after-scan-completion=TTL_AFTER_SCAN_COMPLETION` | OPTIONAL FLAGS | The time to live for one-time scans. |
| `gcloud dataplex datascans create data-documentation` | `DATASCAN` | POSITIONAL ARGUMENTS | ID of the datascan or fully qualified identifier for the datascan. |
| `gcloud dataplex datascans create data-documentation` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud dataplex datascans create data-documentation` | `--data-source-entity=DATA_SOURCE_ENTITY` | REQUIRED FLAGS | The Dataplex entity that contains the data for the data documentation scan, of the form: projects/{project\_id\_or\_number}/locations/{location\_id}/lakes/{lake\_id}/zones/{zone\_id}/entities/{entity\_id}. |
| `gcloud dataplex datascans create data-documentation` | `--data-source-resource=DATA_SOURCE_RESOURCE` | REQUIRED FLAGS | Fully-qualified service resource name of the cloud resource that contains the data for the data documentation scan, of the form: //bigquery.{universe\_domain}/projects/{project\_id\_or\_number}/datasets/{dataset\_id}/tables/{table\_id}. |
| `gcloud dataplex datascans create data-documentation` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the data documentation scan. |
| `gcloud dataplex datascans create data-documentation` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Display name of the data documentation scan. |
| `gcloud dataplex datascans create data-documentation` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataplex datascans create data-documentation` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataplex datascans create data-documentation` | `--validate-only` | OPTIONAL FLAGS | Validate the create action, but don't actually perform it. |
| `gcloud dataplex datascans create data-documentation` | `--custom-instructions=CUSTOM_INSTRUCTIONS` | OPTIONAL FLAGS | Custom instructions to guide the data documentation generation. |
| `gcloud dataplex datascans create data-documentation` | `--enable-catalog-publishing` | OPTIONAL FLAGS | Publish data documentation results to Knowledge Catalog. |
| `gcloud dataplex datascans create data-documentation` | `--sql-dialect=SQL_DIALECT` | OPTIONAL FLAGS | SQL dialect to use in the generated SQL queries. |
| `gcloud dataplex datascans create data-documentation` | `--on-demand=ON_DEMAND` | OPTIONAL FLAGS | If set, the scan runs one-time shortly after data documentation scan creation. |
| `gcloud dataplex datascans create data-documentation` | `--schedule=SCHEDULE` | OPTIONAL FLAGS | Cron schedule (https://en.wikipedia.org/wiki/Cron) for running scans periodically. |
| `gcloud dataplex datascans create data-documentation` | `--one-time` | OPTIONAL FLAGS | If set, the data documentation scan runs once, and is auto-deleted once the ttl\_after\_scan\_completion expires. |
| `gcloud dataplex datascans create data-documentation` | `--ttl-after-scan-completion=TTL_AFTER_SCAN_COMPLETION` | OPTIONAL FLAGS | The time to live for one-time scans. |
| `gcloud dataplex datascans create data-profile` | `DATASCAN` | POSITIONAL ARGUMENTS | ID of the datascan or fully qualified identifier for the datascan. |
| `gcloud dataplex datascans create data-profile` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud dataplex datascans create data-profile` | `--data-source-entity=DATA_SOURCE_ENTITY` | REQUIRED FLAGS | Dataplex entity that contains the data for the data profile scan, of the form: projects/{project\_number}/locations/{location\_id}/lakes/{lake\_id}/zones/{zone\_id}/entities/{entity\_id}. |
| `gcloud dataplex datascans create data-profile` | `--data-source-resource=DATA_SOURCE_RESOURCE` | REQUIRED FLAGS | Fully-qualified service resource name of the cloud resource that contains the data for the data profile scan, of the form: //bigquery.googleapis.com/projects/{project\_number}/datasets/{dataset\_id}/tables/{table\_id}. |
| `gcloud dataplex datascans create data-profile` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the data profile scan. |
| `gcloud dataplex datascans create data-profile` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Display name of the data profile scan. |
| `gcloud dataplex datascans create data-profile` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataplex datascans create data-profile` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataplex datascans create data-profile` | `--validate-only` | OPTIONAL FLAGS | Validate the create action, but don't actually perform it. |
| `gcloud dataplex datascans create data-profile` | `--data-profile-spec-file=DATA_PROFILE_SPEC_FILE` | OPTIONAL FLAGS | path to the JSON/YAML file containing the spec for the data profile scan. |
| `gcloud dataplex datascans create data-profile` | `--enable-catalog-publishing` | OPTIONAL FLAGS | Publish data profile results to Dataplex catalog. |
| `gcloud dataplex datascans create data-profile` | `--exclude-field-names=EXCLUDE_FIELD_NAMES` | OPTIONAL FLAGS | Names of the fields to exclude from data profile. |
| `gcloud dataplex datascans create data-profile` | `--export-results-table=EXPORT_RESULTS_TABLE` | OPTIONAL FLAGS | path to the resource table to export data profile scan results, of the form: //bigquery.googleapis.com/projects/{project\_number}/datasets/{dataset\_id}/tables/{table\_id}. |
| `gcloud dataplex datascans create data-profile` | `--include-field-names=INCLUDE_FIELD_NAMES` | OPTIONAL FLAGS | Names of the fields to include in data profile. |
| `gcloud dataplex datascans create data-profile` | `--mode=MODE` | OPTIONAL FLAGS | The execution mode for the profile scan. |
| `gcloud dataplex datascans create data-profile` | `--row-filter=ROW_FILTER` | OPTIONAL FLAGS | A filter applied to all rows in a single data profile scan job. |
| `gcloud dataplex datascans create data-profile` | `--sampling-percent=SAMPLING_PERCENT` | OPTIONAL FLAGS | The percentage of the records to be selected from the dataset for data profile scan. |
| `gcloud dataplex datascans create data-profile` | `--incremental-field=INCREMENTAL_FIELD` | OPTIONAL FLAGS | Field that contains values that monotonically increase over time (e.g. timestamp). |
| `gcloud dataplex datascans create data-profile` | `--on-demand=ON_DEMAND` | OPTIONAL FLAGS | If set, the scan runs one-time shortly after data profile scan creation. |
| `gcloud dataplex datascans create data-profile` | `--schedule=SCHEDULE` | OPTIONAL FLAGS | Cron schedule (https://en.wikipedia.org/wiki/Cron) for running scans periodically. |
| `gcloud dataplex datascans create data-profile` | `--one-time` | OPTIONAL FLAGS | If set, the data profile scan runs once, and auto deleted once the ttl\_after\_scan\_completion expires. |
| `gcloud dataplex datascans create data-profile` | `--ttl-after-scan-completion=TTL_AFTER_SCAN_COMPLETION` | OPTIONAL FLAGS | The time to live for one-time scans. |
| `gcloud dataplex datascans create data-profile` | `--service-account=SERVICE_ACCOUNT` | OPTIONAL FLAGS | Service account email to run the scan as. |
| `gcloud dataplex datascans create data-profile` | `--use-user-credential` | OPTIONAL FLAGS | If set, the scan runs with the caller's credential. |
| `gcloud dataplex datascans create data-quality` | `DATASCAN` | POSITIONAL ARGUMENTS | ID of the datascan or fully qualified identifier for the datascan. |
| `gcloud dataplex datascans create data-quality` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud dataplex datascans create data-quality` | `--data-quality-spec-file=DATA_QUALITY_SPEC_FILE` | REQUIRED FLAGS | Path to the JSON/YAML file containing the spec for the data quality scan. |
| `gcloud dataplex datascans create data-quality` | `--data-source-entity=DATA_SOURCE_ENTITY` | REQUIRED FLAGS | Dataplex entity that contains the data for the data quality scan, of the form: projects/{project\_number}/locations/{location\_id}/lakes/{lake\_id}/zones/{zone\_id}/entities/{entity\_id}. |
| `gcloud dataplex datascans create data-quality` | `--data-source-resource=DATA_SOURCE_RESOURCE` | REQUIRED FLAGS | Fully-qualified service resource name of the cloud resource that contains the data for the data quality scan, of the form: //bigquery.googleapis.com/projects/{project\_number}/datasets/{dataset\_id}/tables/{table\_id}. |
| `gcloud dataplex datascans create data-quality` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the data quality scan. |
| `gcloud dataplex datascans create data-quality` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Display name of the data quality scan. |
| `gcloud dataplex datascans create data-quality` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataplex datascans create data-quality` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataplex datascans create data-quality` | `--validate-only` | OPTIONAL FLAGS | Validate the create action, but don't actually perform it. |
| `gcloud dataplex datascans create data-quality` | `--incremental-field=INCREMENTAL_FIELD` | OPTIONAL FLAGS | Field that contains values that monotonically increase over time (e.g. timestamp). |
| `gcloud dataplex datascans create data-quality` | `--on-demand=ON_DEMAND` | OPTIONAL FLAGS | If set, the scan runs one-time shortly after data quality scan creation. |
| `gcloud dataplex datascans create data-quality` | `--schedule=SCHEDULE` | OPTIONAL FLAGS | Cron schedule (https://en.wikipedia.org/wiki/Cron) for running scans periodically. |
| `gcloud dataplex datascans create data-quality` | `--one-time` | OPTIONAL FLAGS | If set, the data quality scan runs once, and auto deleted once the ttl\_after\_scan\_completion expires. |
| `gcloud dataplex datascans create data-quality` | `--ttl-after-scan-completion=TTL_AFTER_SCAN_COMPLETION` | OPTIONAL FLAGS | The time to live for one-time scans. |
| `gcloud dataplex datascans create data-quality` | `--service-account=SERVICE_ACCOUNT` | OPTIONAL FLAGS | Service account email to run the scan as. |
| `gcloud dataplex datascans create data-quality` | `--use-user-credential` | OPTIONAL FLAGS | If set, the scan runs with the caller's credential. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `data-discovery` / `data-documentation` / `data-profile` / `data-quality` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/datascans/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
