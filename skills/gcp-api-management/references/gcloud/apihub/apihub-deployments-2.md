---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/deployments
---

# gcloud apihub deployments (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apihub deployments update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DEPLOYMENT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub deployments update - update deployments

SYNOPSIS
    gcloud apihub deployments update (DEPLOYMENT : --location=LOCATION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--endpoints=[ENDPOINTS,...]] [--resource-uri=RESOURCE_URI]
        [--source-environment=SOURCE_ENVIRONMENT]
        [--source-project=SOURCE_PROJECT] [--source-revision=SOURCE_REVISION]
        [--attributes=[ATTRIBUTES,...]
          | --update-attributes=[UPDATE_ATTRIBUTES,...] --clear-attributes
          | --remove-attributes=REMOVE_ATTRIBUTES]
        [--clear-deployment-type
          --deployment-type-json-values=[DEPLOYMENT_TYPE_JSON_VALUES,...]
          | --deployment-type-string-values=[DEPLOYMENT_TYPE_STRING_VALUES,...]
          | --deployment-type-uri-values=[DEPLOYMENT_TYPE_URI_VALUES,...]
          | --deployment-type-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-deployment-type-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-deployment-type-enum-values
          | --remove-deployment-type-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-documentation
          --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI]
        [--clear-environment
          --environment-json-values=[ENVIRONMENT_JSON_VALUES,...]
          | --environment-string-values=[ENVIRONMENT_STRING_VALUES,...]
          | --environment-uri-values=[ENVIRONMENT_URI_VALUES,...]
          | --environment-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-environment-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-environment-enum-values
          | --remove-environment-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-management-url
          --management-url-json-values=[MANAGEMENT_URL_JSON_VALUES,...]
          | --management-url-string-values=[MANAGEMENT_URL_STRING_VALUES,...]
          | --management-url-uri-values=[MANAGEMENT_URL_URI_VALUES,...]
          | --management-url-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-management-url-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-management-url-enum-values
          | --remove-management-url-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-slo --slo-json-values=[SLO_JSON_VALUES,...]
          | --slo-string-values=[SLO_STRING_VALUES,...]
          | --slo-uri-values=[SLO_URI_VALUES,...]
          | --slo-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-slo-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-slo-enum-values
          | --remove-slo-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-source-uri
          --source-uri-json-values=[SOURCE_URI_JSON_VALUES,...]
          | --source-uri-string-values=[SOURCE_URI_STRING_VALUES,...]
          | --source-uri-values=[SOURCE_URI_VALUES,...]
          | --source-uri-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-source-uri-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-source-uri-enum-values
          | --remove-source-uri-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a deployment

EXAMPLES
    To update a deployment with the ID DEPLOYMENT_ID, run:

        $ gcloud apihub deployments update DEPLOYMENT_ID \
            --display-name="New Deployment Name" --project=PROJECT_ID \
            --location=us-central1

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

FLAGS
     --description=DESCRIPTION
        The description of the deployment.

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

     Update attributes.

     At most one of these can be specified:

       --attributes=[ATTRIBUTES,...]
          Set attributes to new value. The list of user defined attributes
          associated with the deployment resource. The key is the attribute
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
            defined attributes associated with the deployment resource. The key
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

     The attribute values associated with resource.

     --clear-deployment-type
        Set googleCloudApihubV1Deployment.deploymentType back to default value.

     Arguments for the Value.

     At most one of these can be specified:

       The attribute values of data type string or JSON.

       --deployment-type-json-values=[DEPLOYMENT_TYPE_JSON_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --deployment-type-string-values=[DEPLOYMENT_TYPE_STRING_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --deployment-type-uri-values=[DEPLOYMENT_TYPE_URI_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type enum.

       Update deployment_type_enum_values.

       At most one of these can be specified:

         --deployment-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
            Set deployment_type_enum_values to new value. The attribute values
            in case attribute data type is enum.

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

         Or at least one of these can be specified:

           --add-deployment-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
              Add new value to deployment_type_enum_values list. The attribute
              values in case attribute data type is enum.

               description
                  The detailed description of the allowed value.

               displayName
                  The display name of the allowed value.

               id
                  The ID of the allowed value.
                  * If provided, the same will be used. The service will
                    throw an error if the specified id is already used by
                    another allowed value in the same attribute resource.
                  * If not provided, a system generated id derived from the
                    display name will be used. In this case, the service will
                    handle conflict resolution by adding a system generated
                    suffix in case of duplicates.

                  This value should be 4-63 characters, and valid characters
                  are /[a-z][0-9]-/.

               immutable
                  When set to true, the allowed value cannot be updated or
                  deleted by the user. It can only be true for System defined
                  attributes.

              Shorthand Example:

                  --add-deployment-type-enum-values=description=string,displayName=string,id=string,immutable=boolean --add-deployment-type-enum-values=description=string,displayName=string,id=string,immutable=boolean

              JSON Example:

                  --add-deployment-type-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

              File Example:

                  --add-deployment-type-enum-values=path_to_file.(yaml|json)

           At most one of these can be specified:

             --clear-deployment-type-enum-values
                Clear deployment_type_enum_values value and set to empty list.

             --remove-deployment-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
                Remove existing value from deployment_type_enum_values list.
                The attribute values in case attribute data type is enum.

                 description
                    The detailed description of the allowed value.

                 displayName
                    The display name of the allowed value.

                 id
                    The ID of the allowed value.
                    + If provided, the same will be used. The service will
                      throw an error if the specified id is already used by
                      another allowed value in the same attribute resource.
                    + If not provided, a system generated id derived from the
                      display name will be used. In this case, the service will
                      handle conflict resolution by adding a system generated
                      suffix in case of duplicates.

                    This value should be 4-63 characters, and valid characters
                    are /[a-z][0-9]-/.

                 immutable
                    When set to true, the allowed value cannot be updated or
                    deleted by the user. It can only be true for System defined
                    attributes.

                Shorthand Example:

                    --remove-deployment-type-enum-values=description=string,displayName=string,id=string,immutable=boolean --remove-deployment-type-enum-values=description=string,displayName=string,id=string,immutable=boolean

                JSON Example:

                    --remove-deployment-type-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

                File Example:

                    --remove-deployment-type-enum-values=path_to_file.(yaml|json)

     Documentation details.

     --clear-documentation
        Set googleCloudApihubV1Deployment.documentation back to default value.

     --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI
        The uri of the externally hosted documentation.

     The attribute values associated with resource.

     --clear-environment
        Set googleCloudApihubV1Deployment.environment back to default value.

     Arguments for the Value.

     At most one of these can be specified:

       The attribute values of data type string or JSON.

       --environment-json-values=[ENVIRONMENT_JSON_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --environment-string-values=[ENVIRONMENT_STRING_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --environment-uri-values=[ENVIRONMENT_URI_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type enum.

       Update environment_enum_values.

       At most one of these can be specified:

         --environment-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
            Set environment_enum_values to new value. The attribute values in
            case attribute data type is enum.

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

                --environment-enum-values=description=string,displayName=string,id=string,immutable=boolean --environment-enum-values=description=string,displayName=string,id=string,immutable=boolean

            JSON Example:

                --environment-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

            File Example:

                --environment-enum-values=path_to_file.(yaml|json)

         Or at least one of these can be specified:

           --add-environment-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
              Add new value to environment_enum_values list. The attribute
              values in case attribute data type is enum.

               description
                  The detailed description of the allowed value.

               displayName
                  The display name of the allowed value.

               id
                  The ID of the allowed value.
                  * If provided, the same will be used. The service will
                    throw an error if the specified id is already used by
                    another allowed value in the same attribute resource.
                  * If not provided, a system generated id derived from the
                    display name will be used. In this case, the service will
                    handle conflict resolution by adding a system generated
                    suffix in case of duplicates.

                  This value should be 4-63 characters, and valid characters
                  are /[a-z][0-9]-/.

               immutable
                  When set to true, the allowed value cannot be updated or
                  deleted by the user. It can only be true for System defined
                  attributes.

              Shorthand Example:

                  --add-environment-enum-values=description=string,displayName=string,id=string,immutable=boolean --add-environment-enum-values=description=string,displayName=string,id=string,immutable=boolean

              JSON Example:

                  --add-environment-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

              File Example:

                  --add-environment-enum-values=path_to_file.(yaml|json)

           At most one of these can be specified:

             --clear-environment-enum-values
                Clear environment_enum_values value and set to empty list.

             --remove-environment-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
                Remove existing value from environment_enum_values list. The
                attribute values in case attribute data type is enum.

                 description
                    The detailed description of the allowed value.

                 displayName
                    The display name of the allowed value.

                 id
                    The ID of the allowed value.
                    + If provided, the same will be used. The service will
                      throw an error if the specified id is already used by
                      another allowed value in the same attribute resource.
                    + If not provided, a system generated id derived from the
                      display name will be used. In this case, the service will
                      handle conflict resolution by adding a system generated
                      suffix in case of duplicates.

                    This value should be 4-63 characters, and valid characters
                    are /[a-z][0-9]-/.

                 immutable
                    When set to true, the allowed value cannot be updated or
                    deleted by the user. It can only be true for System defined
                    attributes.

                Shorthand Example:

                    --remove-environment-enum-values=description=string,displayName=string,id=string,immutable=boolean --remove-environment-enum-values=description=string,displayName=string,id=string,immutable=boolean

                JSON Example:

                    --remove-environment-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

                File Example:

                    --remove-environment-enum-values=path_to_file.(yaml|json)

     The attribute values associated with resource.

     --clear-management-url
        Set googleCloudApihubV1Deployment.managementUrl back to default value.

     Arguments for the Value.

     At most one of these can be specified:

       The attribute values of data type string or JSON.

       --management-url-json-values=[MANAGEMENT_URL_JSON_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --management-url-string-values=[MANAGEMENT_URL_STRING_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --management-url-uri-values=[MANAGEMENT_URL_URI_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type enum.

       Update management_url_enum_values.

       At most one of these can be specified:

         --management-url-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
            Set management_url_enum_values to new value. The attribute values
            in case attribute data type is enum.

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

                --management-url-enum-values=description=string,displayName=string,id=string,immutable=boolean --management-url-enum-values=description=string,displayName=string,id=string,immutable=boolean

            JSON Example:

                --management-url-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

            File Example:

                --management-url-enum-values=path_to_file.(yaml|json)

         Or at least one of these can be specified:

           --add-management-url-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
              Add new value to management_url_enum_values list. The attribute
              values in case attribute data type is enum.

               description
                  The detailed description of the allowed value.

               displayName
                  The display name of the allowed value.

               id
                  The ID of the allowed value.
                  * If provided, the same will be used. The service will
                    throw an error if the specified id is already used by
                    another allowed value in the same attribute resource.
                  * If not provided, a system generated id derived from the
                    display name will be used. In this case, the service will
                    handle conflict resolution by adding a system generated
                    suffix in case of duplicates.

                  This value should be 4-63 characters, and valid characters
                  are /[a-z][0-9]-/.

               immutable
                  When set to true, the allowed value cannot be updated or
                  deleted by the user. It can only be true for System defined
                  attributes.

              Shorthand Example:

                  --add-management-url-enum-values=description=string,displayName=string,id=string,immutable=boolean --add-management-url-enum-values=description=string,displayName=string,id=string,immutable=boolean

              JSON Example:

                  --add-management-url-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

              File Example:

                  --add-management-url-enum-values=path_to_file.(yaml|json)

           At most one of these can be specified:

             --clear-management-url-enum-values
                Clear management_url_enum_values value and set to empty list.

             --remove-management-url-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
                Remove existing value from management_url_enum_values list. The
                attribute values in case attribute data type is enum.

                 description
                    The detailed description of the allowed value.

                 displayName
                    The display name of the allowed value.

                 id
                    The ID of the allowed value.
                    + If provided, the same will be used. The service will
                      throw an error if the specified id is already used by
                      another allowed value in the same attribute resource.
                    + If not provided, a system generated id derived from the
                      display name will be used. In this case, the service will
                      handle conflict resolution by adding a system generated
                      suffix in case of duplicates.

                    This value should be 4-63 characters, and valid characters
                    are /[a-z][0-9]-/.

                 immutable
                    When set to true, the allowed value cannot be updated or
                    deleted by the user. It can only be true for System defined
                    attributes.

                Shorthand Example:

                    --remove-management-url-enum-values=description=string,displayName=string,id=string,immutable=boolean --remove-management-url-enum-values=description=string,displayName=string,id=string,immutable=boolean

                JSON Example:

                    --remove-management-url-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

                File Example:

                    --remove-management-url-enum-values=path_to_file.(yaml|json)

     The attribute values associated with resource.

     --clear-slo
        Set googleCloudApihubV1Deployment.slo back to default value.

     Arguments for the Value.

     At most one of these can be specified:

       The attribute values of data type string or JSON.

       --slo-json-values=[SLO_JSON_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --slo-string-values=[SLO_STRING_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --slo-uri-values=[SLO_URI_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type enum.

       Update slo_enum_values.

       At most one of these can be specified:

         --slo-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
            Set slo_enum_values to new value. The attribute values in case
            attribute data type is enum.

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

                --slo-enum-values=description=string,displayName=string,id=string,immutable=boolean --slo-enum-values=description=string,displayName=string,id=string,immutable=boolean

            JSON Example:

                --slo-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

            File Example:

                --slo-enum-values=path_to_file.(yaml|json)

         Or at least one of these can be specified:

           --add-slo-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
              Add new value to slo_enum_values list. The attribute values in
              case attribute data type is enum.

               description
                  The detailed description of the allowed value.

               displayName
                  The display name of the allowed value.

               id
                  The ID of the allowed value.
                  * If provided, the same will be used. The service will
                    throw an error if the specified id is already used by
                    another allowed value in the same attribute resource.
                  * If not provided, a system generated id derived from the
                    display name will be used. In this case, the service will
                    handle conflict resolution by adding a system generated
                    suffix in case of duplicates.

                  This value should be 4-63 characters, and valid characters
                  are /[a-z][0-9]-/.

               immutable
                  When set to true, the allowed value cannot be updated or
                  deleted by the user. It can only be true for System defined
                  attributes.

              Shorthand Example:

                  --add-slo-enum-values=description=string,displayName=string,id=string,immutable=boolean --add-slo-enum-values=description=string,displayName=string,id=string,immutable=boolean

              JSON Example:

                  --add-slo-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

              File Example:

                  --add-slo-enum-values=path_to_file.(yaml|json)

           At most one of these can be specified:

             --clear-slo-enum-values
                Clear slo_enum_values value and set to empty list.

             --remove-slo-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
                Remove existing value from slo_enum_values list. The attribute
                values in case attribute data type is enum.

                 description
                    The detailed description of the allowed value.

                 displayName
                    The display name of the allowed value.

                 id
                    The ID of the allowed value.
                    + If provided, the same will be used. The service will
                      throw an error if the specified id is already used by
                      another allowed value in the same attribute resource.
                    + If not provided, a system generated id derived from the
                      display name will be used. In this case, the service will
                      handle conflict resolution by adding a system generated
                      suffix in case of duplicates.

                    This value should be 4-63 characters, and valid characters
                    are /[a-z][0-9]-/.

                 immutable
                    When set to true, the allowed value cannot be updated or
                    deleted by the user. It can only be true for System defined
                    attributes.

                Shorthand Example:

                    --remove-slo-enum-values=description=string,displayName=string,id=string,immutable=boolean --remove-slo-enum-values=description=string,displayName=string,id=string,immutable=boolean

                JSON Example:

                    --remove-slo-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

                File Example:

                    --remove-slo-enum-values=path_to_file.(yaml|json)

     The attribute values associated with resource.

     --clear-source-uri
        Set googleCloudApihubV1Deployment.sourceUri back to default value.

     Arguments for the Value.

     At most one of these can be specified:

       The attribute values of data type string or JSON.

       --source-uri-json-values=[SOURCE_URI_JSON_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --source-uri-string-values=[SOURCE_URI_STRING_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --source-uri-values=[SOURCE_URI_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type enum.

       Update source_uri_enum_values.

       At most one of these can be specified:

         --source-uri-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
            Set source_uri_enum_values to new value. The attribute values in
            case attribute data type is enum.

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

                --source-uri-enum-values=description=string,displayName=string,id=string,immutable=boolean --source-uri-enum-values=description=string,displayName=string,id=string,immutable=boolean

            JSON Example:

                --source-uri-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

            File Example:

                --source-uri-enum-values=path_to_file.(yaml|json)

         Or at least one of these can be specified:

           --add-source-uri-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
              Add new value to source_uri_enum_values list. The attribute
              values in case attribute data type is enum.

               description
                  The detailed description of the allowed value.

               displayName
                  The display name of the allowed value.

               id
                  The ID of the allowed value.
                  * If provided, the same will be used. The service will
                    throw an error if the specified id is already used by
                    another allowed value in the same attribute resource.
                  * If not provided, a system generated id derived from the
                    display name will be used. In this case, the service will
                    handle conflict resolution by adding a system generated
                    suffix in case of duplicates.

                  This value should be 4-63 characters, and valid characters
                  are /[a-z][0-9]-/.

               immutable
                  When set to true, the allowed value cannot be updated or
                  deleted by the user. It can only be true for System defined
                  attributes.

              Shorthand Example:

                  --add-source-uri-enum-values=description=string,displayName=string,id=string,immutable=boolean --add-source-uri-enum-values=description=string,displayName=string,id=string,immutable=boolean

              JSON Example:

                  --add-source-uri-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

              File Example:

                  --add-source-uri-enum-values=path_to_file.(yaml|json)

           At most one of these can be specified:

             --clear-source-uri-enum-values
                Clear source_uri_enum_values value and set to empty list.

             --remove-source-uri-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
                Remove existing value from source_uri_enum_values list. The
                attribute values in case attribute data type is enum.

                 description
                    The detailed description of the allowed value.

                 displayName
                    The display name of the allowed value.

                 id
                    The ID of the allowed value.
                    + If provided, the same will be used. The service will
                      throw an error if the specified id is already used by
                      another allowed value in the same attribute resource.
                    + If not provided, a system generated id derived from the
                      display name will be used. In this case, the service will
                      handle conflict resolution by adding a system generated
                      suffix in case of duplicates.

                    This value should be 4-63 characters, and valid characters
                    are /[a-z][0-9]-/.

                 immutable
                    When set to true, the allowed value cannot be updated or
                    deleted by the user. It can only be true for System defined
                    attributes.

                Shorthand Example:

                    --remove-source-uri-enum-values=description=string,displayName=string,id=string,immutable=boolean --remove-source-uri-enum-values=description=string,displayName=string,id=string,immutable=boolean

                JSON Example:

                    --remove-source-uri-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

                File Example:

                    --remove-source-uri-enum-values=path_to_file.(yaml|json)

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

        $ gcloud alpha apihub deployments update
```

### gcloud alpha apihub deployments create

```text
NAME
    gcloud alpha apihub deployments create - create a Deployment

SYNOPSIS
    gcloud alpha apihub deployments create (DEPLOYMENT : --location=LOCATION)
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
```

### gcloud alpha apihub deployments delete

```text
NAME
    gcloud alpha apihub deployments delete - delete a Deployment

SYNOPSIS
    gcloud alpha apihub deployments delete (DEPLOYMENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha apihub deployments delete DEPLOYMENT_ID \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud alpha apihub deployments describe

```text
NAME
    gcloud alpha apihub deployments describe - describe a Deployment

SYNOPSIS
    gcloud alpha apihub deployments describe (DEPLOYMENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha apihub deployments describe DEPLOYMENT_ID \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud alpha apihub deployments list

```text
NAME
    gcloud alpha apihub deployments list - list Deployments

SYNOPSIS
    gcloud alpha apihub deployments list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha apihub deployments list \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud alpha apihub deployments update

```text
NAME
    gcloud alpha apihub deployments update - update deployments

SYNOPSIS
    gcloud alpha apihub deployments update (DEPLOYMENT : --location=LOCATION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--endpoints=[ENDPOINTS,...]] [--resource-uri=RESOURCE_URI]
        [--source-environment=SOURCE_ENVIRONMENT]
        [--source-project=SOURCE_PROJECT] [--source-revision=SOURCE_REVISION]
        [--attributes=[ATTRIBUTES,...]
          | --update-attributes=[UPDATE_ATTRIBUTES,...] --clear-attributes
          | --remove-attributes=REMOVE_ATTRIBUTES]
        [--clear-deployment-type
          --deployment-type-json-values=[DEPLOYMENT_TYPE_JSON_VALUES,...]
          | --deployment-type-string-values=[DEPLOYMENT_TYPE_STRING_VALUES,...]
          | --deployment-type-uri-values=[DEPLOYMENT_TYPE_URI_VALUES,...]
          | --deployment-type-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-deployment-type-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-deployment-type-enum-values
          | --remove-deployment-type-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-documentation
          --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI]
        [--clear-environment
          --environment-json-values=[ENVIRONMENT_JSON_VALUES,...]
          | --environment-string-values=[ENVIRONMENT_STRING_VALUES,...]
          | --environment-uri-values=[ENVIRONMENT_URI_VALUES,...]
          | --environment-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-environment-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-environment-enum-values
          | --remove-environment-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-management-url
          --management-url-json-values=[MANAGEMENT_URL_JSON_VALUES,...]
          | --management-url-string-values=[MANAGEMENT_URL_STRING_VALUES,...]
          | --management-url-uri-values=[MANAGEMENT_URL_URI_VALUES,...]
          | --management-url-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-management-url-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-management-url-enum-values
          | --remove-management-url-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-slo --slo-json-values=[SLO_JSON_VALUES,...]
          | --slo-string-values=[SLO_STRING_VALUES,...]
          | --slo-uri-values=[SLO_URI_VALUES,...]
          | --slo-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-slo-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-slo-enum-values
          | --remove-slo-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-source-uri
          --source-uri-json-values=[SOURCE_URI_JSON_VALUES,...]
          | --source-uri-string-values=[SOURCE_URI_STRING_VALUES,...]
          | --source-uri-values=[SOURCE_URI_VALUES,...]
          | --source-uri-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-source-uri-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-source-uri-enum-values
          | --remove-source-uri-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apihub deployments update` | `DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the deployment or fully qualified identifier for the deployment. |
| `gcloud apihub deployments update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the deployment resource. |
| `gcloud apihub deployments update` | `--description=DESCRIPTION` | FLAGS | The description of the deployment. |
| `gcloud apihub deployments update` | `--display-name=DISPLAY_NAME` | FLAGS | The display name of the deployment. |
| `gcloud apihub deployments update` | `--endpoints=[ENDPOINTS,...]` | FLAGS | The endpoints at which this deployment resource is listening for API requests. |
| `gcloud apihub deployments update` | `--resource-uri=RESOURCE_URI` | FLAGS | The resource URI identifies the deployment within its gateway. |
| `gcloud apihub deployments update` | `--source-environment=SOURCE_ENVIRONMENT` | FLAGS | The environment at source for the deployment. |
| `gcloud apihub deployments update` | `--source-project=SOURCE_PROJECT` | FLAGS | The project to which the deployment belongs. |
| `gcloud apihub deployments update` | `--source-revision=SOURCE_REVISION` | FLAGS | A revision identifier for the underlying gateway configuration that this deployment serves. |
| `gcloud apihub deployments update` | `--attributes=[ATTRIBUTES,...]` | FLAGS | Set attributes to new value. |
| `gcloud apihub deployments update` | `--update-attributes=[UPDATE_ATTRIBUTES,...]` | FLAGS | Update attributes value or add key value pair. |
| `gcloud apihub deployments update` | `--clear-attributes` | FLAGS | Clear attributes value and set to empty map. |
| `gcloud apihub deployments update` | `--remove-attributes=REMOVE_ATTRIBUTES` | FLAGS | Remove existing value from map attributes. |
| `gcloud apihub deployments update` | `--clear-deployment-type` | FLAGS | Set googleCloudApihubV1Deployment.deploymentType back to default value. |
| `gcloud apihub deployments update` | `--deployment-type-json-values=[DEPLOYMENT_TYPE_JSON_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments update` | `--deployment-type-string-values=[DEPLOYMENT_TYPE_STRING_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments update` | `--deployment-type-uri-values=[DEPLOYMENT_TYPE_URI_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments update` | `--deployment-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Set deployment\_type\_enum\_values to new value. |
| `gcloud apihub deployments update` | `--add-deployment-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Add new value to deployment\_type\_enum\_values list. |
| `gcloud apihub deployments update` | `--clear-deployment-type-enum-values` | FLAGS | Clear deployment\_type\_enum\_values value and set to empty list. |
| `gcloud apihub deployments update` | `--remove-deployment-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Remove existing value from deployment\_type\_enum\_values list. |
| `gcloud apihub deployments update` | `--clear-documentation` | FLAGS | Set googleCloudApihubV1Deployment.documentation back to default value. |
| `gcloud apihub deployments update` | `--documentation-external-uri=DOCUMENTATION_EXTERNAL_URI` | FLAGS | The uri of the externally hosted documentation. |
| `gcloud apihub deployments update` | `--clear-environment` | FLAGS | Set googleCloudApihubV1Deployment.environment back to default value. |
| `gcloud apihub deployments update` | `--environment-json-values=[ENVIRONMENT_JSON_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments update` | `--environment-string-values=[ENVIRONMENT_STRING_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments update` | `--environment-uri-values=[ENVIRONMENT_URI_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments update` | `--environment-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Set environment\_enum\_values to new value. |
| `gcloud apihub deployments update` | `--add-environment-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Add new value to environment\_enum\_values list. |
| `gcloud apihub deployments update` | `--clear-environment-enum-values` | FLAGS | Clear environment\_enum\_values value and set to empty list. |
| `gcloud apihub deployments update` | `--remove-environment-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Remove existing value from environment\_enum\_values list. |
| `gcloud apihub deployments update` | `--clear-management-url` | FLAGS | Set googleCloudApihubV1Deployment.managementUrl back to default value. |
| `gcloud apihub deployments update` | `--management-url-json-values=[MANAGEMENT_URL_JSON_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments update` | `--management-url-string-values=[MANAGEMENT_URL_STRING_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments update` | `--management-url-uri-values=[MANAGEMENT_URL_URI_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments update` | `--management-url-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Set management\_url\_enum\_values to new value. |
| `gcloud apihub deployments update` | `--add-management-url-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Add new value to management\_url\_enum\_values list. |
| `gcloud apihub deployments update` | `--clear-management-url-enum-values` | FLAGS | Clear management\_url\_enum\_values value and set to empty list. |
| `gcloud apihub deployments update` | `--remove-management-url-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Remove existing value from management\_url\_enum\_values list. |
| `gcloud apihub deployments update` | `--clear-slo` | FLAGS | Set googleCloudApihubV1Deployment.slo back to default value. |
| `gcloud apihub deployments update` | `--slo-json-values=[SLO_JSON_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments update` | `--slo-string-values=[SLO_STRING_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments update` | `--slo-uri-values=[SLO_URI_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments update` | `--slo-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Set slo\_enum\_values to new value. |
| `gcloud apihub deployments update` | `--add-slo-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Add new value to slo\_enum\_values list. |
| `gcloud apihub deployments update` | `--clear-slo-enum-values` | FLAGS | Clear slo\_enum\_values value and set to empty list. |
| `gcloud apihub deployments update` | `--remove-slo-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Remove existing value from slo\_enum\_values list. |
| `gcloud apihub deployments update` | `--clear-source-uri` | FLAGS | Set googleCloudApihubV1Deployment.sourceUri back to default value. |
| `gcloud apihub deployments update` | `--source-uri-json-values=[SOURCE_URI_JSON_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments update` | `--source-uri-string-values=[SOURCE_URI_STRING_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments update` | `--source-uri-values=[SOURCE_URI_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub deployments update` | `--source-uri-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Set source\_uri\_enum\_values to new value. |
| `gcloud apihub deployments update` | `--add-source-uri-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Add new value to source\_uri\_enum\_values list. |
| `gcloud apihub deployments update` | `--clear-source-uri-enum-values` | FLAGS | Clear source\_uri\_enum\_values value and set to empty list. |
| `gcloud apihub deployments update` | `--remove-source-uri-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Remove existing value from source\_uri\_enum\_values list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud alpha apihub deployments delete` / `gcloud alpha apihub deployments describe` / `gcloud alpha apihub deployments list` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud alpha apihub deployments delete`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DEPLOYMENT_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/deployments (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
