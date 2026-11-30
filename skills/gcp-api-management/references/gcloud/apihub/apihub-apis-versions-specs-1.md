---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/apis/versions/specs
---

# gcloud apihub apis versions specs (part 1/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apihub apis versions specs create

Adapted (not in the official docs): in this help text, the `create` example is removed (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub apis versions specs create - create a Spec

SYNOPSIS
    gcloud apihub apis versions specs create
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

DESCRIPTION
    Create a spec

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

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        The display name of the spec. This can contain the file name of the
        spec.

     The attribute values associated with resource.

     This must be specified.

       Arguments for the Value.

       At most one of these can be specified:

         The attribute values of data type enum.

         --spec-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]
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

                --spec-type-enum-values=description=string,displayName=string,id=string,immutable=boolean --spec-type-enum-values=description=string,displayName=string,id=string,immutable=boolean

            JSON Example:

                --spec-type-enum-values='[{"description": "string", "displayName": "string", "id": "string", "immutable": boolean}]'

            File Example:

                --spec-type-enum-values=path_to_file.(yaml|json)

         The attribute values of data type string or JSON.

         --spec-type-json-values=[SPEC_TYPE_JSON_VALUES,...]
            The attribute values in case attribute data type is string or JSON.

         The attribute values of data type string or JSON.

         --spec-type-string-values=[SPEC_TYPE_STRING_VALUES,...]
            The attribute values in case attribute data type is string or JSON.

         The attribute values of data type string or JSON.

         --spec-type-uri-values=[SPEC_TYPE_URI_VALUES,...]
            The attribute values in case attribute data type is string or JSON.

OPTIONAL FLAGS
     --attributes=[ATTRIBUTES,...]
        The list of user defined attributes associated with the spec. The key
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

     Deployment resource - The deployments linked directly to this spec. Format
     is projects/{project}/locations/{location}/deployments/{deployment} This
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

     Documentation details.

     --documentation-external-uri=DOCUMENTATION_EXTERNAL_URI
        The uri of the externally hosted documentation.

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

     The spec contents.

     --contents=CONTENTS
        The contents of the spec.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --contents-mime-type=CONTENTS_MIME_TYPE
        The mime type of the content for example application/json,
        application/yaml, application/wsdl etc.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     LintResponse contains the response from the linter.

     --lint-response-create-time=LINT_RESPONSE_CREATE_TIME
        Timestamp when the linting response was generated.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --lint-response-linter=LINT_RESPONSE_LINTER
        Name of the linter used. LINT_RESPONSE_LINTER must be one of:

         other
            Linter type other.
         spectral
            Linter type spectral.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --lint-response-source=LINT_RESPONSE_SOURCE
        Name of the linting application.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --lint-response-state=LINT_RESPONSE_STATE
        Lint state represents success or failure for linting.
        LINT_RESPONSE_STATE must be one of:

         lint-state-error
            Linting encountered errors.
         lint-state-success
            Linting was completed successfully.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --lint-response-issues=[code=CODE],[message=MESSAGE],[path=PATH],[range=RANGE],[severity=SEVERITY]
        Array of issues found in the analyzed document.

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

     --lint-response-summary=[count=COUNT],[severity=SEVERITY]
        Summary of all issue types and counts for each severity level.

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

        $ gcloud alpha apihub apis versions specs create
```

### gcloud apihub apis versions specs delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`API_ID`, `SPEC_ID`, `VERSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub apis versions specs delete - delete a Spec

