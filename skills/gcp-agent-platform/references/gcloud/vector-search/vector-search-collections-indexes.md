---
source: https://docs.cloud.google.com/sdk/gcloud/reference/vector-search/collections/indexes
---

# gcloud vector-search collections indexes

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud vector-search collections indexes create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`COLLECTION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vector-search collections indexes create - create an index

SYNOPSIS
    gcloud vector-search collections indexes create
        (INDEX : --collection=COLLECTION --location=LOCATION)
        --index-field=INDEX_FIELD [--async]
        [--dense-scann-feature-norm-type=DENSE_SCANN_FEATURE_NORM_TYPE]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--distance-metric=DISTANCE_METRIC]
        [--filter-fields=[FILTER_FIELDS,...]] [--labels=[LABELS,...]]
        [--request-id=REQUEST_ID] [--store-fields=[STORE_FIELDS,...]]
        [--dedicated-infrastructure-mode=DEDICATED_INFRASTRUCTURE_MODE
          --dedicated-infrastructure-autoscaling-spec-max-replica-count=DEDICATED_INFRASTRUCTURE_AUTOSCALING_SPEC_MAX_REPLICA_COUNT --dedicated-infrastructure-autoscaling-spec-min-replica-count=DEDICATED_INFRASTRUCTURE_AUTOSCALING_SPEC_MIN_REPLICA_COUNT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an index.

EXAMPLES
    To create an index my-index on field my-embedding-field for collection
    COLLECTION_ID in project PROJECT_ID and location us-central1, run:

        $ gcloud vector-search collections indexes create my-index \
            --collection=COLLECTION_ID --location=us-central1 \
            --index-field='my-embedding-field' --display-name='My Index' \
            --project=PROJECT_ID

    To create an index my-index-2 on field my-embedding-field for collection
    COLLECTION_ID in project PROJECT_ID and location us-central1, with filter
    fields genre and year and store fields title, run:

        $ gcloud vector-search collections indexes create my-index-2 \
            --collection=COLLECTION_ID --location=us-central1 \
            --index-field='my-embedding-field' --display-name='My Index 2' \
            --filter-fields=genre,year --store-fields=title \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Index resource - Identifier. name of resource The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument index on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INDEX
          ID of the index or fully qualified identifier for the index.

          To set the index attribute:
          + provide the argument index on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --collection=COLLECTION
          The collection id of the index resource.

          To set the collection attribute:
          + provide the argument index on the command line with a fully
            specified name;
          + provide the argument --collection on the command line.

       --location=LOCATION
          The location id of the index resource.

          To set the location attribute:
          + provide the argument index on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --index-field=INDEX_FIELD
        The collection schema field to index.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     Arguments for the index type.

     Dense ScaNN index configuration.

     --dense-scann-feature-norm-type=DENSE_SCANN_FEATURE_NORM_TYPE
        Feature norm type. DENSE_SCANN_FEATURE_NORM_TYPE must be one of:

         none
            No norm applied.
         unit-l2-norm
            Unit L2 norm.

     --description=DESCRIPTION
        User-specified description of the index

     --display-name=DISPLAY_NAME
        User-specified display name of the index

     --distance-metric=DISTANCE_METRIC
        Distance metric used for indexing. If not specified, will default to
        DOT_PRODUCT. DISTANCE_METRIC must be one of:

         cosine-distance
            Cosine distance metric.
         dot-product
            Dot product distance metric.

     --filter-fields=[FILTER_FIELDS,...]
        The fields to push into the index to enable fast ANN inline filtering.

     --labels=[LABELS,...]
        Labels as key value pairs.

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

     --store-fields=[STORE_FIELDS,...]
        The fields to push into the index to enable inline data retrieval.

     Arguments for the infra type.

     Represents dedicated infrastructure for the index.

     Arguments for the mode.

     --dedicated-infrastructure-mode=DEDICATED_INFRASTRUCTURE_MODE
        Mode of the dedicated infrastructure. DEDICATED_INFRASTRUCTURE_MODE
        must be one of:

         performance-optimized
            This is Performance optimized on E2 or equivalent family.
         storage-optimized
            This is storage optimized variation.

     Specification for autoscaling.

     --dedicated-infrastructure-autoscaling-spec-max-replica-count=DEDICATED_INFRASTRUCTURE_AUTOSCALING_SPEC_MAX_REPLICA_COUNT
        The maximum number of replicas. Must be >= min_replica_count and <=
        1000. For the v1beta version, if not set or set to 0, defaults to the
        greater of min_replica_count and 5. For all other versions, if not set
        or set to 0, defaults to the greater of min_replica_count and 2.

     --dedicated-infrastructure-autoscaling-spec-min-replica-count=DEDICATED_INFRASTRUCTURE_AUTOSCALING_SPEC_MIN_REPLICA_COUNT
        The minimum number of replicas. If not set or set to 0, defaults to 2.
        Must be >= 1 and <= 1000.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the vectorsearch/v1 API. The full documentation for this
    API can be found at:
    https://docs.cloud.google.com/vertex-ai/docs/vector-search-2/overview

NOTES
    This variant is also available:

        $ gcloud beta vector-search collections indexes create
```

