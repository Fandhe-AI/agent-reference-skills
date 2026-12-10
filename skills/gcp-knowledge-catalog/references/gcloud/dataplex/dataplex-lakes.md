---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/lakes
---

# gcloud dataplex lakes

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataplex lakes actions list

```text
NAME
    gcloud dataplex lakes actions list - list Dataplex lake actions

SYNOPSIS
    gcloud dataplex lakes actions list (--lake=LAKE : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Dataplex Actions under a specific lake.

EXAMPLES
    To list all actions of a Dataplex Lake test-lake defined in location
    us-central1 run:

        $ gcloud dataplex lakes actions list --location=us-central1 \
            --lake=test-lake

REQUIRED FLAGS
     Lake resource - Arguments and flags that define the Dataplex Lake actions
     you want to list. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --lake on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --lake=LAKE
          ID of the lake or fully qualified identifier for the lake.

          To set the lake attribute:
          + provide the argument --lake on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument --lake on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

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
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex lakes actions list
```

### gcloud dataplex lakes add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and use placeholders for principals on real email domains; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex lakes add-iam-policy-binding - add IAM policy binding to a
        Dataplex lake resource

SYNOPSIS
    gcloud dataplex lakes add-iam-policy-binding (LAKE : --location=LOCATION)
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add IAM policy binding to a Dataplex lake resource.

EXAMPLES
    To add an IAM policy binding for the role of roles/dataplex.viewer for the
    user test-user@example.com to lake test-lake in location us-central, run:

        $ gcloud dataplex lakes add-iam-policy-binding test-lake \
            --location=us-central1 --role=roles/dataplex.viewer \
            --member=user:PRINCIPAL_EMAIL \
            --project=PROJECT_ID

    See https://cloud.google.com/dataplex/docs/iam-roles for details of policy
    role and member types.

POSITIONAL ARGUMENTS
     Lakes resource - Arguments and flags that define the Dataplex lake you
     want to add IAM policy binding to. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument lake on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       LAKE
          ID of the lakes or fully qualified identifier for the lakes.

          To set the lake attribute:
          + provide the argument lake on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataplex resource.

          To set the location attribute:
          + provide the argument lake on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataplex lakes add-iam-policy-binding
```

### gcloud dataplex lakes authorize

Adapted (not in the official docs): in this help text, the `authorize` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex lakes authorize - authorize a service agent to manage
        resources

SYNOPSIS
    gcloud dataplex lakes authorize
        (--project-resource=PROJECT_RESOURCE
          | --storage-bucket-resource=STORAGE_BUCKET_RESOURCE
          | --bigquery-dataset-resource=BIGQUERY_DATASET_RESOURCE
          --secondary-project=SECONDARY_PROJECT) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    The service agent for the primary project will be granted an IAM role on a
    secondary project, a Cloud Storage bucket, or a BigQuery dataset.

EXAMPLES
    To authorize the service agent in project PROJECT_ID to manage resources
    in the project test-project2, run:

        $ gcloud dataplex lakes authorize --project=PROJECT_ID \
            --project-resource=test-project2

    To authorize the service agent in project PROJECT_ID to manage the Cloud
    Storage bucket dataplex-storage-bucket, run:

        $ gcloud dataplex lakes authorize --project=PROJECT_ID \
            --storage-bucket-resource=dataplex-storage-bucket

    To authorize the service agent in project PROJECT_ID to manage the
    BigQuery dataset test-dataset in project test-project2, run:

        $ gcloud dataplex lakes authorize --project=PROJECT_ID \
            --bigquery-dataset-resource=test-dataset \
            --secondary-project=test-project2

REQUIRED FLAGS
     The resource on which to grant a role to the service agent.

     Exactly one of these must be specified:

       --project-resource=PROJECT_RESOURCE
          The identifier of the project whose resources the service agent will
          manage.

       --storage-bucket-resource=STORAGE_BUCKET_RESOURCE
          The identifier of the Cloud Storage bucket that the service agent
          will manage.

       Or at least one of these can be specified:

         Fields to identify the BigQuery dataset.

         --bigquery-dataset-resource=BIGQUERY_DATASET_RESOURCE
            The identifier of the BigQuery dataset that the service agent will
            manage.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --secondary-project=SECONDARY_PROJECT
            The identifier of the project where the BigQuery dataset is
            located.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataplex lakes authorize
```

