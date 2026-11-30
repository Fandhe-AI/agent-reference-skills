---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/apis/update
---

# gcloud apihub apis update (part 1/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apihub apis update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the `update` example adds a field to change (`--description=DESCRIPTION`) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub apis update - update apis

SYNOPSIS
    gcloud apihub apis update [--api=API] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--fingerprint=FINGERPRINT]
        [--location=LOCATION]
        [--attributes=[ATTRIBUTES,...]
          | --update-attributes=[UPDATE_ATTRIBUTES,...] --clear-attributes
          | --remove-attributes=REMOVE_ATTRIBUTES]
        [--clear-api-functional-requirements
          --api-functional-requirements-json-values=[API_FUNCTIONAL_REQUIREMENTS_JSON_VALUES,
          ...]
          | --api-functional-requirements-string-values=[API_FUNCTIONAL_REQUIREMENTS_STRING_VALUES,
          ...]
          | --api-functional-requirements-uri-values=[API_FUNCTIONAL_REQUIREMENTS_URI_VALUES,
          ...]
          | --api-functional-requirements-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-api-functional-requirements-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-api-functional-requirements-enum-values
          | --remove-api-functional-requirements-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-api-requirements
          --api-requirements-json-values=[API_REQUIREMENTS_JSON_VALUES,...]
          | --api-requirements-string-values=[API_REQUIREMENTS_STRING_VALUES,
          ...]
          | --api-requirements-uri-values=[API_REQUIREMENTS_URI_VALUES,...]
          | --api-requirements-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-api-requirements-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-api-requirements-enum-values
          | --remove-api-requirements-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-api-style --api-style-json-values=[API_STYLE_JSON_VALUES,...]
          | --api-style-string-values=[API_STYLE_STRING_VALUES,...]
          | --api-style-uri-values=[API_STYLE_URI_VALUES,...]
          | --api-style-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-api-style-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-api-style-enum-values
          | --remove-api-style-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-api-technical-requirements
          --api-technical-requirements-json-values=[API_TECHNICAL_REQUIREMENTS_JSON_VALUES,
          ...]
          | --api-technical-requirements-string-values=[API_TECHNICAL_REQUIREMENTS_STRING_VALUES,
          ...]
          | --api-technical-requirements-uri-values=[API_TECHNICAL_REQUIREMENTS_URI_VALUES,
          ...]
          | --api-technical-requirements-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-api-technical-requirements-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-api-technical-requirements-enum-values
          | --remove-api-technical-requirements-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-business-unit
          --business-unit-json-values=[BUSINESS_UNIT_JSON_VALUES,...]
          | --business-unit-string-values=[BUSINESS_UNIT_STRING_VALUES,...]
          | --business-unit-uri-values=[BUSINESS_UNIT_URI_VALUES,...]
          | --business-unit-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-business-unit-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-business-unit-enum-values
          | --remove-business-unit-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-documentation
          --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI]
        [--clear-maturity-level
          --maturity-level-json-values=[MATURITY_LEVEL_JSON_VALUES,...]
          | --maturity-level-string-values=[MATURITY_LEVEL_STRING_VALUES,...]
          | --maturity-level-uri-values=[MATURITY_LEVEL_URI_VALUES,...]
          | --maturity-level-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-maturity-level-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-maturity-level-enum-values
          | --remove-maturity-level-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-owner
          --owner-display-name=OWNER_DISPLAY_NAME --owner-email=OWNER_EMAIL]
        [--clear-selected-version | --selected-version=SELECTED_VERSION]
        [--clear-service-type
          --service-type-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-service-type-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-service-type-enum-values
          | --remove-service-type-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-target-user
          --target-user-json-values=[TARGET_USER_JSON_VALUES,...]
          | --target-user-string-values=[TARGET_USER_STRING_VALUES,...]
          | --target-user-uri-values=[TARGET_USER_URI_VALUES,...]
          | --target-user-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-target-user-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-target-user-enum-values
          | --remove-target-user-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--clear-team --team-json-values=[TEAM_JSON_VALUES,...]
          | --team-string-values=[TEAM_STRING_VALUES,...]
          | --team-uri-values=[TEAM_URI_VALUES,...]
          | --team-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-team-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-team-enum-values
          | --remove-team-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an api

    Note: The positional argument for API ID is currently not supported. Please
    use the --api flag to specify the API ID.

EXAMPLES
    To update an API with the ID my-api, run:

        $ gcloud apihub apis update --api=my-api --project=PROJECT_ID \
            --location=us-central1 --description=DESCRIPTION

FLAGS
     --api=API
        For resources [api, selected-version], provides fallback value for
        resource api attribute. When the resource's full URI path is not
        provided, api will fallback to this flag value.

     --description=DESCRIPTION
        The description of the API resource.

     --display-name=DISPLAY_NAME
        The display name of the API resource.

     --fingerprint=FINGERPRINT
        Fingerprint of the API resource. This must be unique for each API
        resource. It can neither be unset nor be updated to an existing
        fingerprint of another API resource.

     --location=LOCATION
        For resources [api, selected-version], provides fallback value for
        resource location attribute. When the resource's full URI path is not
        provided, location will fallback to this flag value.

     Update attributes.

     At most one of these can be specified:

       --attributes=[ATTRIBUTES,...]
          Set attributes to new value. The list of user defined attributes
          associated with the API resource. The key is the attribute name. It
          will be of the format:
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
            defined attributes associated with the API resource. The key is the
            attribute name. It will be of the format:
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

     --clear-api-functional-requirements
        Set googleCloudApihubV1Api.apiFunctionalRequirements back to default
        value.

     Arguments for the Value.

     At most one of these can be specified:

       The attribute values of data type string or JSON.

       --api-functional-requirements-json-values=[API_FUNCTIONAL_REQUIREMENTS_JSON_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --api-functional-requirements-string-values=[API_FUNCTIONAL_REQUIREMENTS_STRING_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --api-functional-requirements-uri-values=[API_FUNCTIONAL_REQUIREMENTS_URI_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type enum.

       Update api_functional_requirements_enum_values.

       At most one of these can be specified:

         --api-functional-requirements-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
            Set api_functional_requirements_enum_values to new value. The
            attribute values in case attribute data type is enum.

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

                --api-functional-requirements-enum-values=description=string,displayName=string,id=string,immutable=boolean --api-functional-requirements-enum-values=description=string,displayName=string,id=string,immutable=boolean

            JSON Example:

                --api-functional-requirements-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

            File Example:

                --api-functional-requirements-enum-values=path_to_file.(yaml|json)

         Or at least one of these can be specified:

           --add-api-functional-requirements-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
              Add new value to api_functional_requirements_enum_values list.
              The attribute values in case attribute data type is enum.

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

                  --add-api-functional-requirements-enum-values=description=string,displayName=string,id=string,immutable=boolean --add-api-functional-requirements-enum-values=description=string,displayName=string,id=string,immutable=boolean

              JSON Example:

                  --add-api-functional-requirements-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

              File Example:

                  --add-api-functional-requirements-enum-values=path_to_file.(yaml|json)

           At most one of these can be specified:

             --clear-api-functional-requirements-enum-values
                Clear api_functional_requirements_enum_values value and set to
                empty list.

             --remove-api-functional-requirements-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
                Remove existing value from
                api_functional_requirements_enum_values list. The attribute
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

                    --remove-api-functional-requirements-enum-values=description=string,displayName=string,id=string,immutable=boolean --remove-api-functional-requirements-enum-values=description=string,displayName=string,id=string,immutable=boolean

                JSON Example:

                    --remove-api-functional-requirements-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

                File Example:

                    --remove-api-functional-requirements-enum-values=path_to_file.(yaml|json)

     The attribute values associated with resource.

     --clear-api-requirements
        Set googleCloudApihubV1Api.apiRequirements back to default value.

     Arguments for the Value.

     At most one of these can be specified:

       The attribute values of data type string or JSON.

       --api-requirements-json-values=[API_REQUIREMENTS_JSON_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --api-requirements-string-values=[API_REQUIREMENTS_STRING_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --api-requirements-uri-values=[API_REQUIREMENTS_URI_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type enum.

       Update api_requirements_enum_values.

       At most one of these can be specified:

         --api-requirements-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
            Set api_requirements_enum_values to new value. The attribute values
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

                --api-requirements-enum-values=description=string,displayName=string,id=string,immutable=boolean --api-requirements-enum-values=description=string,displayName=string,id=string,immutable=boolean

            JSON Example:

                --api-requirements-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

            File Example:

                --api-requirements-enum-values=path_to_file.(yaml|json)

         Or at least one of these can be specified:

           --add-api-requirements-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
              Add new value to api_requirements_enum_values list. The attribute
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

                  --add-api-requirements-enum-values=description=string,displayName=string,id=string,immutable=boolean --add-api-requirements-enum-values=description=string,displayName=string,id=string,immutable=boolean

              JSON Example:

                  --add-api-requirements-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

              File Example:

                  --add-api-requirements-enum-values=path_to_file.(yaml|json)

           At most one of these can be specified:

             --clear-api-requirements-enum-values
                Clear api_requirements_enum_values value and set to empty list.

             --remove-api-requirements-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
                Remove existing value from api_requirements_enum_values list.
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

                    --remove-api-requirements-enum-values=description=string,displayName=string,id=string,immutable=boolean --remove-api-requirements-enum-values=description=string,displayName=string,id=string,immutable=boolean

                JSON Example:

                    --remove-api-requirements-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

                File Example:

                    --remove-api-requirements-enum-values=path_to_file.(yaml|json)

     The attribute values associated with resource.

     --clear-api-style
        Set googleCloudApihubV1Api.apiStyle back to default value.

     Arguments for the Value.

     At most one of these can be specified:

       The attribute values of data type string or JSON.

       --api-style-json-values=[API_STYLE_JSON_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --api-style-string-values=[API_STYLE_STRING_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --api-style-uri-values=[API_STYLE_URI_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type enum.

       Update api_style_enum_values.

       At most one of these can be specified:

         --api-style-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
            Set api_style_enum_values to new value. The attribute values in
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

                --api-style-enum-values=description=string,displayName=string,id=string,immutable=boolean --api-style-enum-values=description=string,displayName=string,id=string,immutable=boolean

            JSON Example:

                --api-style-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

            File Example:

                --api-style-enum-values=path_to_file.(yaml|json)

         Or at least one of these can be specified:

           --add-api-style-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
              Add new value to api_style_enum_values list. The attribute values
              in case attribute data type is enum.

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

                  --add-api-style-enum-values=description=string,displayName=string,id=string,immutable=boolean --add-api-style-enum-values=description=string,displayName=string,id=string,immutable=boolean

              JSON Example:

                  --add-api-style-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

              File Example:

                  --add-api-style-enum-values=path_to_file.(yaml|json)

           At most one of these can be specified:

             --clear-api-style-enum-values
                Clear api_style_enum_values value and set to empty list.

             --remove-api-style-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
                Remove existing value from api_style_enum_values list. The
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

                    --remove-api-style-enum-values=description=string,displayName=string,id=string,immutable=boolean --remove-api-style-enum-values=description=string,displayName=string,id=string,immutable=boolean

                JSON Example:

                    --remove-api-style-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

                File Example:

                    --remove-api-style-enum-values=path_to_file.(yaml|json)

     The attribute values associated with resource.

     --clear-api-technical-requirements
        Set googleCloudApihubV1Api.apiTechnicalRequirements back to default
        value.

     Arguments for the Value.

     At most one of these can be specified:

       The attribute values of data type string or JSON.

       --api-technical-requirements-json-values=[API_TECHNICAL_REQUIREMENTS_JSON_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --api-technical-requirements-string-values=[API_TECHNICAL_REQUIREMENTS_STRING_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --api-technical-requirements-uri-values=[API_TECHNICAL_REQUIREMENTS_URI_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type enum.

       Update api_technical_requirements_enum_values.

       At most one of these can be specified:

         --api-technical-requirements-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
            Set api_technical_requirements_enum_values to new value. The
            attribute values in case attribute data type is enum.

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

                --api-technical-requirements-enum-values=description=string,displayName=string,id=string,immutable=boolean --api-technical-requirements-enum-values=description=string,displayName=string,id=string,immutable=boolean

            JSON Example:

                --api-technical-requirements-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

            File Example:

                --api-technical-requirements-enum-values=path_to_file.(yaml|json)

         Or at least one of these can be specified:

           --add-api-technical-requirements-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
              Add new value to api_technical_requirements_enum_values list. The
              attribute values in case attribute data type is enum.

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

                  --add-api-technical-requirements-enum-values=description=string,displayName=string,id=string,immutable=boolean --add-api-technical-requirements-enum-values=description=string,displayName=string,id=string,immutable=boolean

              JSON Example:

                  --add-api-technical-requirements-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

              File Example:

                  --add-api-technical-requirements-enum-values=path_to_file.(yaml|json)

           At most one of these can be specified:

             --clear-api-technical-requirements-enum-values
                Clear api_technical_requirements_enum_values value and set to
                empty list.

             --remove-api-technical-requirements-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
                Remove existing value from
                api_technical_requirements_enum_values list. The attribute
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

                    --remove-api-technical-requirements-enum-values=description=string,displayName=string,id=string,immutable=boolean --remove-api-technical-requirements-enum-values=description=string,displayName=string,id=string,immutable=boolean

                JSON Example:

                    --remove-api-technical-requirements-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

                File Example:

                    --remove-api-technical-requirements-enum-values=path_to_file.(yaml|json)

     The attribute values associated with resource.

     --clear-business-unit
        Set googleCloudApihubV1Api.businessUnit back to default value.

     Arguments for the Value.

     At most one of these can be specified:

       The attribute values of data type string or JSON.

       --business-unit-json-values=[BUSINESS_UNIT_JSON_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --business-unit-string-values=[BUSINESS_UNIT_STRING_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --business-unit-uri-values=[BUSINESS_UNIT_URI_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type enum.

       Update business_unit_enum_values.

       At most one of these can be specified:

         --business-unit-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
            Set business_unit_enum_values to new value. The attribute values in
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

                --business-unit-enum-values=description=string,displayName=string,id=string,immutable=boolean --business-unit-enum-values=description=string,displayName=string,id=string,immutable=boolean

            JSON Example:

                --business-unit-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

            File Example:

                --business-unit-enum-values=path_to_file.(yaml|json)

         Or at least one of these can be specified:

           --add-business-unit-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
              Add new value to business_unit_enum_values list. The attribute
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

                  --add-business-unit-enum-values=description=string,displayName=string,id=string,immutable=boolean --add-business-unit-enum-values=description=string,displayName=string,id=string,immutable=boolean

              JSON Example:

                  --add-business-unit-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

              File Example:

                  --add-business-unit-enum-values=path_to_file.(yaml|json)

           At most one of these can be specified:

             --clear-business-unit-enum-values
                Clear business_unit_enum_values value and set to empty list.

             --remove-business-unit-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
                Remove existing value from business_unit_enum_values list. The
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

                    --remove-business-unit-enum-values=description=string,displayName=string,id=string,immutable=boolean --remove-business-unit-enum-values=description=string,displayName=string,id=string,immutable=boolean

                JSON Example:

                    --remove-business-unit-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

                File Example:

                    --remove-business-unit-enum-values=path_to_file.(yaml|json)

     Documentation details.

     --clear-documentation
        Set googleCloudApihubV1Api.documentation back to default value.

     --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI
        The uri of the externally hosted documentation.

     The attribute values associated with resource.

     --clear-maturity-level
        Set googleCloudApihubV1Api.maturityLevel back to default value.

     Arguments for the Value.

     At most one of these can be specified:

       The attribute values of data type string or JSON.

       --maturity-level-json-values=[MATURITY_LEVEL_JSON_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --maturity-level-string-values=[MATURITY_LEVEL_STRING_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --maturity-level-uri-values=[MATURITY_LEVEL_URI_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type enum.

       Update maturity_level_enum_values.

       At most one of these can be specified:

         --maturity-level-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
            Set maturity_level_enum_values to new value. The attribute values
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

                --maturity-level-enum-values=description=string,displayName=string,id=string,immutable=boolean --maturity-level-enum-values=description=string,displayName=string,id=string,immutable=boolean

            JSON Example:

                --maturity-level-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

            File Example:

                --maturity-level-enum-values=path_to_file.(yaml|json)

         Or at least one of these can be specified:

           --add-maturity-level-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
              Add new value to maturity_level_enum_values list. The attribute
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

                  --add-maturity-level-enum-values=description=string,displayName=string,id=string,immutable=boolean --add-maturity-level-enum-values=description=string,displayName=string,id=string,immutable=boolean

              JSON Example:

                  --add-maturity-level-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

              File Example:

                  --add-maturity-level-enum-values=path_to_file.(yaml|json)

           At most one of these can be specified:

             --clear-maturity-level-enum-values
                Clear maturity_level_enum_values value and set to empty list.

             --remove-maturity-level-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
                Remove existing value from maturity_level_enum_values list. The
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

                    --remove-maturity-level-enum-values=description=string,displayName=string,id=string,immutable=boolean --remove-maturity-level-enum-values=description=string,displayName=string,id=string,immutable=boolean

                JSON Example:

                    --remove-maturity-level-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

                File Example:

                    --remove-maturity-level-enum-values=path_to_file.(yaml|json)

     Owner details.

     --clear-owner
        Set googleCloudApihubV1Api.owner back to default value.

     --owner-display-name=OWNER_DISPLAY_NAME
        The name of the owner.

     --owner-email=OWNER_EMAIL
        The email of the owner.

     Update selected_version.

     At most one of these can be specified:

       --clear-selected-version
          Clear selected_version value and set to null.

       Version resource - Set selected_version to new value.

       The selected version for an API resource. This can be used when special
       handling is needed on client side for particular version of the API.
       Format is
       projects/{project}/locations/{location}/apis/{api}/versions/{version}
       This represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --selected-version on the command line with a
          fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the location attribute:
        + provide the argument --selected-version on the command line with a
          fully specified name;
        + provide the argument --location on the command line.

       To set the api attribute:
        + provide the argument --selected-version on the command line with a
          fully specified name;
        + provide the argument --api on the command line.

       --selected-version=SELECTED_VERSION
          ID of the version or fully qualified identifier for the version.

          To set the version attribute:
          + provide the argument --selected-version on the command line.

     The attribute values associated with resource.

     --clear-service-type
        Set googleCloudApihubV1Api.serviceType back to default value.

     The attribute values of data type enum.

     Update service_type_enum_values.

     At most one of these can be specified:

       --service-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          Set service_type_enum_values to new value. The attribute values in
          case attribute data type is enum.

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

              --service-type-enum-values=description=string,displayName=string,id=string,immutable=boolean --service-type-enum-values=description=string,displayName=string,id=string,immutable=boolean

          JSON Example:

              --service-type-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

          File Example:

              --service-type-enum-values=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --add-service-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
            Add new value to service_type_enum_values list. The attribute
            values in case attribute data type is enum.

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

                --add-service-type-enum-values=description=string,displayName=string,id=string,immutable=boolean --add-service-type-enum-values=description=string,displayName=string,id=string,immutable=boolean

            JSON Example:

                --add-service-type-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

            File Example:

                --add-service-type-enum-values=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-service-type-enum-values
              Clear service_type_enum_values value and set to empty list.

           --remove-service-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
              Remove existing value from service_type_enum_values list. The
              attribute values in case attribute data type is enum.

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

                  --remove-service-type-enum-values=description=string,displayName=string,id=string,immutable=boolean --remove-service-type-enum-values=description=string,displayName=string,id=string,immutable=boolean

              JSON Example:

                  --remove-service-type-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

              File Example:

                  --remove-service-type-enum-values=path_to_file.(yaml|json)

     The attribute values associated with resource.

     --clear-target-user
        Set googleCloudApihubV1Api.targetUser back to default value.

     Arguments for the Value.

     At most one of these can be specified:

       The attribute values of data type string or JSON.

       --target-user-json-values=[TARGET_USER_JSON_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --target-user-string-values=[TARGET_USER_STRING_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --target-user-uri-values=[TARGET_USER_URI_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type enum.

       Update target_user_enum_values.

       At most one of these can be specified:

         --target-user-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
            Set target_user_enum_values to new value. The attribute values in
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

                --target-user-enum-values=description=string,displayName=string,id=string,immutable=boolean --target-user-enum-values=description=string,displayName=string,id=string,immutable=boolean

            JSON Example:

                --target-user-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

            File Example:

                --target-user-enum-values=path_to_file.(yaml|json)

         Or at least one of these can be specified:

           --add-target-user-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
              Add new value to target_user_enum_values list. The attribute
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

                  --add-target-user-enum-values=description=string,displayName=string,id=string,immutable=boolean --add-target-user-enum-values=description=string,displayName=string,id=string,immutable=boolean

              JSON Example:

                  --add-target-user-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

              File Example:

                  --add-target-user-enum-values=path_to_file.(yaml|json)

           At most one of these can be specified:

             --clear-target-user-enum-values
                Clear target_user_enum_values value and set to empty list.

             --remove-target-user-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
                Remove existing value from target_user_enum_values list. The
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

                    --remove-target-user-enum-values=description=string,displayName=string,id=string,immutable=boolean --remove-target-user-enum-values=description=string,displayName=string,id=string,immutable=boolean

                JSON Example:

                    --remove-target-user-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

                File Example:

                    --remove-target-user-enum-values=path_to_file.(yaml|json)

     The attribute values associated with resource.

     --clear-team
        Set googleCloudApihubV1Api.team back to default value.

     Arguments for the Value.

     At most one of these can be specified:

       The attribute values of data type string or JSON.

       --team-json-values=[TEAM_JSON_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --team-string-values=[TEAM_STRING_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --team-uri-values=[TEAM_URI_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type enum.

       Update team_enum_values.

       At most one of these can be specified:

         --team-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
            Set team_enum_values to new value. The attribute values in case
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

                --team-enum-values=description=string,displayName=string,id=string,immutable=boolean --team-enum-values=description=string,displayName=string,id=string,immutable=boolean

            JSON Example:

                --team-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

            File Example:

                --team-enum-values=path_to_file.(yaml|json)

         Or at least one of these can be specified:

           --add-team-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
              Add new value to team_enum_values list. The attribute values in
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

                  --add-team-enum-values=description=string,displayName=string,id=string,immutable=boolean --add-team-enum-values=description=string,displayName=string,id=string,immutable=boolean

              JSON Example:

                  --add-team-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

              File Example:

                  --add-team-enum-values=path_to_file.(yaml|json)

           At most one of these can be specified:

             --clear-team-enum-values
                Clear team_enum_values value and set to empty list.

             --remove-team-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
                Remove existing value from team_enum_values list. The attribute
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

                    --remove-team-enum-values=description=string,displayName=string,id=string,immutable=boolean --remove-team-enum-values=description=string,displayName=string,id=string,immutable=boolean

                JSON Example:

                    --remove-team-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

                File Example:

                    --remove-team-enum-values=path_to_file.(yaml|json)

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

        $ gcloud alpha apihub apis update
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apihub apis update` | `--api=API` | FLAGS | For resources \[api, selected-version\], provides fallback value for resource api attribute. |
| `gcloud apihub apis update` | `--description=DESCRIPTION` | FLAGS | The description of the API resource. |
| `gcloud apihub apis update` | `--display-name=DISPLAY_NAME` | FLAGS | The display name of the API resource. |
| `gcloud apihub apis update` | `--fingerprint=FINGERPRINT` | FLAGS | Fingerprint of the API resource. |
| `gcloud apihub apis update` | `--location=LOCATION` | FLAGS | For resources \[api, selected-version\], provides fallback value for resource location attribute. |
| `gcloud apihub apis update` | `--attributes=[ATTRIBUTES,...]` | FLAGS | Set attributes to new value. |
| `gcloud apihub apis update` | `--update-attributes=[UPDATE_ATTRIBUTES,...]` | FLAGS | Update attributes value or add key value pair. |
| `gcloud apihub apis update` | `--clear-attributes` | FLAGS | Clear attributes value and set to empty map. |
| `gcloud apihub apis update` | `--remove-attributes=REMOVE_ATTRIBUTES` | FLAGS | Remove existing value from map attributes. |
| `gcloud apihub apis update` | `--clear-api-functional-requirements` | FLAGS | Set googleCloudApihubV1Api.apiFunctionalRequirements back to default value. |
| `gcloud apihub apis update` | `--api-functional-requirements-json-values=[API_FUNCTIONAL_REQUIREMENTS_JSON_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--api-functional-requirements-string-values=[API_FUNCTIONAL_REQUIREMENTS_STRING_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--api-functional-requirements-uri-values=[API_FUNCTIONAL_REQUIREMENTS_URI_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--api-functional-requirements-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Set api\_functional\_requirements\_enum\_values to new value. |
| `gcloud apihub apis update` | `--add-api-functional-requirements-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Add new value to api\_functional\_requirements\_enum\_values list. |
| `gcloud apihub apis update` | `--clear-api-functional-requirements-enum-values` | FLAGS | Clear api\_functional\_requirements\_enum\_values value and set to empty list. |
| `gcloud apihub apis update` | `--remove-api-functional-requirements-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Remove existing value from api\_functional\_requirements\_enum\_values list. |
| `gcloud apihub apis update` | `--clear-api-requirements` | FLAGS | Set googleCloudApihubV1Api.apiRequirements back to default value. |
| `gcloud apihub apis update` | `--api-requirements-json-values=[API_REQUIREMENTS_JSON_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--api-requirements-string-values=[API_REQUIREMENTS_STRING_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--api-requirements-uri-values=[API_REQUIREMENTS_URI_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--api-requirements-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Set api\_requirements\_enum\_values to new value. |
| `gcloud apihub apis update` | `--add-api-requirements-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Add new value to api\_requirements\_enum\_values list. |
| `gcloud apihub apis update` | `--clear-api-requirements-enum-values` | FLAGS | Clear api\_requirements\_enum\_values value and set to empty list. |
| `gcloud apihub apis update` | `--remove-api-requirements-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Remove existing value from api\_requirements\_enum\_values list. |
| `gcloud apihub apis update` | `--clear-api-style` | FLAGS | Set googleCloudApihubV1Api.apiStyle back to default value. |
| `gcloud apihub apis update` | `--api-style-json-values=[API_STYLE_JSON_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--api-style-string-values=[API_STYLE_STRING_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--api-style-uri-values=[API_STYLE_URI_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--api-style-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Set api\_style\_enum\_values to new value. |
| `gcloud apihub apis update` | `--add-api-style-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Add new value to api\_style\_enum\_values list. |
| `gcloud apihub apis update` | `--clear-api-style-enum-values` | FLAGS | Clear api\_style\_enum\_values value and set to empty list. |
| `gcloud apihub apis update` | `--remove-api-style-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Remove existing value from api\_style\_enum\_values list. |
| `gcloud apihub apis update` | `--clear-api-technical-requirements` | FLAGS | Set googleCloudApihubV1Api.apiTechnicalRequirements back to default value. |
| `gcloud apihub apis update` | `--api-technical-requirements-json-values=[API_TECHNICAL_REQUIREMENTS_JSON_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--api-technical-requirements-string-values=[API_TECHNICAL_REQUIREMENTS_STRING_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--api-technical-requirements-uri-values=[API_TECHNICAL_REQUIREMENTS_URI_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--api-technical-requirements-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Set api\_technical\_requirements\_enum\_values to new value. |
| `gcloud apihub apis update` | `--add-api-technical-requirements-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Add new value to api\_technical\_requirements\_enum\_values list. |
| `gcloud apihub apis update` | `--clear-api-technical-requirements-enum-values` | FLAGS | Clear api\_technical\_requirements\_enum\_values value and set to empty list. |
| `gcloud apihub apis update` | `--remove-api-technical-requirements-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Remove existing value from api\_technical\_requirements\_enum\_values list. |
| `gcloud apihub apis update` | `--clear-business-unit` | FLAGS | Set googleCloudApihubV1Api.businessUnit back to default value. |
| `gcloud apihub apis update` | `--business-unit-json-values=[BUSINESS_UNIT_JSON_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--business-unit-string-values=[BUSINESS_UNIT_STRING_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--business-unit-uri-values=[BUSINESS_UNIT_URI_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--business-unit-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Set business\_unit\_enum\_values to new value. |
| `gcloud apihub apis update` | `--add-business-unit-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Add new value to business\_unit\_enum\_values list. |
| `gcloud apihub apis update` | `--clear-business-unit-enum-values` | FLAGS | Clear business\_unit\_enum\_values value and set to empty list. |
| `gcloud apihub apis update` | `--remove-business-unit-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Remove existing value from business\_unit\_enum\_values list. |
| `gcloud apihub apis update` | `--clear-documentation` | FLAGS | Set googleCloudApihubV1Api.documentation back to default value. |
| `gcloud apihub apis update` | `--documentation-external-uri=DOCUMENTATION_EXTERNAL_URI` | FLAGS | The uri of the externally hosted documentation. |
| `gcloud apihub apis update` | `--clear-maturity-level` | FLAGS | Set googleCloudApihubV1Api.maturityLevel back to default value. |
| `gcloud apihub apis update` | `--maturity-level-json-values=[MATURITY_LEVEL_JSON_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--maturity-level-string-values=[MATURITY_LEVEL_STRING_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--maturity-level-uri-values=[MATURITY_LEVEL_URI_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--maturity-level-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Set maturity\_level\_enum\_values to new value. |
| `gcloud apihub apis update` | `--add-maturity-level-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Add new value to maturity\_level\_enum\_values list. |
| `gcloud apihub apis update` | `--clear-maturity-level-enum-values` | FLAGS | Clear maturity\_level\_enum\_values value and set to empty list. |
| `gcloud apihub apis update` | `--remove-maturity-level-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Remove existing value from maturity\_level\_enum\_values list. |
| `gcloud apihub apis update` | `--clear-owner` | FLAGS | Set googleCloudApihubV1Api.owner back to default value. |
| `gcloud apihub apis update` | `--owner-display-name=OWNER_DISPLAY_NAME` | FLAGS | The name of the owner. |
| `gcloud apihub apis update` | `--owner-email=OWNER_EMAIL` | FLAGS | The email of the owner. |
| `gcloud apihub apis update` | `--clear-selected-version` | FLAGS | Clear selected\_version value and set to null. |
| `gcloud apihub apis update` | `--selected-version=SELECTED_VERSION` | FLAGS | ID of the version or fully qualified identifier for the version. |
| `gcloud apihub apis update` | `--clear-service-type` | FLAGS | Set googleCloudApihubV1Api.serviceType back to default value. |
| `gcloud apihub apis update` | `--service-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Set service\_type\_enum\_values to new value. |
| `gcloud apihub apis update` | `--add-service-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Add new value to service\_type\_enum\_values list. |
| `gcloud apihub apis update` | `--clear-service-type-enum-values` | FLAGS | Clear service\_type\_enum\_values value and set to empty list. |
| `gcloud apihub apis update` | `--remove-service-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Remove existing value from service\_type\_enum\_values list. |
| `gcloud apihub apis update` | `--clear-target-user` | FLAGS | Set googleCloudApihubV1Api.targetUser back to default value. |
| `gcloud apihub apis update` | `--target-user-json-values=[TARGET_USER_JSON_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--target-user-string-values=[TARGET_USER_STRING_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--target-user-uri-values=[TARGET_USER_URI_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--target-user-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Set target\_user\_enum\_values to new value. |
| `gcloud apihub apis update` | `--add-target-user-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Add new value to target\_user\_enum\_values list. |
| `gcloud apihub apis update` | `--clear-target-user-enum-values` | FLAGS | Clear target\_user\_enum\_values value and set to empty list. |
| `gcloud apihub apis update` | `--remove-target-user-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Remove existing value from target\_user\_enum\_values list. |
| `gcloud apihub apis update` | `--clear-team` | FLAGS | Set googleCloudApihubV1Api.team back to default value. |
| `gcloud apihub apis update` | `--team-json-values=[TEAM_JSON_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--team-string-values=[TEAM_STRING_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--team-uri-values=[TEAM_URI_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis update` | `--team-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Set team\_enum\_values to new value. |
| `gcloud apihub apis update` | `--add-team-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Add new value to team\_enum\_values list. |
| `gcloud apihub apis update` | `--clear-team-enum-values` | FLAGS | Clear team\_enum\_values value and set to empty list. |
| `gcloud apihub apis update` | `--remove-team-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Remove existing value from team\_enum\_values list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (update example): the `gcloud apihub apis update` example in `gcloud help` names no field to change (it passes only the resource to change and its location); the example here adds `--description=DESCRIPTION`, the first update flag in the SYNOPSIS that takes a single value, and its description says which field it changes. Use the update flags on this page for other fields.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/apis/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
