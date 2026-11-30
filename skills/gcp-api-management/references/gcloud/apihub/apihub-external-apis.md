---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/external-apis
---

# gcloud apihub external-apis

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apihub external-apis create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the `create` example passes the external API ID as the positional argument (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub external-apis create - create an External Api

SYNOPSIS
    gcloud apihub external-apis create (EXTERNAL_API : --location=LOCATION)
        --display-name=DISPLAY_NAME [--attributes=[ATTRIBUTES,...]]
        [--description=DESCRIPTION]
        [--documentation-external-uri=DOCUMENTATION_EXTERNAL_URI]
        [--endpoints=[ENDPOINTS,...]] [--paths=[PATHS,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an external api

EXAMPLES
    To create an external API with the ID my-external-api, run:

        $ gcloud apihub external-apis create \
            my-external-api \
            --display-name="My External API" --project=PROJECT_ID \
            --location=us-central1

POSITIONAL ARGUMENTS
     ExternalApi resource - Identifier. Format:
     projects/{project}/locations/{location}/externalApi/{externalApi}. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument external_api on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       EXTERNAL_API
          ID of the externalApi or fully qualified identifier for the
          externalApi.

          To set the external_api attribute:
          + provide the argument external_api on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the externalApi resource.

          To set the location attribute:
          + provide the argument external_api on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        Display name of the external API. Max length is 63 characters (Unicode
        Code Points).

OPTIONAL FLAGS
     --attributes=[ATTRIBUTES,...]
        The list of user defined attributes associated with the Version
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
        Description of the external API. Max length is 2000 characters (Unicode
        Code Points).

     Documentation details.

     --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI
        The uri of the externally hosted documentation.

     --endpoints=[ENDPOINTS,...]
        List of endpoints on which this API is accessible.

     --paths=[PATHS,...]
        List of paths served by this API.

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

        $ gcloud alpha apihub external-apis create
```

### gcloud apihub external-apis delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`EXTERNAL_API_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub external-apis delete - delete an External Api

SYNOPSIS
    gcloud apihub external-apis delete (EXTERNAL_API : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an external api

EXAMPLES
    To delete an external API with the ID EXTERNAL_API_ID, run:

        $ gcloud apihub external-apis delete EXTERNAL_API_ID \
            --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     ExternalApi resource - The name of the External API resource to delete.
     Format: projects/{project}/locations/{location}/externalApis/{externalApi}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument external_api on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       EXTERNAL_API
          ID of the externalApi or fully qualified identifier for the
          externalApi.

          To set the external_api attribute:
          + provide the argument external_api on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the externalApi resource.

          To set the location attribute:
          + provide the argument external_api on the command line with a
            fully specified name;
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

        $ gcloud alpha apihub external-apis delete
```

### gcloud apihub external-apis describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`EXTERNAL_API_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub external-apis describe - describe an External Api

SYNOPSIS
    gcloud apihub external-apis describe (EXTERNAL_API : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an external api

EXAMPLES
    To describe an external API with the ID EXTERNAL_API_ID, run:

        $ gcloud apihub external-apis describe EXTERNAL_API_ID \
            --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     ExternalApi resource - The name of the External API resource to retrieve.
     Format: projects/{project}/locations/{location}/externalApis/{externalApi}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument external_api on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       EXTERNAL_API
          ID of the externalApi or fully qualified identifier for the
          externalApi.

          To set the external_api attribute:
          + provide the argument external_api on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the externalApi resource.

          To set the location attribute:
          + provide the argument external_api on the command line with a
            fully specified name;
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

        $ gcloud alpha apihub external-apis describe
```

### gcloud apihub external-apis list

```text
NAME
    gcloud apihub external-apis list - list External Apis

SYNOPSIS
    gcloud apihub external-apis list --location=LOCATION [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List external apis

EXAMPLES
    To list all external APIs in project my-project and location us-central1,
    run:

        $ gcloud apihub external-apis list --project=my-project \
            --location=us-central1

REQUIRED FLAGS
     Location resource - The parent, which owns this collection of External API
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

        $ gcloud alpha apihub external-apis list
```

### gcloud apihub external-apis update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`EXTERNAL_API_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub external-apis update - update an External Api

SYNOPSIS
    gcloud apihub external-apis update (EXTERNAL_API : --location=LOCATION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--attributes=[ATTRIBUTES,...]
          | --update-attributes=[UPDATE_ATTRIBUTES,...] --clear-attributes
          | --remove-attributes=REMOVE_ATTRIBUTES]
        [--clear-documentation
          --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI]
        [--endpoints=[ENDPOINTS,...]
          | --add-endpoints=[ADD_ENDPOINTS,...] --clear-endpoints
          | --remove-endpoints=[REMOVE_ENDPOINTS,...]]
        [--paths=[PATHS,...] | --add-paths=[ADD_PATHS,...] --clear-paths
          | --remove-paths=[REMOVE_PATHS,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an external api

EXAMPLES
    To update the display name of an external API with the ID EXTERNAL_API_ID,
    run:

        $ gcloud apihub external-apis update EXTERNAL_API_ID \
            --display-name="New External API Name" --project=PROJECT_ID \
            --location=us-central1

POSITIONAL ARGUMENTS
     ExternalApi resource - Identifier. Format:
     projects/{project}/locations/{location}/externalApi/{externalApi}. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument external_api on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       EXTERNAL_API
          ID of the externalApi or fully qualified identifier for the
          externalApi.

          To set the external_api attribute:
          + provide the argument external_api on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the externalApi resource.

          To set the location attribute:
          + provide the argument external_api on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --description=DESCRIPTION
        Description of the external API. Max length is 2000 characters (Unicode
        Code Points).

     --display-name=DISPLAY_NAME
        Display name of the external API. Max length is 63 characters (Unicode
        Code Points).

     Update attributes.

     At most one of these can be specified:

       --attributes=[ATTRIBUTES,...]
          Set attributes to new value. The list of user defined attributes
          associated with the Version resource. The key is the attribute name.
          It will be of the format:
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
            defined attributes associated with the Version resource. The key is
            the attribute name. It will be of the format:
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

     Documentation details.

     --clear-documentation
        Set googleCloudApihubV1ExternalApi.documentation back to default value.

     --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI
        The uri of the externally hosted documentation.

     Update endpoints.

     At most one of these can be specified:

       --endpoints=[ENDPOINTS,...]
          Set endpoints to new value.

       Or at least one of these can be specified:

         --add-endpoints=[ADD_ENDPOINTS,...]
            Add new value to endpoints list.

         At most one of these can be specified:

           --clear-endpoints
              Clear endpoints value and set to empty list.

           --remove-endpoints=[REMOVE_ENDPOINTS,...]
              Remove existing value from endpoints list.

     Update paths.

     At most one of these can be specified:

       --paths=[PATHS,...]
          Set paths to new value.

       Or at least one of these can be specified:

         --add-paths=[ADD_PATHS,...]
            Add new value to paths list.

         At most one of these can be specified:

           --clear-paths
              Clear paths value and set to empty list.

           --remove-paths=[REMOVE_PATHS,...]
              Remove existing value from paths list.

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

        $ gcloud alpha apihub external-apis update
```

### gcloud alpha apihub external-apis create

```text
NAME
    gcloud alpha apihub external-apis create - create an External Api

SYNOPSIS
    gcloud alpha apihub external-apis create
        (EXTERNAL_API : --location=LOCATION) --display-name=DISPLAY_NAME
        [--attributes=[ATTRIBUTES,...]] [--description=DESCRIPTION]
        [--documentation-external-uri=DOCUMENTATION_EXTERNAL_URI]
        [--endpoints=[ENDPOINTS,...]] [--paths=[PATHS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub external-apis delete

```text
NAME
    gcloud alpha apihub external-apis delete - delete an External Api

SYNOPSIS
    gcloud alpha apihub external-apis delete
        (EXTERNAL_API : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub external-apis describe

```text
NAME
    gcloud alpha apihub external-apis describe - describe an External Api

SYNOPSIS
    gcloud alpha apihub external-apis describe
        (EXTERNAL_API : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub external-apis list

```text
NAME
    gcloud alpha apihub external-apis list - list External Apis

SYNOPSIS
    gcloud alpha apihub external-apis list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub external-apis update

```text
NAME
    gcloud alpha apihub external-apis update - update an External Api

SYNOPSIS
    gcloud alpha apihub external-apis update
        (EXTERNAL_API : --location=LOCATION) [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME]
        [--attributes=[ATTRIBUTES,...]
          | --update-attributes=[UPDATE_ATTRIBUTES,...] --clear-attributes
          | --remove-attributes=REMOVE_ATTRIBUTES]
        [--clear-documentation
          --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI]
        [--endpoints=[ENDPOINTS,...]
          | --add-endpoints=[ADD_ENDPOINTS,...] --clear-endpoints
          | --remove-endpoints=[REMOVE_ENDPOINTS,...]]
        [--paths=[PATHS,...] | --add-paths=[ADD_PATHS,...] --clear-paths
          | --remove-paths=[REMOVE_PATHS,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apihub external-apis create` | `EXTERNAL_API` | POSITIONAL ARGUMENTS | ID of the externalApi or fully qualified identifier for the externalApi. |
| `gcloud apihub external-apis create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the externalApi resource. |
| `gcloud apihub external-apis create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Display name of the external API. |
| `gcloud apihub external-apis create` | `--attributes=[ATTRIBUTES,...]` | OPTIONAL FLAGS | The list of user defined attributes associated with the Version resource. |
| `gcloud apihub external-apis create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the external API. |
| `gcloud apihub external-apis create` | `--documentation-external-uri=DOCUMENTATION_EXTERNAL_URI` | OPTIONAL FLAGS | The uri of the externally hosted documentation. |
| `gcloud apihub external-apis create` | `--endpoints=[ENDPOINTS,...]` | OPTIONAL FLAGS | List of endpoints on which this API is accessible. |
| `gcloud apihub external-apis create` | `--paths=[PATHS,...]` | OPTIONAL FLAGS | List of paths served by this API. |
| `gcloud apihub external-apis delete` | `EXTERNAL_API` | POSITIONAL ARGUMENTS | ID of the externalApi or fully qualified identifier for the externalApi. |
| `gcloud apihub external-apis delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the externalApi resource. |
| `gcloud apihub external-apis describe` | `EXTERNAL_API` | POSITIONAL ARGUMENTS | ID of the externalApi or fully qualified identifier for the externalApi. |
| `gcloud apihub external-apis describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the externalApi resource. |
| `gcloud apihub external-apis list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud apihub external-apis list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud apihub external-apis list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud apihub external-apis list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud apihub external-apis list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud apihub external-apis list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud apihub external-apis update` | `EXTERNAL_API` | POSITIONAL ARGUMENTS | ID of the externalApi or fully qualified identifier for the externalApi. |
| `gcloud apihub external-apis update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the externalApi resource. |
| `gcloud apihub external-apis update` | `--description=DESCRIPTION` | FLAGS | Description of the external API. |
| `gcloud apihub external-apis update` | `--display-name=DISPLAY_NAME` | FLAGS | Display name of the external API. |
| `gcloud apihub external-apis update` | `--attributes=[ATTRIBUTES,...]` | FLAGS | Set attributes to new value. |
| `gcloud apihub external-apis update` | `--update-attributes=[UPDATE_ATTRIBUTES,...]` | FLAGS | Update attributes value or add key value pair. |
| `gcloud apihub external-apis update` | `--clear-attributes` | FLAGS | Clear attributes value and set to empty map. |
| `gcloud apihub external-apis update` | `--remove-attributes=REMOVE_ATTRIBUTES` | FLAGS | Remove existing value from map attributes. |
| `gcloud apihub external-apis update` | `--clear-documentation` | FLAGS | Set googleCloudApihubV1ExternalApi.documentation back to default value. |
| `gcloud apihub external-apis update` | `--documentation-external-uri=DOCUMENTATION_EXTERNAL_URI` | FLAGS | The uri of the externally hosted documentation. |
| `gcloud apihub external-apis update` | `--endpoints=[ENDPOINTS,...]` | FLAGS | Set endpoints to new value. |
| `gcloud apihub external-apis update` | `--add-endpoints=[ADD_ENDPOINTS,...]` | FLAGS | Add new value to endpoints list. |
| `gcloud apihub external-apis update` | `--clear-endpoints` | FLAGS | Clear endpoints value and set to empty list. |
| `gcloud apihub external-apis update` | `--remove-endpoints=[REMOVE_ENDPOINTS,...]` | FLAGS | Remove existing value from endpoints list. |
| `gcloud apihub external-apis update` | `--paths=[PATHS,...]` | FLAGS | Set paths to new value. |
| `gcloud apihub external-apis update` | `--add-paths=[ADD_PATHS,...]` | FLAGS | Add new value to paths list. |
| `gcloud apihub external-apis update` | `--clear-paths` | FLAGS | Clear paths value and set to empty list. |
| `gcloud apihub external-apis update` | `--remove-paths=[REMOVE_PATHS,...]` | FLAGS | Remove existing value from paths list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`EXTERNAL_API_ID`), also in their descriptions.
- Corrected from the official docs: the example of `gcloud apihub external-apis create` in `gcloud help` passes the new ID as `--external-api=my-external-api`, but the SYNOPSIS takes it as the positional `EXTERNAL_API` and gcloud 593.0.0 rejects the example ("unrecognized arguments: --external-api=my-external-api"); the command definition in gcloud 593.0.0 (`lib/surface/apihub/external_apis/_partials/_create_ga.yaml`) maps that positional argument to `externalApiId`. This page passes `my-external-api` as the positional argument (Adapted; the parse was checked with gcloud 593.0.0, the service behavior was not).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/external-apis (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
