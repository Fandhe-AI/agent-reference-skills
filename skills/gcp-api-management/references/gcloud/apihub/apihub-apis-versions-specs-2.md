---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/apis/versions/specs
---

# gcloud apihub apis versions specs (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apihub apis versions specs update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`API_ID`, `SPEC_ID`, `VERSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub apis versions specs update - update specs

SYNOPSIS
    gcloud apihub apis versions specs update
        (SPEC : --api=API --version=VERSION) [--display-name=DISPLAY_NAME]
        [--location=LOCATION] [--parsing-mode=PARSING_MODE]
        [--source-uri=SOURCE_URI]
        [--attributes=[ATTRIBUTES,...]
          | --update-attributes=[UPDATE_ATTRIBUTES,...] --clear-attributes
          | --remove-attributes=REMOVE_ATTRIBUTES]
        [--clear-contents
          --contents=CONTENTS --contents-mime-type=CONTENTS_MIME_TYPE]
        [--clear-documentation
          --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI]
        [--clear-lint-response
          --lint-response-create-time=LINT_RESPONSE_CREATE_TIME
          --lint-response-linter=LINT_RESPONSE_LINTER
          --lint-response-source=LINT_RESPONSE_SOURCE
          --lint-response-state=LINT_RESPONSE_STATE
          --lint-response-issues=[code=CODE],
          [message=MESSAGE],[path=PATH],[range=RANGE],[severity=SEVERITY]
          | --add-lint-response-issues=[code=CODE],
          [message=MESSAGE],[path=PATH],[range=RANGE],[severity=SEVERITY]
          --clear-lint-response-issues
          | --remove-lint-response-issues=[code=CODE],
          [message=MESSAGE],[path=PATH],[range=RANGE],[severity=SEVERITY]
          --lint-response-summary=[count=COUNT],[severity=SEVERITY]
          | --add-lint-response-summary=[count=COUNT],[severity=SEVERITY]
          --clear-lint-response-summary
          | --remove-lint-response-summary=[count=COUNT],[severity=SEVERITY]]
        [--clear-spec-type --spec-type-json-values=[SPEC_TYPE_JSON_VALUES,...]
          | --spec-type-string-values=[SPEC_TYPE_STRING_VALUES,...]
          | --spec-type-uri-values=[SPEC_TYPE_URI_VALUES,...]
          | --spec-type-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-spec-type-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-spec-type-enum-values
          | --remove-spec-type-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--deployments=[DEPLOYMENTS,...]
          | --add-deployments=[ADD_DEPLOYMENTS,...] --clear-deployments
          | --remove-deployments=[REMOVE_DEPLOYMENTS,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a spec

EXAMPLES
    To update a spec with the ID SPEC_ID for version VERSION_ID and API API_ID,
    run:

        $ gcloud apihub apis versions specs update SPEC_ID \
            --version=VERSION_ID --api=API_ID \
            --display-name="New Spec Name" --project=PROJECT_ID \
            --location=us-central1

POSITIONAL ARGUMENTS
     Spec resource - Identifier. The name of the spec.

     Format:
     projects/{project}/locations/{location}/apis/{api}/versions/{version}/specs/{spec}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument spec on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument spec on the command line with a fully specified
        name;
      * provide the argument --location on the command line.

     This must be specified.

       SPEC
          ID of the spec or fully qualified identifier for the spec.

          To set the spec attribute:
          + provide the argument spec on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --api=API
          The api id of the spec resource.

          To set the api attribute:
          + provide the argument spec on the command line with a fully
            specified name;
          + provide the argument --api on the command line.

       --version=VERSION
          The version id of the spec resource.

          To set the version attribute:
          + provide the argument spec on the command line with a fully
            specified name;
          + provide the argument --version on the command line.

FLAGS
     --display-name=DISPLAY_NAME
        The display name of the spec. This can contain the file name of the
        spec.

     --location=LOCATION
        For resources [spec, deployments], provides fallback value for resource
        location attribute. When the resource's full URI path is not provided,
        location will fallback to this flag value.

     --parsing-mode=PARSING_MODE
        Enum specifying the parsing mode for OpenAPI Specification (OAS)
        parsing. PARSING_MODE must be one of:

         relaxed
            Parsing of the Spec on create and update is relaxed, meaning that
            parsing errors the spec contents will not fail the API call.
         strict
            Parsing of the Spec on create and update is strict, meaning that
            parsing errors in the spec contents will fail the API call.

     --source-uri=SOURCE_URI
        The URI of the spec source in case file is uploaded from an external
        version control system.

     Update attributes.

     At most one of these can be specified:

       --attributes=[ATTRIBUTES,...]
          Set attributes to new value. The list of user defined attributes
          associated with the spec. The key is the attribute name. It will be
          of the format:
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
            defined attributes associated with the spec. The key is the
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

     The spec contents.

     --clear-contents
        Set googleCloudApihubV1Spec.contents back to default value.

     --contents=CONTENTS
        The contents of the spec.

     --contents-mime-type=CONTENTS_MIME_TYPE
        The mime type of the content for example application/json,
        application/yaml, application/wsdl etc.

     Documentation details.

     --clear-documentation
        Set googleCloudApihubV1Spec.documentation back to default value.

     --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI
        The uri of the externally hosted documentation.

     LintResponse contains the response from the linter.

     --clear-lint-response
        Set googleCloudApihubV1Spec.lintResponse back to default value.

     --lint-response-create-time=LINT_RESPONSE_CREATE_TIME
        Timestamp when the linting response was generated.

     --lint-response-linter=LINT_RESPONSE_LINTER
        Name of the linter used. LINT_RESPONSE_LINTER must be one of:

         other
            Linter type other.
         spectral
            Linter type spectral.

     --lint-response-source=LINT_RESPONSE_SOURCE
        Name of the linting application.

     --lint-response-state=LINT_RESPONSE_STATE
        Lint state represents success or failure for linting.
        LINT_RESPONSE_STATE must be one of:

         lint-state-error
            Linting encountered errors.
         lint-state-success
            Linting was completed successfully.

     Update lint_response_issues.

     At most one of these can be specified:

       --lint-response-issues=[code=CODE],[message=MESSAGE],[path=PATH],[range=RANGE],[severity=SEVERITY]
          Set lint_response_issues to new value. Array of issues found in the
          analyzed document.

           code
              Rule code unique to each rule defined in linter.

           message
              Human-readable message describing the issue found by the linter.

           path
              An array of strings indicating the location in the analyzed
              document where the rule was triggered.

           range
              Object describing where in the file the issue was found.

               end
                  End of the issue.

                   character
                      Character position within the line (zero-indexed).

                   line
                      Line number (zero-indexed).

               start
                  Start of the issue.

                   character
                      Character position within the line (zero-indexed).

                   line
                      Line number (zero-indexed).

           severity
              Severity level of the rule violation.

          Shorthand Example:

              --lint-response-issues=code=string,message=string,path=[string],range={end={character=int,line=int},start={character=int,line=int}},severity=string --lint-response-issues=code=string,message=string,path=[string],range={end={character=int,line=int},start={character=int,line=int}},severity=string

          JSON Example:

              --lint-response-issues='[{"code": "string", "message": "string", "path": ["string"], "range": {"end": {"character": int, "line": int}, "start": {"character": int, "line": int}}, "severity": "string"}]'

          File Example:

              --lint-response-issues=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --add-lint-response-issues=[code=CODE],[message=MESSAGE],[path=PATH],[range=RANGE],[severity=SEVERITY]
            Add new value to lint_response_issues list. Array of issues found
            in the analyzed document.

             code
                Rule code unique to each rule defined in linter.

             message
                Human-readable message describing the issue found by the
                linter.

             path
                An array of strings indicating the location in the analyzed
                document where the rule was triggered.

             range
                Object describing where in the file the issue was found.

                 end
                    End of the issue.

                     character
                        Character position within the line (zero-indexed).

                     line
                        Line number (zero-indexed).

                 start
                    Start of the issue.

                     character
                        Character position within the line (zero-indexed).

                     line
                        Line number (zero-indexed).

             severity
                Severity level of the rule violation.

            Shorthand Example:

                --add-lint-response-issues=code=string,message=string,path=[string],range={end={character=int,line=int},start={character=int,line=int}},severity=string --add-lint-response-issues=code=string,message=string,path=[string],range={end={character=int,line=int},start={character=int,line=int}},severity=string

            JSON Example:

                --add-lint-response-issues='[{"code": "string", "message": "string", "path": ["string"], "range": {"end": {"character": int, "line": int}, "start": {"character": int, "line": int}}, "severity": "string"}]'

            File Example:

                --add-lint-response-issues=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-lint-response-issues
              Clear lint_response_issues value and set to empty list.

           --remove-lint-response-issues=[code=CODE],[message=MESSAGE],[path=PATH],[range=RANGE],[severity=SEVERITY]
              Remove existing value from lint_response_issues list. Array of
              issues found in the analyzed document.

               code
                  Rule code unique to each rule defined in linter.

               message
                  Human-readable message describing the issue found by the
                  linter.

               path
                  An array of strings indicating the location in the analyzed
                  document where the rule was triggered.

               range
                  Object describing where in the file the issue was found.

                   end
                      End of the issue.

                       character
                          Character position within the line (zero-indexed).

                       line
                          Line number (zero-indexed).

                   start
                      Start of the issue.

                       character
                          Character position within the line (zero-indexed).

                       line
                          Line number (zero-indexed).

               severity
                  Severity level of the rule violation.

              Shorthand Example:

                  --remove-lint-response-issues=code=string,message=string,path=[string],range={end={character=int,line=int},start={character=int,line=int}},severity=string --remove-lint-response-issues=code=string,message=string,path=[string],range={end={character=int,line=int},start={character=int,line=int}},severity=string

              JSON Example:

                  --remove-lint-response-issues='[{"code": "string", "message": "string", "path": ["string"], "range": {"end": {"character": int, "line": int}, "start": {"character": int, "line": int}}, "severity": "string"}]'

              File Example:

                  --remove-lint-response-issues=path_to_file.(yaml|json)

     Update lint_response_summary.

     At most one of these can be specified:

       --lint-response-summary=[count=COUNT],[severity=SEVERITY]
          Set lint_response_summary to new value. Summary of all issue types
          and counts for each severity level.

           count
              Count of issues with the given severity.

           severity
              Severity of the issue.

          Shorthand Example:

              --lint-response-summary=count=int,severity=string --lint-response-summary=count=int,severity=string

          JSON Example:

              --lint-response-summary='[{"count": int, "severity": "string"}]'

          File Example:

              --lint-response-summary=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --add-lint-response-summary=[count=COUNT],[severity=SEVERITY]
            Add new value to lint_response_summary list. Summary of all issue
            types and counts for each severity level.

             count
                Count of issues with the given severity.

             severity
                Severity of the issue.

            Shorthand Example:

                --add-lint-response-summary=count=int,severity=string --add-lint-response-summary=count=int,severity=string

            JSON Example:

                --add-lint-response-summary='[{"count": int, "severity": "string"}]'

            File Example:

                --add-lint-response-summary=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-lint-response-summary
              Clear lint_response_summary value and set to empty list.

           --remove-lint-response-summary=[count=COUNT],[severity=SEVERITY]
              Remove existing value from lint_response_summary list. Summary of
              all issue types and counts for each severity level.

               count
                  Count of issues with the given severity.

               severity
                  Severity of the issue.

              Shorthand Example:

                  --remove-lint-response-summary=count=int,severity=string --remove-lint-response-summary=count=int,severity=string

              JSON Example:

                  --remove-lint-response-summary='[{"count": int, "severity": "string"}]'

              File Example:

                  --remove-lint-response-summary=path_to_file.(yaml|json)

     The attribute values associated with resource.

     --clear-spec-type
        Set googleCloudApihubV1Spec.specType back to default value.

     Arguments for the Value.

     At most one of these can be specified:

       The attribute values of data type string or JSON.

       --spec-type-json-values=[SPEC_TYPE_JSON_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --spec-type-string-values=[SPEC_TYPE_STRING_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type string or JSON.

       --spec-type-uri-values=[SPEC_TYPE_URI_VALUES,...]
          The attribute values in case attribute data type is string or JSON.

       The attribute values of data type enum.

       Update spec_type_enum_values.

       At most one of these can be specified:

         --spec-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
            Set spec_type_enum_values to new value. The attribute values in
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

                --spec-type-enum-values=description=string,displayName=string,id=string,immutable=boolean --spec-type-enum-values=description=string,displayName=string,id=string,immutable=boolean

            JSON Example:

                --spec-type-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

            File Example:

                --spec-type-enum-values=path_to_file.(yaml|json)

         Or at least one of these can be specified:

           --add-spec-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
              Add new value to spec_type_enum_values list. The attribute values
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

                  --add-spec-type-enum-values=description=string,displayName=string,id=string,immutable=boolean --add-spec-type-enum-values=description=string,displayName=string,id=string,immutable=boolean

              JSON Example:

                  --add-spec-type-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

              File Example:

                  --add-spec-type-enum-values=path_to_file.(yaml|json)

           At most one of these can be specified:

             --clear-spec-type-enum-values
                Clear spec_type_enum_values value and set to empty list.

             --remove-spec-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
                Remove existing value from spec_type_enum_values list. The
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

                    --remove-spec-type-enum-values=description=string,displayName=string,id=string,immutable=boolean --remove-spec-type-enum-values=description=string,displayName=string,id=string,immutable=boolean

                JSON Example:

                    --remove-spec-type-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

                File Example:

                    --remove-spec-type-enum-values=path_to_file.(yaml|json)

     Update deployments.

     At most one of these can be specified:

       Deployment resource - Set deployments to new value.

       The deployments linked directly to this spec. Format is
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

       The deployments linked directly to this spec. Format is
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

           The deployments linked directly to this spec. Format is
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

        $ gcloud alpha apihub apis versions specs update
```

### gcloud alpha apihub apis versions specs create

```text
NAME
    gcloud alpha apihub apis versions specs create - create a Spec

SYNOPSIS
    gcloud alpha apihub apis versions specs create
        (SPEC : --api=API --version=VERSION) --display-name=DISPLAY_NAME
        (--spec-type-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --spec-type-json-values=[SPEC_TYPE_JSON_VALUES,...]
          | --spec-type-string-values=[SPEC_TYPE_STRING_VALUES,...]
          | --spec-type-uri-values=[SPEC_TYPE_URI_VALUES,...])
        [--attributes=[ATTRIBUTES,...]] [--deployments=[DEPLOYMENTS,...]]
        [--documentation-external-uri=DOCUMENTATION_EXTERNAL_URI]
        [--location=LOCATION] [--parsing-mode=PARSING_MODE]
        [--source-uri=SOURCE_URI]
        [--contents=CONTENTS --contents-mime-type=CONTENTS_MIME_TYPE]
        [[--lint-response-create-time=LINT_RESPONSE_CREATE_TIME
          --lint-response-linter=LINT_RESPONSE_LINTER
          --lint-response-source=LINT_RESPONSE_SOURCE
          --lint-response-state=LINT_RESPONSE_STATE
          : --lint-response-issues=[code=CODE],
          [message=MESSAGE],[path=PATH],[range=RANGE],[severity=SEVERITY]
          --lint-response-summary=[count=COUNT],[severity=SEVERITY]]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apihub apis versions specs delete

```text
NAME
    gcloud alpha apihub apis versions specs delete - delete a Spec

SYNOPSIS
    gcloud alpha apihub apis versions specs delete
        (SPEC : --api=API --location=LOCATION --version=VERSION)
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha apihub apis versions specs delete SPEC_ID \
    --api=API \
    --location=LOCATION \
    --version=VERSION \
    --project=PROJECT_ID
```

### gcloud alpha apihub apis versions specs describe

```text
NAME
    gcloud alpha apihub apis versions specs describe - describe a Spec

SYNOPSIS
    gcloud alpha apihub apis versions specs describe
        (SPEC : --api=API --location=LOCATION --version=VERSION)
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha apihub apis versions specs describe SPEC_ID \
    --api=API \
    --location=LOCATION \
    --version=VERSION \
    --project=PROJECT_ID
```

### gcloud alpha apihub apis versions specs get-contents

```text
NAME
    gcloud alpha apihub apis versions specs get-contents - get the contents of
        a spec

SYNOPSIS
    gcloud alpha apihub apis versions specs get-contents SPEC --api=API
        --location=LOCATION --version=VERSION [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha apihub apis versions specs get-contents SPEC_ID \
    --api=API \
    --location=LOCATION \
    --version=VERSION \
    --project=PROJECT_ID
```

### gcloud alpha apihub apis versions specs lint

```text
NAME
    gcloud alpha apihub apis versions specs lint - lint a Spec

SYNOPSIS
    gcloud alpha apihub apis versions specs lint
        (SPEC : --api=API --location=LOCATION --version=VERSION)
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha apihub apis versions specs lint SPEC_ID \
    --api=API \
    --location=LOCATION \
    --version=VERSION \
    --project=PROJECT_ID
```

### gcloud alpha apihub apis versions specs list

```text
NAME
    gcloud alpha apihub apis versions specs list - list Specs

SYNOPSIS
    gcloud alpha apihub apis versions specs list
        (--version=VERSION : --api=API --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud alpha apihub apis versions specs list \
    --version=VERSION \
    --api=API \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud alpha apihub apis versions specs update

```text
NAME
    gcloud alpha apihub apis versions specs update - update specs

SYNOPSIS
    gcloud alpha apihub apis versions specs update
        (SPEC : --api=API --version=VERSION) [--display-name=DISPLAY_NAME]
        [--location=LOCATION] [--parsing-mode=PARSING_MODE]
        [--source-uri=SOURCE_URI]
        [--attributes=[ATTRIBUTES,...]
          | --update-attributes=[UPDATE_ATTRIBUTES,...] --clear-attributes
          | --remove-attributes=REMOVE_ATTRIBUTES]
        [--clear-contents
          --contents=CONTENTS --contents-mime-type=CONTENTS_MIME_TYPE]
        [--clear-documentation
          --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI]
        [--clear-lint-response
          --lint-response-create-time=LINT_RESPONSE_CREATE_TIME
          --lint-response-linter=LINT_RESPONSE_LINTER
          --lint-response-source=LINT_RESPONSE_SOURCE
          --lint-response-state=LINT_RESPONSE_STATE
          --lint-response-issues=[code=CODE],
          [message=MESSAGE],[path=PATH],[range=RANGE],[severity=SEVERITY]
          | --add-lint-response-issues=[code=CODE],
          [message=MESSAGE],[path=PATH],[range=RANGE],[severity=SEVERITY]
          --clear-lint-response-issues
          | --remove-lint-response-issues=[code=CODE],
          [message=MESSAGE],[path=PATH],[range=RANGE],[severity=SEVERITY]
          --lint-response-summary=[count=COUNT],[severity=SEVERITY]
          | --add-lint-response-summary=[count=COUNT],[severity=SEVERITY]
          --clear-lint-response-summary
          | --remove-lint-response-summary=[count=COUNT],[severity=SEVERITY]]
        [--clear-spec-type --spec-type-json-values=[SPEC_TYPE_JSON_VALUES,...]
          | --spec-type-string-values=[SPEC_TYPE_STRING_VALUES,...]
          | --spec-type-uri-values=[SPEC_TYPE_URI_VALUES,...]
          | --spec-type-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          | --add-spec-type-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
          --clear-spec-type-enum-values
          | --remove-spec-type-enum-values=[description=DESCRIPTION],
          [displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]]
        [--deployments=[DEPLOYMENTS,...]
          | --add-deployments=[ADD_DEPLOYMENTS,...] --clear-deployments
          | --remove-deployments=[REMOVE_DEPLOYMENTS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apihub apis versions specs update` | `SPEC` | POSITIONAL ARGUMENTS | ID of the spec or fully qualified identifier for the spec. |
| `gcloud apihub apis versions specs update` | `--api=API` | POSITIONAL ARGUMENTS | The api id of the spec resource. |
| `gcloud apihub apis versions specs update` | `--version=VERSION` | POSITIONAL ARGUMENTS | The version id of the spec resource. |
| `gcloud apihub apis versions specs update` | `--display-name=DISPLAY_NAME` | FLAGS | The display name of the spec. |
| `gcloud apihub apis versions specs update` | `--location=LOCATION` | FLAGS | For resources \[spec, deployments\], provides fallback value for resource location attribute. |
| `gcloud apihub apis versions specs update` | `--parsing-mode=PARSING_MODE` | FLAGS | Enum specifying the parsing mode for OpenAPI Specification (OAS) parsing. |
| `gcloud apihub apis versions specs update` | `--source-uri=SOURCE_URI` | FLAGS | The URI of the spec source in case file is uploaded from an external version control system. |
| `gcloud apihub apis versions specs update` | `--attributes=[ATTRIBUTES,...]` | FLAGS | Set attributes to new value. |
| `gcloud apihub apis versions specs update` | `--update-attributes=[UPDATE_ATTRIBUTES,...]` | FLAGS | Update attributes value or add key value pair. |
| `gcloud apihub apis versions specs update` | `--clear-attributes` | FLAGS | Clear attributes value and set to empty map. |
| `gcloud apihub apis versions specs update` | `--remove-attributes=REMOVE_ATTRIBUTES` | FLAGS | Remove existing value from map attributes. |
| `gcloud apihub apis versions specs update` | `--clear-contents` | FLAGS | Set googleCloudApihubV1Spec.contents back to default value. |
| `gcloud apihub apis versions specs update` | `--contents=CONTENTS` | FLAGS | The contents of the spec. |
| `gcloud apihub apis versions specs update` | `--contents-mime-type=CONTENTS_MIME_TYPE` | FLAGS | The mime type of the content for example application/json, application/yaml, application/wsdl etc. |
| `gcloud apihub apis versions specs update` | `--clear-documentation` | FLAGS | Set googleCloudApihubV1Spec.documentation back to default value. |
| `gcloud apihub apis versions specs update` | `--documentation-external-uri=DOCUMENTATION_EXTERNAL_URI` | FLAGS | The uri of the externally hosted documentation. |
| `gcloud apihub apis versions specs update` | `--clear-lint-response` | FLAGS | Set googleCloudApihubV1Spec.lintResponse back to default value. |
| `gcloud apihub apis versions specs update` | `--lint-response-create-time=LINT_RESPONSE_CREATE_TIME` | FLAGS | Timestamp when the linting response was generated. |
| `gcloud apihub apis versions specs update` | `--lint-response-linter=LINT_RESPONSE_LINTER` | FLAGS | Name of the linter used. |
| `gcloud apihub apis versions specs update` | `--lint-response-source=LINT_RESPONSE_SOURCE` | FLAGS | Name of the linting application. |
| `gcloud apihub apis versions specs update` | `--lint-response-state=LINT_RESPONSE_STATE` | FLAGS | Lint state represents success or failure for linting. |
| `gcloud apihub apis versions specs update` | `--lint-response-issues=[code=CODE],[message=MESSAGE],[path=PATH],[range=RANGE],[severity=SEVERITY]` | FLAGS | Set lint\_response\_issues to new value. |
| `gcloud apihub apis versions specs update` | `--add-lint-response-issues=[code=CODE],[message=MESSAGE],[path=PATH],[range=RANGE],[severity=SEVERITY]` | FLAGS | Add new value to lint\_response\_issues list. |
| `gcloud apihub apis versions specs update` | `--clear-lint-response-issues` | FLAGS | Clear lint\_response\_issues value and set to empty list. |
| `gcloud apihub apis versions specs update` | `--remove-lint-response-issues=[code=CODE],[message=MESSAGE],[path=PATH],[range=RANGE],[severity=SEVERITY]` | FLAGS | Remove existing value from lint\_response\_issues list. |
| `gcloud apihub apis versions specs update` | `--lint-response-summary=[count=COUNT],[severity=SEVERITY]` | FLAGS | Set lint\_response\_summary to new value. |
| `gcloud apihub apis versions specs update` | `--add-lint-response-summary=[count=COUNT],[severity=SEVERITY]` | FLAGS | Add new value to lint\_response\_summary list. |
| `gcloud apihub apis versions specs update` | `--clear-lint-response-summary` | FLAGS | Clear lint\_response\_summary value and set to empty list. |
| `gcloud apihub apis versions specs update` | `--remove-lint-response-summary=[count=COUNT],[severity=SEVERITY]` | FLAGS | Remove existing value from lint\_response\_summary list. |
| `gcloud apihub apis versions specs update` | `--clear-spec-type` | FLAGS | Set googleCloudApihubV1Spec.specType back to default value. |
| `gcloud apihub apis versions specs update` | `--spec-type-json-values=[SPEC_TYPE_JSON_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis versions specs update` | `--spec-type-string-values=[SPEC_TYPE_STRING_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis versions specs update` | `--spec-type-uri-values=[SPEC_TYPE_URI_VALUES,...]` | FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis versions specs update` | `--spec-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Set spec\_type\_enum\_values to new value. |
| `gcloud apihub apis versions specs update` | `--add-spec-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Add new value to spec\_type\_enum\_values list. |
| `gcloud apihub apis versions specs update` | `--clear-spec-type-enum-values` | FLAGS | Clear spec\_type\_enum\_values value and set to empty list. |
| `gcloud apihub apis versions specs update` | `--remove-spec-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | FLAGS | Remove existing value from spec\_type\_enum\_values list. |
| `gcloud apihub apis versions specs update` | `--deployments=[DEPLOYMENTS,...]` | FLAGS | IDs of the deployments or fully qualified identifiers for the deployments. |
| `gcloud apihub apis versions specs update` | `--add-deployments=[ADD_DEPLOYMENTS,...]` | FLAGS | IDs of the deployments or fully qualified identifiers for the deployments. |
| `gcloud apihub apis versions specs update` | `--clear-deployments` | FLAGS | Clear deployments value and set to empty list. |
| `gcloud apihub apis versions specs update` | `--remove-deployments=[REMOVE_DEPLOYMENTS,...]` | FLAGS | IDs of the deployments or fully qualified identifiers for the deployments. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud alpha apihub apis versions specs delete` / `gcloud alpha apihub apis versions specs describe` / `gcloud alpha apihub apis versions specs get-contents` / `gcloud alpha apihub apis versions specs lint` / `gcloud alpha apihub apis versions specs list` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud alpha apihub apis versions specs delete` / `gcloud alpha apihub apis versions specs lint`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`API_ID`, `SPEC_ID`, `VERSION_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/apis/versions/specs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