### gcloud dataplex lakes create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex lakes create - create a Dataplex lake resource

SYNOPSIS
    gcloud dataplex lakes create (LAKE : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--labels=[KEY=VALUE,...]] [--metastore-service=METASTORE_SERVICE]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    A lake is a centralized repository for managing data across the
    organization, where enterprise data is distributed across many cloud
    projects, and stored in a variety of storage services, such as Google Cloud
    Storage and BigQuery. A lake provides data admins with tools to organize,
    secure and manage their data at scale, and provides data scientists and
    data engineers an integrated experience to easily search, discover, analyze
    and transform data and associated metadata.

    The Lake ID will be used to generate names such as database and dataset
    names when publishing metadata to Hive Metastore and BigQuery. The Lake id
    must follow these rules:
      o Must contain only lowercase letters, numbers, and hyphens.
      o Must start with a letter.
      o Must end with a number or a letter.
      o Must be between 1-63 characters.
      o Must be unique within the customer project / location.

EXAMPLES
    To create a Dataplex lake with name my-dataplex-lake in location
    us-central1, run:

        $ gcloud dataplex lakes create my-dataplex-lake --location=us-central \
            --project=PROJECT_ID

    To create a Dataplex lake with name my-dataplex-lake in location
    us-central1 with metastore service service-123abc attached, run:

        $ gcloud dataplex lakes create my-dataplex-lake \
            --location=us-central \
            --metastore-service=projects/PROJECT_ID/services/service-123abc \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Lakes resource - Arguments and flags that define the Dataplex lake you
     want to create. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument lake on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       LAKE
          ID of the lakes or fully qualified identifier for the lakes.

          To set the lake attribute:
          + provide the argument lake on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataplex resource.

          To set the location attribute:
          + provide the argument lake on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Description of the lake.

     --display-name=DISPLAY_NAME
        Display name of the lake.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     Settings to manage metadata publishing to a Hive Metastore from a lake.

     --metastore-service=METASTORE_SERVICE
        A relative reference to the Dataproc Metastore
        (https://cloud.google.com/dataproc-metastore/docs) service instance
        into which metadata will be published. This is of the form:
        projects/{project_number}/locations/{location_id}/services/{service_id}
        where the location matches the location of the lake.

     --validate-only
        Validate the create action, but don't actually perform it.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataplex lakes create
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud dataplex lakes create my-dataplex-lake \
    --location=us-central1 \
    --project=PROJECT_ID

gcloud dataplex lakes create my-dataplex-lake \
    --location=us-central1 \
    --metastore-service=projects/PROJECT_ID/locations/us-central1/services/service-123abc \
    --project=PROJECT_ID
```

### gcloud dataplex lakes deauthorize

Adapted (not in the official docs): in this help text, the `deauthorize` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex lakes deauthorize - deauthorize a service agent from
        managing resources

SYNOPSIS
    gcloud dataplex lakes deauthorize
        (--project-resource=PROJECT_RESOURCE
          | --storage-bucket-resource=STORAGE_BUCKET_RESOURCE
          | --bigquery-dataset-resource=BIGQUERY_DATASET_RESOURCE
          --secondary-project=SECONDARY_PROJECT) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    The service agent for the primary project will have its IAM role revoked
    from a secondary project, a Cloud Storage bucket, or a BigQuery dataset.

EXAMPLES
    To deauthorize the service agent in project PROJECT_ID from managing
    resources in the project test-project2, run:

        $ gcloud dataplex lakes deauthorize --project=PROJECT_ID \
            --project-resource=test-project2

    To deauthorize the service agent in project PROJECT_ID from managing the
    Cloud Storage bucket dataplex-storage-bucket, run:

        $ gcloud dataplex lakes deauthorize --project=PROJECT_ID \
            --storage-bucket-resource=dataplex-storage-bucket

    To deauthorize the service agent in project PROJECT_ID from managing the
    BigQuery dataset test-dataset in project test-project2, run:

        $ gcloud dataplex lakes deauthorize --project=PROJECT_ID \
            --bigquery-dataset-resource=test-dataset \
            --secondary-project=test-project2

REQUIRED FLAGS
     The resource for which the service agent's role will be revoked.

     Exactly one of these must be specified:

       --project-resource=PROJECT_RESOURCE
          The identifier of the project whose resources the service agent will
          no longer manage.

       --storage-bucket-resource=STORAGE_BUCKET_RESOURCE
          The identifier of the Cloud Storage bucket that the service agent
          will no longer manage.

       Or at least one of these can be specified:

         Fields to identify the BigQuery dataset.

         --bigquery-dataset-resource=BIGQUERY_DATASET_RESOURCE
            The identifier of the BigQuery dataset that the service agent will
            no longer manage.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --secondary-project=SECONDARY_PROJECT
            The identifier of the project where the BigQuery dataset is
            located.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataplex lakes deauthorize
```

### gcloud dataplex lakes delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex lakes delete - delete a Dataplex lake resource

SYNOPSIS
    gcloud dataplex lakes delete (LAKE : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Dataplex lake resource.

EXAMPLES
    To delete a Dataplex lake test-lake in location us-central1, run:

        $ gcloud dataplex lakes delete test-lake --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Lake resource - Arguments and flags that define the Dataplex lake you want
     to delete. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument lake on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       LAKE
          ID of the lake or fully qualified identifier for the lake.

          To set the lake attribute:
          + provide the argument lake on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument lake on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

FLAGS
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
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex lakes delete
```

### gcloud dataplex lakes describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex lakes describe - describe a Dataplex lake resource

SYNOPSIS
    gcloud dataplex lakes describe (LAKE : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Displays all details of a Dataplex lake resource given a valid lake ID.

EXAMPLES
    To describe a Dataplex lake test-lake in location us-central1, run:

        $ gcloud dataplex lakes describe test-lake --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Lake resource - Arguments and flags that define the Dataplex lake you want
     to retrieve. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument lake on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       LAKE
          ID of the lake or fully qualified identifier for the lake.

          To set the lake attribute:
          + provide the argument lake on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument lake on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex lakes describe
```

### gcloud dataplex lakes get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex lakes get-iam-policy - get the IAM policy for a Dataplex
        lake resource

SYNOPSIS
    gcloud dataplex lakes get-iam-policy (LAKE : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Displays the IAM policy associated with a Dataplex lake resource. If
    formatted as JSON, the output can be edited and used as a policy file for
    set-iam-policy. The output includes an "etag" field identifying the version
    emitted and allowing detection of concurrent policy updates.

EXAMPLES
    To print the IAM policy for Dataplex lake test-lake in location
    us-central1, run:

        $ gcloud dataplex lakes get-iam-policy test-lake \
          --location=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Lake resource - Arguments and flags that define the Dataplex lake IAM
     policy you want to retrieve. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument lake on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       LAKE
          ID of the lake or fully qualified identifier for the lake.

          To set the lake attribute:
          + provide the argument lake on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument lake on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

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
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex lakes get-iam-policy
```

### gcloud dataplex lakes list

```text
NAME
    gcloud dataplex lakes list - list Dataplex lake resources under a project

SYNOPSIS
    gcloud dataplex lakes list [--location=LOCATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Dataplex lake resource under a specific project and location.

EXAMPLES
    To list all Dataplex lake resources in location us-central, run:

        $ gcloud dataplex lakes list --project=test-project \
          --location=us-central1

    To list all Dataplex lakes in all locations, run:

        $ gcloud dataplex lakes list --project=test-project --location=-

FLAGS
     Location resource - Arguments and flags that define the Dataplex lake you
     want to list. This represents a Cloud resource. (NOTE) Some attributes are
     not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property dataplex/location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property dataplex/location.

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
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex lakes list
```

### gcloud dataplex lakes remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and use placeholders for principals on real email domains; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex lakes remove-iam-policy-binding - remove IAM policy binding
        from a Dataplex lake resource

SYNOPSIS
    gcloud dataplex lakes remove-iam-policy-binding
        (LAKE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove IAM policy binding from a Dataplex lake resource.

EXAMPLES
    To remove an IAM policy binding for the role roles/dataplex.viewer for the
    user test-user@example.com from lake test-lake in location 'us-central', run:

        $ gcloud dataplex lakes remove-iam-policy-binding test-lake \
            --location=us-central1 --role=roles/dataplex.viewer \
            --member=user:PRINCIPAL_EMAIL \
            --project=PROJECT_ID

    See https://cloud.google.com/dataplex/docs/iam-roles for details of policy
    role and member types.

POSITIONAL ARGUMENTS
     Lakes resource - Arguments and flags that define the Dataplex lake you
     want to remove IAM policy binding from. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument lake on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       LAKE
          ID of the lakes or fully qualified identifier for the lakes.

          To set the lake attribute:
          + provide the argument lake on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataplex resource.

          To set the location attribute:
          + provide the argument lake on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataplex lakes remove-iam-policy-binding
```

### gcloud dataplex lakes set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex lakes set-iam-policy - set the IAM policy to a Dataplex
        lake as defined in a JSON or YAML file

SYNOPSIS
    gcloud dataplex lakes set-iam-policy (LAKE : --location=LOCATION)
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Lakes resource - Arguments and flags that define the Dataplex lake you
     want to set IAM policy binding to. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument lake on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       LAKE
          ID of the lakes or fully qualified identifier for the lakes.

          To set the lake attribute:
          + provide the argument lake on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataplex resource.

          To set the location attribute:
          + provide the argument lake on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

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
    This variant is also available:

        $ gcloud alpha dataplex lakes set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud dataplex lakes get-iam-policy \
    --location=us-central1 test-lake \
    --project=PROJECT_ID
```

### gcloud dataplex lakes update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex lakes update - update a Dataplex lake resource

SYNOPSIS
    gcloud dataplex lakes update (LAKE : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--labels=[KEY=VALUE,...]] [--metastore-service=METASTORE_SERVICE]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Dataplex lake resource.

EXAMPLES
    To update a Dataplex Lake test-lake in location us-central1 to have the
    display name first-dataplex-lake and metastore service
    projects/PROJECT_ID/locations/us-central1/service/test-service, run:

        $ gcloud dataplex lakes update test-lake --location=us-central1 \
            --display-name="first-dataplex-lake" \
            --metastore-service="projects/PROJECT_ID/locations/us-central1/service/test-service" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Lakes resource - Arguments and flags that define the Dataplex lake you
     want to update. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument lake on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       LAKE
          ID of the lakes or fully qualified identifier for the lakes.

          To set the lake attribute:
          + provide the argument lake on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataplex resource.

          To set the location attribute:
          + provide the argument lake on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Description of the lake

     --display-name=DISPLAY_NAME
        Display Name

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     Settings to manage metadata publishing to a Hive Metastore from a lake.

     --metastore-service=METASTORE_SERVICE
        A relative reference to the Dataproc Metastore
        (https://cloud.google.com/dataproc-metastore/docs) service instance
        into which metadata will be published. This is of the form:
        projects/{project_number}/locations/{location_id}/services/{service_id}
        where the location matches the location of the lake.

     --validate-only
        Validate the update action, but don't actually perform it.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataplex lakes update
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud dataplex lakes update test-lake \
    --location=us-central1 \
    --display-name="first-dataplex-lake" \
    --metastore-service="projects/PROJECT_ID/locations/us-central1/services/test-service" \
    --project=PROJECT_ID
```

### gcloud alpha dataplex lakes actions list

```text
NAME
    gcloud alpha dataplex lakes actions list - list Dataplex lake actions

SYNOPSIS
    gcloud alpha dataplex lakes actions list
        (--lake=LAKE : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex lakes add-iam-policy-binding

```text
NAME
    gcloud alpha dataplex lakes add-iam-policy-binding - add IAM policy binding
        to a Dataplex lake resource

SYNOPSIS
    gcloud alpha dataplex lakes add-iam-policy-binding
        (LAKE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex lakes authorize

```text
NAME
    gcloud alpha dataplex lakes authorize - authorize a service agent to manage
        resources

SYNOPSIS
    gcloud alpha dataplex lakes authorize
        (--project-resource=PROJECT_RESOURCE
          | --storage-bucket-resource=STORAGE_BUCKET_RESOURCE
          | --bigquery-dataset-resource=BIGQUERY_DATASET_RESOURCE
          --secondary-project=SECONDARY_PROJECT) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex lakes create

```text
NAME
    gcloud alpha dataplex lakes create - create a Dataplex lake resource

SYNOPSIS
    gcloud alpha dataplex lakes create (LAKE : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--labels=[KEY=VALUE,...]] [--metastore-service=METASTORE_SERVICE]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex lakes deauthorize

```text
NAME
    gcloud alpha dataplex lakes deauthorize - deauthorize a service agent from
        managing resources

SYNOPSIS
    gcloud alpha dataplex lakes deauthorize
        (--project-resource=PROJECT_RESOURCE
          | --storage-bucket-resource=STORAGE_BUCKET_RESOURCE
          | --bigquery-dataset-resource=BIGQUERY_DATASET_RESOURCE
          --secondary-project=SECONDARY_PROJECT) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex lakes delete

```text
NAME
    gcloud alpha dataplex lakes delete - delete a Dataplex lake resource

SYNOPSIS
    gcloud alpha dataplex lakes delete (LAKE : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex lakes describe

```text
NAME
    gcloud alpha dataplex lakes describe - describe a Dataplex lake resource

SYNOPSIS
    gcloud alpha dataplex lakes describe (LAKE : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex lakes get-iam-policy

```text
NAME
    gcloud alpha dataplex lakes get-iam-policy - get the IAM policy for a
        Dataplex lake resource

SYNOPSIS
    gcloud alpha dataplex lakes get-iam-policy (LAKE : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex lakes list

```text
NAME
    gcloud alpha dataplex lakes list - list Dataplex lake resources under a
        project

SYNOPSIS
    gcloud alpha dataplex lakes list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex lakes remove-iam-policy-binding

```text
NAME
    gcloud alpha dataplex lakes remove-iam-policy-binding - remove IAM policy
        binding from a Dataplex lake resource

SYNOPSIS
    gcloud alpha dataplex lakes remove-iam-policy-binding
        (LAKE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex lakes set-iam-policy

```text
NAME
    gcloud alpha dataplex lakes set-iam-policy - set the IAM policy to a
        Dataplex lake as defined in a JSON or YAML file

SYNOPSIS
    gcloud alpha dataplex lakes set-iam-policy (LAKE : --location=LOCATION)
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex lakes update

```text
NAME
    gcloud alpha dataplex lakes update - update a Dataplex lake resource

SYNOPSIS
    gcloud alpha dataplex lakes update (LAKE : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--labels=[KEY=VALUE,...]] [--metastore-service=METASTORE_SERVICE]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataplex lakes actions list` | `--lake=LAKE` | REQUIRED FLAGS | ID of the lake or fully qualified identifier for the lake. |
| `gcloud dataplex lakes actions list` | `--location=LOCATION` | REQUIRED FLAGS | Location of the Dataplex resource. |
| `gcloud dataplex lakes actions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud dataplex lakes actions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud dataplex lakes actions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud dataplex lakes actions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud dataplex lakes actions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud dataplex lakes add-iam-policy-binding` | `LAKE` | POSITIONAL ARGUMENTS | ID of the lakes or fully qualified identifier for the lakes. |
| `gcloud dataplex lakes add-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud dataplex lakes add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud dataplex lakes add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud dataplex lakes authorize` | `--project-resource=PROJECT_RESOURCE` | REQUIRED FLAGS | The identifier of the project whose resources the service agent will manage. |
| `gcloud dataplex lakes authorize` | `--storage-bucket-resource=STORAGE_BUCKET_RESOURCE` | REQUIRED FLAGS | The identifier of the Cloud Storage bucket that the service agent will manage. |
| `gcloud dataplex lakes authorize` | `--bigquery-dataset-resource=BIGQUERY_DATASET_RESOURCE` | REQUIRED FLAGS | The identifier of the BigQuery dataset that the service agent will manage. |
| `gcloud dataplex lakes authorize` | `--secondary-project=SECONDARY_PROJECT` | REQUIRED FLAGS | The identifier of the project where the BigQuery dataset is located. |
| `gcloud dataplex lakes create` | `LAKE` | POSITIONAL ARGUMENTS | ID of the lakes or fully qualified identifier for the lakes. |
| `gcloud dataplex lakes create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud dataplex lakes create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataplex lakes create` | `--description=DESCRIPTION` | FLAGS | Description of the lake. |
| `gcloud dataplex lakes create` | `--display-name=DISPLAY_NAME` | FLAGS | Display name of the lake. |
| `gcloud dataplex lakes create` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataplex lakes create` | `--metastore-service=METASTORE_SERVICE` | FLAGS | A relative reference to the Dataproc Metastore (https://cloud.google.com/dataproc-metastore/docs) service instance into which metadata will be published. |
| `gcloud dataplex lakes create` | `--validate-only` | FLAGS | Validate the create action, but don't actually perform it. |
| `gcloud dataplex lakes deauthorize` | `--project-resource=PROJECT_RESOURCE` | REQUIRED FLAGS | The identifier of the project whose resources the service agent will no longer manage. |
| `gcloud dataplex lakes deauthorize` | `--storage-bucket-resource=STORAGE_BUCKET_RESOURCE` | REQUIRED FLAGS | The identifier of the Cloud Storage bucket that the service agent will no longer manage. |
| `gcloud dataplex lakes deauthorize` | `--bigquery-dataset-resource=BIGQUERY_DATASET_RESOURCE` | REQUIRED FLAGS | The identifier of the BigQuery dataset that the service agent will no longer manage. |
| `gcloud dataplex lakes deauthorize` | `--secondary-project=SECONDARY_PROJECT` | REQUIRED FLAGS | The identifier of the project where the BigQuery dataset is located. |
| `gcloud dataplex lakes delete` | `LAKE` | POSITIONAL ARGUMENTS | ID of the lake or fully qualified identifier for the lake. |
| `gcloud dataplex lakes delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex lakes delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataplex lakes describe` | `LAKE` | POSITIONAL ARGUMENTS | ID of the lake or fully qualified identifier for the lake. |
| `gcloud dataplex lakes describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex lakes get-iam-policy` | `LAKE` | POSITIONAL ARGUMENTS | ID of the lake or fully qualified identifier for the lake. |
| `gcloud dataplex lakes get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex lakes get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud dataplex lakes get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud dataplex lakes get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud dataplex lakes get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud dataplex lakes list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud dataplex lakes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud dataplex lakes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud dataplex lakes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud dataplex lakes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud dataplex lakes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud dataplex lakes remove-iam-policy-binding` | `LAKE` | POSITIONAL ARGUMENTS | ID of the lakes or fully qualified identifier for the lakes. |
| `gcloud dataplex lakes remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud dataplex lakes remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud dataplex lakes remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud dataplex lakes set-iam-policy` | `LAKE` | POSITIONAL ARGUMENTS | ID of the lakes or fully qualified identifier for the lakes. |
| `gcloud dataplex lakes set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud dataplex lakes set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud dataplex lakes update` | `LAKE` | POSITIONAL ARGUMENTS | ID of the lakes or fully qualified identifier for the lakes. |
| `gcloud dataplex lakes update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud dataplex lakes update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataplex lakes update` | `--description=DESCRIPTION` | FLAGS | Description of the lake |
| `gcloud dataplex lakes update` | `--display-name=DISPLAY_NAME` | FLAGS | Display Name |
| `gcloud dataplex lakes update` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataplex lakes update` | `--metastore-service=METASTORE_SERVICE` | FLAGS | A relative reference to the Dataproc Metastore (https://cloud.google.com/dataproc-metastore/docs) service instance into which metadata will be published. |
| `gcloud dataplex lakes update` | `--validate-only` | FLAGS | Validate the update action, but don't actually perform it. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `authorize` / `create` / `deauthorize` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `foo@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `foo@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (the runnable form; the help text above keeps the official wording except the lines marked Adapted): the `--metastore-service` flag takes `projects/{project_number}/locations/{location_id}/services/{service_id}` "where the location matches the location of the lake", but the `create` example omits `locations/{location_id}` and the `update` example writes `service/` for `services/`; the runnable form uses `projects/PROJECT_ID/locations/us-central1/services/service-123abc` and `projects/PROJECT_ID/locations/us-central1/services/test-service`.
- Corrected from the official docs (the runnable form; the help text above keeps the official wording except the lines marked Adapted): the examples say "in location us-central1" but pass `--location=us-central`, which is not a region ID; the runnable form passes `--location=us-central1`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/lakes (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
