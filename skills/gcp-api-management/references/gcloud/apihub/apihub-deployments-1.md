---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/deployments
---

# gcloud apihub deployments (part 1/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apihub deployments create

Adapted (not in the official docs): in this help text, the `create` example is removed (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub deployments create - create a Deployment

SYNOPSIS
    gcloud apihub deployments create (DEPLOYMENT : --location=LOCATION)
        --display-name=DISPLAY_NAME --endpoints=[ENDPOINTS,...]
        --resource-uri=RESOURCE_URI
        (--deployment-type-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --deployment-type-json-values=[DEPLOYMENT_TYPE_JSON_VALUES,...]
          | --deployment-type-string-values=[DEPLOYMENT_TYPE_STRING_VALUES,...]
          | --deployment-type-uri-values=[DEPLOYMENT_TYPE_URI_VALUES,...])
        [--attributes=[ATTRIBUTES,...]] [--description=DESCRIPTION]
        [--documentation-external-uri=DOCUMENTATION_EXTERNAL_URI]
        [--source-environment=SOURCE_ENVIRONMENT]
        [--source-project=SOURCE_PROJECT] [--source-revision=SOURCE_REVISION]
        [--environment-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --environment-json-values=[ENVIRONMENT_JSON_VALUES,...]
          | --environment-string-values=[ENVIRONMENT_STRING_VALUES,...]
          | --environment-uri-values=[ENVIRONMENT_URI_VALUES,...]]
        [--management-url-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --management-url-json-values=[MANAGEMENT_URL_JSON_VALUES,...]
          | --management-url-string-values=[MANAGEMENT_URL_STRING_VALUES,...]
          | --management-url-uri-values=[MANAGEMENT_URL_URI_VALUES,...]]
        [--slo-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --slo-json-values=[SLO_JSON_VALUES,...]
          | --slo-string-values=[SLO_STRING_VALUES,...]
          | --slo-uri-values=[SLO_URI_VALUES,...]]
        [--source-uri-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --source-uri-json-values=[SOURCE_URI_JSON_VALUES,...]
          | --source-uri-string-values=[SOURCE_URI_STRING_VALUES,...]
          | --source-uri-values=[SOURCE_URI_VALUES,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a deployment

POSITIONAL ARGUMENTS
     Deployment resource - Identifier. The name of the deployment.

     Format: projects/{project}/locations/{location}/deployments/{deployment}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument deployment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DEPLOYMENT
          ID of the deployment or fully qualified identifier for the
          deployment.

          To set the deployment attribute:
          + provide the argument deployment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the deployment resource.

          To set the location attribute:
          + provide the argument deployment on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        The display name of the deployment.

     --endpoints=[ENDPOINTS,...]
        The endpoints at which this deployment resource is listening for API
        requests. This could be a list of complete URIs, hostnames or an IP
        addresses.

     --resource-uri=RESOURCE_URI
        The resource URI identifies the deployment within its gateway. For
        Apigee gateways, its recommended to use the format:
        organizations/{org}/environments/{env}/apis/{api}. For ex: if a proxy
        with name orders is deployed in staging environment of cymbal
        organization, the resource URI would be:
        organizations/cymbal/environments/staging/apis/orders.

     The attribute values associated with resource.

     This must be specified.

       Arguments for the Value.

       At most one of these can be specified:

         The attribute values of data type enum.

         --deployment-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
            Required, The attribute values in case attribute data type is enum.

             description
                The detailed description of the allowed value.

             displayName
                The display name of the allowed value.

             id
                The ID of the allowed value.
                o If provided, the same will be used. The service will throw
                  an error if the specified id is already used by another
                  allowed value in the same attribute resource.
                o If not provided, a system generated id derived from the
                  display name will be used. In this case, the service will
                  handle conflict resolution by adding a system generated
                  suffix in case of duplicates.

                This value should be 4-63 characters, and valid characters are
                /[a-z][0-9]-/.

             immutable
                When set to true, the allowed value cannot be updated or
                deleted by the user. It can only be true for System defined
                attributes.

            Shorthand Example:

                --deployment-type-enum-values=description=string,displayName=string,id=string,immutable=boolean --deployment-type-enum-values=description=string,displayName=string,id=string,immutable=boolean

            JSON Example:

                --deployment-type-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

            File Example:

                --deployment-type-enum-values=path_to_file.(yaml|json)

         The attribute values of data type string or JSON.

         --deployment-type-json-values=[DEPLOYMENT_TYPE_JSON_VALUES,...]
            The attribute values in case attribute data type is string or JSON.

         The attribute values of data type string or JSON.

         --deployment-type-string-values=[DEPLOYMENT_TYPE_STRING_VALUES,...]
            The attribute values in case attribute data type is string or JSON.

         The attribute values of data type string or JSON.

         --deployment-type-uri-values=[DEPLOYMENT_TYPE_URI_VALUES,...]
            The attribute values in case attribute data type is string or JSON.

OPTIONAL FLAGS
     --attributes=[ATTRIBUTES,...]
        The list of user defined attributes associated with the deployment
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
        The description of the deployment.

     Documentation details.

     --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI
        The uri of the externally hosted documentation.

     --source-environment=SOURCE_ENVIRONMENT
        The environment at source for the deployment. For example: prod, dev,
        staging, etc.

     --source-project=SOURCE_PROJECT
        The project to which the deployment belongs. For Google Cloud gateways,
        this will refer to the project identifier. For others like Edge/OPDK,
        this will refer to the org identifier.

     --source-revision=SOURCE_REVISION
        A revision identifier for the underlying gateway configuration that
        this deployment serves. For Apigee gateway variants, this is typically
        the proxy revision number populated automatically when the deployment
        is discovered.

     The attribute values associated with resource.

     Arguments for the Value.

     At most one of these can be specified:

       The attribute values of data type enum.

       --environment-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          Required, The attribute values in case attribute data type is enum.

           description
              The detailed description of the allowed value.

           displayName
              The display name of the allowed value.

           id
              The ID of the allowed value.
              - If provided, the same will be used. The service will throw an
                error if the specified id is already used by another allowed
                value in the same attribute resource.
              - If not provided, a system generated id derived from the
                display name will be used. In this case, the service will
                handle conflict resolution by adding a system generated suffix
                in case of duplicates.

              This value should be 4-63 characters, and valid characters are
              /[a-z][0-9]-/.

           immutable
              When set to true, the allowed value cannot be updated or deleted
              by the user. It can only be true for System defined attributes.

          Shorthand Example:

              --environment-enum-values=description=string,displayName=string,id=string,immutable=boolean --environment-enum-values=description=string,displayName=string,id=string,immutable=boolean

          JSON Example:

              --environment-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

          File Example:

              --environment-enum-values=path_to_file.(yaml|json)

       The attribute values of data type string or JSON.

       --environment-json-values=[ENVIRONMENT_JSON_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --environment-string-values=[ENVIRONMENT_STRING_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --environment-uri-values=[ENVIRONMENT_URI_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

     The attribute values associated with resource.

     Arguments for the Value.

     At most one of these can be specified:

       The attribute values of data type enum.

       --management-url-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          Required, The attribute values in case attribute data type is enum.

           description
              The detailed description of the allowed value.

           displayName
              The display name of the allowed value.

           id
              The ID of the allowed value.
              - If provided, the same will be used. The service will throw an
                error if the specified id is already used by another allowed
                value in the same attribute resource.
              - If not provided, a system generated id derived from the
                display name will be used. In this case, the service will
                handle conflict resolution by adding a system generated suffix
                in case of duplicates.

              This value should be 4-63 characters, and valid characters are
              /[a-z][0-9]-/.

           immutable
              When set to true, the allowed value cannot be updated or deleted
              by the user. It can only be true for System defined attributes.

          Shorthand Example:

              --management-url-enum-values=description=string,displayName=string,id=string,immutable=boolean --management-url-enum-values=description=string,displayName=string,id=string,immutable=boolean

          JSON Example:

              --management-url-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

          File Example:

              --management-url-enum-values=path_to_file.(yaml|json)

       The attribute values of data type string or JSON.

       --management-url-json-values=[MANAGEMENT_URL_JSON_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --management-url-string-values=[MANAGEMENT_URL_STRING_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --management-url-uri-values=[MANAGEMENT_URL_URI_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

     The attribute values associated with resource.

     Arguments for the Value.

     At most one of these can be specified:

       The attribute values of data type enum.

       --slo-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          Required, The attribute values in case attribute data type is enum.

           description
              The detailed description of the allowed value.

           displayName
              The display name of the allowed value.

           id
              The ID of the allowed value.
              - If provided, the same will be used. The service will throw an
                error if the specified id is already used by another allowed
                value in the same attribute resource.
              - If not provided, a system generated id derived from the
                display name will be used. In this case, the service will
                handle conflict resolution by adding a system generated suffix
                in case of duplicates.

              This value should be 4-63 characters, and valid characters are
              /[a-z][0-9]-/.

           immutable
              When set to true, the allowed value cannot be updated or deleted
              by the user. It can only be true for System defined attributes.

          Shorthand Example:

              --slo-enum-values=description=string,displayName=string,id=string,immutable=boolean --slo-enum-values=description=string,displayName=string,id=string,immutable=boolean

          JSON Example:

              --slo-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

          File Example:

              --slo-enum-values=path_to_file.(yaml|json)

       The attribute values of data type string or JSON.

       --slo-json-values=[SLO_JSON_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --slo-string-values=[SLO_STRING_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --slo-uri-values=[SLO_URI_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

     The attribute values associated with resource.

     Arguments for the Value.

     At most one of these can be specified:

       The attribute values of data type enum.

       --source-uri-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          Required, The attribute values in case attribute data type is enum.

           description
              The detailed description of the allowed value.

           displayName
              The display name of the allowed value.

           id
              The ID of the allowed value.
              - If provided, the same will be used. The service will throw an
                error if the specified id is already used by another allowed
                value in the same attribute resource.
              - If not provided, a system generated id derived from the
                display name will be used. In this case, the service will
                handle conflict resolution by adding a system generated suffix
                in case of duplicates.

              This value should be 4-63 characters, and valid characters are
              /[a-z][0-9]-/.

           immutable
              When set to true, the allowed value cannot be updated or deleted
              by the user. It can only be true for System defined attributes.

          Shorthand Example:

              --source-uri-enum-values=description=string,displayName=string,id=string,immutable=boolean --source-uri-enum-values=description=string,displayName=string,id=string,immutable=boolean

          JSON Example:

              --source-uri-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

          File Example:

              --source-uri-enum-values=path_to_file.(yaml|json)

       The attribute values of data type string or JSON.

       --source-uri-json-values=[SOURCE_URI_JSON_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --source-uri-string-values=[SOURCE_URI_STRING_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --source-uri-values=[SOURCE_URI_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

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

        $ gcloud alpha apihub deployments create
```

### gcloud apihub deployments delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DEPLOYMENT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub deployments delete - delete a Deployment

SYNOPSIS
    gcloud apihub deployments delete (DEPLOYMENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a deployment

EXAMPLES
    To delete a deployment with the ID DEPLOYMENT_ID, run:

        $ gcloud apihub deployments delete DEPLOYMENT_ID \
            --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     Deployment resource - The name of the deployment resource to delete.
     Format: projects/{project}/locations/{location}/deployments/{deployment}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument deployment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DEPLOYMENT
          ID of the deployment or fully qualified identifier for the
          deployment.

          To set the deployment attribute:
          + provide the argument deployment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the deployment resource.

          To set the location attribute:
          + provide the argument deployment on the command line with a fully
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

        $ gcloud alpha apihub deployments delete
```

### gcloud apihub deployments describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DEPLOYMENT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub deployments describe - describe a Deployment

SYNOPSIS
    gcloud apihub deployments describe (DEPLOYMENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a deployment

EXAMPLES
    To describe a deployment with the ID DEPLOYMENT_ID, run:

        $ gcloud apihub deployments describe DEPLOYMENT_ID \
            --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     Deployment resource - The name of the deployment resource to retrieve.
     Format: projects/{project}/locations/{location}/deployments/{deployment}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument deployment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DEPLOYMENT
          ID of the deployment or fully qualified identifier for the
          deployment.

          To set the deployment attribute:
          + provide the argument deployment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the deployment resource.

          To set the location attribute:
          + provide the argument deployment on the command line with a fully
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

        $ gcloud alpha apihub deployments describe
```

### gcloud apihub deployments list

```text
NAME
    gcloud apihub deployments list - list Deployments

SYNOPSIS
    gcloud apihub deployments list --location=LOCATION [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List deployments

EXAMPLES
    To list all deployments in project my-project and location us-central1,
    run:

        $ gcloud apihub deployments list --project=my-project \
            --location=us-central1

REQUIRED FLAGS
     Location resource - The parent, which owns this collection of deployment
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

        $ gcloud alpha apihub deployments list
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apihub deployments create` | `DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the deployment or fully qualified identifier for the deployment. |
| `gcloud apihub deployments create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the deployment resource. |
| `gcloud apihub deployments create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | The display name of the deployment. |
| `gcloud apihub deployments create` | `--endpoints=[ENDPOINTS,...]` | REQUIRED FLAGS | The endpoints at which this deployment resource is listening for API requests. |
| `gcloud apihub deployments create` | `--resource-uri=RESOURCE_URI` | REQUIRED FLAGS | The resource URI identifies the deployment within its gateway. |
| `gcloud apihub deployments create` | `--deployment-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | REQUIRED FLAGS | Required, The attribute values in case attribute data type is enum. |
| `gcloud apihub deployments create` | `--deployment-type-json-values=[DEPLOYMENT_TYPE_JSON_VALUES,...]` | REQUIRED FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments create` | `--deployment-type-string-values=[DEPLOYMENT_TYPE_STRING_VALUES,...]` | REQUIRED FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments create` | `--deployment-type-uri-values=[DEPLOYMENT_TYPE_URI_VALUES,...]` | REQUIRED FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments create` | `--attributes=[ATTRIBUTES,...]` | OPTIONAL FLAGS | The list of user defined attributes associated with the deployment resource. |
| `gcloud apihub deployments create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The description of the deployment. |
| `gcloud apihub deployments create` | `--documentation-external-uri=DOCUMENTATION_EXTERNAL_URI` | OPTIONAL FLAGS | The uri of the externally hosted documentation. |
| `gcloud apihub deployments create` | `--source-environment=SOURCE_ENVIRONMENT` | OPTIONAL FLAGS | The environment at source for the deployment. |
| `gcloud apihub deployments create` | `--source-project=SOURCE_PROJECT` | OPTIONAL FLAGS | The project to which the deployment belongs. |
| `gcloud apihub deployments create` | `--source-revision=SOURCE_REVISION` | OPTIONAL FLAGS | A revision identifier for the underlying gateway configuration that this deployment serves. |
| `gcloud apihub deployments create` | `--environment-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | OPTIONAL FLAGS | Required, The attribute values in case attribute data type is enum. |
| `gcloud apihub deployments create` | `--environment-json-values=[ENVIRONMENT_JSON_VALUES,...]` | OPTIONAL FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments create` | `--environment-string-values=[ENVIRONMENT_STRING_VALUES,...]` | OPTIONAL FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments create` | `--environment-uri-values=[ENVIRONMENT_URI_VALUES,...]` | OPTIONAL FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments create` | `--management-url-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | OPTIONAL FLAGS | Required, The attribute values in case attribute data type is enum. |
| `gcloud apihub deployments create` | `--management-url-json-values=[MANAGEMENT_URL_JSON_VALUES,...]` | OPTIONAL FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments create` | `--management-url-string-values=[MANAGEMENT_URL_STRING_VALUES,...]` | OPTIONAL FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments create` | `--management-url-uri-values=[MANAGEMENT_URL_URI_VALUES,...]` | OPTIONAL FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments create` | `--slo-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | OPTIONAL FLAGS | Required, The attribute values in case attribute data type is enum. |
| `gcloud apihub deployments create` | `--slo-json-values=[SLO_JSON_VALUES,...]` | OPTIONAL FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments create` | `--slo-string-values=[SLO_STRING_VALUES,...]` | OPTIONAL FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments create` | `--slo-uri-values=[SLO_URI_VALUES,...]` | OPTIONAL FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments create` | `--source-uri-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | OPTIONAL FLAGS | Required, The attribute values in case attribute data type is enum. |
| `gcloud apihub deployments create` | `--source-uri-json-values=[SOURCE_URI_JSON_VALUES,...]` | OPTIONAL FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments create` | `--source-uri-string-values=[SOURCE_URI_STRING_VALUES,...]` | OPTIONAL FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments create` | `--source-uri-values=[SOURCE_URI_VALUES,...]` | OPTIONAL FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments delete` | `DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the deployment or fully qualified identifier for the deployment. |
| `gcloud apihub deployments delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the deployment resource. |
| `gcloud apihub deployments describe` | `DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the deployment or fully qualified identifier for the deployment. |
| `gcloud apihub deployments describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the deployment resource. |
| `gcloud apihub deployments list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud apihub deployments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud apihub deployments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud apihub deployments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud apihub deployments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud apihub deployments list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DEPLOYMENT_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Removed from the official examples: the `create` example of `gcloud apihub deployments create` in `gcloud help` ("To create a deployment with the ID my-deployment") passes the ID as `--deployment=my-deployment` (the SYNOPSIS takes it as the positional `DEPLOYMENT`) and `--deployment-type=apigee`, and gcloud 593.0.0 rejects it ("unrecognized arguments"); gcloud 593.0.0 has no `--deployment-type` flag; the SYNOPSIS requires one of the `--deployment-type-*-values` flags and also `--endpoints` and `--resource-uri`, which the example omits. The value to pass is not given in the help or the Discovery document (the Discovery description of `Deployment.deploymentType`: "All values should be from the list of allowed values defined for the attribute", the `projects/{project}/locations/{location}/attributes/system-deployment-type` attribute, which "can be retrieved via GetAttribute API"), so this page removes the example instead of guessing it: follow the SYNOPSIS and the flag descriptions above.
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/deployments (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
