---
source: https://docs.cloud.google.com/sdk/gcloud/reference/vector-search/collections/update
---

# gcloud vector-search collections update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud vector-search collections update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`COLLECTION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vector-search collections update - update a collection

SYNOPSIS
    gcloud vector-search collections update (COLLECTION : --location=LOCATION)
        [--async] [--data-schema=DATA_SCHEMA] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--request-id=REQUEST_ID]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS]
        [--vector-schema=[VECTOR_SCHEMA,...]
          | --update-vector-schema=[UPDATE_VECTOR_SCHEMA,...]
          --clear-vector-schema | --remove-vector-schema=REMOVE_VECTOR_SCHEMA]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a collection.

EXAMPLES
    To update a collection COLLECTION_ID in project PROJECT_ID and location
    us-central1, run:

        $ gcloud vector-search collections update COLLECTION_ID \
            --location=us-central1 --display-name='My Updated Collection' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Collection resource - Identifier. name of resource The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument collection on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       COLLECTION
          ID of the collection or fully qualified identifier for the
          collection.

          To set the collection attribute:
          + provide the argument collection on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the collection resource.

          To set the location attribute:
          + provide the argument collection on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --data-schema=DATA_SCHEMA
        JSON Schema for data. Field names must contain only alphanumeric
        characters, underscores, and hyphens. The schema must be compliant with
        JSON Schema Draft 7 (https://json-schema.org/draft-07/schema).

     --description=DESCRIPTION
        User-specified description of the collection

     --display-name=DISPLAY_NAME
        User-specified display name of the collection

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

     Update vector_schema.

     At most one of these can be specified:

       --vector-schema=[VECTOR_SCHEMA,...]
          Set vector_schema to new value. Schema for vector fields. Only vector
          fields in this schema will be searchable. Field names must contain
          only alphanumeric characters, underscores, and hyphens.

           KEY
              Sets KEY value.

           VALUE
              Sets VALUE value.

               denseVector
                  Dense vector field.

                   dimensions
                      Dimensionality of the vector field.

                   vertexEmbeddingConfig
                      Configuration for generating embeddings for the vector
                      field. If not specified, the embedding field must be
                      populated in the DataObject.

                       modelId
                          Required: ID of the embedding model to use. See
                          https://cloud.google.com/vertex-ai/generative-ai/docs/learn/models#embeddings-models
                          for the list of supported models.

                       taskType
                          Optional: Task type for the embeddings. Required for
                          text-only embedding models, see
                          https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types
                          Not needed for multi modal embedding models, see
                          https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings#specify-task-instructions.

                       textTemplate
                          Text template for the input to the model. The
                          template must contain one or more references to
                          fields in the DataObject, e.g.: "Movie Title: {title}
                          ---- Movie Plot: {plot}".

                          Required when using the text-only path.

               sparseVector
                  Sparse vector field.

          Shorthand Example:

              --vector-schema=string={denseVector={dimensions=int,vertexEmbeddingConfig={modelId=string,taskType=string,textTemplate=string}},sparseVector}

          JSON Example:

              --vector-schema='{"string": {"denseVector": {"dimensions": int, "vertexEmbeddingConfig": {"modelId": "string", "taskType": "string", "textTemplate": "string"}}, "sparseVector": {}}}'

          File Example:

              --vector-schema=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-vector-schema=[UPDATE_VECTOR_SCHEMA,...]
            Update vector_schema value or add key value pair. Schema for vector
            fields. Only vector fields in this schema will be searchable. Field
            names must contain only alphanumeric characters, underscores, and
            hyphens.

             KEY
                Sets KEY value.

             VALUE
                Sets VALUE value.

                 denseVector
                    Dense vector field.

                     dimensions
                        Dimensionality of the vector field.

                     vertexEmbeddingConfig
                        Configuration for generating embeddings for the vector
                        field. If not specified, the embedding field must be
                        populated in the DataObject.

                         modelId
                            Required: ID of the embedding model to use. See
                            https://cloud.google.com/vertex-ai/generative-ai/docs/learn/models#embeddings-models
                            for the list of supported models.

                         taskType
                            Optional: Task type for the embeddings. Required
                            for text-only embedding models, see
                            https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types
                            Not needed for multi modal embedding models, see
                            https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings#specify-task-instructions.

                         textTemplate
                            Text template for the input to the model. The
                            template must contain one or more references to
                            fields in the DataObject, e.g.: "Movie Title:
                            {title} ---- Movie Plot: {plot}".

                            Required when using the text-only path.

                 sparseVector
                    Sparse vector field.

            Shorthand Example:

                --update-vector-schema=string={denseVector={dimensions=int,vertexEmbeddingConfig={modelId=string,taskType=string,textTemplate=string}},sparseVector}

            JSON Example:

                --update-vector-schema='{"string": {"denseVector": {"dimensions": int, "vertexEmbeddingConfig": {"modelId": "string", "taskType": "string", "textTemplate": "string"}}, "sparseVector": {}}}'

            File Example:

                --update-vector-schema=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-vector-schema
              Clear vector_schema value and set to empty map.

           --remove-vector-schema=REMOVE_VECTOR_SCHEMA
              Remove existing value from map vector_schema. Sets
              remove_vector_schema value.

              Shorthand Example:

                  --remove-vector-schema=string,string

              JSON Example:

                  --remove-vector-schema=["string"]

              File Example:

                  --remove-vector-schema=path_to_file.(yaml|json)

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

        $ gcloud beta vector-search collections update
```

### gcloud beta vector-search collections update

```text
NAME
    gcloud beta vector-search collections update - update a collection

SYNOPSIS
    gcloud beta vector-search collections update
        (COLLECTION : --location=LOCATION) [--async]
        [--data-schema=DATA_SCHEMA] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--request-id=REQUEST_ID]
        [--schema=SCHEMA]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS]
        [--vector-schema=[VECTOR_SCHEMA,...]
          | --update-vector-schema=[UPDATE_VECTOR_SCHEMA,...]
          --clear-vector-schema | --remove-vector-schema=REMOVE_VECTOR_SCHEMA]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud vector-search collections update` | `COLLECTION` | POSITIONAL ARGUMENTS | ID of the collection or fully qualified identifier for the collection. |
| `gcloud vector-search collections update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the collection resource. |
| `gcloud vector-search collections update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vector-search collections update` | `--data-schema=DATA_SCHEMA` | FLAGS | JSON Schema for data. |
| `gcloud vector-search collections update` | `--description=DESCRIPTION` | FLAGS | User-specified description of the collection |
| `gcloud vector-search collections update` | `--display-name=DISPLAY_NAME` | FLAGS | User-specified display name of the collection |
| `gcloud vector-search collections update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud vector-search collections update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud vector-search collections update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud vector-search collections update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud vector-search collections update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |
| `gcloud vector-search collections update` | `--vector-schema=[VECTOR_SCHEMA,...]` | FLAGS | Set vector\_schema to new value. |
| `gcloud vector-search collections update` | `--update-vector-schema=[UPDATE_VECTOR_SCHEMA,...]` | FLAGS | Update vector\_schema value or add key value pair. |
| `gcloud vector-search collections update` | `--clear-vector-schema` | FLAGS | Clear vector\_schema value and set to empty map. |
| `gcloud vector-search collections update` | `--remove-vector-schema=REMOVE_VECTOR_SCHEMA` | FLAGS | Remove existing value from map vector\_schema. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`COLLECTION_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/vector-search/collections/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
