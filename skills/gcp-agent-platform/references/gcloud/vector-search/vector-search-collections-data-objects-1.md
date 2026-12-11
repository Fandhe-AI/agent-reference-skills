---
source: https://docs.cloud.google.com/sdk/gcloud/reference/vector-search/collections/data-objects
---

# gcloud vector-search collections data-objects (part 1/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud vector-search collections data-objects aggregate

Adapted (not in the official docs): in this help text, the `aggregate` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vector-search collections data-objects aggregate - aggregate data
        objects

SYNOPSIS
    gcloud vector-search collections data-objects aggregate
        --aggregation-method=AGGREGATION_METHOD --collection=COLLECTION
        --location=LOCATION [--json-filter=JSON_FILTER] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Aggregate data objects.

EXAMPLES
    To aggregate data objects from collection my-collection in location
    us-central1 in project PROJECT_ID with aggregation method COUNT, run:

        $ gcloud vector-search collections data-objects aggregate \
            --collection=my-collection --location=us-central1 \
            --aggregation-method=count --project=PROJECT_ID

REQUIRED FLAGS
     --aggregation-method=AGGREGATION_METHOD
        The aggregation method to apply to the query. AGGREGATION_METHOD must
        be (only one value is supported):

         count
            Count the number of data objects that match the filter.

     --collection=COLLECTION
        The collection to aggregate data objects from.

     --location=LOCATION
        Location of the collection.

OPTIONAL FLAGS
     --json-filter=JSON_FILTER
        A filter expression in JSON format to apply to the aggregate, e.g.
        '{"genre": {"$eq": "sci-fi"}}'.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta vector-search collections data-objects aggregate
```

### gcloud vector-search collections data-objects batch-create

Adapted (not in the official docs): in this help text, the `batch-create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`COLLECTION_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the line breaks and indentation that `gcloud help` puts inside JSON strings of single-quoted values are written as one space (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vector-search collections data-objects batch-create - create a batch
        of data objects

SYNOPSIS
    gcloud vector-search collections data-objects batch-create
        --requests=[dataObject=DATAOBJECT],
          [dataObjectId=DATAOBJECTID],[parent=PARENT]
        (--collection=COLLECTION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a batch of data objects.

EXAMPLES
    To create a batch of data objects in collection COLLECTION_ID, project
    PROJECT_ID and location us-central1, run:

        $ gcloud vector-search collections data-objects batch-create \
            --collection=COLLECTION_ID --location=us-central1 \
            --requests='[{"parent":"projects/PROJECT_ID/locations/us-central1/collections/COLLECTION_ID","dataObjectId":"my-do-b1","dataObject":{"data":{"title":"Batched Movie 1"},"vectors":{"plot_embedding":{"dense":{"values":[0.1,0.8,0.3]}}}}},
         {"parent":"projects/PROJECT_ID/locations/us-central1/collections/COLLECTION_ID","dataObjectId":"my-do-b2","dataObject":{"data":{"title":"Batched Movie 2"},"vectors":{"plot_embedding":{"dense":{"values":[0.4,0.5,0.6]}}}}}]' --project=PROJECT_ID

REQUIRED FLAGS
     --requests=[dataObject=DATAOBJECT],[dataObjectId=DATAOBJECTID],[parent=PARENT]
        Required, The request message specifying the resources to create. A
        maximum of 1000 DataObjects can be created in a batch.

         dataObject
            The DataObject to create.

             data
                The data of the dataObject.

             etag
                The etag of the dataObject.

             name
                Identifier. The fully qualified resource name of the
                dataObject.

                Format:
                projects/{project}/locations/{location}/collections/{collection}/dataObjects/{data_object_id}
                The data_object_id must be 1-63 characters long, and comply
                with RFC1035 (https://www.ietf.org/rfc/rfc1035.txt).

             vectors
                The vectors of the dataObject.

                 KEY
                    Sets KEY value.

                 VALUE
                    Sets VALUE value.

                     dense
                        A dense vector.

                         values
                            The values of the vector.

                     sparse
                        A sparse vector.

                         indices
                            The corresponding indices for the values.

                         values
                            The values of the vector.

         dataObjectId
            The id of the dataObject to create. The id must be 1-63 characters
            long, and comply with RFC1035
            (https://www.ietf.org/rfc/rfc1035.txt). Specifically, it must be
            1-63 characters long and match the regular expression
            [a-z](?:[-a-z0-9]{0,61}[a-z0-9])?.

         parent
            The resource name of the Collection to create the DataObject in.
            Format:
            projects/{project}/locations/{location}/collections/{collection}.

        Shorthand Example:

            --requests=dataObject={data={...},etag=string,name=string,vectors={string={dense={values=[float]},sparse={indices=[int],values=[float]}}}},dataObjectId=string,parent=string --requests=dataObject={data={...},etag=string,name=string,vectors={string={dense={values=[float]},sparse={indices=[int],values=[float]}}}},dataObjectId=string,parent=string

        JSON Example:

            --requests='[{"dataObject": {"data": {...}, "etag": "string", "name": "string", "vectors": {"string": {"dense": {"values": [float]}, "sparse": {"indices": [int], "values": [float]}}}}, "dataObjectId": "string", "parent": "string"}]'

        File Example:

            --requests=path_to_file.(yaml|json)

     Collection resource - The resource name of the Collection to create the
     DataObjects in. Format:
     projects/{project}/locations/{location}/collections/{collection}. The
     parent field in the CreateDataObjectRequest messages must match this
     field. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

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

        $ gcloud beta vector-search collections data-objects batch-create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud vector-search collections data-objects batch-create \
    --collection=COLLECTION_ID \
    --location=us-central1 \
    --requests='[{"parent":"projects/PROJECT_ID/locations/us-central1/collections/COLLECTION_ID","dataObjectId":"my-do-b1","dataObject":{"data":{"title":"Batched Movie 1"},"vectors":{"plot_embedding":{"dense":{"values":[0.1,0.8,0.3]}}}}}, {"parent":"projects/PROJECT_ID/locations/us-central1/collections/COLLECTION_ID","dataObjectId":"my-do-b2","dataObject":{"data":{"title":"Batched Movie 2"},"vectors":{"plot_embedding":{"dense":{"values":[0.4,0.5,0.6]}}}}}]' \
    --project=PROJECT_ID
```

