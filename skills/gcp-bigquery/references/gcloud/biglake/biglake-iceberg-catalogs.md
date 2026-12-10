---
source: https://docs.cloud.google.com/sdk/gcloud/reference/biglake/iceberg/catalogs
---

# gcloud biglake iceberg catalogs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud biglake iceberg catalogs create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CRYPTO_KEY_ID`, `KEY_RING_ID`, `NAMESPACE_ID`, `SERVICE_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud biglake iceberg catalogs create - create a BigLake Iceberg REST
        catalog

SYNOPSIS
    gcloud biglake iceberg catalogs create CATALOG --catalog-type=CATALOG_TYPE
        [--credential-mode=CREDENTIAL_MODE; default="end-user"]
        [--cross-cloud-cache=MODE] [--default-location=DEFAULT_LOCATION]
        [--description=DESCRIPTION]
        [--federated-catalog-identity-mode=FEDERATED_CATALOG_IDENTITY_MODE]
        [--federated-catalog-type=FEDERATED_CATALOG_TYPE]
        [--glue-aws-region=GLUE_AWS_REGION]
        [--glue-aws-role-arn=GLUE_AWS_ROLE_ARN]
        [--glue-warehouse=GLUE_WAREHOUSE]
        [--metadata-service-directory-name=METADATA_SERVICE_DIRECTORY_NAME]
        [--namespace-filters=[NAMESPACE,...]]
        [--primary-location=PRIMARY_LOCATION]
        [--refresh-interval=REFRESH_INTERVAL]
        [--restricted-locations=[LOCATION,...]] [--secret-name=SECRET_NAME]
        [--service-directory-name=SERVICE_DIRECTORY_NAME]
        [--snowflake-account-identifier=SNOWFLAKE_ACCOUNT_IDENTIFIER]
        [--snowflake-role=SNOWFLAKE_ROLE]
        [--snowflake-warehouse=SNOWFLAKE_WAREHOUSE]
        [--unity-catalog-name=UNITY_CATALOG_NAME]
        [--unity-instance-name=UNITY_INSTANCE_NAME]
        [--unity-service-principal-application-id=UNITY_SERVICE_PRINCIPAL_APPLICATION_ID]
        [--workday-base-url=WORKDAY_BASE_URL] [--workday-tenant=WORKDAY_TENANT]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a BigLake Iceberg REST catalog.

EXAMPLES
    To add a catalog using a Cloud Storage bucket my-catalog-bucket, run:

        $ gcloud biglake iceberg catalogs create my-catalog-bucket \
            --catalog-type=gcs-bucket \
            --project=PROJECT_ID

    To create a catalog using a Cloud Storage bucket my-catalog-bucket with
    vended credentials, run:

        $ gcloud biglake iceberg catalogs create my-catalog-bucket \
            --catalog-type=gcs-bucket --credential-mode=vended-credentials \
            --project=PROJECT_ID

    To create a catalog my-lakehouse-catalog with catalog type lakehouse, run:

        $ gcloud biglake iceberg catalogs create my-lakehouse-catalog \
            --catalog-type=lakehouse --default-location=gs://my-bucket \
            --project=PROJECT_ID

    To create a catalog my-lakehouse-catalog with cross-cloud cache enabled,
    run:

        $ gcloud biglake iceberg catalogs create my-lakehouse-catalog \
            --catalog-type=lakehouse --default-location=gs://my-bucket \
            --cross-cloud-cache=enabled \
            --project=PROJECT_ID

    To create a catalog my-lakehouse-catalog with CMEK encryption, run:

        $ gcloud biglake iceberg catalogs create my-lakehouse-catalog \
            --catalog-type=lakehouse --default-location=gs://my-bucket \
            --kms-key=projects/PROJECT_ID/locations/us-central1/keyRings/KEY_RING_ID/cryptoKeys/CRYPTO_KEY_ID \
            --project=PROJECT_ID

    To create a unity federated catalog my-federated-catalog, run:

        $ gcloud biglake iceberg catalogs create my-federated-catalog \
            --catalog-type=federated --federated-catalog-type=unity \
            --service-directory-name=projects/PROJECT_ID/locations/us/namespaces/NAMESPACE_ID/services/SERVICE_ID \
            --unity-catalog-name=my-catalog \
            --unity-instance-name=instance.cloud.databricks.com \
            --unity-service-principal-application-id=xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx --primary-location=us \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Catalog resource - The Iceberg Catalog to create. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument catalog on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CATALOG
          ID of the catalog or fully qualified identifier for the catalog.

          To set the catalog attribute:
          + provide the argument catalog on the command line.

REQUIRED FLAGS
     --catalog-type=CATALOG_TYPE
        Catalog type to create the catalog with. CATALOG_TYPE must be one of:

         biglake
            BigLake Iceberg catalog. Catalog type which allows namespaces and
            tables within a catalog to be mapped to locations beyond the
            catalog's designated default. Note: biglake and lakehouse catalog
            types are the same.
         federated
            BigLake federated catalog mirroring a remote catalog.
         gcs-bucket
            A catalog backed by a Cloud Storage bucket.
         lakehouse
            BigLake Iceberg catalog. Catalog type which allows namespaces and
            tables within a catalog to be mapped to locations beyond the
            catalog's designated default. Note: biglake and lakehouse catalog
            types are the same.