### gcloud vector-search collections indexes delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`COLLECTION_ID`, `INDEX_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vector-search collections indexes delete - delete an index

SYNOPSIS
    gcloud vector-search collections indexes delete
        (INDEX : --collection=COLLECTION --location=LOCATION) [--async]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an index.

EXAMPLES
    To delete an index INDEX_ID in collection COLLECTION_ID, project PROJECT_ID
    and location us-central1, run:

        $ gcloud vector-search collections indexes delete INDEX_ID \
            --collection=COLLECTION_ID --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Index resource - The resource name of the Index to delete. Format:
     projects/{project}/locations/{location}/collections/{collection}/indexes/Delete
     an index. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument index on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INDEX
          ID of the index or fully qualified identifier for the index.

          To set the index attribute:
          + provide the argument index on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --collection=COLLECTION
          The collection id of the index resource.

          To set the collection attribute:
          + provide the argument index on the command line with a fully
            specified name;
          + provide the argument --collection on the command line.

       --location=LOCATION
          The location id of the index resource.

          To set the location attribute:
          + provide the argument index on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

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
    This command uses the vectorsearch/v1 API. The full documentation for this
    API can be found at:
    https://docs.cloud.google.com/vertex-ai/docs/vector-search-2/overview

NOTES
    This variant is also available:

        $ gcloud beta vector-search collections indexes delete
```

### gcloud vector-search collections indexes describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`COLLECTION_ID`, `INDEX_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vector-search collections indexes describe - describe an index