### gcloud vector-search collections data-objects batch-delete

Adapted (not in the official docs): in this help text, the `batch-delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`COLLECTION_ID`, `DATA_OBJECT_ID_1`, `DATA_OBJECT_ID_2`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vector-search collections data-objects batch-delete - delete a batch
        of data objects

SYNOPSIS
    gcloud vector-search collections data-objects batch-delete
        --requests=[etag=ETAG],[name=NAME]
        (--collection=COLLECTION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a batch of data objects.

EXAMPLES
    To delete a batch of data objects in collection COLLECTION_ID, project
    PROJECT_ID and location us-central1, run:

        $ gcloud vector-search collections data-objects batch-delete \
            --collection=COLLECTION_ID --location=us-central1 \
            --requests='[{"name":"projects/PROJECT_ID/locations/us-central1/collections/COLLECTION_ID/dataObjects/DATA_OBJECT_ID_1"},{"name":"projects/PROJECT_ID/locations/us-central1/collections/COLLECTION_ID/dataObjects/DATA_OBJECT_ID_2"}]' --project=PROJECT_ID

REQUIRED FLAGS
     --requests=[etag=ETAG],[name=NAME]
        Required, The request message specifying the resources to delete. A
        maximum of 1000 DataObjects can be deleted in a batch.

         etag
            The current etag of the DataObject. If an etag is provided and does
            not match the current etag of the DataObject, deletion will be
            blocked and an ABORTED error will be returned.

         name
            The name of the DataObject resource to be deleted. Format:
            projects/{project}/locations/{location}/collections/{collection}/dataObjects/{dataObject}.

        Shorthand Example:

            --requests=etag=string,name=string --requests=etag=string,name=string

        JSON Example:

            --requests='[{"etag": "string", "name": "string"}]'

        File Example:

            --requests=path_to_file.(yaml|json)

     Collection resource - The resource name of the Collection to delete the
     DataObjects in. Format:
     projects/{project}/locations/{location}/collections/{collection}. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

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

        $ gcloud beta vector-search collections data-objects batch-delete
```

### gcloud vector-search collections data-objects batch-search

```text
NAME
    gcloud vector-search collections data-objects batch-search - batch search
        data objects from a Vector Search collection

SYNOPSIS
    gcloud vector-search collections data-objects batch-search
        --collection=COLLECTION --location=LOCATION
        --searches-from-file=SEARCHES_FROM_FILE
        [[--rrf-weights=[WEIGHT,...]
          : --combine-output-data-fields=[DATA_OUTPUT_FIELD,...]
          --combine-output-metadata-fields=[METADATA_OUTPUT_FIELD,...]
          --combine-output-vector-fields=[VECTOR_OUTPUT_FIELD,...]
          --combine-top-k=COMBINE_TOP_K]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Batch search data objects from a Vector Search collection. Searches can be
    specified in a JSON file via --searches-from-file.

EXAMPLES
    To batch search data objects from collection my-collection in location
    us-central1 using searches defined in searches.json, run:

        $ gcloud vector-search collections data-objects batch-search \
            --collection=my-collection --location=us-central1 \
            --searches-from-file=searches.json

    Example searches.json:

        [
          {
            "semanticSearch": {
              "searchText": "sci-fi movie",
              "searchField": "vector1",
              "topK": 10
            }
          },
          {
            "vectorSearch": {
              "searchField": "vector2",
              "topK": 5,
              "vector": { "values": [0.1, 0.2, 0.3] }
            }
          }
        ]

    To request an optional query-time target recall for a search, include
    denseScannParams.targetRecall (a value in [0, 1]) inside that search's
    searchHint.indexHint in the JSON file:

        [
          {
            "vectorSearch": {
              "searchField": "plot_embedding",
              "vector": { "values": [0.1, 0.2, 0.3] },
              "topK": 10,
              "searchHint": {
                "indexHint": {
                  "name": "projects/my-project/locations/us-central1/collections/my-collection/indexes/my-index",
                  "denseScannParams": { "targetRecall": 0.95 }
                }
              }
            }
          }
        ]

REQUIRED FLAGS
     --collection=COLLECTION
        The collection to batch search data objects from.

     --location=LOCATION
        Location of the collection.

     --searches-from-file=SEARCHES_FROM_FILE
        Path to a JSON file containing a list of searches. Each element in list
        should be a JSON object representing a Search message, e.g.,
        {"semanticSearch": {"searchText": "...", "searchField": "..."}}. Keys
        must be camelCase as in API definition. Example file content:

            [
              {
                "vectorSearch": {
                  "vector": {
                    "values": [
                      1,
                      2,
                      3,
                      4
                    ]
                  },
                  "searchField": "genre_embedding",
                  "topK": 10,
                  "outputFields": {
                    "dataFields": [
                      "director",
                      "genre",
                      "title",
                      "year"
                    ]
                  }
                }
              },
              {
                "semanticSearch": {
                  "searchText": "sci-fi movie",
                  "searchField": "plot_embedding",
                  "taskType": "SEMANTIC_SIMILARITY",
                  "topK": 10
                }
              },
              {
                "textSearch": {
                  "searchText": "movie 1",
                  "dataFieldNames": ["title"],
                  "topK": 10
                }
              }
            ]

OPTIONAL FLAGS
     Combine Results Options

     Ranker

     This must be specified.

       RRF Ranker

       --rrf-weights=[WEIGHT,...]
          RRF weights for combining results.

     --combine-output-data-fields=[DATA_OUTPUT_FIELD,...]
        List of data fields to include in combined output.

     --combine-output-metadata-fields=[METADATA_OUTPUT_FIELD,...]
        List of metadata fields to include in combined output.

     --combine-output-vector-fields=[VECTOR_OUTPUT_FIELD,...]
        List of vector fields to include in combined output.

     --combine-top-k=COMBINE_TOP_K
        Top K results to return when combining results.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta vector-search collections data-objects batch-search
```

