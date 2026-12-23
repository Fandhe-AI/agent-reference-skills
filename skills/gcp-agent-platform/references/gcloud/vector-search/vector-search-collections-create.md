---
source: https://docs.cloud.google.com/sdk/gcloud/reference/vector-search/collections/create
---

# gcloud vector-search collections create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud vector-search collections create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CRYPTO_KEY_ID`, `KEY_RING_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vector-search collections create - create a collection

SYNOPSIS
    gcloud vector-search collections create (COLLECTION : --location=LOCATION)
        [--async] [--data-schema=DATA_SCHEMA] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME]
        [--encryption-spec-crypto-key-name=ENCRYPTION_SPEC_CRYPTO_KEY_NAME]
        [--labels=[LABELS,...]] [--request-id=REQUEST_ID]
        [--vector-schema=[VECTOR_SCHEMA,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a collection.

EXAMPLES
    To create a collection my-collection in project PROJECT_ID and location
    us-central1 to store dense embedding vectors with 100 dimensions, run:

        $ gcloud vector-search collections create my-collection \
            --location=us-central1 --display-name='My Collection' \
            --vector-schema='{"my-embedding-field": {"denseVector":
         {"dimensions": 100}}}' --project=PROJECT_ID

    To create a collection my-collection in project PROJECT_ID and location
    us-central1 with data schema and vector schema, run:

        $ gcloud vector-search collections create my-collection \
            --location=us-central1 --display-name='My Collection' \
            --data-schema='{"type":"object","properties":{"year":{"type":"number"},"genre":{"type":"string"},"director":{"type":"string"},"title":{"type":"string"}}}' \
            --vector-schema='{"plot_embedding":{"denseVector":{"dimensions":3}},"genre_embedding":{"denseVector":{"dimensions":4}},"sparse_embedding":{"sparseVector":{}}}' --project=PROJECT_ID

    To create a CMEK-encrypted collection my-collection in project PROJECT_ID
    and location us-central1 to store dense embedding vectors with 100
    dimensions, run:

        $ gcloud vector-search collections create my-collection \
            --location=us-central1 --display-name='My Collection' \
            --vector-schema='{"my-embedding-field": {"denseVector":
         {"dimensions": 100}}}' \
            --encryption-spec-crypto-key-name='projects/PROJECT_ID/locations/us-central1/keyRings/KEY_RING_ID/cryptoKeys/CRYPTO_KEY_ID' \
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

     Represents a customer-managed encryption key specification that can be
     applied to a Vector Search collection.

     --encryption-spec-crypto-key-name=ENCRYPTION_SPEC_CRYPTO_KEY_NAME
        Resource name of the Cloud KMS key used to protect the resource.

        The Cloud KMS key must be in the same region as the resource. It must
        have the format
        projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}.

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

     --vector-schema=[VECTOR_SCHEMA,...]
        Schema for vector fields. Only vector fields in this schema will be
        searchable. Field names must contain only alphanumeric characters,
        underscores, and hyphens.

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
                        Text template for the input to the model. The template
                        must contain one or more references to fields in the
                        DataObject, e.g.: "Movie Title: {title} ---- Movie
                        Plot: {plot}".

                        Required when using the text-only path.

             sparseVector
                Sparse vector field.

        Shorthand Example:

            --vector-schema=string={denseVector={dimensions=int,vertexEmbeddingConfig={modelId=string,taskType=string,textTemplate=string}},sparseVector}

        JSON Example:

            --vector-schema='{"string": {"denseVector": {"dimensions": int, "vertexEmbeddingConfig": {"modelId": "string", "taskType": "string", "textTemplate": "string"}}, "sparseVector": {}}}'

        File Example:

            --vector-schema=path_to_file.(yaml|json)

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

        $ gcloud beta vector-search collections create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud vector-search collections create my-collection \
    --location=us-central1 \
    --display-name='My Collection' \
    --vector-schema='{"my-embedding-field": {"denseVector": {"dimensions": 100}}}' \
    --project=PROJECT_ID

gcloud vector-search collections create my-collection \
    --location=us-central1 \
    --display-name='My Collection' \
    --data-schema='{"type":"object","properties":{"year":{"type":"number"},"genre":{"type":"string"},"director":{"type":"string"},"title":{"type":"string"}}}' \
    --vector-schema='{"plot_embedding":{"denseVector":{"dimensions":3}},"genre_embedding":{"denseVector":{"dimensions":4}},"sparse_embedding":{"sparseVector":{}}}' \
    --project=PROJECT_ID

gcloud vector-search collections create my-collection \
    --location=us-central1 \
    --display-name='My Collection' \
    --vector-schema='{"my-embedding-field": {"denseVector": {"dimensions": 100}}}' \
    --encryption-spec-crypto-key-name='projects/PROJECT_ID/locations/us-central1/keyRings/KEY_RING_ID/cryptoKeys/CRYPTO_KEY_ID' \
    --project=PROJECT_ID
```

### gcloud beta vector-search collections create

```text
NAME
    gcloud beta vector-search collections create - create a collection

SYNOPSIS
    gcloud beta vector-search collections create
        (COLLECTION : --location=LOCATION) [--async]
        [--data-schema=DATA_SCHEMA] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME]
        [--encryption-spec-crypto-key-name=ENCRYPTION_SPEC_CRYPTO_KEY_NAME]
        [--labels=[LABELS,...]] [--request-id=REQUEST_ID] [--schema=SCHEMA]
        [--vector-schema=[VECTOR_SCHEMA,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud vector-search collections create` | `COLLECTION` | POSITIONAL ARGUMENTS | ID of the collection or fully qualified identifier for the collection. |
| `gcloud vector-search collections create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the collection resource. |
| `gcloud vector-search collections create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vector-search collections create` | `--data-schema=DATA_SCHEMA` | FLAGS | JSON Schema for data. |
| `gcloud vector-search collections create` | `--description=DESCRIPTION` | FLAGS | User-specified description of the collection |
| `gcloud vector-search collections create` | `--display-name=DISPLAY_NAME` | FLAGS | User-specified display name of the collection |
| `gcloud vector-search collections create` | `--encryption-spec-crypto-key-name=ENCRYPTION_SPEC_CRYPTO_KEY_NAME` | FLAGS | Resource name of the Cloud KMS key used to protect the resource. |
| `gcloud vector-search collections create` | `--labels=[LABELS,...]` | FLAGS | Labels as key value pairs. |
| `gcloud vector-search collections create` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud vector-search collections create` | `--vector-schema=[VECTOR_SCHEMA,...]` | FLAGS | Schema for vector fields. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CRYPTO_KEY_ID`, `KEY_RING_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/vector-search/collections/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