SYNOPSIS
    gcloud vector-search collections indexes describe
        (INDEX : --collection=COLLECTION --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get details about a specific index.

EXAMPLES
    To describe index INDEX_ID in collection COLLECTION_ID, project PROJECT_ID
    and location us-central1, run:

        $ gcloud vector-search collections indexes describe INDEX_ID \
            --collection=COLLECTION_ID --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Index resource - Name of the resource The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument index on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INDEX
          ID of the index or fully qualified identifier for the index.

          To set the index attribute:
          + provide the argument index on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --collection=COLLECTION
          The collection id of the index resource.

          To set the collection attribute:
          + provide the argument index on the command line with a fully
            specified name;
          + provide the argument --collection on the command line.

       --location=LOCATION
          The location id of the index resource.

          To set the location attribute:
          + provide the argument index on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the vectorsearch/v1 API. The full documentation for this
    API can be found at:
    https://docs.cloud.google.com/vertex-ai/docs/vector-search-2/overview

NOTES
    This variant is also available:

        $ gcloud beta vector-search collections indexes describe
```

### gcloud vector-search collections indexes list

```text
NAME
    gcloud vector-search collections indexes list - list indexes

SYNOPSIS
    gcloud vector-search collections indexes list
        (--collection=COLLECTION : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List indexes in a collection.

EXAMPLES
    To list indexes in collection my-collection, project my-project and
    location us-central1, run:

        $ gcloud vector-search collections indexes list \
            --collection=my-collection --location=us-central1 \
            --project=my-project

REQUIRED FLAGS
     Collection resource - Parent value for ListIndexesRequest The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument --collection on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --collection=COLLECTION
          ID of the collection or fully qualified identifier for the
          collection.

          To set the collection attribute:
          + provide the argument --collection on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location id of the collection resource.

          To set the location attribute:
          + provide the argument --collection on the command line with a
            fully specified name;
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
    This command uses the vectorsearch/v1 API. The full documentation for this
    API can be found at:
    https://docs.cloud.google.com/vertex-ai/docs/vector-search-2/overview

NOTES
    This variant is also available:

        $ gcloud beta vector-search collections indexes list
```

### gcloud vector-search collections indexes update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`COLLECTION_ID`, `INDEX_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vector-search collections indexes update - update an index

SYNOPSIS
    gcloud vector-search collections indexes update
        (INDEX : --collection=COLLECTION --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--distance-metric=DISTANCE_METRIC] [--index-field=INDEX_FIELD]
        [--request-id=REQUEST_ID]
        [--clear-dedicated-infrastructure
          --dedicated-infrastructure-mode=DEDICATED_INFRASTRUCTURE_MODE
          --dedicated-infrastructure-autoscaling-spec-max-replica-count=DEDICATED_INFRASTRUCTURE_AUTOSCALING_SPEC_MAX_REPLICA_COUNT --dedicated-infrastructure-autoscaling-spec-min-replica-count=DEDICATED_INFRASTRUCTURE_AUTOSCALING_SPEC_MIN_REPLICA_COUNT]
        [--clear-dense-scann
          --dense-scann-feature-norm-type=DENSE_SCANN_FEATURE_NORM_TYPE]
        [--filter-fields=[FILTER_FIELDS,...]
          | --add-filter-fields=[ADD_FILTER_FIELDS,...] --clear-filter-fields
          | --remove-filter-fields=[REMOVE_FILTER_FIELDS,...]]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS]
        [--store-fields=[STORE_FIELDS,...]
          | --add-store-fields=[ADD_STORE_FIELDS,...] --clear-store-fields
          | --remove-store-fields=[REMOVE_STORE_FIELDS,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an index.

EXAMPLES
    To update the display name and description of index INDEX_ID in collection
    COLLECTION_ID, project PROJECT_ID and location us-central1, run:

        $ gcloud vector-search collections indexes update INDEX_ID \
            --collection=COLLECTION_ID --location=us-central1 \
            --display-name='My Updated Index' \
            --description='My updated index description' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Index resource - Identifier. name of resource The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument index on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INDEX
          ID of the index or fully qualified identifier for the index.

          To set the index attribute:
          + provide the argument index on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --collection=COLLECTION
          The collection id of the index resource.

          To set the collection attribute:
          + provide the argument index on the command line with a fully
            specified name;
          + provide the argument --collection on the command line.

       --location=LOCATION
          The location id of the index resource.

          To set the location attribute:
          + provide the argument index on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        User-specified description of the index

     --display-name=DISPLAY_NAME
        User-specified display name of the index

     --distance-metric=DISTANCE_METRIC
        Distance metric used for indexing. If not specified, will default to
        DOT_PRODUCT. DISTANCE_METRIC must be one of:

         cosine-distance
            Cosine distance metric.
         dot-product
            Dot product distance metric.

     --index-field=INDEX_FIELD
        The collection schema field to index.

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

     Arguments for the infra type.

     Represents dedicated infrastructure for the index.

     --clear-dedicated-infrastructure
        Set googleCloudVectorsearchV1Index.dedicatedInfrastructure back to
        default value.

     Arguments for the mode.

     --dedicated-infrastructure-mode=DEDICATED_INFRASTRUCTURE_MODE
        Mode of the dedicated infrastructure. DEDICATED_INFRASTRUCTURE_MODE
        must be one of:

         performance-optimized
            This is Performance optimized on E2 or equivalent family.
         storage-optimized
            This is storage optimized variation.

     Specification for autoscaling.

     --dedicated-infrastructure-autoscaling-spec-max-replica-count=DEDICATED_INFRASTRUCTURE_AUTOSCALING_SPEC_MAX_REPLICA_COUNT
        The maximum number of replicas. Must be >= min_replica_count and <=
        1000. For the v1beta version, if not set or set to 0, defaults to the
        greater of min_replica_count and 5. For all other versions, if not set
        or set to 0, defaults to the greater of min_replica_count and 2.

     --dedicated-infrastructure-autoscaling-spec-min-replica-count=DEDICATED_INFRASTRUCTURE_AUTOSCALING_SPEC_MIN_REPLICA_COUNT
        The minimum number of replicas. If not set or set to 0, defaults to 2.
        Must be >= 1 and <= 1000.

     Arguments for the index type.

     Dense ScaNN index configuration.

     --clear-dense-scann
        Set googleCloudVectorsearchV1Index.denseScann back to default value.

     --dense-scann-feature-norm-type=DENSE_SCANN_FEATURE_NORM_TYPE
        Feature norm type. DENSE_SCANN_FEATURE_NORM_TYPE must be one of:

         none
            No norm applied.
         unit-l2-norm
            Unit L2 norm.

     Update filter_fields.

     At most one of these can be specified:

       --filter-fields=[FILTER_FIELDS,...]
          Set filter_fields to new value.

       Or at least one of these can be specified:

         --add-filter-fields=[ADD_FILTER_FIELDS,...]
            Add new value to filter_fields list.

         At most one of these can be specified:

           --clear-filter-fields
              Clear filter_fields value and set to empty list.

           --remove-filter-fields=[REMOVE_FILTER_FIELDS,...]
              Remove existing value from filter_fields list.

     Update labels.

     At most one of these can be specified:

       --labels=[LABELS,...]
          Set labels to new value. Labels as key value pairs.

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
            Update labels value or add key value pair. Labels as key value
            pairs.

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

     Update store_fields.

     At most one of these can be specified:

       --store-fields=[STORE_FIELDS,...]
          Set store_fields to new value.

       Or at least one of these can be specified:

         --add-store-fields=[ADD_STORE_FIELDS,...]
            Add new value to store_fields list.

         At most one of these can be specified:

           --clear-store-fields
              Clear store_fields value and set to empty list.

           --remove-store-fields=[REMOVE_STORE_FIELDS,...]
              Remove existing value from store_fields list.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the vectorsearch/v1 API. The full documentation for this
    API can be found at:
    https://docs.cloud.google.com/vertex-ai/docs/vector-search-2/overview

NOTES
    This variant is also available:

        $ gcloud beta vector-search collections indexes update
```

### gcloud beta vector-search collections indexes create

```text
NAME
    gcloud beta vector-search collections indexes create - create an index

SYNOPSIS
    gcloud beta vector-search collections indexes create
        (INDEX : --collection=COLLECTION --location=LOCATION)
        --index-field=INDEX_FIELD [--async]
        [--dense-scann-feature-norm-type=DENSE_SCANN_FEATURE_NORM_TYPE]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--distance-metric=DISTANCE_METRIC]
        [--filter-fields=[FILTER_FIELDS,...]] [--labels=[LABELS,...]]
        [--request-id=REQUEST_ID] [--store-fields=[STORE_FIELDS,...]]
        [--dedicated-infrastructure-mode=DEDICATED_INFRASTRUCTURE_MODE
          --dedicated-infrastructure-autoscaling-spec-max-replica-count=DEDICATED_INFRASTRUCTURE_AUTOSCALING_SPEC_MAX_REPLICA_COUNT --dedicated-infrastructure-autoscaling-spec-min-replica-count=DEDICATED_INFRASTRUCTURE_AUTOSCALING_SPEC_MIN_REPLICA_COUNT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta vector-search collections indexes delete

```text
NAME
    gcloud beta vector-search collections indexes delete - delete an index

SYNOPSIS
    gcloud beta vector-search collections indexes delete
        (INDEX : --collection=COLLECTION --location=LOCATION) [--async]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta vector-search collections indexes describe

```text
NAME
    gcloud beta vector-search collections indexes describe - describe an index

SYNOPSIS
    gcloud beta vector-search collections indexes describe
        (INDEX : --collection=COLLECTION --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta vector-search collections indexes list

```text
NAME
    gcloud beta vector-search collections indexes list - list indexes

SYNOPSIS
    gcloud beta vector-search collections indexes list
        (--collection=COLLECTION : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta vector-search collections indexes update

```text
NAME
    gcloud beta vector-search collections indexes update - update an index

SYNOPSIS
    gcloud beta vector-search collections indexes update
        (INDEX : --collection=COLLECTION --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--distance-metric=DISTANCE_METRIC] [--index-field=INDEX_FIELD]
        [--request-id=REQUEST_ID]
        [--clear-dedicated-infrastructure
          --dedicated-infrastructure-mode=DEDICATED_INFRASTRUCTURE_MODE
          --dedicated-infrastructure-autoscaling-spec-max-replica-count=DEDICATED_INFRASTRUCTURE_AUTOSCALING_SPEC_MAX_REPLICA_COUNT --dedicated-infrastructure-autoscaling-spec-min-replica-count=DEDICATED_INFRASTRUCTURE_AUTOSCALING_SPEC_MIN_REPLICA_COUNT]
        [--clear-dense-scann
          --dense-scann-feature-norm-type=DENSE_SCANN_FEATURE_NORM_TYPE]
        [--filter-fields=[FILTER_FIELDS,...]
          | --add-filter-fields=[ADD_FILTER_FIELDS,...] --clear-filter-fields
          | --remove-filter-fields=[REMOVE_FILTER_FIELDS,...]]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS]
        [--store-fields=[STORE_FIELDS,...]
          | --add-store-fields=[ADD_STORE_FIELDS,...] --clear-store-fields
          | --remove-store-fields=[REMOVE_STORE_FIELDS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud vector-search collections indexes create` | `INDEX` | POSITIONAL ARGUMENTS | ID of the index or fully qualified identifier for the index. |
| `gcloud vector-search collections indexes create` | `--collection=COLLECTION` | POSITIONAL ARGUMENTS | The collection id of the index resource. |
| `gcloud vector-search collections indexes create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the index resource. |
| `gcloud vector-search collections indexes create` | `--index-field=INDEX_FIELD` | REQUIRED FLAGS | The collection schema field to index. |
| `gcloud vector-search collections indexes create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vector-search collections indexes create` | `--dense-scann-feature-norm-type=DENSE_SCANN_FEATURE_NORM_TYPE` | OPTIONAL FLAGS | Feature norm type. |
| `gcloud vector-search collections indexes create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | User-specified description of the index |
| `gcloud vector-search collections indexes create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | User-specified display name of the index |
| `gcloud vector-search collections indexes create` | `--distance-metric=DISTANCE_METRIC` | OPTIONAL FLAGS | Distance metric used for indexing. |
| `gcloud vector-search collections indexes create` | `--filter-fields=[FILTER_FIELDS,...]` | OPTIONAL FLAGS | The fields to push into the index to enable fast ANN inline filtering. |
| `gcloud vector-search collections indexes create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Labels as key value pairs. |
| `gcloud vector-search collections indexes create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional request ID to identify requests. |
| `gcloud vector-search collections indexes create` | `--store-fields=[STORE_FIELDS,...]` | OPTIONAL FLAGS | The fields to push into the index to enable inline data retrieval. |
| `gcloud vector-search collections indexes create` | `--dedicated-infrastructure-mode=DEDICATED_INFRASTRUCTURE_MODE` | OPTIONAL FLAGS | Mode of the dedicated infrastructure. |
| `gcloud vector-search collections indexes create` | `--dedicated-infrastructure-autoscaling-spec-max-replica-count=DEDICATED_INFRASTRUCTURE_AUTOSCALING_SPEC_MAX_REPLICA_COUNT` | OPTIONAL FLAGS | The maximum number of replicas. |
| `gcloud vector-search collections indexes create` | `--dedicated-infrastructure-autoscaling-spec-min-replica-count=DEDICATED_INFRASTRUCTURE_AUTOSCALING_SPEC_MIN_REPLICA_COUNT` | OPTIONAL FLAGS | The minimum number of replicas. |
| `gcloud vector-search collections indexes delete` | `INDEX` | POSITIONAL ARGUMENTS | ID of the index or fully qualified identifier for the index. |
| `gcloud vector-search collections indexes delete` | `--collection=COLLECTION` | POSITIONAL ARGUMENTS | The collection id of the index resource. |
| `gcloud vector-search collections indexes delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the index resource. |
| `gcloud vector-search collections indexes delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vector-search collections indexes delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud vector-search collections indexes describe` | `INDEX` | POSITIONAL ARGUMENTS | ID of the index or fully qualified identifier for the index. |
| `gcloud vector-search collections indexes describe` | `--collection=COLLECTION` | POSITIONAL ARGUMENTS | The collection id of the index resource. |
| `gcloud vector-search collections indexes describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the index resource. |
| `gcloud vector-search collections indexes list` | `--collection=COLLECTION` | REQUIRED FLAGS | ID of the collection or fully qualified identifier for the collection. |
| `gcloud vector-search collections indexes list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the collection resource. |
| `gcloud vector-search collections indexes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud vector-search collections indexes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud vector-search collections indexes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud vector-search collections indexes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud vector-search collections indexes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud vector-search collections indexes update` | `INDEX` | POSITIONAL ARGUMENTS | ID of the index or fully qualified identifier for the index. |
| `gcloud vector-search collections indexes update` | `--collection=COLLECTION` | POSITIONAL ARGUMENTS | The collection id of the index resource. |
| `gcloud vector-search collections indexes update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the index resource. |
| `gcloud vector-search collections indexes update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vector-search collections indexes update` | `--description=DESCRIPTION` | FLAGS | User-specified description of the index |
| `gcloud vector-search collections indexes update` | `--display-name=DISPLAY_NAME` | FLAGS | User-specified display name of the index |
| `gcloud vector-search collections indexes update` | `--distance-metric=DISTANCE_METRIC` | FLAGS | Distance metric used for indexing. |
| `gcloud vector-search collections indexes update` | `--index-field=INDEX_FIELD` | FLAGS | The collection schema field to index. |
| `gcloud vector-search collections indexes update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud vector-search collections indexes update` | `--clear-dedicated-infrastructure` | FLAGS | Set googleCloudVectorsearchV1Index.dedicatedInfrastructure back to default value. |
| `gcloud vector-search collections indexes update` | `--dedicated-infrastructure-mode=DEDICATED_INFRASTRUCTURE_MODE` | FLAGS | Mode of the dedicated infrastructure. |
| `gcloud vector-search collections indexes update` | `--dedicated-infrastructure-autoscaling-spec-max-replica-count=DEDICATED_INFRASTRUCTURE_AUTOSCALING_SPEC_MAX_REPLICA_COUNT` | FLAGS | The maximum number of replicas. |
| `gcloud vector-search collections indexes update` | `--dedicated-infrastructure-autoscaling-spec-min-replica-count=DEDICATED_INFRASTRUCTURE_AUTOSCALING_SPEC_MIN_REPLICA_COUNT` | FLAGS | The minimum number of replicas. |
| `gcloud vector-search collections indexes update` | `--clear-dense-scann` | FLAGS | Set googleCloudVectorsearchV1Index.denseScann back to default value. |
| `gcloud vector-search collections indexes update` | `--dense-scann-feature-norm-type=DENSE_SCANN_FEATURE_NORM_TYPE` | FLAGS | Feature norm type. |
| `gcloud vector-search collections indexes update` | `--filter-fields=[FILTER_FIELDS,...]` | FLAGS | Set filter\_fields to new value. |
| `gcloud vector-search collections indexes update` | `--add-filter-fields=[ADD_FILTER_FIELDS,...]` | FLAGS | Add new value to filter\_fields list. |
| `gcloud vector-search collections indexes update` | `--clear-filter-fields` | FLAGS | Clear filter\_fields value and set to empty list. |
| `gcloud vector-search collections indexes update` | `--remove-filter-fields=[REMOVE_FILTER_FIELDS,...]` | FLAGS | Remove existing value from filter\_fields list. |
| `gcloud vector-search collections indexes update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud vector-search collections indexes update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud vector-search collections indexes update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud vector-search collections indexes update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |
| `gcloud vector-search collections indexes update` | `--store-fields=[STORE_FIELDS,...]` | FLAGS | Set store\_fields to new value. |
| `gcloud vector-search collections indexes update` | `--add-store-fields=[ADD_STORE_FIELDS,...]` | FLAGS | Add new value to store\_fields list. |
| `gcloud vector-search collections indexes update` | `--clear-store-fields` | FLAGS | Clear store\_fields value and set to empty list. |
| `gcloud vector-search collections indexes update` | `--remove-store-fields=[REMOVE_STORE_FIELDS,...]` | FLAGS | Remove existing value from store\_fields list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`COLLECTION_ID`, `INDEX_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/vector-search/collections/indexes (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