### gcloud vector-search collections data-objects batch-update

Adapted (not in the official docs): in this help text, the `batch-update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`COLLECTION_ID`, `DATA_OBJECT_ID_1`, `DATA_OBJECT_ID_2`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the line breaks and indentation that `gcloud help` puts inside JSON strings of single-quoted values are written as one space (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vector-search collections data-objects batch-update - update a batch
        of data objects

SYNOPSIS
    gcloud vector-search collections data-objects batch-update
        --requests=[dataObject=DATAOBJECT],[updateMask=UPDATEMASK]
        (--collection=COLLECTION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a batch of data objects.

EXAMPLES
    To update a batch of data objects in collection COLLECTION_ID, project
    PROJECT_ID and location us-central1, run:

        $ gcloud vector-search collections data-objects batch-update \
            --collection=COLLECTION_ID --location=us-central1 \
            --requests='[{"dataObject":{"name":"projects/PROJECT_ID/locations/us-central1/collections/COLLECTION_ID/dataObjects/DATA_OBJECT_ID_1","data":{"genre":"Thriller"}},"updateMask":"data.genre"},{"dataObject":{"name":"projects/PROJECT_ID/locations/us-central1/collections/COLLECTION_ID/dataObjects/DATA_OBJECT_ID_2","data":{"director":"Different Director"}},"updateMask":"data.director"}]' --project=PROJECT_ID

REQUIRED FLAGS
     --requests=[dataObject=DATAOBJECT],[updateMask=UPDATEMASK]
        Required, The request message specifying the resources to update. A
        maximum of 1000 DataObjects can be updated in a batch.

         dataObject
            The DataObject which replaces the resource on the server.

             data
                The data of the dataObject.

             etag
                The etag of the dataObject.

             name
                Identifier. The fully qualified resource name of the
                dataObject.

                Format:
                projects/{project}/locations/{location}/collections/{collection}/dataObjects/{data_object_id}
                The data_object_id must be 1-63 characters long, and comply
                with RFC1035 (https://www.ietf.org/rfc/rfc1035.txt).

             vectors
                The vectors of the dataObject.

                 KEY
                    Sets KEY value.

                 VALUE
                    Sets VALUE value.

                     dense
                        A dense vector.

                         values
                            The values of the vector.

                     sparse
                        A sparse vector.

                         indices
                            The corresponding indices for the values.

                         values
                            The values of the vector.

         updateMask
            The update mask applies to the resource. See
            [google.protobuf.FieldMask][google.protobuf.FieldMask].

        Shorthand Example:

            --requests=dataObject={data={...},etag=string,name=string,vectors={string={dense={values=[float]},sparse={indices=[int],values=[float]}}}},updateMask=string --requests=dataObject={data={...},etag=string,name=string,vectors={string={dense={values=[float]},sparse={indices=[int],values=[float]}}}},updateMask=string

        JSON Example:

            --requests='[{"dataObject": {"data": {...}, "etag": "string", "name": "string", "vectors": {"string": {"dense": {"values": [float]}, "sparse": {"indices": [int], "values": [float]}}}}, "updateMask": "string"}]'

        File Example:

            --requests=path_to_file.(yaml|json)

     Collection resource - The resource name of the Collection to update the
     DataObjects in. Format:
     projects/{project}/locations/{location}/collections/{collection}. The
     parent field in the UpdateDataObjectRequest messages must match this
     field. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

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

        $ gcloud beta vector-search collections data-objects batch-update
```

### gcloud vector-search collections data-objects create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`COLLECTION_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the line breaks and indentation that `gcloud help` puts inside JSON strings of single-quoted values are written as one space (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vector-search collections data-objects create - create a data object

