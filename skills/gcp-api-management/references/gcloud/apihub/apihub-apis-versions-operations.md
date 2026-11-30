---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/apis/versions/operations
---

# gcloud apihub apis versions operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apihub apis versions operations create

Adapted (not in the official docs): in this help text, the `gcloud apihub apis versions operations create` example adds the arguments that the SYNOPSIS requires (`OPERATION --api=API --version=VERSION`) and the target project (`--project=PROJECT_ID`); the `create` example also passes `--location`, `--http-operation-method` and `--http-operation-path` (Notes); the `--details-deprecated` and `--[no-]details-deprecated` descriptions restore the opening backtick of `operation.deprecated` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub apis versions operations create - create apiOperations

SYNOPSIS
    gcloud apihub apis versions operations create
        (OPERATION : --api=API --version=VERSION)
        [--attributes=[ATTRIBUTES,...]] [--deployments=[DEPLOYMENTS,...]]
        [--location=LOCATION]
        [--details-deprecated --details-description=DETAILS_DESCRIPTION
          --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI
          --http-operation-method=HTTP_OPERATION_METHOD
          --http-operation-path=HTTP_OPERATION_PATH
          --http-operation-path-description=HTTP_OPERATION_PATH_DESCRIPTION
          | [--mcp-tool-name=MCP_TOOL_NAME
          : --mcp-tool-description=MCP_TOOL_DESCRIPTION
          --mcp-tool-input-schema-json=MCP_TOOL_INPUT_SCHEMA_JSON
          --mcp-tool-output-schema-json=MCP_TOOL_OUTPUT_SCHEMA_JSON
          --mcp-tool-title=MCP_TOOL_TITLE
          --mcp-tool-annotations-additional-hints=[MCP_TOOL_ANNOTATIONS_ADDITIONAL_HINTS,
          ...] --mcp-tool-annotations-destructive-hint
          --mcp-tool-annotations-idempotent-hint
          --mcp-tool-annotations-open-world-hint
          --mcp-tool-annotations-read-only-hint
          --mcp-tool-annotations-title=MCP_TOOL_ANNOTATIONS_TITLE]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an apiOperation

EXAMPLES
    To create the apiOperation, run:

        $ gcloud apihub apis versions operations create OPERATION --api=API --version=VERSION --location=LOCATION --http-operation-method=get --http-operation-path=HTTP_OPERATION_PATH --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Operation resource - Identifier. The name of the operation.

     Format:
     projects/{project}/locations/{location}/apis/{api}/versions/{version}/operations/{operation}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --api=API
          The api id of the operation resource.

          To set the api attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --api on the command line.

       --version=VERSION
          The version id of the operation resource.

          To set the version attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --version on the command line.

FLAGS
     --attributes=[ATTRIBUTES,...]
        The list of user defined attributes associated with the API operation
        resource. The key is the attribute name. It will be of the format:
        projects/{project}/locations/{location}/attributes/{attribute}. The
        value is the attribute values associated with the resource.

         KEY
            Sets KEY value.

         VALUE
            Sets VALUE value.

             enumValues
                The attribute values associated with a resource in case
                attribute data type is enum.

                 values
                    The attribute values in case attribute data type is enum.

                     description
                        The detailed description of the allowed value.

                     displayName
                        The display name of the allowed value.

                     id
                        The ID of the allowed value.
                        * If provided, the same will be used. The service
                          will throw an error if the specified id is already
                          used by another allowed value in the same attribute
                          resource.
                        * If not provided, a system generated id derived from
                          the display name will be used. In this case, the
                          service will handle conflict resolution by adding a
                          system generated suffix in case of duplicates.

                        This value should be 4-63 characters, and valid
                        characters are /[a-z][0-9]-/.

                     immutable
                        When set to true, the allowed value cannot be updated
                        or deleted by the user. It can only be true for System
                        defined attributes.

             jsonValues
                The attribute values associated with a resource in case
                attribute data type is JSON.

                 values
                    The attribute values in case attribute data type is string
                    or JSON.

             stringValues
                The attribute values associated with a resource in case
                attribute data type is string.

                 values
                    The attribute values in case attribute data type is string
                    or JSON.

             uriValues
                The attribute values associated with a resource in case
                attribute data type is URL, URI or IP, like
                gs://bucket-name/object-name.

                 values
                    The attribute values in case attribute data type is string
                    or JSON.

        Shorthand Example:

            --attributes=string={enumValues={values=[{description=string,displayName=string,id=string,immutable=boolean}]},jsonValues={values=[string]},stringValues={values=[string]},uriValues={values=[string]}}

        JSON Example:

            --attributes='{"string": {"enumValues": {"values": [{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]}, "jsonValues": {"values": ["string"]}, "stringValues": {"values": ["string"]}, "uriValues": {"values": ["string"]}}}'

        File Example:

            --attributes=path_to_file.(yaml|json)

     Deployment resource - The deployments linked directly to this API
     operation. For an operation generated from a spec, set the link on the
     parent spec with gcloud apihub apis versions specs create --deployments
     instead. Format is
     projects/{project}/locations/{location}/deployments/{deployment} This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --deployments on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --deployments on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     --deployments=[DEPLOYMENTS,...]
        IDs of the deployments or fully qualified identifiers for the
        deployments.

        To set the deployment attribute:
        * provide the argument --deployments on the command line.

     --location=LOCATION
        For resources [operation, deployments], provides fallback value for
        resource location attribute. When the resource's full URI path is not
        provided, location will fallback to this flag value.

     The operation details parsed from the spec.

     --details-deprecated
        For OpenAPI spec, this will be set if `operation.deprecated`is marked as
        true in the spec.

     --details-description=DETAILS_DESCRIPTION
        Description of the operation behavior. For OpenAPI spec, this will map
        to operation.description in the spec, in case description is empty,
        operation.summary will be used.

     Documentation details.

     --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI
        The uri of the externally hosted documentation.

     Arguments for the operation.

     At most one of these can be specified:

       The HTTP Operation.

       --http-operation-method=HTTP_OPERATION_METHOD
          Operation method Note: Even though this field is optional, it is
          required for
          [CreateApiOperation][google.cloud.apihub.v1.ApiHub.CreateApiOperation]
          API and we will fail the request if not provided.
          HTTP_OPERATION_METHOD must be one of:

           delete
              Delete Operation type.
           get
              Get Operation type.
           head
              Head Operation type.
           options
              Options Operation type.
           patch
              Patch Operation type.
           post
              Post Operation type.
           put
              Put Operation type.
           trace
              Trace Operation type.

       The path details derived from the spec.

       --http-operation-path=HTTP_OPERATION_PATH
          Complete path relative to server endpoint. Note: Even though this
          field is optional, it is required for
          [CreateApiOperation][google.cloud.apihub.v1.ApiHub.CreateApiOperation]
          API and we will fail the request if not provided.

       --http-operation-path-description=HTTP_OPERATION_PATH_DESCRIPTION
          A short description for the path applicable to all operations.

       Details describing an MCP Tool.

       --mcp-tool-name=MCP_TOOL_NAME
          The name of the tool, unique within its parent scope (version).

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --mcp-tool-description=MCP_TOOL_DESCRIPTION
          Description of what the tool does.

       The operation schema needed for an operation.

       Arguments for the value.

       --mcp-tool-input-schema-json=MCP_TOOL_INPUT_SCHEMA_JSON
          The JSON schema. Only valid JSON is accepted but semantic validation
          of schema is not supported right now.

       The operation schema needed for an operation.

       Arguments for the value.

       --mcp-tool-output-schema-json=MCP_TOOL_OUTPUT_SCHEMA_JSON
          The JSON schema. Only valid JSON is accepted but semantic validation
          of schema is not supported right now.

       --mcp-tool-title=MCP_TOOL_TITLE
          Optional title for the tool.

       Annotations for a Tool.

       --mcp-tool-annotations-additional-hints=[MCP_TOOL_ANNOTATIONS_ADDITIONAL_HINTS,...]
          Additional hints which may help tools and not covered in defaults.

           KEY
              Sets KEY value.

           VALUE
              Sets VALUE value.

          Shorthand Example:

              --mcp-tool-annotations-additional-hints=string=string

          JSON Example:

              --mcp-tool-annotations-additional-hints='{"string": "string"}'

          File Example:

              --mcp-tool-annotations-additional-hints=path_to_file.(yaml|json)

       Arguments for the destructive hint.

       --mcp-tool-annotations-destructive-hint
          Hint indicating if the tool may have destructive side effects.

       Arguments for the idempotent hint.

       --mcp-tool-annotations-idempotent-hint
          Hint indicating if the tool is idempotent.

       Arguments for the open world hint.

       --mcp-tool-annotations-open-world-hint
          Hint indicating if the tool interacts with the open world (e.g.,
          internet).

       Arguments for the read only hint.

       --mcp-tool-annotations-read-only-hint
          Hint indicating if the tool is read-only.

       --mcp-tool-annotations-title=MCP_TOOL_ANNOTATIONS_TITLE
          A human-readable title for the tool (if different from Tool.title).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub apis versions operations create
```

### gcloud apihub apis versions operations delete

Adapted (not in the official docs): in this help text, the `gcloud apihub apis versions operations delete` example adds the arguments that the SYNOPSIS requires (`OPERATION --api=API --location=LOCATION --version=VERSION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub apis versions operations delete - delete apiOperations

SYNOPSIS
    gcloud apihub apis versions operations delete
        (OPERATION : --api=API --location=LOCATION --version=VERSION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an apiOperation

EXAMPLES
    To delete the apiOperation, run:

        $ gcloud apihub apis versions operations delete OPERATION --api=API --location=LOCATION --version=VERSION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Operation resource - The name of the operation resource to delete. Format:
     projects/{project}/locations/{location}/apis/{api}/versions/{version}/operations/{operation}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --api=API
          The api id of the operation resource.

          To set the api attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --api on the command line.

       --location=LOCATION
          The location id of the operation resource.

          To set the location attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --version=VERSION
          The version id of the operation resource.

          To set the version attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --version on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub apis versions operations delete
```

### gcloud apihub apis versions operations describe

Adapted (not in the official docs): in this help text, the `gcloud apihub apis versions operations describe` example adds the arguments that the SYNOPSIS requires (`OPERATION --api=API --location=LOCATION --version=VERSION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub apis versions operations describe - describe apiOperations

SYNOPSIS
    gcloud apihub apis versions operations describe
        (OPERATION : --api=API --location=LOCATION --version=VERSION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an apiOperation

EXAMPLES
    To describe the apiOperation, run:

        $ gcloud apihub apis versions operations describe OPERATION --api=API --location=LOCATION --version=VERSION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Operation resource - The name of the operation to retrieve. Format:
     projects/{project}/locations/{location}/apis/{api}/versions/{version}/operations/{operation}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --api=API
          The api id of the operation resource.

          To set the api attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --api on the command line.

       --location=LOCATION
          The location id of the operation resource.

          To set the location attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --version=VERSION
          The version id of the operation resource.

          To set the version attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --version on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub apis versions operations describe
```

### gcloud apihub apis versions operations list

Adapted (not in the official docs): in this help text, the `gcloud apihub apis versions operations list` example adds the arguments that the SYNOPSIS requires (`--version=VERSION --api=API --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub apis versions operations list - list apiOperations

SYNOPSIS
    gcloud apihub apis versions operations list
        (--version=VERSION : --api=API --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List apiOperations

EXAMPLES
    To list all apiOperations, run:

        $ gcloud apihub apis versions operations list --version=VERSION --api=API --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     Version resource - The parent which owns this collection of operations
     i.e., the API version. Format:
     projects/{project}/locations/{location}/apis/{api}/versions/{version} The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --version on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --version=VERSION
          ID of the version or fully qualified identifier for the version.

          To set the version attribute:
          + provide the argument --version on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --api=API
          The api id of the version resource.

          To set the api attribute:
          + provide the argument --version on the command line with a fully
            specified name;
          + provide the argument --api on the command line.

       --location=LOCATION
          The location id of the version resource.

          To set the location attribute:
          + provide the argument --version on the command line with a fully
            specified name;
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
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub apis versions operations list
```

### gcloud apihub apis versions operations update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`API_ID`, `OPERATION_ID`, `VERSION_ID`), also in its description; the `--details-deprecated` and `--[no-]details-deprecated` descriptions restore the opening backtick of `operation.deprecated` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub apis versions operations update - update apiOperations

SYNOPSIS
    gcloud apihub apis versions operations update
        (OPERATION : --api=API --version=VERSION) [--location=LOCATION]
        [--attributes=[ATTRIBUTES,...]
          | --update-attributes=[UPDATE_ATTRIBUTES,...] --clear-attributes
          | --remove-attributes=REMOVE_ATTRIBUTES]
        [--clear-details --[no-]details-deprecated
          --details-description=DETAILS_DESCRIPTION
          --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI
          --http-operation-method=HTTP_OPERATION_METHOD
          --http-operation-path=HTTP_OPERATION_PATH
          --http-operation-path-description=HTTP_OPERATION_PATH_DESCRIPTION
          | --mcp-tool-description=MCP_TOOL_DESCRIPTION
          --mcp-tool-input-schema-json=MCP_TOOL_INPUT_SCHEMA_JSON
          --mcp-tool-name=MCP_TOOL_NAME
          --mcp-tool-output-schema-json=MCP_TOOL_OUTPUT_SCHEMA_JSON
          --mcp-tool-title=MCP_TOOL_TITLE
          --[no-]mcp-tool-annotations-destructive-hint
          --[no-]mcp-tool-annotations-idempotent-hint
          --[no-]mcp-tool-annotations-open-world-hint
          --[no-]mcp-tool-annotations-read-only-hint
          --mcp-tool-annotations-title=MCP_TOOL_ANNOTATIONS_TITLE
          --mcp-tool-annotations-additional-hints=[MCP_TOOL_ANNOTATIONS_ADDITIONAL_HINTS,
          ...]
          | --update-mcp-tool-annotations-additional-hints=[UPDATE_MCP_TOOL_ANNOTATIONS_ADDITIONAL_HINTS,
          ...] --clear-mcp-tool-annotations-additional-hints
          | --remove-mcp-tool-annotations-additional-hints=REMOVE_MCP_TOOL_ANNOTATIONS_ADDITIONAL_HINTS]
        [--deployments=[DEPLOYMENTS,...]
          | --add-deployments=[ADD_DEPLOYMENTS,...] --clear-deployments
          | --remove-deployments=[REMOVE_DEPLOYMENTS,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an apiOperation

EXAMPLES
    To update an operation with the ID OPERATION_ID for version VERSION_ID and
    API API_ID, run:

        $ gcloud apihub apis versions operations update OPERATION_ID \
            --version=VERSION_ID --api=API_ID \
            --details-description="New Description" --project=PROJECT_ID \
            --location=us-central1

POSITIONAL ARGUMENTS
     Operation resource - Identifier. The name of the operation.

     Format:
     projects/{project}/locations/{location}/apis/{api}/versions/{version}/operations/{operation}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --api=API
          The api id of the operation resource.

          To set the api attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --api on the command line.

       --version=VERSION
          The version id of the operation resource.

          To set the version attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --version on the command line.

FLAGS
     --location=LOCATION
        For resources [operation, deployments], provides fallback value for
        resource location attribute. When the resource's full URI path is not
        provided, location will fallback to this flag value.

     Update attributes.

     At most one of these can be specified:

       --attributes=[ATTRIBUTES,...]
          Set attributes to new value. The list of user defined attributes
          associated with the API operation resource. The key is the attribute
          name. It will be of the format:
          projects/{project}/locations/{location}/attributes/{attribute}. The
          value is the attribute values associated with the resource.

           KEY
              Sets KEY value.

           VALUE
              Sets VALUE value.

               enumValues
                  The attribute values associated with a resource in case
                  attribute data type is enum.

                   values
                      The attribute values in case attribute data type is enum.

                       description
                          The detailed description of the allowed value.

                       displayName
                          The display name of the allowed value.

                       id
                          The ID of the allowed value.
                          + If provided, the same will be used. The service
                            will throw an error if the specified id is already
                            used by another allowed value in the same attribute
                            resource.
                          + If not provided, a system generated id derived
                            from the display name will be used. In this case,
                            the service will handle conflict resolution by
                            adding a system generated suffix in case of
                            duplicates.

                          This value should be 4-63 characters, and valid
                          characters are /[a-z][0-9]-/.

                       immutable
                          When set to true, the allowed value cannot be updated
                          or deleted by the user. It can only be true for
                          System defined attributes.

               jsonValues
                  The attribute values associated with a resource in case
                  attribute data type is JSON.

                   values
                      The attribute values in case attribute data type is
                      string or JSON.

               stringValues
                  The attribute values associated with a resource in case
                  attribute data type is string.

                   values
                      The attribute values in case attribute data type is
                      string or JSON.

               uriValues
                  The attribute values associated with a resource in case
                  attribute data type is URL, URI or IP, like
                  gs://bucket-name/object-name.

                   values
                      The attribute values in case attribute data type is
                      string or JSON.

          Shorthand Example:

              --attributes=string={enumValues={values=[{description=string,displayName=string,id=string,immutable=boolean}]},jsonValues={values=[string]},stringValues={values=[string]},uriValues={values=[string]}}

          JSON Example:

              --attributes='{"string": {"enumValues": {"values": [{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]}, "jsonValues": {"values": ["string"]}, "stringValues": {"values": ["string"]}, "uriValues": {"values": ["string"]}}}'

          File Example:

              --attributes=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-attributes=[UPDATE_ATTRIBUTES,...]
            Update attributes value or add key value pair. The list of user
            defined attributes associated with the API operation resource. The
            key is the attribute name. It will be of the format:
            projects/{project}/locations/{location}/attributes/{attribute}. The
            value is the attribute values associated with the resource.

             KEY
                Sets KEY value.

             VALUE
                Sets VALUE value.

                 enumValues
                    The attribute values associated with a resource in case
                    attribute data type is enum.

                     values
                        The attribute values in case attribute data type is
                        enum.

                         description
                            The detailed description of the allowed value.

                         displayName
                            The display name of the allowed value.

                         id
                            The ID of the allowed value.
                            - If provided, the same will be used. The service
                              will throw an error if the specified id is
                              already used by another allowed value in the same
                              attribute resource.
                            - If not provided, a system generated id derived
                              from the display name will be used. In this case,
                              the service will handle conflict resolution by
                              adding a system generated suffix in case of
                              duplicates.

                            This value should be 4-63 characters, and valid
                            characters are /[a-z][0-9]-/.

                         immutable
                            When set to true, the allowed value cannot be
                            updated or deleted by the user. It can only be true
                            for System defined attributes.

                 jsonValues
                    The attribute values associated with a resource in case
                    attribute data type is JSON.

                     values
                        The attribute values in case attribute data type is
                        string or JSON.

                 stringValues
                    The attribute values associated with a resource in case
                    attribute data type is string.

                     values
                        The attribute values in case attribute data type is
                        string or JSON.

                 uriValues
                    The attribute values associated with a resource in case
                    attribute data type is URL, URI or IP, like
                    gs://bucket-name/object-name.

                     values
                        The attribute values in case attribute data type is
                        string or JSON.

            Shorthand Example:

                --update-attributes=string={enumValues={values=[{description=string,displayName=string,id=string,immutable=boolean}]},jsonValues={values=[string]},stringValues={values=[string]},uriValues={values=[string]}}

            JSON Example:

                --update-attributes='{"string": {"enumValues": {"values": [{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]}, "jsonValues": {"values": ["string"]}, "stringValues": {"values": ["string"]}, "uriValues": {"values": ["string"]}}}'

            File Example:

                --update-attributes=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-attributes
              Clear attributes value and set to empty map.

           --remove-attributes=REMOVE_ATTRIBUTES
              Remove existing value from map attributes. Sets remove_attributes
              value.

              Shorthand Example:

                  --remove-attributes=string,string

              JSON Example:

                  --remove-attributes=["string"]

              File Example:

                  --remove-attributes=path_to_file.(yaml|json)

     The operation details parsed from the spec.

     --clear-details
        Set googleCloudApihubV1ApiOperation.details back to default value.

     --[no-]details-deprecated
        For OpenAPI spec, this will be set if `operation.deprecated`is marked as
        true in the spec. Use *--details-deprecated* to enable and
        *--no-details-deprecated* to disable.

     --details-description=DETAILS_DESCRIPTION
        Description of the operation behavior. For OpenAPI spec, this will map
        to operation.description in the spec, in case description is empty,
        operation.summary will be used.

     Documentation details.

     --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI
        The uri of the externally hosted documentation.

     Arguments for the operation.

     At most one of these can be specified:

       The HTTP Operation.

       --http-operation-method=HTTP_OPERATION_METHOD
          Operation method Note: Even though this field is optional, it is
          required for
          [CreateApiOperation][google.cloud.apihub.v1.ApiHub.CreateApiOperation]
          API and we will fail the request if not provided.
          HTTP_OPERATION_METHOD must be one of:

           delete
              Delete Operation type.
           get
              Get Operation type.
           head
              Head Operation type.
           options
              Options Operation type.
           patch
              Patch Operation type.
           post
              Post Operation type.
           put
              Put Operation type.
           trace
              Trace Operation type.

       The path details derived from the spec.

       --http-operation-path=HTTP_OPERATION_PATH
          Complete path relative to server endpoint. Note: Even though this
          field is optional, it is required for
          [CreateApiOperation][google.cloud.apihub.v1.ApiHub.CreateApiOperation]
          API and we will fail the request if not provided.

       --http-operation-path-description=HTTP_OPERATION_PATH_DESCRIPTION
          A short description for the path applicable to all operations.

       Details describing an MCP Tool.

       --mcp-tool-description=MCP_TOOL_DESCRIPTION
          Description of what the tool does.

       The operation schema needed for an operation.

       Arguments for the value.

       --mcp-tool-input-schema-json=MCP_TOOL_INPUT_SCHEMA_JSON
          The JSON schema. Only valid JSON is accepted but semantic validation
          of schema is not supported right now.

       --mcp-tool-name=MCP_TOOL_NAME
          The name of the tool, unique within its parent scope (version).

       The operation schema needed for an operation.

       Arguments for the value.

       --mcp-tool-output-schema-json=MCP_TOOL_OUTPUT_SCHEMA_JSON
          The JSON schema. Only valid JSON is accepted but semantic validation
          of schema is not supported right now.

       --mcp-tool-title=MCP_TOOL_TITLE
          Optional title for the tool.

       Annotations for a Tool.

       Arguments for the destructive hint.

       --[no-]mcp-tool-annotations-destructive-hint
          Hint indicating if the tool may have destructive side effects. Use
          --mcp-tool-annotations-destructive-hint to enable and
          --no-mcp-tool-annotations-destructive-hint to disable.

       Arguments for the idempotent hint.

       --[no-]mcp-tool-annotations-idempotent-hint
          Hint indicating if the tool is idempotent. Use
          --mcp-tool-annotations-idempotent-hint to enable and
          --no-mcp-tool-annotations-idempotent-hint to disable.

       Arguments for the open world hint.

       --[no-]mcp-tool-annotations-open-world-hint
          Hint indicating if the tool interacts with the open world (e.g.,
          internet). Use --mcp-tool-annotations-open-world-hint to enable and
          --no-mcp-tool-annotations-open-world-hint to disable.

       Arguments for the read only hint.

       --[no-]mcp-tool-annotations-read-only-hint
          Hint indicating if the tool is read-only. Use
          --mcp-tool-annotations-read-only-hint to enable and
          --no-mcp-tool-annotations-read-only-hint to disable.

       --mcp-tool-annotations-title=MCP_TOOL_ANNOTATIONS_TITLE
          A human-readable title for the tool (if different from Tool.title).

       Update mcp_tool_annotations_additional_hints.

       At most one of these can be specified:

         --mcp-tool-annotations-additional-hints=[MCP_TOOL_ANNOTATIONS_ADDITIONAL_HINTS,...]
            Set mcp_tool_annotations_additional_hints to new value. Additional
            hints which may help tools and not covered in defaults.

             KEY
                Sets KEY value.

             VALUE
                Sets VALUE value.

            Shorthand Example:

                --mcp-tool-annotations-additional-hints=string=string

            JSON Example:

                --mcp-tool-annotations-additional-hints='{"string": "string"}'

            File Example:

                --mcp-tool-annotations-additional-hints=path_to_file.(yaml|json)

         Or at least one of these can be specified:

           --update-mcp-tool-annotations-additional-hints=[UPDATE_MCP_TOOL_ANNOTATIONS_ADDITIONAL_HINTS,...]
              Update mcp_tool_annotations_additional_hints value or add key
              value pair. Additional hints which may help tools and not covered
              in defaults.

               KEY
                  Sets KEY value.

               VALUE
                  Sets VALUE value.

              Shorthand Example:

                  --update-mcp-tool-annotations-additional-hints=string=string

              JSON Example:

                  --update-mcp-tool-annotations-additional-hints='{"string": "string"}'

              File Example:

                  --update-mcp-tool-annotations-additional-hints=path_to_file.(yaml|json)

           At most one of these can be specified:

             --clear-mcp-tool-annotations-additional-hints
                Clear mcp_tool_annotations_additional_hints value and set to
                empty map.

             --remove-mcp-tool-annotations-additional-hints=REMOVE_MCP_TOOL_ANNOTATIONS_ADDITIONAL_HINTS
                Remove existing value from map
                mcp_tool_annotations_additional_hints. Sets
                remove_mcp_tool_annotations_additional_hints value.

                Shorthand Example:

                    --remove-mcp-tool-annotations-additional-hints=string,string

                JSON Example:

                    --remove-mcp-tool-annotations-additional-hints=["string"]

                File Example:

                    --remove-mcp-tool-annotations-additional-hints=path_to_file.(yaml|json)

     Update deployments.

     At most one of these can be specified:

       Deployment resource - Set deployments to new value.

       The deployments linked directly to this API operation. For an operation
       generated from a spec, set the link on the parent spec with gcloud
       apihub apis versions specs update --deployments instead. Format is
       projects/{project}/locations/{location}/deployments/{deployment} This
       represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --deployments on the command line with a fully
          specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument --deployments on the command line with a fully
          specified name;
        + provide the argument --location on the command line.

       --deployments=[DEPLOYMENTS,...]
          IDs of the deployments or fully qualified identifiers for the
          deployments.

          To set the deployment attribute:
          + provide the argument --deployments on the command line.

       Deployment resource - Add new value to deployments list.

       The deployments linked directly to this API operation. For an operation
       generated from a spec, set the link on the parent spec with gcloud
       apihub apis versions specs update --deployments instead. Format is
       projects/{project}/locations/{location}/deployments/{deployment} This
       represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --add-deployments on the command line with a
          fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument --add-deployments on the command line with a
          fully specified name;
        + provide the argument --location on the command line.

       --add-deployments=[ADD_DEPLOYMENTS,...]
          IDs of the deployments or fully qualified identifiers for the
          deployments.

          To set the deployment attribute:
          + provide the argument --add-deployments on the command line.

       At most one of these can be specified:

         --clear-deployments
            Clear deployments value and set to empty list.

         Or at least one of these can be specified:

           Deployment resource - Remove value from deployments list.

           The deployments linked directly to this API operation. For an
           operation generated from a spec, set the link on the parent spec
           with gcloud apihub apis versions specs update --deployments instead.
           Format is
           projects/{project}/locations/{location}/deployments/{deployment}
           This represents a Cloud resource. (NOTE) Some attributes are not
           given arguments in this group but can be set in other ways.

           To set the project attribute:
            o provide the argument --remove-deployments on the command line
              with a fully specified name;
            o provide the argument --project on the command line;
            o set the property core/project.

           To set the location attribute:
            o provide the argument --remove-deployments on the command line
              with a fully specified name;
            o provide the argument --location on the command line.

           --remove-deployments=[REMOVE_DEPLOYMENTS,...]
              IDs of the deployments or fully qualified identifiers for the
              deployments.

              To set the deployment attribute:
              o provide the argument --remove-deployments on the command
                line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub apis versions operations update
```

### gcloud alpha apihub apis versions operations create

```text
NAME
    gcloud alpha apihub apis versions operations create - create apiOperations

SYNOPSIS
    gcloud alpha apihub apis versions operations create
        (OPERATION : --api=API --version=VERSION)
        [--attributes=[ATTRIBUTES,...]] [--deployments=[DEPLOYMENTS,...]]
        [--location=LOCATION]
        [--details-deprecated --details-description=DETAILS_DESCRIPTION
          --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI
          --http-operation-method=HTTP_OPERATION_METHOD
          --http-operation-path=HTTP_OPERATION_PATH
          --http-operation-path-description=HTTP_OPERATION_PATH_DESCRIPTION
          | [--mcp-tool-name=MCP_TOOL_NAME
          : --mcp-tool-description=MCP_TOOL_DESCRIPTION
          --mcp-tool-input-schema-json=MCP_TOOL_INPUT_SCHEMA_JSON
          --mcp-tool-output-schema-json=MCP_TOOL_OUTPUT_SCHEMA_JSON
          --mcp-tool-title=MCP_TOOL_TITLE
          --mcp-tool-annotations-additional-hints=[MCP_TOOL_ANNOTATIONS_ADDITIONAL_HINTS,
          ...] --mcp-tool-annotations-destructive-hint
          --mcp-tool-annotations-idempotent-hint
          --mcp-tool-annotations-open-world-hint
          --mcp-tool-annotations-read-only-hint
          --mcp-tool-annotations-title=MCP_TOOL_ANNOTATIONS_TITLE]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub apis versions operations delete

```text
NAME
    gcloud alpha apihub apis versions operations delete - delete apiOperations

SYNOPSIS
    gcloud alpha apihub apis versions operations delete
        (OPERATION : --api=API --location=LOCATION --version=VERSION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub apis versions operations describe

```text
NAME
    gcloud alpha apihub apis versions operations describe - describe
        apiOperations

SYNOPSIS
    gcloud alpha apihub apis versions operations describe
        (OPERATION : --api=API --location=LOCATION --version=VERSION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub apis versions operations list

```text
NAME
    gcloud alpha apihub apis versions operations list - list apiOperations

SYNOPSIS
    gcloud alpha apihub apis versions operations list
        (--version=VERSION : --api=API --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub apis versions operations update

```text
NAME
    gcloud alpha apihub apis versions operations update - update apiOperations

SYNOPSIS
    gcloud alpha apihub apis versions operations update
        (OPERATION : --api=API --version=VERSION) [--location=LOCATION]
        [--attributes=[ATTRIBUTES,...]
          | --update-attributes=[UPDATE_ATTRIBUTES,...] --clear-attributes
          | --remove-attributes=REMOVE_ATTRIBUTES]
        [--clear-details --[no-]details-deprecated
          --details-description=DETAILS_DESCRIPTION
          --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI
          --http-operation-method=HTTP_OPERATION_METHOD
          --http-operation-path=HTTP_OPERATION_PATH
          --http-operation-path-description=HTTP_OPERATION_PATH_DESCRIPTION
          | --mcp-tool-description=MCP_TOOL_DESCRIPTION
          --mcp-tool-input-schema-json=MCP_TOOL_INPUT_SCHEMA_JSON
          --mcp-tool-name=MCP_TOOL_NAME
          --mcp-tool-output-schema-json=MCP_TOOL_OUTPUT_SCHEMA_JSON
          --mcp-tool-title=MCP_TOOL_TITLE
          --[no-]mcp-tool-annotations-destructive-hint
          --[no-]mcp-tool-annotations-idempotent-hint
          --[no-]mcp-tool-annotations-open-world-hint
          --[no-]mcp-tool-annotations-read-only-hint
          --mcp-tool-annotations-title=MCP_TOOL_ANNOTATIONS_TITLE
          --mcp-tool-annotations-additional-hints=[MCP_TOOL_ANNOTATIONS_ADDITIONAL_HINTS,
          ...]
          | --update-mcp-tool-annotations-additional-hints=[UPDATE_MCP_TOOL_ANNOTATIONS_ADDITIONAL_HINTS,
          ...] --clear-mcp-tool-annotations-additional-hints
          | --remove-mcp-tool-annotations-additional-hints=REMOVE_MCP_TOOL_ANNOTATIONS_ADDITIONAL_HINTS]
        [--deployments=[DEPLOYMENTS,...]
          | --add-deployments=[ADD_DEPLOYMENTS,...] --clear-deployments
          | --remove-deployments=[REMOVE_DEPLOYMENTS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apihub apis versions operations create` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud apihub apis versions operations create` | `--api=API` | POSITIONAL ARGUMENTS | The api id of the operation resource. |
| `gcloud apihub apis versions operations create` | `--version=VERSION` | POSITIONAL ARGUMENTS | The version id of the operation resource. |
| `gcloud apihub apis versions operations create` | `--attributes=[ATTRIBUTES,...]` | FLAGS | The list of user defined attributes associated with the API operation resource. |
| `gcloud apihub apis versions operations create` | `--deployments=[DEPLOYMENTS,...]` | FLAGS | IDs of the deployments or fully qualified identifiers for the deployments. |
| `gcloud apihub apis versions operations create` | `--location=LOCATION` | FLAGS | For resources \[operation, deployments\], provides fallback value for resource location attribute. |
| `gcloud apihub apis versions operations create` | `--details-deprecated` | FLAGS | For OpenAPI spec, this will be set if \`operation.deprecated\`is marked as true in the spec. |
| `gcloud apihub apis versions operations create` | `--details-description=DETAILS_DESCRIPTION` | FLAGS | Description of the operation behavior. |
| `gcloud apihub apis versions operations create` | `--documentation-external-uri=DOCUMENTATION_EXTERNAL_URI` | FLAGS | The uri of the externally hosted documentation. |
| `gcloud apihub apis versions operations create` | `--http-operation-method=HTTP_OPERATION_METHOD` | FLAGS | Operation method Note: Even though this field is optional, it is required for \[CreateApiOperation\]\[google.cloud.apihub.v1.ApiHub.CreateApiOperation\] API and we will fail the request if not provided. |
| `gcloud apihub apis versions operations create` | `--http-operation-path=HTTP_OPERATION_PATH` | FLAGS | Complete path relative to server endpoint. |
| `gcloud apihub apis versions operations create` | `--http-operation-path-description=HTTP_OPERATION_PATH_DESCRIPTION` | FLAGS | A short description for the path applicable to all operations. |
| `gcloud apihub apis versions operations create` | `--mcp-tool-name=MCP_TOOL_NAME` | FLAGS | The name of the tool, unique within its parent scope (version). |
| `gcloud apihub apis versions operations create` | `--mcp-tool-description=MCP_TOOL_DESCRIPTION` | FLAGS | Description of what the tool does. |
| `gcloud apihub apis versions operations create` | `--mcp-tool-input-schema-json=MCP_TOOL_INPUT_SCHEMA_JSON` | FLAGS | The JSON schema. |
| `gcloud apihub apis versions operations create` | `--mcp-tool-output-schema-json=MCP_TOOL_OUTPUT_SCHEMA_JSON` | FLAGS | The JSON schema. |
| `gcloud apihub apis versions operations create` | `--mcp-tool-title=MCP_TOOL_TITLE` | FLAGS | Optional title for the tool. |
| `gcloud apihub apis versions operations create` | `--mcp-tool-annotations-additional-hints=[MCP_TOOL_ANNOTATIONS_ADDITIONAL_HINTS,...]` | FLAGS | Additional hints which may help tools and not covered in defaults. |
| `gcloud apihub apis versions operations create` | `--mcp-tool-annotations-destructive-hint` | FLAGS | Hint indicating if the tool may have destructive side effects. |
| `gcloud apihub apis versions operations create` | `--mcp-tool-annotations-idempotent-hint` | FLAGS | Hint indicating if the tool is idempotent. |
| `gcloud apihub apis versions operations create` | `--mcp-tool-annotations-open-world-hint` | FLAGS | Hint indicating if the tool interacts with the open world (e.g., internet). |
| `gcloud apihub apis versions operations create` | `--mcp-tool-annotations-read-only-hint` | FLAGS | Hint indicating if the tool is read-only. |
| `gcloud apihub apis versions operations create` | `--mcp-tool-annotations-title=MCP_TOOL_ANNOTATIONS_TITLE` | FLAGS | A human-readable title for the tool (if different from Tool.title). |
| `gcloud apihub apis versions operations delete` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud apihub apis versions operations delete` | `--api=API` | POSITIONAL ARGUMENTS | The api id of the operation resource. |
| `gcloud apihub apis versions operations delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the operation resource. |
| `gcloud apihub apis versions operations delete` | `--version=VERSION` | POSITIONAL ARGUMENTS | The version id of the operation resource. |
| `gcloud apihub apis versions operations describe` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud apihub apis versions operations describe` | `--api=API` | POSITIONAL ARGUMENTS | The api id of the operation resource. |
| `gcloud apihub apis versions operations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the operation resource. |
| `gcloud apihub apis versions operations describe` | `--version=VERSION` | POSITIONAL ARGUMENTS | The version id of the operation resource. |
| `gcloud apihub apis versions operations list` | `--version=VERSION` | REQUIRED FLAGS | ID of the version or fully qualified identifier for the version. |
| `gcloud apihub apis versions operations list` | `--api=API` | REQUIRED FLAGS | The api id of the version resource. |
| `gcloud apihub apis versions operations list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the version resource. |
| `gcloud apihub apis versions operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud apihub apis versions operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud apihub apis versions operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud apihub apis versions operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud apihub apis versions operations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud apihub apis versions operations update` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud apihub apis versions operations update` | `--api=API` | POSITIONAL ARGUMENTS | The api id of the operation resource. |
| `gcloud apihub apis versions operations update` | `--version=VERSION` | POSITIONAL ARGUMENTS | The version id of the operation resource. |
| `gcloud apihub apis versions operations update` | `--location=LOCATION` | FLAGS | For resources \[operation, deployments\], provides fallback value for resource location attribute. |
| `gcloud apihub apis versions operations update` | `--attributes=[ATTRIBUTES,...]` | FLAGS | Set attributes to new value. |
| `gcloud apihub apis versions operations update` | `--update-attributes=[UPDATE_ATTRIBUTES,...]` | FLAGS | Update attributes value or add key value pair. |
| `gcloud apihub apis versions operations update` | `--clear-attributes` | FLAGS | Clear attributes value and set to empty map. |
| `gcloud apihub apis versions operations update` | `--remove-attributes=REMOVE_ATTRIBUTES` | FLAGS | Remove existing value from map attributes. |
| `gcloud apihub apis versions operations update` | `--clear-details` | FLAGS | Set googleCloudApihubV1ApiOperation.details back to default value. |
| `gcloud apihub apis versions operations update` | `--[no-]details-deprecated` | FLAGS | For OpenAPI spec, this will be set if \`operation.deprecated\`is marked as true in the spec. |
| `gcloud apihub apis versions operations update` | `--details-description=DETAILS_DESCRIPTION` | FLAGS | Description of the operation behavior. |
| `gcloud apihub apis versions operations update` | `--documentation-external-uri=DOCUMENTATION_EXTERNAL_URI` | FLAGS | The uri of the externally hosted documentation. |
| `gcloud apihub apis versions operations update` | `--http-operation-method=HTTP_OPERATION_METHOD` | FLAGS | Operation method Note: Even though this field is optional, it is required for \[CreateApiOperation\]\[google.cloud.apihub.v1.ApiHub.CreateApiOperation\] API and we will fail the request if not provided. |
| `gcloud apihub apis versions operations update` | `--http-operation-path=HTTP_OPERATION_PATH` | FLAGS | Complete path relative to server endpoint. |
| `gcloud apihub apis versions operations update` | `--http-operation-path-description=HTTP_OPERATION_PATH_DESCRIPTION` | FLAGS | A short description for the path applicable to all operations. |
| `gcloud apihub apis versions operations update` | `--mcp-tool-description=MCP_TOOL_DESCRIPTION` | FLAGS | Description of what the tool does. |
| `gcloud apihub apis versions operations update` | `--mcp-tool-input-schema-json=MCP_TOOL_INPUT_SCHEMA_JSON` | FLAGS | The JSON schema. |
| `gcloud apihub apis versions operations update` | `--mcp-tool-name=MCP_TOOL_NAME` | FLAGS | The name of the tool, unique within its parent scope (version). |
| `gcloud apihub apis versions operations update` | `--mcp-tool-output-schema-json=MCP_TOOL_OUTPUT_SCHEMA_JSON` | FLAGS | The JSON schema. |
| `gcloud apihub apis versions operations update` | `--mcp-tool-title=MCP_TOOL_TITLE` | FLAGS | Optional title for the tool. |
| `gcloud apihub apis versions operations update` | `--[no-]mcp-tool-annotations-destructive-hint` | FLAGS | Hint indicating if the tool may have destructive side effects. |
| `gcloud apihub apis versions operations update` | `--[no-]mcp-tool-annotations-idempotent-hint` | FLAGS | Hint indicating if the tool is idempotent. |
| `gcloud apihub apis versions operations update` | `--[no-]mcp-tool-annotations-open-world-hint` | FLAGS | Hint indicating if the tool interacts with the open world (e.g., internet). |
| `gcloud apihub apis versions operations update` | `--[no-]mcp-tool-annotations-read-only-hint` | FLAGS | Hint indicating if the tool is read-only. |
| `gcloud apihub apis versions operations update` | `--mcp-tool-annotations-title=MCP_TOOL_ANNOTATIONS_TITLE` | FLAGS | A human-readable title for the tool (if different from Tool.title). |
| `gcloud apihub apis versions operations update` | `--mcp-tool-annotations-additional-hints=[MCP_TOOL_ANNOTATIONS_ADDITIONAL_HINTS,...]` | FLAGS | Set mcp\_tool\_annotations\_additional\_hints to new value. |
| `gcloud apihub apis versions operations update` | `--update-mcp-tool-annotations-additional-hints=[UPDATE_MCP_TOOL_ANNOTATIONS_ADDITIONAL_HINTS,...]` | FLAGS | Update mcp\_tool\_annotations\_additional\_hints value or add key value pair. |
| `gcloud apihub apis versions operations update` | `--clear-mcp-tool-annotations-additional-hints` | FLAGS | Clear mcp\_tool\_annotations\_additional\_hints value and set to empty map. |
| `gcloud apihub apis versions operations update` | `--remove-mcp-tool-annotations-additional-hints=REMOVE_MCP_TOOL_ANNOTATIONS_ADDITIONAL_HINTS` | FLAGS | Remove existing value from map mcp\_tool\_annotations\_additional\_hints. |
| `gcloud apihub apis versions operations update` | `--deployments=[DEPLOYMENTS,...]` | FLAGS | IDs of the deployments or fully qualified identifiers for the deployments. |
| `gcloud apihub apis versions operations update` | `--add-deployments=[ADD_DEPLOYMENTS,...]` | FLAGS | IDs of the deployments or fully qualified identifiers for the deployments. |
| `gcloud apihub apis versions operations update` | `--clear-deployments` | FLAGS | Clear deployments value and set to empty list. |
| `gcloud apihub apis versions operations update` | `--remove-deployments=[REMOVE_DEPLOYMENTS,...]` | FLAGS | IDs of the deployments or fully qualified identifiers for the deployments. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`API_ID`, `OPERATION_ID`, `VERSION_ID`), also in their descriptions.
- Corrected from the official docs (examples that give only the command): the examples of `gcloud apihub apis versions operations create` (added: `OPERATION --api=API --version=VERSION`); `gcloud apihub apis versions operations delete` (added: `OPERATION --api=API --location=LOCATION --version=VERSION`); `gcloud apihub apis versions operations describe` (added: `OPERATION --api=API --location=LOCATION --version=VERSION`); `gcloud apihub apis versions operations list` (added: `--version=VERSION --api=API --location=LOCATION`) in `gcloud help` give only the command, without the arguments that the SYNOPSIS requires; the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs: the example of `gcloud apihub apis versions operations create` (built from the SYNOPSIS, see the Corrected line above) names no location, but the help says how the location attribute of `OPERATION` is set ("provide the argument operation on the command line with a fully specified name;" or "provide the argument --location on the command line."; no property gives it a default) and "This must be specified."; it also omits `--http-operation-method` and `--http-operation-path`, whose descriptions say "Note: Even though this field is optional, it is required for `[CreateApiOperation][google.cloud.apihub.v1.ApiHub.CreateApiOperation]` API and we will fail the request if not provided." (the reference link markup is in a code span here) The example here adds `--location=LOCATION`, `--http-operation-method=get` (one of the values that the flag description lists; choose the method of the operation) and `--http-operation-path=HTTP_OPERATION_PATH` (the "Complete path relative to server endpoint"). (Adapted; the parse was checked with gcloud 593.0.0, the service behavior was not).
- Corrected from the official docs: the `--details-deprecated` description of `gcloud apihub apis versions operations create` and the `--[no-]details-deprecated` description of `gcloud apihub apis versions operations update` read "For OpenAPI spec, this will be set if operation.deprecated" followed by a backtick (U+0060) and "is marked as true in the spec.", with no backtick before `operation.deprecated`; the API Hub Discovery document (`apihub.v1`, the `deprecated` field of `GoogleCloudApihubV1OperationDetails`) writes `operation.deprecated` and `true` as code spans, so this page restores the opening backtick before `operation.deprecated` (the help text drops the backticks around `true`, which this page leaves as is).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/apis/versions/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