OPTIONAL FLAGS
     --credential-mode=CREDENTIAL_MODE; default="end-user"
        Credential mode to create the catalog with. CREDENTIAL_MODE must be one
        of:

         end-user
            Use end user credentials to access the catalog.
         vended-credentials
            Use vended credentials to access the catalog.

     --cross-cloud-cache=MODE
        Whether to enable caching of remote data on Google Cloud. This may
        result in data being temporarily persisted on Google Cloud. MODE must
        be one of: enabled, disabled.

     --default-location=DEFAULT_LOCATION
        Can only be used with BigLake catalogs. The default storage location
        for the catalog, e.g., gs://my-bucket/....

     --description=DESCRIPTION
        Description of the resource.

     --federated-catalog-identity-mode=FEDERATED_CATALOG_IDENTITY_MODE
        The identity mode for the federated catalog.
        FEDERATED_CATALOG_IDENTITY_MODE must be one of:

         service-identity
            Queries execute using the BigLake service account.
         user-identity-federation
            Queries execute using the end user's identity and are propagated to
            the remote catalog. Identity federation must be configured in the
            remote catalog.

     --federated-catalog-type=FEDERATED_CATALOG_TYPE
        Type of the federated catalog. FEDERATED_CATALOG_TYPE must be one of:
        unity, glue, snowflake, workday.

     --glue-aws-region=GLUE_AWS_REGION
        The AWS region of the Glue catalog to connect to.

     --glue-aws-role-arn=GLUE_AWS_ROLE_ARN
        The AWS role ARN of the Glue catalog that the BigLake federated catalog
        will assume to access the catalog.

     --glue-warehouse=GLUE_WAREHOUSE
        The warehouse to connect to in AWS Glue Iceberg REST Catalog.

     --metadata-service-directory-name=METADATA_SERVICE_DIRECTORY_NAME
        The service directory resource name used to route metadata layer
        traffic with the remote catalog over a private network connection, in
        the format
        projects/{project_id}/locations/{location}/namespaces/{namespace}/services/{service_name}.
        This is used to retrieve catalog metadata (such as Iceberg
        configurations, namespaces, and tables) and to fetch OAuth tokens. See
        https://docs.cloud.google.com/lakehouse/docs/set-up-cross-cloud-lakehouse#setup-cci.

     --namespace-filters=[NAMESPACE,...]
        Filters to determine which namespaces are included in the refresh
        process. Empty list means include all namespaces.

     --primary-location=PRIMARY_LOCATION
        Primary location for mirroring the remote catalog metadata. It must be
        a BigLake-supported location, and it should be proximate to the remote
        catalog's location for better performance and lower cost.

     --refresh-interval=REFRESH_INTERVAL
        The interval for refreshing metadata from the remote catalog (e.g.,
        "1hr5m30s"). Defaults to seconds if no unit is specified. If unset, the
        refresh interval will be set to 0s (background refresh disabled).

     --restricted-locations=[LOCATION,...]
        Additional Google Cloud Storage buckets and locations (e.g.,
        gs://my-other-bucket/...) that are permitted for use by resources
        within a catalog. This field is currently only used for BigLake
        catalogs.If restricted_locations is empty and unrestricted catalog
        creation is enabled, all accessible locations are allowed. Otherwise,
        only default_location and locations in this list are allowed.

     --secret-name=SECRET_NAME
        The secret resource name in Secret Manager, in the format
        projects/{project_id}/locations/{location}/secrets/{secret_id} or
        projects/{project_id}/locations/{location}/secrets/{secret_id}/versions/{version_id}.

     --service-directory-name=SERVICE_DIRECTORY_NAME
        The service directory resource name for request routing, in the format
        projects/{project_id}/locations/{location}/namespaces/{namespace}/services/{service_name}.
        see
        https://docs.cloud.google.com/lakehouse/docs/set-up-cross-cloud-lakehouse#setup-cci.

     --snowflake-account-identifier=SNOWFLAKE_ACCOUNT_IDENTIFIER
        The account identifier of the Snowflake catalog to connect to.

     --snowflake-role=SNOWFLAKE_ROLE
        The specific role to request for the Snowflake catalog.

     --snowflake-warehouse=SNOWFLAKE_WAREHOUSE
        The warehouse to connect to in Snowflake.

     --unity-catalog-name=UNITY_CATALOG_NAME
        Name of the catalog in Unity Catalog.

     --unity-instance-name=UNITY_INSTANCE_NAME
        The instance name is the first part of the URL when you log into your
        Databricks deployment. For example, for a Databricks on Google Cloud
        workspace URL https://1.1.gcp.databricks.com, the instance name is
        1.1.gcp.databricks.com.

     --unity-service-principal-application-id=UNITY_SERVICE_PRINCIPAL_APPLICATION_ID
        Optional. The application ID of the Databricks service principal that
        will be used to access the Unity Catalog in the OIDC authentication
        flow. With OIDC, the secret-name argument is not used.

     --workday-base-url=WORKDAY_BASE_URL
        The base URL of the Workday instance.

     --workday-tenant=WORKDAY_TENANT
        The Workday tenant name.

     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the catalog. The Lakehouse encryption service account
     (lh-<project_number>@gcp-sa-lakehouse.iam.gserviceaccount.com) must hold
     permission 'Cloud KMS CryptoKey Encrypter/Decrypter'. The arguments in
     this group can be used to specify the attributes of this resource.

     --kms-key=KMS_KEY
        ID of the key or fully qualified identifier for the key.

        To set the kms-key attribute:
        * provide the argument --kms-key on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --kms-keyring=KMS_KEYRING
        The KMS keyring of the key.

        To set the kms-keyring attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-keyring on the command line.

     --kms-location=KMS_LOCATION
        The Google Cloud location for the key.

        To set the kms-location attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-location on the command line.

     --kms-project=KMS_PROJECT
        The Google Cloud project for the key.

        To set the kms-project attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-project on the command line;
        * set the property core/project.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha biglake iceberg catalogs create

        $ gcloud beta biglake iceberg catalogs create
```

### gcloud biglake iceberg catalogs delete

```text
NAME
    gcloud biglake iceberg catalogs delete - delete a BigLake Iceberg REST
        catalog

SYNOPSIS
    gcloud biglake iceberg catalogs delete CATALOG [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a BigLake Iceberg REST catalog.

POSITIONAL ARGUMENTS
     Catalog resource - The Iceberg Catalog to delete. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument catalog on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CATALOG
          ID of the catalog or fully qualified identifier for the catalog.

          To set the catalog attribute:
          + provide the argument catalog on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha biglake iceberg catalogs delete

        $ gcloud beta biglake iceberg catalogs delete
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud biglake iceberg catalogs delete CATALOG_ID \
    --project=PROJECT_ID
```

### gcloud biglake iceberg catalogs describe

```text
NAME
    gcloud biglake iceberg catalogs describe - describe a BigLake Iceberg REST
        catalog

SYNOPSIS
    gcloud biglake iceberg catalogs describe CATALOG [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a BigLake Iceberg REST catalog.

POSITIONAL ARGUMENTS
     Catalog resource - The Iceberg Catalog to describe. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument catalog on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CATALOG
          ID of the catalog or fully qualified identifier for the catalog.

          To set the catalog attribute:
          + provide the argument catalog on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha biglake iceberg catalogs describe

        $ gcloud beta biglake iceberg catalogs describe
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud biglake iceberg catalogs describe CATALOG_ID \
    --project=PROJECT_ID
```

### gcloud biglake iceberg catalogs failover

```text
NAME
    gcloud biglake iceberg catalogs failover - failover a BigLake Iceberg REST
        catalog

SYNOPSIS
    gcloud biglake iceberg catalogs failover CATALOG
        --primary-replica=PRIMARY_REPLICA
        [--conditional-failover-replication-time=CONDITIONAL_FAILOVER_REPLICATION_TIME]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Failover a BigLake Iceberg REST catalog.

POSITIONAL ARGUMENTS
     Catalog resource - The Iceberg Catalog to failover. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument catalog on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CATALOG
          ID of the catalog or fully qualified identifier for the catalog.

          To set the catalog attribute:
          + provide the argument catalog on the command line.

REQUIRED FLAGS
     --primary-replica=PRIMARY_REPLICA
        The primary replica region to failover to.

OPTIONAL FLAGS
     --conditional-failover-replication-time=CONDITIONAL_FAILOVER_REPLICATION_TIME
        If not specified, wait for all data from the source region to replicate
        to the new primary region before completing the failover, with no data
        loss. If specified, the failover will be executed immediately,
        accepting data loss of any data commited after the specified timestamp.
        This timestamp must be in UTC format, e.g.
        "2025-10-09T01:13:34.038262Z". See $ gcloud topic datetimes for more
        information.

     --validate-only
        If true, the failover will be validated but not executed.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha biglake iceberg catalogs failover

        $ gcloud beta biglake iceberg catalogs failover
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud biglake iceberg catalogs failover CATALOG_ID \
    --primary-replica=PRIMARY_REPLICA \
    --project=PROJECT_ID
```

### gcloud biglake iceberg catalogs get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CATALOG_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud biglake iceberg catalogs get-iam-policy - get the IAM policy for a
        BigLake Iceberg REST catalog

SYNOPSIS
    gcloud biglake iceberg catalogs get-iam-policy CATALOG
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gets the IAM policy for a BigLake Iceberg REST catalog.

EXAMPLES
    To get the IAM policy for the catalog CATALOG_ID run:

        $ gcloud biglake iceberg catalogs get-iam-policy CATALOG_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Catalog resource - The Iceberg Catalog to get the IAM policy for. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument catalog on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CATALOG
          ID of the catalog or fully qualified identifier for the catalog.

          To set the catalog attribute:
          + provide the argument catalog on the command line.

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

NOTES
    These variants are also available:

        $ gcloud alpha biglake iceberg catalogs get-iam-policy

        $ gcloud beta biglake iceberg catalogs get-iam-policy
```

### gcloud biglake iceberg catalogs list

```text
NAME
    gcloud biglake iceberg catalogs list - list BigLake Iceberg REST catalogs

SYNOPSIS
    gcloud biglake iceberg catalogs list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List BigLake Iceberg REST catalogs.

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
    These variants are also available:

        $ gcloud alpha biglake iceberg catalogs list

        $ gcloud beta biglake iceberg catalogs list
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud biglake iceberg catalogs list \
    --project=PROJECT_ID
```

### gcloud biglake iceberg catalogs set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud biglake iceberg catalogs set-iam-policy - set the IAM policy for a
        BigLake Iceberg REST catalog

SYNOPSIS
    gcloud biglake iceberg catalogs set-iam-policy CATALOG POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for a BigLake Iceberg REST catalog.

POSITIONAL ARGUMENTS
     Catalog resource - The Iceberg Catalog to set the IAM policy for. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument catalog on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CATALOG
          ID of the catalog or fully qualified identifier for the catalog.

          To set the catalog attribute:
          + provide the argument catalog on the command line.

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

NOTES
    These variants are also available:

        $ gcloud alpha biglake iceberg catalogs set-iam-policy

        $ gcloud beta biglake iceberg catalogs set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud biglake iceberg catalogs get-iam-policy CATALOG_ID \
    --project=PROJECT_ID
```

### gcloud biglake iceberg catalogs update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CATALOG_ID`, `CRYPTO_KEY_ID`, `KEY_RING_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud biglake iceberg catalogs update - update a BigLake Iceberg REST
        catalog

SYNOPSIS
    gcloud biglake iceberg catalogs update CATALOG
        [--catalog-type=CATALOG_TYPE]
        [--credential-mode=CREDENTIAL_MODE; default="end-user"]
        [--cross-cloud-cache=MODE] [--description=DESCRIPTION]
        [--federated-catalog-identity-mode=FEDERATED_CATALOG_IDENTITY_MODE]
        [--glue-aws-role-arn=GLUE_AWS_ROLE_ARN]
        [--metadata-service-directory-name=METADATA_SERVICE_DIRECTORY_NAME]
        [--namespace-filters=[NAMESPACE,...]]
        [--refresh-interval=REFRESH_INTERVAL]
        [--restricted-locations=[LOCATION,...]] [--secret-name=SECRET_NAME]
        [--service-directory-name=SERVICE_DIRECTORY_NAME]
        [--snowflake-role=SNOWFLAKE_ROLE]
        [--unity-service-principal-application-id=UNITY_SERVICE_PRINCIPAL_APPLICATION_ID]
        [--clear-kms-key | [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a BigLake Iceberg REST catalog.

EXAMPLES
    To update the description of a catalog CATALOG_ID, run:

        $ gcloud biglake iceberg catalogs update CATALOG_ID \
            --description="updated description" \
            --project=PROJECT_ID

    To update a catalog CATALOG_ID to catalog type lakehouse with
    restricted locations, run:

        $ gcloud biglake iceberg catalogs update CATALOG_ID \
            --catalog-type=lakehouse \
            --restricted-locations=gs://my-bucket1,gs://my-bucket2 \
            --project=PROJECT_ID

    To update a catalog CATALOG_ID to enable cross-cloud cache, run:

        $ gcloud biglake iceberg catalogs update CATALOG_ID \
            --cross-cloud-cache=enabled \
            --project=PROJECT_ID

    To update the Cloud KMS key of a catalog CATALOG_ID, run:

        $ gcloud biglake iceberg catalogs update CATALOG_ID \
            --kms-key=projects/PROJECT_ID/locations/us-central1/keyRings/KEY_RING_ID/cryptoKeys/CRYPTO_KEY_ID \
            --project=PROJECT_ID

    To update the refresh interval and namespace filters for a federated
    catalog CATALOG_ID, run:

        $ gcloud biglake iceberg catalogs update CATALOG_ID \
            --refresh-interval=1h --namespace-filters=db1,db2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Catalog resource - The Iceberg Catalog to update. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument catalog on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CATALOG
          ID of the catalog or fully qualified identifier for the catalog.

          To set the catalog attribute:
          + provide the argument catalog on the command line.

FLAGS
     --catalog-type=CATALOG_TYPE
        Catalog type to update the catalog with. Currently only updating to a
        BigLake or Lakehouse catalog type is supported. CATALOG_TYPE must be
        one of:

         biglake
            BigLake Iceberg catalog. Catalog type which allows namespaces and
            tables within a catalog to be mapped to locations beyond the
            catalog's designated default. Note: biglake and lakehouse catalog
            types are the same.
         lakehouse
            BigLake Iceberg catalog. Catalog type which allows namespaces and
            tables within a catalog to be mapped to locations beyond the
            catalog's designated default. Note: biglake and lakehouse catalog
            types are the same.

     --credential-mode=CREDENTIAL_MODE; default="end-user"
        Credential mode to create the catalog with. CREDENTIAL_MODE must be one
        of:

         end-user
            Use end user credentials to access the catalog.
         vended-credentials
            Use vended credentials to access the catalog.

     --cross-cloud-cache=MODE
        Whether to enable caching of remote data on Google Cloud. This may
        result in data being temporarily persisted on Google Cloud. MODE must
        be one of: enabled, disabled.

     --description=DESCRIPTION
        Description of the resource.

     --federated-catalog-identity-mode=FEDERATED_CATALOG_IDENTITY_MODE
        The identity mode for the federated catalog.
        FEDERATED_CATALOG_IDENTITY_MODE must be one of:

         service-identity
            Queries execute using the BigLake service account.
         user-identity-federation
            Queries execute using the end user's identity and are propagated to
            the remote catalog. Identity federation must be configured in the
            remote catalog.

     --glue-aws-role-arn=GLUE_AWS_ROLE_ARN
        The AWS role ARN of the Glue catalog that the BigLake federated catalog
        will assume to access the catalog.

     --metadata-service-directory-name=METADATA_SERVICE_DIRECTORY_NAME
        The service directory resource name used to route metadata layer
        traffic with the remote catalog over a private network connection, in
        the format
        projects/{project_id}/locations/{location}/namespaces/{namespace}/services/{service_name}.
        This is used to retrieve catalog metadata (such as Iceberg
        configurations, namespaces, and tables) and to fetch OAuth tokens. See
        https://docs.cloud.google.com/lakehouse/docs/set-up-cross-cloud-lakehouse#setup-cci.

     --namespace-filters=[NAMESPACE,...]
        Filters to determine which namespaces are included in the refresh
        process. Empty list means include all namespaces.

     --refresh-interval=REFRESH_INTERVAL
        Interval for refreshing metadata from the remote catalog (e.g.,
        "1hr5m30s"). Defaults to seconds if no unit is specified. If unset, the
        refresh interval will be set to 0s (background refresh disabled).

     --restricted-locations=[LOCATION,...]
        Additional Google Cloud Storage buckets and locations (e.g.,
        gs://my-other-bucket/...) that are permitted for use by resources
        within a catalog. This field is currently only used for BigLake
        catalogs.If restricted_locations is empty and unrestricted catalog
        creation is enabled, all accessible locations are allowed. Otherwise,
        only default_location and locations in this list are allowed.

     --secret-name=SECRET_NAME
        Resource name of the Secret Manager secret, in the format
        projects/{project_id}/locations/{location}/secrets/{secret_id} or
        projects/{project_id}/locations/{location}/secrets/{secret_id}/versions/{version_id}.

     --service-directory-name=SERVICE_DIRECTORY_NAME
        The service directory resource name for request routing, in the format
        projects/{project_id}/locations/{location}/namespaces/{namespace}/services/{service_name}.
        see
        https://docs.cloud.google.com/lakehouse/docs/set-up-cross-cloud-lakehouse#setup-cci.

     --snowflake-role=SNOWFLAKE_ROLE
        The specific role to request for the Snowflake catalog.

     --unity-service-principal-application-id=UNITY_SERVICE_PRINCIPAL_APPLICATION_ID
        Optional. The application ID of the Databricks service principal that
        will be used to access the Unity Catalog in the OIDC authentication
        flow. With OIDC, the secret-name argument is not used.

     At most one of these can be specified:

       --clear-kms-key
          Clear the Cloud KMS key for the catalog and revert to Google-managed
          encryption.

       Or at least one of these can be specified:

         Key resource - The Cloud KMS (Key Management Service) cryptokey that
         will be used to protect the catalog. The Lakehouse encryption service
         account (lh-<project_number>@gcp-sa-lakehouse.iam.gserviceaccount.com)
         must hold permission 'Cloud KMS CryptoKey Encrypter/Decrypter'. The
         arguments in this group can be used to specify the attributes of this
         resource.

         --kms-key=KMS_KEY
            ID of the key or fully qualified identifier for the key.

            To set the kms-key attribute:
            - provide the argument --kms-key on the command line.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --kms-keyring=KMS_KEYRING
            The KMS keyring of the key.

            To set the kms-keyring attribute:
            - provide the argument --kms-key on the command line with a fully
              specified name;
            - provide the argument --kms-keyring on the command line.

         --kms-location=KMS_LOCATION
            The Google Cloud location for the key.

            To set the kms-location attribute:
            - provide the argument --kms-key on the command line with a fully
              specified name;
            - provide the argument --kms-location on the command line.

         --kms-project=KMS_PROJECT
            The Google Cloud project for the key.

            To set the kms-project attribute:
            - provide the argument --kms-key on the command line with a fully
              specified name;
            - provide the argument --kms-project on the command line;
            - set the property core/project.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha biglake iceberg catalogs update

        $ gcloud beta biglake iceberg catalogs update
```

### gcloud beta biglake iceberg catalogs create

```text
NAME
    gcloud beta biglake iceberg catalogs create - create a BigLake Iceberg REST
        catalog

SYNOPSIS
    gcloud beta biglake iceberg catalogs create CATALOG
        --catalog-type=CATALOG_TYPE
        [--credential-mode=CREDENTIAL_MODE; default="end-user"]
        [--cross-cloud-cache=MODE] [--default-location=DEFAULT_LOCATION]
        [--description=DESCRIPTION]
        [--federated-catalog-identity-mode=FEDERATED_CATALOG_IDENTITY_MODE]
        [--federated-catalog-type=FEDERATED_CATALOG_TYPE]
        [--glue-aws-region=GLUE_AWS_REGION]
        [--glue-aws-role-arn=GLUE_AWS_ROLE_ARN]
        [--glue-warehouse=GLUE_WAREHOUSE]
        [--metadata-service-directory-name=METADATA_SERVICE_DIRECTORY_NAME]
        [--namespace-filters=[NAMESPACE,...]]
        [--primary-location=PRIMARY_LOCATION]
        [--refresh-interval=REFRESH_INTERVAL]
        [--restricted-locations=[LOCATION,...]] [--secret-name=SECRET_NAME]
        [--service-directory-name=SERVICE_DIRECTORY_NAME]
        [--snowflake-account-identifier=SNOWFLAKE_ACCOUNT_IDENTIFIER]
        [--snowflake-role=SNOWFLAKE_ROLE]
        [--snowflake-user-identity-federation-role=SNOWFLAKE_USER_IDENTITY_FEDERATION_ROLE]
        [--snowflake-warehouse=SNOWFLAKE_WAREHOUSE]
        [--unity-catalog-name=UNITY_CATALOG_NAME]
        [--unity-instance-name=UNITY_INSTANCE_NAME]
        [--unity-service-principal-application-id=UNITY_SERVICE_PRINCIPAL_APPLICATION_ID]
        [--workday-api-client-client-id=WORKDAY_API_CLIENT_CLIENT_ID]
        [--workday-base-url=WORKDAY_BASE_URL] [--workday-tenant=WORKDAY_TENANT]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta biglake iceberg catalogs delete

```text
NAME
    gcloud beta biglake iceberg catalogs delete - delete a BigLake Iceberg REST
        catalog

SYNOPSIS
    gcloud beta biglake iceberg catalogs delete CATALOG [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta biglake iceberg catalogs describe

```text
NAME
    gcloud beta biglake iceberg catalogs describe - describe a BigLake Iceberg
        REST catalog

SYNOPSIS
    gcloud beta biglake iceberg catalogs describe CATALOG
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta biglake iceberg catalogs failover

```text
NAME
    gcloud beta biglake iceberg catalogs failover - failover a BigLake Iceberg
        REST catalog

SYNOPSIS
    gcloud beta biglake iceberg catalogs failover CATALOG
        --primary-replica=PRIMARY_REPLICA
        [--conditional-failover-replication-time=CONDITIONAL_FAILOVER_REPLICATION_TIME]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta biglake iceberg catalogs get-iam-policy

```text
NAME
    gcloud beta biglake iceberg catalogs get-iam-policy - get the IAM policy
        for a BigLake Iceberg REST catalog

SYNOPSIS
    gcloud beta biglake iceberg catalogs get-iam-policy CATALOG
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta biglake iceberg catalogs list

```text
NAME
    gcloud beta biglake iceberg catalogs list - list BigLake Iceberg REST
        catalogs

SYNOPSIS
    gcloud beta biglake iceberg catalogs list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta biglake iceberg catalogs set-iam-policy

```text
NAME
    gcloud beta biglake iceberg catalogs set-iam-policy - set the IAM policy
        for a BigLake Iceberg REST catalog

SYNOPSIS
    gcloud beta biglake iceberg catalogs set-iam-policy CATALOG POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta biglake iceberg catalogs update

```text
NAME
    gcloud beta biglake iceberg catalogs update - update a BigLake Iceberg REST
        catalog

SYNOPSIS
    gcloud beta biglake iceberg catalogs update CATALOG
        [--catalog-type=CATALOG_TYPE]
        [--credential-mode=CREDENTIAL_MODE; default="end-user"]
        [--cross-cloud-cache=MODE] [--description=DESCRIPTION]
        [--federated-catalog-identity-mode=FEDERATED_CATALOG_IDENTITY_MODE]
        [--glue-aws-role-arn=GLUE_AWS_ROLE_ARN]
        [--metadata-service-directory-name=METADATA_SERVICE_DIRECTORY_NAME]
        [--namespace-filters=[NAMESPACE,...]]
        [--refresh-interval=REFRESH_INTERVAL]
        [--restricted-locations=[LOCATION,...]] [--secret-name=SECRET_NAME]
        [--service-directory-name=SERVICE_DIRECTORY_NAME]
        [--snowflake-role=SNOWFLAKE_ROLE]
        [--snowflake-user-identity-federation-role=SNOWFLAKE_USER_IDENTITY_FEDERATION_ROLE]
        [--unity-service-principal-application-id=UNITY_SERVICE_PRINCIPAL_APPLICATION_ID]
        [--workday-api-client-client-id=WORKDAY_API_CLIENT_CLIENT_ID]
        [--clear-kms-key | [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake iceberg catalogs create

```text
NAME
    gcloud alpha biglake iceberg catalogs create - create a BigLake Iceberg
        REST catalog

SYNOPSIS
    gcloud alpha biglake iceberg catalogs create CATALOG
        --catalog-type=CATALOG_TYPE
        [--credential-mode=CREDENTIAL_MODE; default="end-user"]
        [--cross-cloud-cache=MODE] [--default-location=DEFAULT_LOCATION]
        [--description=DESCRIPTION]
        [--federated-catalog-identity-mode=FEDERATED_CATALOG_IDENTITY_MODE]
        [--federated-catalog-type=FEDERATED_CATALOG_TYPE]
        [--glue-aws-region=GLUE_AWS_REGION]
        [--glue-aws-role-arn=GLUE_AWS_ROLE_ARN]
        [--glue-warehouse=GLUE_WAREHOUSE]
        [--metadata-service-directory-name=METADATA_SERVICE_DIRECTORY_NAME]
        [--namespace-filters=[NAMESPACE,...]]
        [--primary-location=PRIMARY_LOCATION]
        [--refresh-interval=REFRESH_INTERVAL]
        [--restricted-locations=[LOCATION,...]] [--secret-name=SECRET_NAME]
        [--service-directory-name=SERVICE_DIRECTORY_NAME]
        [--snowflake-account-identifier=SNOWFLAKE_ACCOUNT_IDENTIFIER]
        [--snowflake-role=SNOWFLAKE_ROLE]
        [--snowflake-user-identity-federation-role=SNOWFLAKE_USER_IDENTITY_FEDERATION_ROLE]
        [--snowflake-warehouse=SNOWFLAKE_WAREHOUSE]
        [--unity-catalog-name=UNITY_CATALOG_NAME]
        [--unity-instance-name=UNITY_INSTANCE_NAME]
        [--unity-service-principal-application-id=UNITY_SERVICE_PRINCIPAL_APPLICATION_ID]
        [--workday-api-client-client-id=WORKDAY_API_CLIENT_CLIENT_ID]
        [--workday-base-url=WORKDAY_BASE_URL] [--workday-tenant=WORKDAY_TENANT]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake iceberg catalogs delete

```text
NAME
    gcloud alpha biglake iceberg catalogs delete - delete a BigLake Iceberg
        REST catalog

SYNOPSIS
    gcloud alpha biglake iceberg catalogs delete CATALOG [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake iceberg catalogs describe

```text
NAME
    gcloud alpha biglake iceberg catalogs describe - describe a BigLake Iceberg
        REST catalog

SYNOPSIS
    gcloud alpha biglake iceberg catalogs describe CATALOG
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake iceberg catalogs failover

```text
NAME
    gcloud alpha biglake iceberg catalogs failover - failover a BigLake Iceberg
        REST catalog

SYNOPSIS
    gcloud alpha biglake iceberg catalogs failover CATALOG
        --primary-replica=PRIMARY_REPLICA
        [--conditional-failover-replication-time=CONDITIONAL_FAILOVER_REPLICATION_TIME]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake iceberg catalogs get-iam-policy

```text
NAME
    gcloud alpha biglake iceberg catalogs get-iam-policy - get the IAM policy
        for a BigLake Iceberg REST catalog

SYNOPSIS
    gcloud alpha biglake iceberg catalogs get-iam-policy CATALOG
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake iceberg catalogs list

```text
NAME
    gcloud alpha biglake iceberg catalogs list - list BigLake Iceberg REST
        catalogs

SYNOPSIS
    gcloud alpha biglake iceberg catalogs list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake iceberg catalogs set-iam-policy

```text
NAME
    gcloud alpha biglake iceberg catalogs set-iam-policy - set the IAM policy
        for a BigLake Iceberg REST catalog

SYNOPSIS
    gcloud alpha biglake iceberg catalogs set-iam-policy CATALOG POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha biglake iceberg catalogs update

```text
NAME
    gcloud alpha biglake iceberg catalogs update - update a BigLake Iceberg
        REST catalog

SYNOPSIS
    gcloud alpha biglake iceberg catalogs update CATALOG
        [--catalog-type=CATALOG_TYPE]
        [--credential-mode=CREDENTIAL_MODE; default="end-user"]
        [--cross-cloud-cache=MODE] [--description=DESCRIPTION]
        [--federated-catalog-identity-mode=FEDERATED_CATALOG_IDENTITY_MODE]
        [--glue-aws-role-arn=GLUE_AWS_ROLE_ARN]
        [--metadata-service-directory-name=METADATA_SERVICE_DIRECTORY_NAME]
        [--namespace-filters=[NAMESPACE,...]]
        [--refresh-interval=REFRESH_INTERVAL]
        [--restricted-locations=[LOCATION,...]] [--secret-name=SECRET_NAME]
        [--service-directory-name=SERVICE_DIRECTORY_NAME]
        [--snowflake-role=SNOWFLAKE_ROLE]
        [--snowflake-user-identity-federation-role=SNOWFLAKE_USER_IDENTITY_FEDERATION_ROLE]
        [--unity-service-principal-application-id=UNITY_SERVICE_PRINCIPAL_APPLICATION_ID]
        [--workday-api-client-client-id=WORKDAY_API_CLIENT_CLIENT_ID]
        [--clear-kms-key | [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud biglake iceberg catalogs create` | `CATALOG` | POSITIONAL ARGUMENTS | ID of the catalog or fully qualified identifier for the catalog. |
| `gcloud biglake iceberg catalogs create` | `--catalog-type=CATALOG_TYPE` | REQUIRED FLAGS | Catalog type to create the catalog with. |
| `gcloud biglake iceberg catalogs create` | `--credential-mode=CREDENTIAL_MODE` | OPTIONAL FLAGS | Credential mode to create the catalog with. Default: "end-user". |
| `gcloud biglake iceberg catalogs create` | `--cross-cloud-cache=MODE` | OPTIONAL FLAGS | Whether to enable caching of remote data on Google Cloud. |
| `gcloud biglake iceberg catalogs create` | `--default-location=DEFAULT_LOCATION` | OPTIONAL FLAGS | Can only be used with BigLake catalogs. |
| `gcloud biglake iceberg catalogs create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the resource. |
| `gcloud biglake iceberg catalogs create` | `--federated-catalog-identity-mode=FEDERATED_CATALOG_IDENTITY_MODE` | OPTIONAL FLAGS | The identity mode for the federated catalog. |
| `gcloud biglake iceberg catalogs create` | `--federated-catalog-type=FEDERATED_CATALOG_TYPE` | OPTIONAL FLAGS | Type of the federated catalog. |
| `gcloud biglake iceberg catalogs create` | `--glue-aws-region=GLUE_AWS_REGION` | OPTIONAL FLAGS | The AWS region of the Glue catalog to connect to. |
| `gcloud biglake iceberg catalogs create` | `--glue-aws-role-arn=GLUE_AWS_ROLE_ARN` | OPTIONAL FLAGS | The AWS role ARN of the Glue catalog that the BigLake federated catalog will assume to access the catalog. |
| `gcloud biglake iceberg catalogs create` | `--glue-warehouse=GLUE_WAREHOUSE` | OPTIONAL FLAGS | The warehouse to connect to in AWS Glue Iceberg REST Catalog. |
| `gcloud biglake iceberg catalogs create` | `--metadata-service-directory-name=METADATA_SERVICE_DIRECTORY_NAME` | OPTIONAL FLAGS | The service directory resource name used to route metadata layer traffic with the remote catalog over a private network connection, in the format projects/{project\_id}/locations/{location}/namespaces/{namespace}/services/{service\_name}. |
| `gcloud biglake iceberg catalogs create` | `--namespace-filters=[NAMESPACE,...]` | OPTIONAL FLAGS | Filters to determine which namespaces are included in the refresh process. |
| `gcloud biglake iceberg catalogs create` | `--primary-location=PRIMARY_LOCATION` | OPTIONAL FLAGS | Primary location for mirroring the remote catalog metadata. |
| `gcloud biglake iceberg catalogs create` | `--refresh-interval=REFRESH_INTERVAL` | OPTIONAL FLAGS | The interval for refreshing metadata from the remote catalog (e.g., "1hr5m30s"). |
| `gcloud biglake iceberg catalogs create` | `--restricted-locations=[LOCATION,...]` | OPTIONAL FLAGS | Additional Google Cloud Storage buckets and locations (e.g., gs://my-other-bucket/...) that are permitted for use by resources within a catalog. |
| `gcloud biglake iceberg catalogs create` | `--secret-name=SECRET_NAME` | OPTIONAL FLAGS | The secret resource name in Secret Manager, in the format projects/{project\_id}/locations/{location}/secrets/{secret\_id} or projects/{project\_id}/locations/{location}/secrets/{secret\_id}/versions/{version\_id}. |
| `gcloud biglake iceberg catalogs create` | `--service-directory-name=SERVICE_DIRECTORY_NAME` | OPTIONAL FLAGS | The service directory resource name for request routing, in the format projects/{project\_id}/locations/{location}/namespaces/{namespace}/services/{service\_name}. see https://docs.cloud.google.com/lakehouse/docs/set-up-cross-cloud-lakehouse#setup-cci. |
| `gcloud biglake iceberg catalogs create` | `--snowflake-account-identifier=SNOWFLAKE_ACCOUNT_IDENTIFIER` | OPTIONAL FLAGS | The account identifier of the Snowflake catalog to connect to. |
| `gcloud biglake iceberg catalogs create` | `--snowflake-role=SNOWFLAKE_ROLE` | OPTIONAL FLAGS | The specific role to request for the Snowflake catalog. |
| `gcloud biglake iceberg catalogs create` | `--snowflake-warehouse=SNOWFLAKE_WAREHOUSE` | OPTIONAL FLAGS | The warehouse to connect to in Snowflake. |
| `gcloud biglake iceberg catalogs create` | `--unity-catalog-name=UNITY_CATALOG_NAME` | OPTIONAL FLAGS | Name of the catalog in Unity Catalog. |
| `gcloud biglake iceberg catalogs create` | `--unity-instance-name=UNITY_INSTANCE_NAME` | OPTIONAL FLAGS | The instance name is the first part of the URL when you log into your Databricks deployment. |
| `gcloud biglake iceberg catalogs create` | `--unity-service-principal-application-id=UNITY_SERVICE_PRINCIPAL_APPLICATION_ID` | OPTIONAL FLAGS | Optional. The application ID of the Databricks service principal that will be used to access the Unity Catalog in the OIDC authentication flow. |
| `gcloud biglake iceberg catalogs create` | `--workday-base-url=WORKDAY_BASE_URL` | OPTIONAL FLAGS | The base URL of the Workday instance. |
| `gcloud biglake iceberg catalogs create` | `--workday-tenant=WORKDAY_TENANT` | OPTIONAL FLAGS | The Workday tenant name. |
| `gcloud biglake iceberg catalogs create` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud biglake iceberg catalogs create` | `--kms-keyring=KMS_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud biglake iceberg catalogs create` | `--kms-location=KMS_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud biglake iceberg catalogs create` | `--kms-project=KMS_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud biglake iceberg catalogs delete` | `CATALOG` | POSITIONAL ARGUMENTS | ID of the catalog or fully qualified identifier for the catalog. |
| `gcloud biglake iceberg catalogs describe` | `CATALOG` | POSITIONAL ARGUMENTS | ID of the catalog or fully qualified identifier for the catalog. |
| `gcloud biglake iceberg catalogs failover` | `CATALOG` | POSITIONAL ARGUMENTS | ID of the catalog or fully qualified identifier for the catalog. |
| `gcloud biglake iceberg catalogs failover` | `--primary-replica=PRIMARY_REPLICA` | REQUIRED FLAGS | The primary replica region to failover to. |
| `gcloud biglake iceberg catalogs failover` | `--conditional-failover-replication-time=CONDITIONAL_FAILOVER_REPLICATION_TIME` | OPTIONAL FLAGS | If not specified, wait for all data from the source region to replicate to the new primary region before completing the failover, with no data loss. |
| `gcloud biglake iceberg catalogs failover` | `--validate-only` | OPTIONAL FLAGS | If true, the failover will be validated but not executed. |
| `gcloud biglake iceberg catalogs get-iam-policy` | `CATALOG` | POSITIONAL ARGUMENTS | ID of the catalog or fully qualified identifier for the catalog. |
| `gcloud biglake iceberg catalogs get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud biglake iceberg catalogs get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud biglake iceberg catalogs get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud biglake iceberg catalogs get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud biglake iceberg catalogs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud biglake iceberg catalogs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud biglake iceberg catalogs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud biglake iceberg catalogs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud biglake iceberg catalogs list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud biglake iceberg catalogs set-iam-policy` | `CATALOG` | POSITIONAL ARGUMENTS | ID of the catalog or fully qualified identifier for the catalog. |
| `gcloud biglake iceberg catalogs set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud biglake iceberg catalogs update` | `CATALOG` | POSITIONAL ARGUMENTS | ID of the catalog or fully qualified identifier for the catalog. |
| `gcloud biglake iceberg catalogs update` | `--catalog-type=CATALOG_TYPE` | FLAGS | Catalog type to update the catalog with. |
| `gcloud biglake iceberg catalogs update` | `--credential-mode=CREDENTIAL_MODE` | FLAGS | Credential mode to create the catalog with. Default: "end-user". |
| `gcloud biglake iceberg catalogs update` | `--cross-cloud-cache=MODE` | FLAGS | Whether to enable caching of remote data on Google Cloud. |
| `gcloud biglake iceberg catalogs update` | `--description=DESCRIPTION` | FLAGS | Description of the resource. |
| `gcloud biglake iceberg catalogs update` | `--federated-catalog-identity-mode=FEDERATED_CATALOG_IDENTITY_MODE` | FLAGS | The identity mode for the federated catalog. |
| `gcloud biglake iceberg catalogs update` | `--glue-aws-role-arn=GLUE_AWS_ROLE_ARN` | FLAGS | The AWS role ARN of the Glue catalog that the BigLake federated catalog will assume to access the catalog. |
| `gcloud biglake iceberg catalogs update` | `--metadata-service-directory-name=METADATA_SERVICE_DIRECTORY_NAME` | FLAGS | The service directory resource name used to route metadata layer traffic with the remote catalog over a private network connection, in the format projects/{project\_id}/locations/{location}/namespaces/{namespace}/services/{service\_name}. |
| `gcloud biglake iceberg catalogs update` | `--namespace-filters=[NAMESPACE,...]` | FLAGS | Filters to determine which namespaces are included in the refresh process. |
| `gcloud biglake iceberg catalogs update` | `--refresh-interval=REFRESH_INTERVAL` | FLAGS | Interval for refreshing metadata from the remote catalog (e.g., "1hr5m30s"). |
| `gcloud biglake iceberg catalogs update` | `--restricted-locations=[LOCATION,...]` | FLAGS | Additional Google Cloud Storage buckets and locations (e.g., gs://my-other-bucket/...) that are permitted for use by resources within a catalog. |
| `gcloud biglake iceberg catalogs update` | `--secret-name=SECRET_NAME` | FLAGS | Resource name of the Secret Manager secret, in the format projects/{project\_id}/locations/{location}/secrets/{secret\_id} or projects/{project\_id}/locations/{location}/secrets/{secret\_id}/versions/{version\_id}. |
| `gcloud biglake iceberg catalogs update` | `--service-directory-name=SERVICE_DIRECTORY_NAME` | FLAGS | The service directory resource name for request routing, in the format projects/{project\_id}/locations/{location}/namespaces/{namespace}/services/{service\_name}. see https://docs.cloud.google.com/lakehouse/docs/set-up-cross-cloud-lakehouse#setup-cci. |
| `gcloud biglake iceberg catalogs update` | `--snowflake-role=SNOWFLAKE_ROLE` | FLAGS | The specific role to request for the Snowflake catalog. |
| `gcloud biglake iceberg catalogs update` | `--unity-service-principal-application-id=UNITY_SERVICE_PRINCIPAL_APPLICATION_ID` | FLAGS | Optional. The application ID of the Databricks service principal that will be used to access the Unity Catalog in the OIDC authentication flow. |
| `gcloud biglake iceberg catalogs update` | `--clear-kms-key` | FLAGS | Clear the Cloud KMS key for the catalog and revert to Google-managed encryption. |
| `gcloud biglake iceberg catalogs update` | `--kms-key=KMS_KEY` | FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud biglake iceberg catalogs update` | `--kms-keyring=KMS_KEYRING` | FLAGS | The KMS keyring of the key. |
| `gcloud biglake iceberg catalogs update` | `--kms-location=KMS_LOCATION` | FLAGS | The Google Cloud location for the key. |
| `gcloud biglake iceberg catalogs update` | `--kms-project=KMS_PROJECT` | FLAGS | The Google Cloud project for the key. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud biglake iceberg catalogs delete` / `gcloud biglake iceberg catalogs describe` / `gcloud biglake iceberg catalogs failover` / `gcloud biglake iceberg catalogs list` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud biglake iceberg catalogs delete` / `gcloud biglake iceberg catalogs failover`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CATALOG_ID`, `CRYPTO_KEY_ID`, `KEY_RING_ID`, `NAMESPACE_ID`, `SERVICE_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/biglake/iceberg/catalogs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