SYNOPSIS
    gcloud vector-search collections data-objects create
        (DATA_OBJECT : --collection=COLLECTION --location=LOCATION)
        [--data=DATA] [--etag=ETAG] [--vectors=[VECTORS,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a data object.

EXAMPLES
    To create a data object my-do-1 in collection COLLECTION_ID, project
    PROJECT_ID and location us-central1, run:

        $ gcloud vector-search collections data-objects create my-do-1 \
            --collection=COLLECTION_ID --location=us-central1 \
            --data='{"director":"Frank Darabont","genre":"Drama","title":"The Shawshank Redemption","year":1994}' \
            --vectors='{"genre_embedding":{"dense":{"values":[0.4,0.5,0.6,0.7]}},"plot_embedding":{"dense":{"values":[0.1,0.2,0.3]}},"sparse_embedding":{"sparse":{"indices":[1,5,10],"values":[0.1,0.5,0.21]}}}' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DataObject resource - Identifier. The fully qualified resource name of the
     dataObject.

     Format:
     projects/{project}/locations/{location}/collections/{collection}/dataObjects/{data_object_id}
     The data_object_id must be 1-63 characters long, and comply with RFC1035
     (https://www.ietf.org/rfc/rfc1035.txt). The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument data_object on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATA_OBJECT
          ID of the dataObject or fully qualified identifier for the
          dataObject.

          To set the data_object attribute:
          + provide the argument data_object on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --collection=COLLECTION
          The collection id of the dataObject resource.

          To set the collection attribute:
          + provide the argument data_object on the command line with a fully
            specified name;
          + provide the argument --collection on the command line.

       --location=LOCATION
          The location id of the dataObject resource.

          To set the location attribute:
          + provide the argument data_object on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --data=DATA
        The data of the dataObject.

     --etag=ETAG
        The etag of the dataObject.

     --vectors=[VECTORS,...]
        The vectors of the dataObject.

         KEY
            Sets KEY value.

         VALUE
            Sets VALUE value.

             dense
                A dense vector.

                 values
                    The values of the vector.

             sparse
                A sparse vector.

                 indices
                    The corresponding indices for the values.

                 values
                    The values of the vector.

        Shorthand Example:

            --vectors=string={dense={values=[float]},sparse={indices=[int],values=[float]}}

        JSON Example:

            --vectors='{"string": {"dense": {"values": [float]}, "sparse": {"indices": [int], "values": [float]}}}'

        File Example:

            --vectors=path_to_file.(yaml|json)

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

        $ gcloud beta vector-search collections data-objects create
```

### gcloud vector-search collections data-objects delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`COLLECTION_ID`, `DATA_OBJECT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vector-search collections data-objects delete - delete a data object

SYNOPSIS
    gcloud vector-search collections data-objects delete
        (DATA_OBJECT : --collection=COLLECTION --location=LOCATION)
        [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a data object.

EXAMPLES
    To delete a data object DATA_OBJECT_ID from collection COLLECTION_ID, project
    PROJECT_ID and location us-central1, run:

        $ gcloud vector-search collections data-objects delete DATA_OBJECT_ID \
            --collection=COLLECTION_ID --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DataObject resource - The name of the DataObject resource to be deleted.
     Format:
     projects/{project}/locations/{location}/collections/{collection}/dataObjects/{dataObject}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument data_object on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATA_OBJECT
          ID of the dataObject or fully qualified identifier for the
          dataObject.

          To set the data_object attribute:
          + provide the argument data_object on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --collection=COLLECTION
          The collection id of the dataObject resource.

          To set the collection attribute:
          + provide the argument data_object on the command line with a fully
            specified name;
          + provide the argument --collection on the command line.

       --location=LOCATION
          The location id of the dataObject resource.

          To set the location attribute:
          + provide the argument data_object on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --etag=ETAG
        The current etag of the DataObject. If an etag is provided and does not
        match the current etag of the DataObject, deletion will be blocked and
        an ABORTED error will be returned.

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

        $ gcloud beta vector-search collections data-objects delete
```

### gcloud vector-search collections data-objects describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`COLLECTION_ID`, `DATA_OBJECT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vector-search collections data-objects describe - describe a data
        object

SYNOPSIS
    gcloud vector-search collections data-objects describe
        (DATA_OBJECT : --collection=COLLECTION --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get details about a specific data object.

EXAMPLES
    To describe data object DATA_OBJECT_ID from collection COLLECTION_ID, project
    PROJECT_ID and location us-central1, run:

        $ gcloud vector-search collections data-objects describe DATA_OBJECT_ID \
            --collection=COLLECTION_ID --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DataObject resource - The name of the DataObject resource. Format:
     projects/{project}/locations/{location}/collections/{collection}/dataObjects/{dataObject}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument data_object on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATA_OBJECT
          ID of the dataObject or fully qualified identifier for the
          dataObject.

          To set the data_object attribute:
          + provide the argument data_object on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --collection=COLLECTION
          The collection id of the dataObject resource.

          To set the collection attribute:
          + provide the argument data_object on the command line with a fully
            specified name;
          + provide the argument --collection on the command line.

       --location=LOCATION
          The location id of the dataObject resource.

          To set the location attribute:
          + provide the argument data_object on the command line with a fully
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

        $ gcloud beta vector-search collections data-objects describe
```

### gcloud vector-search collections data-objects query

```text
NAME
    gcloud vector-search collections data-objects query - query data objects
        from a Vector Search collection

SYNOPSIS
    gcloud vector-search collections data-objects query --collection=COLLECTION
        --location=LOCATION [--json-filter=JSON_FILTER]
        [--output-data-fields=[DATA_OUTPUT_FIELD,...]
          --output-metadata-fields=[METADATA_OUTPUT_FIELD,...]
          --output-vector-fields=[VECTOR_OUTPUT_FIELD,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Query data objects from a Vector Search collection.

EXAMPLES
    To query data objects from collection my-collection in location us-central1
    with a filter, run:

        $ gcloud vector-search collections data-objects query \
            --collection=my-collection --location=us-central1 --limit=10 \
            --json-filter='{"some_field": {"$eq": "some_value"}}'

REQUIRED FLAGS
     --collection=COLLECTION
        The collection to query data objects from.

     --location=LOCATION
        Location of the collection.

FLAGS
     --json-filter=JSON_FILTER
        A filter expression in JSON format to apply to the query, e.g.
        '{"genre": {"$eq": "sci-fi"}}'.

     Output fields

     --output-data-fields=[DATA_OUTPUT_FIELD,...]
        List of data fields to include in the output. Use * to include all data
        fields.

     --output-metadata-fields=[METADATA_OUTPUT_FIELD,...]
        List of metadata fields to include in the output. Use * to include all
        metadata fields.

     --output-vector-fields=[VECTOR_OUTPUT_FIELD,...]
        List of vector fields to include in the output. Use * to include all
        vector fields.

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
    This variant is also available:

        $ gcloud beta vector-search collections data-objects query
```

### gcloud vector-search collections data-objects search

Adapted (not in the official docs): in this help text, the `search` example adds `--dense-scann-target-recall=TARGET_RECALL`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the `--dense-scann-target-recall` description marks `--dense-scann-search-leaves-pct` and `--dense-scann-initial-candidate-count` as beta only (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vector-search collections data-objects search - search data objects
        from a Vector Search collection

SYNOPSIS
    gcloud vector-search collections data-objects search
        --collection=COLLECTION --location=LOCATION
        (--semantic-search-field=SEMANTIC_SEARCH_FIELD
          --semantic-search-text=SEMANTIC_SEARCH_TEXT
          --semantic-task-type=SEMANTIC_TASK_TYPE
          | --text-search-data-fields=[DATA_FIELD_NAME,...]
          --text-search-text=TEXT_SEARCH_TEXT
          | [--vector-from-file=VECTOR_FROM_FILE
          --vector-search-field=VECTOR_SEARCH_FIELD
          : --distance-metric=DISTANCE_METRIC]) [--json-filter=JSON_FILTER]
        [--top-k=TOP_K]
        [--output-data-fields=[DATA_OUTPUT_FIELD,...]
          --output-metadata-fields=[METADATA_OUTPUT_FIELD,...]
          --output-vector-fields=[VECTOR_OUTPUT_FIELD,...]]
        [--use-knn
          | [--use-index=INDEX : --dense-scann-target-recall=TARGET_RECALL]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Search data objects from a Vector Search collection.

EXAMPLES
    To search data objects from collection my-collection in location
    us-central1 using text search and return 10 results, run:

        $ gcloud vector-search collections data-objects search \
            --collection=my-collection --location=us-central1 \
            --text-search-text="test" \
            --text-search-data-fields="text_field" --top-k=10

    To search data objects from collection my-collection in location
    us-central1 using semantic search and return 5 results, run:

        $ gcloud vector-search collections data-objects search \
            --collection=my-collection --location=us-central1 \
            --semantic-search-text="sci-fi" \
            --semantic-search-field="plot_embedding" \
            --semantic-task-type="retrieval-query" --top-k=5

    To search data objects from collection my-collection in location
    us-central1 using vector search with an index hint and return 7 results,
    run:

        $ gcloud vector-search collections data-objects search \
            --collection=my-collection --location=us-central1 \
            --vector-search-field="genre_embedding" \
            --vector-from-file="vector.json" --use-index="my-index" \
            --top-k=7 \
            --dense-scann-target-recall=TARGET_RECALL

    To search data objects from collection my-collection in location
    us-central1 using vector search with KNN for exact results, run:

        $ gcloud vector-search collections data-objects search \
            --collection=my-collection --location=us-central1 \
            --vector-search-field="genre_embedding" \
            --vector-from-file="vector.json" --use-knn --top-k=7

    To search data objects from collection my-collection in location
    us-central1 using vector search with an index hint and a target recall of
    0.95, run:

        $ gcloud vector-search collections data-objects search \
            --collection=my-collection --location=us-central1 \
            --vector-search-field="genre_embedding" \
            --vector-from-file="vector.json" --use-index="my-index" \
            --dense-scann-target-recall=0.95

REQUIRED FLAGS
     --collection=COLLECTION
        The collection to search data objects from.

     --location=LOCATION
        Location of the collection.

     Search type

     Exactly one of these must be specified:

       Semantic Search

       --semantic-search-field=SEMANTIC_SEARCH_FIELD
          The vector field to search.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --semantic-search-text=SEMANTIC_SEARCH_TEXT
          The query text for semantic search.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --semantic-task-type=SEMANTIC_TASK_TYPE
          The task type of the query embedding for semantic search.
          SEMANTIC_TASK_TYPE must be one of:

           classification
              Specifies that the given text will be classified.
           clustering
              Specifies that the embeddings will be used for clustering.
           code-retrieval-query
              Specifies that the embeddings will be used for code retrieval.
           fact-verification
              Specifies that the embeddings will be used for fact verification.
           question-answering
              Specifies that the embeddings will be used for question
              answering.
           retrieval-document
              Specifies the given text is a document from the corpus being
              searched.
           retrieval-query
              Specifies the given text is a query in a search/retrieval
              setting.
           semantic-similarity
              Specifies the given text will be used for STS.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Text Search

       --text-search-data-fields=[DATA_FIELD_NAME,...]
          The data field names to search.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --text-search-text=TEXT_SEARCH_TEXT
          The query text for text search.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Vector Search

       --vector-from-file=VECTOR_FROM_FILE
          Path to a JSON file containing dense or sparse vector to search with.

          + Example file content for dense vector:

              {
                "dense": {
                  "values": [
                    0.7,
                    0.6,
                    0.5,
                    0.4
                  ]
                }
              }

          + Example file content for sparse vector:

              {
                "sparse": {
                  "indices": [1, 5, 10],
                  "values": [0.1, 0.5, 0.21]
                }
              }

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --vector-search-field=VECTOR_SEARCH_FIELD
          The vector field to search.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --distance-metric=DISTANCE_METRIC
          The distance metric to use for the KNN search. If not specified,
          dot-product will be used as the default. DISTANCE_METRIC must be one
          of:

           cosine-distance
              Cosine distance metric.
           dot-product
              Dot product distance metric.

OPTIONAL FLAGS
     --json-filter=JSON_FILTER
        A filter expression in JSON format to apply to the search, e.g.
        '{"genre": {"$eq": "sci-fi"}}'.

     --top-k=TOP_K
        The number of nearest neighbors to return. Default is 10.

     Output fields

     --output-data-fields=[DATA_OUTPUT_FIELD,...]
        List of data fields to include in the output. Use * to include all data
        fields.

     --output-metadata-fields=[METADATA_OUTPUT_FIELD,...]
        List of metadata fields to include in the output. Use * to include all
        metadata fields.

     --output-vector-fields=[VECTOR_OUTPUT_FIELD,...]
        List of vector fields to include in the output. Use * to include all
        vector fields.

     Search Hint

     At most one of these can be specified:

       --use-knn
          If set to true, the search will use the system's default K-Nearest
          Neighbor (KNN) index engine. This flag is compatible only with
          Semantic Search and Vector Search.

       Or at least one of these can be specified:

         Use Index Options

         --use-index=INDEX
            Full resource name or ID of the index to use for the search. This
            flag is compatible only with Semantic Search and Vector Search.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         Dense ScaNN Tuning

         --dense-scann-target-recall=TARGET_RECALL
            Optional advanced tuning parameter: the query-time target recall
            for dense ScaNN search, a value in [0, 1]. Cannot be combined with
            --dense-scann-search-leaves-pct (beta only) or
            --dense-scann-initial-candidate-count (beta only).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta vector-search collections data-objects search
```

### gcloud vector-search collections data-objects update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`COLLECTION_ID`, `DATA_OBJECT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vector-search collections data-objects update - update a data object

SYNOPSIS
    gcloud vector-search collections data-objects update
        (DATA_OBJECT : --collection=COLLECTION --location=LOCATION)
        [--data=DATA] [--etag=ETAG]
        [--vectors=[VECTORS,...]
          | --update-vectors=[UPDATE_VECTORS,...] --clear-vectors
          | --remove-vectors=REMOVE_VECTORS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a data object.

EXAMPLES
    To update data for data object DATA_OBJECT_ID in collection COLLECTION_ID, project
    PROJECT_ID and location us-central1, run:

        $ gcloud vector-search collections data-objects update DATA_OBJECT_ID \
            --collection=COLLECTION_ID --location=us-central1 \
            --data='{"year":1995}' --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DataObject resource - Identifier. The fully qualified resource name of the
     dataObject.

     Format:
     projects/{project}/locations/{location}/collections/{collection}/dataObjects/{data_object_id}
     The data_object_id must be 1-63 characters long, and comply with RFC1035
     (https://www.ietf.org/rfc/rfc1035.txt). The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument data_object on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATA_OBJECT
          ID of the dataObject or fully qualified identifier for the
          dataObject.

          To set the data_object attribute:
          + provide the argument data_object on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --collection=COLLECTION
          The collection id of the dataObject resource.

          To set the collection attribute:
          + provide the argument data_object on the command line with a fully
            specified name;
          + provide the argument --collection on the command line.

       --location=LOCATION
          The location id of the dataObject resource.

          To set the location attribute:
          + provide the argument data_object on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --data=DATA
        The data of the dataObject.

     --etag=ETAG
        The etag of the dataObject.

     Update vectors.

     At most one of these can be specified:

       --vectors=[VECTORS,...]
          Set vectors to new value. The vectors of the dataObject.

           KEY
              Sets KEY value.

           VALUE
              Sets VALUE value.

               dense
                  A dense vector.

                   values
                      The values of the vector.

               sparse
                  A sparse vector.

                   indices
                      The corresponding indices for the values.

                   values
                      The values of the vector.

          Shorthand Example:

              --vectors=string={dense={values=[float]},sparse={indices=[int],values=[float]}}

          JSON Example:

              --vectors='{"string": {"dense": {"values": [float]}, "sparse": {"indices": [int], "values": [float]}}}'

          File Example:

              --vectors=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-vectors=[UPDATE_VECTORS,...]
            Update vectors value or add key value pair. The vectors of the
            dataObject.

             KEY
                Sets KEY value.

             VALUE
                Sets VALUE value.

                 dense
                    A dense vector.

                     values
                        The values of the vector.

                 sparse
                    A sparse vector.

                     indices
                        The corresponding indices for the values.

                     values
                        The values of the vector.

            Shorthand Example:

                --update-vectors=string={dense={values=[float]},sparse={indices=[int],values=[float]}}

            JSON Example:

                --update-vectors='{"string": {"dense": {"values": [float]}, "sparse": {"indices": [int], "values": [float]}}}'

            File Example:

                --update-vectors=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-vectors
              Clear vectors value and set to empty map.

           --remove-vectors=REMOVE_VECTORS
              Remove existing value from map vectors. Sets remove_vectors
              value.

              Shorthand Example:

                  --remove-vectors=string,string

              JSON Example:

                  --remove-vectors=["string"]

              File Example:

                  --remove-vectors=path_to_file.(yaml|json)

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

        $ gcloud beta vector-search collections data-objects update
```

### gcloud beta vector-search collections data-objects aggregate

```text
NAME
    gcloud beta vector-search collections data-objects aggregate - aggregate
        data objects

SYNOPSIS
    gcloud beta vector-search collections data-objects aggregate
        --aggregation-method=AGGREGATION_METHOD --collection=COLLECTION
        --location=LOCATION [--json-filter=JSON_FILTER] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta vector-search collections data-objects batch-create

```text
NAME
    gcloud beta vector-search collections data-objects batch-create - create a
        batch of data objects

SYNOPSIS
    gcloud beta vector-search collections data-objects batch-create
        --requests=[dataObject=DATAOBJECT],
          [dataObjectId=DATAOBJECTID],[parent=PARENT]
        (--collection=COLLECTION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta vector-search collections data-objects batch-delete

```text
NAME
    gcloud beta vector-search collections data-objects batch-delete - delete a
        batch of data objects

SYNOPSIS
    gcloud beta vector-search collections data-objects batch-delete
        --requests=[etag=ETAG],[name=NAME]
        (--collection=COLLECTION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud vector-search collections data-objects aggregate` | `--aggregation-method=AGGREGATION_METHOD` | REQUIRED FLAGS | The aggregation method to apply to the query. |
| `gcloud vector-search collections data-objects aggregate` | `--collection=COLLECTION` | REQUIRED FLAGS | The collection to aggregate data objects from. |
| `gcloud vector-search collections data-objects aggregate` | `--location=LOCATION` | REQUIRED FLAGS | Location of the collection. |
| `gcloud vector-search collections data-objects aggregate` | `--json-filter=JSON_FILTER` | OPTIONAL FLAGS | A filter expression in JSON format to apply to the aggregate, e.g. '{"genre": {"$eq": "sci-fi"}}'. |
| `gcloud vector-search collections data-objects batch-create` | `--requests=[dataObject=DATAOBJECT],[dataObjectId=DATAOBJECTID],[parent=PARENT]` | REQUIRED FLAGS | Required, The request message specifying the resources to create. |
| `gcloud vector-search collections data-objects batch-create` | `--collection=COLLECTION` | REQUIRED FLAGS | ID of the collection or fully qualified identifier for the collection. |
| `gcloud vector-search collections data-objects batch-create` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the collection resource. |
| `gcloud vector-search collections data-objects batch-delete` | `--requests=[etag=ETAG],[name=NAME]` | REQUIRED FLAGS | Required, The request message specifying the resources to delete. |
| `gcloud vector-search collections data-objects batch-delete` | `--collection=COLLECTION` | REQUIRED FLAGS | ID of the collection or fully qualified identifier for the collection. |
| `gcloud vector-search collections data-objects batch-delete` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the collection resource. |
| `gcloud vector-search collections data-objects batch-search` | `--collection=COLLECTION` | REQUIRED FLAGS | The collection to batch search data objects from. |
| `gcloud vector-search collections data-objects batch-search` | `--location=LOCATION` | REQUIRED FLAGS | Location of the collection. |
| `gcloud vector-search collections data-objects batch-search` | `--searches-from-file=SEARCHES_FROM_FILE` | REQUIRED FLAGS | Path to a JSON file containing a list of searches. |
| `gcloud vector-search collections data-objects batch-search` | `--rrf-weights=[WEIGHT,...]` | OPTIONAL FLAGS | RRF weights for combining results. |
| `gcloud vector-search collections data-objects batch-search` | `--combine-output-data-fields=[DATA_OUTPUT_FIELD,...]` | OPTIONAL FLAGS | List of data fields to include in combined output. |
| `gcloud vector-search collections data-objects batch-search` | `--combine-output-metadata-fields=[METADATA_OUTPUT_FIELD,...]` | OPTIONAL FLAGS | List of metadata fields to include in combined output. |
| `gcloud vector-search collections data-objects batch-search` | `--combine-output-vector-fields=[VECTOR_OUTPUT_FIELD,...]` | OPTIONAL FLAGS | List of vector fields to include in combined output. |
| `gcloud vector-search collections data-objects batch-search` | `--combine-top-k=COMBINE_TOP_K` | OPTIONAL FLAGS | Top K results to return when combining results. |
| `gcloud vector-search collections data-objects batch-update` | `--requests=[dataObject=DATAOBJECT],[updateMask=UPDATEMASK]` | REQUIRED FLAGS | Required, The request message specifying the resources to update. |
| `gcloud vector-search collections data-objects batch-update` | `--collection=COLLECTION` | REQUIRED FLAGS | ID of the collection or fully qualified identifier for the collection. |
| `gcloud vector-search collections data-objects batch-update` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the collection resource. |
| `gcloud vector-search collections data-objects create` | `DATA_OBJECT` | POSITIONAL ARGUMENTS | ID of the dataObject or fully qualified identifier for the dataObject. |
| `gcloud vector-search collections data-objects create` | `--collection=COLLECTION` | POSITIONAL ARGUMENTS | The collection id of the dataObject resource. |
| `gcloud vector-search collections data-objects create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the dataObject resource. |
| `gcloud vector-search collections data-objects create` | `--data=DATA` | FLAGS | The data of the dataObject. |
| `gcloud vector-search collections data-objects create` | `--etag=ETAG` | FLAGS | The etag of the dataObject. |
| `gcloud vector-search collections data-objects create` | `--vectors=[VECTORS,...]` | FLAGS | The vectors of the dataObject. |
| `gcloud vector-search collections data-objects delete` | `DATA_OBJECT` | POSITIONAL ARGUMENTS | ID of the dataObject or fully qualified identifier for the dataObject. |
| `gcloud vector-search collections data-objects delete` | `--collection=COLLECTION` | POSITIONAL ARGUMENTS | The collection id of the dataObject resource. |
| `gcloud vector-search collections data-objects delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the dataObject resource. |
| `gcloud vector-search collections data-objects delete` | `--etag=ETAG` | FLAGS | The current etag of the DataObject. |
| `gcloud vector-search collections data-objects describe` | `DATA_OBJECT` | POSITIONAL ARGUMENTS | ID of the dataObject or fully qualified identifier for the dataObject. |
| `gcloud vector-search collections data-objects describe` | `--collection=COLLECTION` | POSITIONAL ARGUMENTS | The collection id of the dataObject resource. |
| `gcloud vector-search collections data-objects describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the dataObject resource. |
| `gcloud vector-search collections data-objects query` | `--collection=COLLECTION` | REQUIRED FLAGS | The collection to query data objects from. |
| `gcloud vector-search collections data-objects query` | `--location=LOCATION` | REQUIRED FLAGS | Location of the collection. |
| `gcloud vector-search collections data-objects query` | `--json-filter=JSON_FILTER` | FLAGS | A filter expression in JSON format to apply to the query, e.g. '{"genre": {"$eq": "sci-fi"}}'. |
| `gcloud vector-search collections data-objects query` | `--output-data-fields=[DATA_OUTPUT_FIELD,...]` | FLAGS | List of data fields to include in the output. |
| `gcloud vector-search collections data-objects query` | `--output-metadata-fields=[METADATA_OUTPUT_FIELD,...]` | FLAGS | List of metadata fields to include in the output. |
| `gcloud vector-search collections data-objects query` | `--output-vector-fields=[VECTOR_OUTPUT_FIELD,...]` | FLAGS | List of vector fields to include in the output. |
| `gcloud vector-search collections data-objects query` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud vector-search collections data-objects query` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud vector-search collections data-objects query` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud vector-search collections data-objects query` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud vector-search collections data-objects query` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud vector-search collections data-objects search` | `--collection=COLLECTION` | REQUIRED FLAGS | The collection to search data objects from. |
| `gcloud vector-search collections data-objects search` | `--location=LOCATION` | REQUIRED FLAGS | Location of the collection. |
| `gcloud vector-search collections data-objects search` | `--semantic-search-field=SEMANTIC_SEARCH_FIELD` | REQUIRED FLAGS | The vector field to search. |
| `gcloud vector-search collections data-objects search` | `--semantic-search-text=SEMANTIC_SEARCH_TEXT` | REQUIRED FLAGS | The query text for semantic search. |
| `gcloud vector-search collections data-objects search` | `--semantic-task-type=SEMANTIC_TASK_TYPE` | REQUIRED FLAGS | The task type of the query embedding for semantic search. |
| `gcloud vector-search collections data-objects search` | `--text-search-data-fields=[DATA_FIELD_NAME,...]` | REQUIRED FLAGS | The data field names to search. |
| `gcloud vector-search collections data-objects search` | `--text-search-text=TEXT_SEARCH_TEXT` | REQUIRED FLAGS | The query text for text search. |
| `gcloud vector-search collections data-objects search` | `--vector-from-file=VECTOR_FROM_FILE` | REQUIRED FLAGS | Path to a JSON file containing dense or sparse vector to search with. |
| `gcloud vector-search collections data-objects search` | `--vector-search-field=VECTOR_SEARCH_FIELD` | REQUIRED FLAGS | The vector field to search. |
| `gcloud vector-search collections data-objects search` | `--distance-metric=DISTANCE_METRIC` | REQUIRED FLAGS | The distance metric to use for the KNN search. |
| `gcloud vector-search collections data-objects search` | `--json-filter=JSON_FILTER` | OPTIONAL FLAGS | A filter expression in JSON format to apply to the search, e.g. '{"genre": {"$eq": "sci-fi"}}'. |
| `gcloud vector-search collections data-objects search` | `--top-k=TOP_K` | OPTIONAL FLAGS | The number of nearest neighbors to return. |
| `gcloud vector-search collections data-objects search` | `--output-data-fields=[DATA_OUTPUT_FIELD,...]` | OPTIONAL FLAGS | List of data fields to include in the output. |
| `gcloud vector-search collections data-objects search` | `--output-metadata-fields=[METADATA_OUTPUT_FIELD,...]` | OPTIONAL FLAGS | List of metadata fields to include in the output. |
| `gcloud vector-search collections data-objects search` | `--output-vector-fields=[VECTOR_OUTPUT_FIELD,...]` | OPTIONAL FLAGS | List of vector fields to include in the output. |
| `gcloud vector-search collections data-objects search` | `--use-knn` | OPTIONAL FLAGS | If set to true, the search will use the system's default K-Nearest Neighbor (KNN) index engine. |
| `gcloud vector-search collections data-objects search` | `--use-index=INDEX` | OPTIONAL FLAGS | Full resource name or ID of the index to use for the search. |
| `gcloud vector-search collections data-objects search` | `--dense-scann-target-recall=TARGET_RECALL` | OPTIONAL FLAGS | Optional advanced tuning parameter: the query-time target recall for dense ScaNN search, a value in \[0, 1\]. |
| `gcloud vector-search collections data-objects update` | `DATA_OBJECT` | POSITIONAL ARGUMENTS | ID of the dataObject or fully qualified identifier for the dataObject. |
| `gcloud vector-search collections data-objects update` | `--collection=COLLECTION` | POSITIONAL ARGUMENTS | The collection id of the dataObject resource. |
| `gcloud vector-search collections data-objects update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the dataObject resource. |
| `gcloud vector-search collections data-objects update` | `--data=DATA` | FLAGS | The data of the dataObject. |
| `gcloud vector-search collections data-objects update` | `--etag=ETAG` | FLAGS | The etag of the dataObject. |
| `gcloud vector-search collections data-objects update` | `--vectors=[VECTORS,...]` | FLAGS | Set vectors to new value. |
| `gcloud vector-search collections data-objects update` | `--update-vectors=[UPDATE_VECTORS,...]` | FLAGS | Update vectors value or add key value pair. |
| `gcloud vector-search collections data-objects update` | `--clear-vectors` | FLAGS | Clear vectors value and set to empty map. |
| `gcloud vector-search collections data-objects update` | `--remove-vectors=REMOVE_VECTORS` | FLAGS | Remove existing value from map vectors. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `aggregate` / `batch-create` / `batch-delete` / `batch-update` / `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`COLLECTION_ID`, `DATA_OBJECT_ID`, `DATA_OBJECT_ID_1`, `DATA_OBJECT_ID_2`), also in their descriptions.
- Corrected from the official docs: the `--dense-scann-target-recall` description of the GA `gcloud vector-search collections data-objects search` says it "Cannot be combined with --dense-scann-search-leaves-pct or --dense-scann-initial-candidate-count.", but the GA command has neither flag (Google Cloud CLI 593.0.0: "unrecognized arguments: --dense-scann-search-leaves-pct=..." and "--dense-scann-initial-candidate-count=..."; `gcloud beta vector-search collections data-objects search` accepts both). `surface/vector_search/collections/data_objects/search.py` adds the two flags (the "Low-level Dense ScaNN Overrides" group) only when the release track is BETA (the beta SYNOPSIS is on `vector-search-collections-data-objects-2.md`). This page adds "(beta only)" after each of the two flags there (Adapted).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--dense-scann-target-recall`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--dense-scann-target-recall=TARGET_RECALL` and leave the project as the help gives it.
- Corrected from the official docs: `gcloud help` also wraps example lines inside the JSON strings of single-quoted values (such as `"title":"Batched Movie` and `1"` on the next line). Inside single quotes the shell keeps the line break and the indentation, so the JSON string would contain a raw line break, which JSON does not allow; this page writes the line break and the indentation inside those JSON strings as one space (Adapted). Line breaks between JSON values, outside the strings, are valid JSON whitespace and are kept.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/vector-search/collections/data-objects (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
