---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/dependencies
---

# gcloud apihub dependencies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apihub dependencies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`API_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the `create` example passes the dependency ID as the positional argument and the operation names with `--consumer-operation-resource-name` / `--supplier-operation-resource-name` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub dependencies create - create a Dependency

SYNOPSIS
    gcloud apihub dependencies create (DEPENDENCY : --location=LOCATION)
        (--consumer-external-api-resource-name=CONSUMER_EXTERNAL_API_RESOURCE_NAME | --consumer-operation-resource-name=CONSUMER_OPERATION_RESOURCE_NAME)
        (--supplier-external-api-resource-name=SUPPLIER_EXTERNAL_API_RESOURCE_NAME | --supplier-operation-resource-name=SUPPLIER_OPERATION_RESOURCE_NAME)
        [--attributes=[ATTRIBUTES,...]] [--description=DESCRIPTION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a dependency

    Note: The positional argument for Dependency ID is currently not supported.
    Please use the --dependency flag to specify the Dependency ID.

EXAMPLES
    To create a dependency with the ID my-dependency, run:

        $ gcloud apihub dependencies create my-dependency \
            --consumer-operation-resource-name=projects/PROJECT_ID/locations/us-central1/apis/API_ID/versions/v1/operations/get-users \
            --supplier-operation-resource-name=projects/PROJECT_ID/locations/us-central1/apis/other-api/versions/v1/operations/list-items --project=PROJECT_ID \
            --location=us-central1

POSITIONAL ARGUMENTS
     Dependency resource - Identifier. The name of the dependency in the API
     Hub.

     Format: projects/{project}/locations/{location}/dependencies/{dependency}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument dependency on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DEPENDENCY
          ID of the dependency or fully qualified identifier for the
          dependency.

          To set the dependency attribute:
          + provide the argument dependency on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the dependency resource.

          To set the location attribute:
          + provide the argument dependency on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     Reference to an entity participating in a dependency.

     This must be specified.

       Arguments for the identifier.

       At most one of these can be specified:

         --consumer-external-api-resource-name=CONSUMER_EXTERNAL_API_RESOURCE_NAME
            The resource name of an external API in the API Hub.

            Format:
            projects/{project}/locations/{location}/externalApis/{external_api}

         --consumer-operation-resource-name=CONSUMER_OPERATION_RESOURCE_NAME
            The resource name of an operation in the API Hub.

            Format:
            projects/{project}/locations/{location}/apis/{api}/versions/{version}/operations/{operation}

     Reference to an entity participating in a dependency.

     This must be specified.

       Arguments for the identifier.

       At most one of these can be specified:

         --supplier-external-api-resource-name=SUPPLIER_EXTERNAL_API_RESOURCE_NAME
            The resource name of an external API in the API Hub.

            Format:
            projects/{project}/locations/{location}/externalApis/{external_api}

         --supplier-operation-resource-name=SUPPLIER_OPERATION_RESOURCE_NAME
            The resource name of an operation in the API Hub.

            Format:
            projects/{project}/locations/{location}/apis/{api}/versions/{version}/operations/{operation}

OPTIONAL FLAGS
     --attributes=[ATTRIBUTES,...]
        The list of user defined attributes associated with the dependency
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

     --description=DESCRIPTION
        Human readable description corresponding of the dependency.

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

        $ gcloud alpha apihub dependencies create
```

### gcloud apihub dependencies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DEPENDENCY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub dependencies delete - delete a Dependency

SYNOPSIS
    gcloud apihub dependencies delete (DEPENDENCY : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a dependency

EXAMPLES
    To delete a dependency with the ID DEPENDENCY_ID, run:

        $ gcloud apihub dependencies delete DEPENDENCY_ID \
            --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     Dependency resource - The name of the dependency resource to delete.
     Format: projects/{project}/locations/{location}/dependencies/{dependency}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument dependency on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DEPENDENCY
          ID of the dependency or fully qualified identifier for the
          dependency.

          To set the dependency attribute:
          + provide the argument dependency on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the dependency resource.

          To set the location attribute:
          + provide the argument dependency on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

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

        $ gcloud alpha apihub dependencies delete
```

### gcloud apihub dependencies describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DEPENDENCY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub dependencies describe - describe a Dependency

SYNOPSIS
    gcloud apihub dependencies describe (DEPENDENCY : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a dependency

EXAMPLES
    To describe a dependency with the ID DEPENDENCY_ID, run:

        $ gcloud apihub dependencies describe DEPENDENCY_ID \
            --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     Dependency resource - The name of the dependency resource to retrieve.
     Format: projects/{project}/locations/{location}/dependencies/{dependency}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument dependency on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DEPENDENCY
          ID of the dependency or fully qualified identifier for the
          dependency.

          To set the dependency attribute:
          + provide the argument dependency on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the dependency resource.

          To set the location attribute:
          + provide the argument dependency on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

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

        $ gcloud alpha apihub dependencies describe
```

### gcloud apihub dependencies list

```text
NAME
    gcloud apihub dependencies list - list Dependencies

SYNOPSIS
    gcloud apihub dependencies list --location=LOCATION [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List dependencies

EXAMPLES
    To list all dependencies in project my-project and location us-central1,
    run:

        $ gcloud apihub dependencies list --project=my-project \
            --location=us-central1

REQUIRED FLAGS
     Location resource - The parent which owns this collection of dependency
     resources. Format: projects/{project}/locations/{location} This represents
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
    This command uses the apihub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub

NOTES
    This variant is also available:

        $ gcloud alpha apihub dependencies list
```

### gcloud apihub dependencies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DEPENDENCY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub dependencies update - update a Dependency

SYNOPSIS
    gcloud apihub dependencies update (DEPENDENCY : --location=LOCATION)
        [--description=DESCRIPTION]
        [--attributes=[ATTRIBUTES,...]
          | --update-attributes=[UPDATE_ATTRIBUTES,...] --clear-attributes
          | --remove-attributes=REMOVE_ATTRIBUTES] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a dependency

EXAMPLES
    To update the description of a dependency with the ID DEPENDENCY_ID, run:

        $ gcloud apihub dependencies update DEPENDENCY_ID \
            --description="New Description" --project=PROJECT_ID \
            --location=us-central1

POSITIONAL ARGUMENTS
     Dependency resource - Identifier. The name of the dependency in the API
     Hub.

     Format: projects/{project}/locations/{location}/dependencies/{dependency}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument dependency on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DEPENDENCY
          ID of the dependency or fully qualified identifier for the
          dependency.

          To set the dependency attribute:
          + provide the argument dependency on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the dependency resource.

          To set the location attribute:
          + provide the argument dependency on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --description=DESCRIPTION
        Human readable description corresponding of the dependency.

     Update attributes.

     At most one of these can be specified:

       --attributes=[ATTRIBUTES,...]
          Set attributes to new value. The list of user defined attributes
          associated with the dependency resource. The key is the attribute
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
            defined attributes associated with the dependency resource. The key
            is the attribute name. It will be of the format:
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

        $ gcloud alpha apihub dependencies update
```

### gcloud alpha apihub dependencies create

```text
NAME
    gcloud alpha apihub dependencies create - create a Dependency

SYNOPSIS
    gcloud alpha apihub dependencies create (DEPENDENCY : --location=LOCATION)
        (--consumer-external-api-resource-name=CONSUMER_EXTERNAL_API_RESOURCE_NAME | --consumer-operation-resource-name=CONSUMER_OPERATION_RESOURCE_NAME)
        (--supplier-external-api-resource-name=SUPPLIER_EXTERNAL_API_RESOURCE_NAME | --supplier-operation-resource-name=SUPPLIER_OPERATION_RESOURCE_NAME)
        [--attributes=[ATTRIBUTES,...]] [--description=DESCRIPTION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub dependencies delete

```text
NAME
    gcloud alpha apihub dependencies delete - delete a Dependency

SYNOPSIS
    gcloud alpha apihub dependencies delete (DEPENDENCY : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub dependencies describe

```text
NAME
    gcloud alpha apihub dependencies describe - describe a Dependency

SYNOPSIS
    gcloud alpha apihub dependencies describe
        (DEPENDENCY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub dependencies list

```text
NAME
    gcloud alpha apihub dependencies list - list Dependencies

SYNOPSIS
    gcloud alpha apihub dependencies list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub dependencies update

```text
NAME
    gcloud alpha apihub dependencies update - update a Dependency

SYNOPSIS
    gcloud alpha apihub dependencies update (DEPENDENCY : --location=LOCATION)
        [--description=DESCRIPTION]
        [--attributes=[ATTRIBUTES,...]
          | --update-attributes=[UPDATE_ATTRIBUTES,...] --clear-attributes
          | --remove-attributes=REMOVE_ATTRIBUTES] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apihub dependencies create` | `DEPENDENCY` | POSITIONAL ARGUMENTS | ID of the dependency or fully qualified identifier for the dependency. |
| `gcloud apihub dependencies create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the dependency resource. |
| `gcloud apihub dependencies create` | `--consumer-external-api-resource-name=CONSUMER_EXTERNAL_API_RESOURCE_NAME` | REQUIRED FLAGS | The resource name of an external API in the API Hub. |
| `gcloud apihub dependencies create` | `--consumer-operation-resource-name=CONSUMER_OPERATION_RESOURCE_NAME` | REQUIRED FLAGS | The resource name of an operation in the API Hub. |
| `gcloud apihub dependencies create` | `--supplier-external-api-resource-name=SUPPLIER_EXTERNAL_API_RESOURCE_NAME` | REQUIRED FLAGS | The resource name of an external API in the API Hub. |
| `gcloud apihub dependencies create` | `--supplier-operation-resource-name=SUPPLIER_OPERATION_RESOURCE_NAME` | REQUIRED FLAGS | The resource name of an operation in the API Hub. |
| `gcloud apihub dependencies create` | `--attributes=[ATTRIBUTES,...]` | OPTIONAL FLAGS | The list of user defined attributes associated with the dependency resource. |
| `gcloud apihub dependencies create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Human readable description corresponding of the dependency. |
| `gcloud apihub dependencies delete` | `DEPENDENCY` | POSITIONAL ARGUMENTS | ID of the dependency or fully qualified identifier for the dependency. |
| `gcloud apihub dependencies delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the dependency resource. |
| `gcloud apihub dependencies describe` | `DEPENDENCY` | POSITIONAL ARGUMENTS | ID of the dependency or fully qualified identifier for the dependency. |
| `gcloud apihub dependencies describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the dependency resource. |
| `gcloud apihub dependencies list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud apihub dependencies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud apihub dependencies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud apihub dependencies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud apihub dependencies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud apihub dependencies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud apihub dependencies update` | `DEPENDENCY` | POSITIONAL ARGUMENTS | ID of the dependency or fully qualified identifier for the dependency. |
| `gcloud apihub dependencies update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the dependency resource. |
| `gcloud apihub dependencies update` | `--description=DESCRIPTION` | FLAGS | Human readable description corresponding of the dependency. |
| `gcloud apihub dependencies update` | `--attributes=[ATTRIBUTES,...]` | FLAGS | Set attributes to new value. |
| `gcloud apihub dependencies update` | `--update-attributes=[UPDATE_ATTRIBUTES,...]` | FLAGS | Update attributes value or add key value pair. |
| `gcloud apihub dependencies update` | `--clear-attributes` | FLAGS | Clear attributes value and set to empty map. |
| `gcloud apihub dependencies update` | `--remove-attributes=REMOVE_ATTRIBUTES` | FLAGS | Remove existing value from map attributes. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`API_ID`, `DEPENDENCY_ID`), also in their descriptions.
- Corrected from the official docs: the example of `gcloud apihub dependencies create` in `gcloud help` passes the new ID as `--dependency=my-dependency`, but the SYNOPSIS takes it as the positional `DEPENDENCY` and gcloud 593.0.0 rejects the example ("unrecognized arguments: --dependency=my-dependency"); it also passes `--consumer=...` and `--supplier=...`, which gcloud 593.0.0 does not have: the SYNOPSIS requires one of `--consumer-external-api-resource-name` / `--consumer-operation-resource-name` and one of `--supplier-external-api-resource-name` / `--supplier-operation-resource-name`. Both values in the example are operation names (`.../versions/v1/operations/...`), so this page passes them with `--consumer-operation-resource-name` and `--supplier-operation-resource-name`. The DESCRIPTION of the command says "The positional argument for Dependency ID is currently not supported. Please use the --dependency flag to specify the Dependency ID.", but gcloud 593.0.0 has no `--dependency` flag; the command definition (`lib/surface/apihub/dependencies/_partials/_create_ga.yaml`: `is_positional: true`, `request_id_field: dependencyId`) takes the ID only as the positional argument. This page passes `my-dependency` as the positional argument (Adapted; the parse was checked with gcloud 593.0.0, the service behavior was not).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/dependencies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