SYNOPSIS
    gcloud apihub apis versions specs delete
        (SPEC : --api=API --location=LOCATION --version=VERSION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a spec

EXAMPLES
    To delete a spec with the ID SPEC_ID for version VERSION_ID and API API_ID,
    run:

        $ gcloud apihub apis versions specs delete SPEC_ID \
            --version=VERSION_ID --api=API_ID --project=PROJECT_ID \
            --location=us-central1

POSITIONAL ARGUMENTS
     Spec resource - The name of the spec to delete. Format:
     projects/{project}/locations/{location}/apis/{api}/versions/{version}/specs/{spec}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument spec on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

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

       --location=LOCATION
          The location id of the spec resource.

          To set the location attribute:
          + provide the argument spec on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --version=VERSION
          The version id of the spec resource.

          To set the version attribute:
          + provide the argument spec on the command line with a fully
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

        $ gcloud alpha apihub apis versions specs delete
```

### gcloud apihub apis versions specs describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`API_ID`, `SPEC_ID`, `VERSION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub apis versions specs describe - describe a Spec

SYNOPSIS
    gcloud apihub apis versions specs describe
        (SPEC : --api=API --location=LOCATION --version=VERSION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a spec

EXAMPLES
    To describe a spec with the ID SPEC_ID for version VERSION_ID and API
    my-api, run:

        $ gcloud apihub apis versions specs describe SPEC_ID \
            --version=VERSION_ID --api=API_ID --project=PROJECT_ID \
            --location=us-central1

POSITIONAL ARGUMENTS
     Spec resource - The name of the spec to retrieve. Format:
     projects/{project}/locations/{location}/apis/{api}/versions/{version}/specs/{spec}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument spec on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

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

       --location=LOCATION
          The location id of the spec resource.

          To set the location attribute:
          + provide the argument spec on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --version=VERSION
          The version id of the spec resource.

          To set the version attribute:
          + provide the argument spec on the command line with a fully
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

        $ gcloud alpha apihub apis versions specs describe
```

### gcloud apihub apis versions specs get-contents

```text
NAME
    gcloud apihub apis versions specs get-contents - get the contents of a spec

SYNOPSIS
    gcloud apihub apis versions specs get-contents SPEC --api=API
        --location=LOCATION --version=VERSION [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the contents of a spec.

EXAMPLES
    To get the contents of a spec, run:

        $ gcloud apihub apis versions specs get-contents SPEC --api=API \
            --version=VERSION --location=LOCATION

POSITIONAL ARGUMENTS
     SPEC
        The spec ID.

REQUIRED FLAGS
     --api=API
        The API ID.

     --location=LOCATION
        The location ID.

     --version=VERSION
        The version ID.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha apihub apis versions specs get-contents
```

### gcloud apihub apis versions specs lint

Adapted (not in the official docs): in this help text, the `lint` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`API_ID`, `SPEC_ID`, `VERSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apihub apis versions specs lint - lint a Spec

SYNOPSIS
    gcloud apihub apis versions specs lint
        (SPEC : --api=API --location=LOCATION --version=VERSION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lint a spec

EXAMPLES
    To lint a spec with the ID SPEC_ID for version VERSION_ID and API API_ID,
    run:

        $ gcloud apihub apis versions specs lint SPEC_ID \
            --version=VERSION_ID --api=API_ID --project=PROJECT_ID \
            --location=us-central1

POSITIONAL ARGUMENTS
     Spec resource - The name of the spec to be linted. Format:
     projects/{project}/locations/{location}/apis/{api}/versions/{version}/specs/{spec}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument spec on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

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

       --location=LOCATION
          The location id of the spec resource.

          To set the location attribute:
          + provide the argument spec on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --version=VERSION
          The version id of the spec resource.

          To set the version attribute:
          + provide the argument spec on the command line with a fully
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

        $ gcloud alpha apihub apis versions specs lint
```

### gcloud apihub apis versions specs list

```text
NAME
    gcloud apihub apis versions specs list - list Specs

SYNOPSIS
    gcloud apihub apis versions specs list
        (--version=VERSION : --api=API --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List specs

EXAMPLES
    To list all specs for version my-version and API my-api, run:

        $ gcloud apihub apis versions specs list --version=my-version \
            --api=my-api --project=my-project --location=us-central1

REQUIRED FLAGS
     Version resource - The parent, which owns this collection of specs.
     Format:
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

        $ gcloud alpha apihub apis versions specs list
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apihub apis versions specs create` | `SPEC` | POSITIONAL ARGUMENTS | ID of the spec or fully qualified identifier for the spec. |
| `gcloud apihub apis versions specs create` | `--api=API` | POSITIONAL ARGUMENTS | The api id of the spec resource. |
| `gcloud apihub apis versions specs create` | `--version=VERSION` | POSITIONAL ARGUMENTS | The version id of the spec resource. |
| `gcloud apihub apis versions specs create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | The display name of the spec. |
| `gcloud apihub apis versions specs create` | `--spec-type-enum-values=[description=DESCRIPTION],[displayName=DISPLAYNAME],[id=ID],[immutable=IMMUTABLE]` | REQUIRED FLAGS | Required, The attribute values in case attribute data type is enum. |
| `gcloud apihub apis versions specs create` | `--spec-type-json-values=[SPEC_TYPE_JSON_VALUES,...]` | REQUIRED FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis versions specs create` | `--spec-type-string-values=[SPEC_TYPE_STRING_VALUES,...]` | REQUIRED FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis versions specs create` | `--spec-type-uri-values=[SPEC_TYPE_URI_VALUES,...]` | REQUIRED FLAGS | The attribute values in case attribute data type is string or JSON. |
| `gcloud apihub apis versions specs create` | `--attributes=[ATTRIBUTES,...]` | OPTIONAL FLAGS | The list of user defined attributes associated with the spec. |
| `gcloud apihub apis versions specs create` | `--deployments=[DEPLOYMENTS,...]` | OPTIONAL FLAGS | IDs of the deployments or fully qualified identifiers for the deployments. |
| `gcloud apihub apis versions specs create` | `--documentation-external-uri=DOCUMENTATION_EXTERNAL_URI` | OPTIONAL FLAGS | The uri of the externally hosted documentation. |
| `gcloud apihub apis versions specs create` | `--location=LOCATION` | OPTIONAL FLAGS | For resources \[spec, deployments\], provides fallback value for resource location attribute. |
| `gcloud apihub apis versions specs create` | `--parsing-mode=PARSING_MODE` | OPTIONAL FLAGS | Enum specifying the parsing mode for OpenAPI Specification (OAS) parsing. |
| `gcloud apihub apis versions specs create` | `--source-uri=SOURCE_URI` | OPTIONAL FLAGS | The URI of the spec source in case file is uploaded from an external version control system. |
| `gcloud apihub apis versions specs create` | `--contents=CONTENTS` | OPTIONAL FLAGS | The contents of the spec. |
| `gcloud apihub apis versions specs create` | `--contents-mime-type=CONTENTS_MIME_TYPE` | OPTIONAL FLAGS | The mime type of the content for example application/json, application/yaml, application/wsdl etc. |
| `gcloud apihub apis versions specs create` | `--lint-response-create-time=LINT_RESPONSE_CREATE_TIME` | OPTIONAL FLAGS | Timestamp when the linting response was generated. |
| `gcloud apihub apis versions specs create` | `--lint-response-linter=LINT_RESPONSE_LINTER` | OPTIONAL FLAGS | Name of the linter used. |
| `gcloud apihub apis versions specs create` | `--lint-response-source=LINT_RESPONSE_SOURCE` | OPTIONAL FLAGS | Name of the linting application. |
| `gcloud apihub apis versions specs create` | `--lint-response-state=LINT_RESPONSE_STATE` | OPTIONAL FLAGS | Lint state represents success or failure for linting. |
| `gcloud apihub apis versions specs create` | `--lint-response-issues=[code=CODE],[message=MESSAGE],[path=PATH],[range=RANGE],[severity=SEVERITY]` | OPTIONAL FLAGS | Array of issues found in the analyzed document. |
| `gcloud apihub apis versions specs create` | `--lint-response-summary=[count=COUNT],[severity=SEVERITY]` | OPTIONAL FLAGS | Summary of all issue types and counts for each severity level. |
| `gcloud apihub apis versions specs delete` | `SPEC` | POSITIONAL ARGUMENTS | ID of the spec or fully qualified identifier for the spec. |
| `gcloud apihub apis versions specs delete` | `--api=API` | POSITIONAL ARGUMENTS | The api id of the spec resource. |
| `gcloud apihub apis versions specs delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the spec resource. |
| `gcloud apihub apis versions specs delete` | `--version=VERSION` | POSITIONAL ARGUMENTS | The version id of the spec resource. |
| `gcloud apihub apis versions specs describe` | `SPEC` | POSITIONAL ARGUMENTS | ID of the spec or fully qualified identifier for the spec. |
| `gcloud apihub apis versions specs describe` | `--api=API` | POSITIONAL ARGUMENTS | The api id of the spec resource. |
| `gcloud apihub apis versions specs describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the spec resource. |
| `gcloud apihub apis versions specs describe` | `--version=VERSION` | POSITIONAL ARGUMENTS | The version id of the spec resource. |
| `gcloud apihub apis versions specs get-contents` | `SPEC` | POSITIONAL ARGUMENTS | The spec ID. |
| `gcloud apihub apis versions specs get-contents` | `--api=API` | REQUIRED FLAGS | The API ID. |
| `gcloud apihub apis versions specs get-contents` | `--location=LOCATION` | REQUIRED FLAGS | The location ID. |
| `gcloud apihub apis versions specs get-contents` | `--version=VERSION` | REQUIRED FLAGS | The version ID. |
| `gcloud apihub apis versions specs lint` | `SPEC` | POSITIONAL ARGUMENTS | ID of the spec or fully qualified identifier for the spec. |
| `gcloud apihub apis versions specs lint` | `--api=API` | POSITIONAL ARGUMENTS | The api id of the spec resource. |
| `gcloud apihub apis versions specs lint` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the spec resource. |
| `gcloud apihub apis versions specs lint` | `--version=VERSION` | POSITIONAL ARGUMENTS | The version id of the spec resource. |
| `gcloud apihub apis versions specs list` | `--version=VERSION` | REQUIRED FLAGS | ID of the version or fully qualified identifier for the version. |
| `gcloud apihub apis versions specs list` | `--api=API` | REQUIRED FLAGS | The api id of the version resource. |
| `gcloud apihub apis versions specs list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the version resource. |
| `gcloud apihub apis versions specs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud apihub apis versions specs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud apihub apis versions specs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud apihub apis versions specs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud apihub apis versions specs list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `lint` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`API_ID`, `SPEC_ID`, `VERSION_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Removed from the official examples: the `create` example of `gcloud apihub apis versions specs create` in `gcloud help` ("To create a spec with the ID my-spec for version my-version and API my-api") passes the ID as `--spec=my-spec` (the SYNOPSIS takes it as the positional `SPEC`) and `--spec-type=openapi`, and gcloud 593.0.0 rejects it ("unrecognized arguments"); gcloud 593.0.0 has no `--spec-type` flag; the SYNOPSIS requires one of `--spec-type-enum-values`, `--spec-type-json-values`, `--spec-type-string-values` and `--spec-type-uri-values`. The value to pass is not given in the help or the Discovery document (the Discovery description of `Spec.specType`: "The value should be one of the allowed values defined for `projects/{project}/locations/{location}/attributes/system-spec-type` attribute. ... The same can be retrieved via GetAttribute API."), so this page removes the example instead of guessing it: follow the SYNOPSIS and the flag descriptions above.
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/apis/versions/specs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
