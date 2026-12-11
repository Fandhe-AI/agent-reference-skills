---
source: https://docs.cloud.google.com/sdk/gcloud/reference/gemini/code-repository-indexes
---

# gcloud gemini code-repository-indexes (part 1/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud gemini code-repository-indexes create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; the `create` example passes the full resource name of a key to `--kms-key` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini code-repository-indexes create - create a code repository
        index instance

SYNOPSIS
    gcloud gemini code-repository-indexes create
        (CODE_REPOSITORY_INDEX : --location=LOCATION) [--async]
        [--kms-key=KMS_KEY] [--labels=[LABELS,...]] [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a code repository index instance.

    The instance will be created in the specified project and location.

EXAMPLES
    To create a code repository index instance my-instance in project
    PROJECT_ID and location us-central1, run:

        $ gcloud gemini code-repository-indexes create my-instance \
            --project=PROJECT_ID --location=us-central1

    To create a code repository index instance my-instance in project
    PROJECT_ID, location us-central1 with your managed encryption key run:

        $ gcloud gemini code-repository-indexes create my-instance \
            --project=PROJECT_ID --location=us-central1 \
            --kms-key=projects/PROJECT_ID/locations/KMS_LOCATION/keyRings/KEYRING/cryptoKeys/KEY

    Note: --kms-key can be only passed during index creation and can not be
    used during update.

POSITIONAL ARGUMENTS
     CodeRepositoryIndex resource - Identifier. name of resource The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument code_repository_index on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CODE_REPOSITORY_INDEX
          ID of the codeRepositoryIndex or fully qualified identifier for the
          codeRepositoryIndex.

          To set the code_repository_index attribute:
          + provide the argument code_repository_index on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the codeRepositoryIndex resource.

          To set the location attribute:
          + provide the argument code_repository_index on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --kms-key=KMS_KEY
        Customer-managed encryption key name, in the format
        projects/*/locations/*/keyRings/*/cryptoKeys/*.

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

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

### gcloud gemini code-repository-indexes delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CODE_REPOSITORY_INDEX_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini code-repository-indexes delete - delete a code repository
        index instance

SYNOPSIS
    gcloud gemini code-repository-indexes delete
        (CODE_REPOSITORY_INDEX : --location=LOCATION) [--async] [--force]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a code repository index instance.

EXAMPLES
    To delete code repository index instance CODE_REPOSITORY_INDEX_ID in project PROJECT_ID
    and location us-central1, run:

        $ gcloud gemini code-repository-indexes delete CODE_REPOSITORY_INDEX_ID \
            --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     CodeRepositoryIndex resource - Name of the resource The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument code_repository_index on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CODE_REPOSITORY_INDEX
          ID of the codeRepositoryIndex or fully qualified identifier for the
          codeRepositoryIndex.

          To set the code_repository_index attribute:
          + provide the argument code_repository_index on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the codeRepositoryIndex resource.

          To set the location attribute:
          + provide the argument code_repository_index on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --force
        If set to true, any RepositoryGroups from this CodeRepositoryIndex will
        also be deleted. (Otherwise, the request will only work if the
        CodeRepositoryIndex has no RepositoryGroups.)

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes after the first request.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

### gcloud gemini code-repository-indexes describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CODE_REPOSITORY_INDEX_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the description names the location that the command passes, `us-central1` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini code-repository-indexes describe - get details of a code
        repository index instance

SYNOPSIS
    gcloud gemini code-repository-indexes describe
        (CODE_REPOSITORY_INDEX : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get details of a code repository index instance.

EXAMPLES
    To get the details of code repository index instance CODE_REPOSITORY_INDEX_ID in project
    PROJECT_ID and location us-central1, run:

        $ gcloud gemini code-repository-indexes describe CODE_REPOSITORY_INDEX_ID \
            --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     CodeRepositoryIndex resource - Name of the resource The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument code_repository_index on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CODE_REPOSITORY_INDEX
          ID of the codeRepositoryIndex or fully qualified identifier for the
          codeRepositoryIndex.

          To set the code_repository_index attribute:
          + provide the argument code_repository_index on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the codeRepositoryIndex resource.

          To set the location attribute:
          + provide the argument code_repository_index on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

### gcloud gemini code-repository-indexes list

Adapted (not in the official docs): in this help text, the description names the location that the command passes, `us-central1` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini code-repository-indexes list - list all code repository index
        instances in a specified project and location

SYNOPSIS
    gcloud gemini code-repository-indexes list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all code repository index instances in a specified project and
    location.

EXAMPLES
    To list all code repository index instances in project my-project and
    location us-central1, run:

        $ gcloud gemini code-repository-indexes list --project=my-project \
            --location=us-central1

REQUIRED FLAGS
     Location resource - Parent value for ListCodeRepositoryIndexesRequest This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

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
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

### gcloud gemini code-repository-indexes repository-groups create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CODE_REPOSITORY_INDEX_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the `--repositories` value is single-quoted, with upper-case placeholders instead of the angle-bracket ones (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini code-repository-indexes repository-groups create - create a
        repository group for a given code repository index instance

SYNOPSIS
    gcloud gemini code-repository-indexes repository-groups create
        (REPOSITORY_GROUP
          : --code-repository-index=CODE_REPOSITORY_INDEX --location=LOCATION)
        [--async] [--labels=[LABELS,...]]
        [--repositories=[branchPattern=BRANCHPATTERN],[resource=RESOURCE]]
        [--request-id=REQUEST_ID]
        [--resources=[authConfig=AUTHCONFIG],
          [connection=CONNECTION],[sourceConfig=SOURCECONFIG],[type=TYPE]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a repository group for a given code repository index instance.

EXAMPLES
    To create a repository group my-repository-group for a code repository
    index instance CODE_REPOSITORY_INDEX_ID in project PROJECT_ID and location us-central1
    with one Developer Connect repository and branch pattern .*, run:

        $ gcloud gemini code-repository-indexes repository-groups create \
            my-repository-group --code-repository-index=CODE_REPOSITORY_INDEX_ID \
            --project=PROJECT_ID --location=us-central1 \
            --repositories='branchPattern=.*,resource=developerconnect.googleapis.com/projects/PROJECT/locations/LOCATION/connections/CONNECTION/gitRepositoryLinks/REPOSITORY'

    Developer Connect Git repository resource must already exist. Refer to
    Developer Connect documentation
    (http://cloud.google.com/developer-connect/docs/connect-repo) for more
    details.

    To create a repository group my-repository-group for a code repository
    index instance CODE_REPOSITORY_INDEX_ID in project PROJECT_ID and location us-central1
    with a fully qualified name, run:

        $ gcloud gemini code-repository-indexes repository-groups create \
            projects/PROJECT_ID/locations/us-central1/codeRepositoryIndexes/CODE_REPOSITORY_INDEX_ID/repositoryGroups/my-repository-group \
            --repositories='branchPattern=.*,resource=developerconnect.googleapis.com/projects/PROJECT/locations/LOCATION/connections/CONNECTION/gitRepositoryLinks/REPOSITORY'

    Developer Connect Git repository resource must already exist. Refer to
    Developer Connect documentation
    (http://cloud.google.com/developer-connect/docs/connect-repo) for more
    details.

    To create a repository group my-repository-group for a code repository
    index instance CODE_REPOSITORY_INDEX_ID in project PROJECT_ID and location us-central1
    with Developer Connect repositories defined in a separate file, run:

        $ gcloud gemini code-repository-indexes repository-groups create \
            my-repository-group --code-repository-index=CODE_REPOSITORY_INDEX_ID \
            --project=PROJECT_ID --location=us-central1 \
            --repositories=@/path/to/repositories.json

    Developer Connect Git repository resource must already exist. Refer to
    Developer Connect documentation
    (http://cloud.google.com/developer-connect/docs/connect-repo) for more
    details.

POSITIONAL ARGUMENTS
     RepositoryGroup resource - Identifier. name of resource The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument repository_group on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REPOSITORY_GROUP
          ID of the repositoryGroup or fully qualified identifier for the
          repositoryGroup.

          To set the repository_group attribute:
          + provide the argument repository_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --code-repository-index=CODE_REPOSITORY_INDEX
          The codeRepositoryIndex id of the repositoryGroup resource.

          To set the code-repository-index attribute:
          + provide the argument repository_group on the command line with a
            fully specified name;
          + provide the argument --code-repository-index on the command line.

       --location=LOCATION
          The location id of the repositoryGroup resource.

          To set the location attribute:
          + provide the argument repository_group on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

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

     --repositories=[branchPattern=BRANCHPATTERN],[resource=RESOURCE]
        List of repositories to group.

         branchPattern
            The Git branch pattern used for indexing in RE2 syntax. See
            https://github.com/google/re2/wiki/syntax for syntax.

         resource
            The DeveloperConnect repository full resource name, relative
            resource name or resource URL to be indexed.

        Shorthand Example:

            --repositories=branchPattern=string,resource=string --repositories=branchPattern=string,resource=string

        JSON Example:

            --repositories='[{"branchPattern": "string", "resource": "string"}]'

        File Example:

            --repositories=path_to_file.(yaml|json)

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes since the first request.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

     --resources=[authConfig=AUTHCONFIG],[connection=CONNECTION],[sourceConfig=SOURCECONFIG],[type=TYPE]
        List of third party connection resources.

         authConfig
            The authentication configuration for the resource.

             apiToken
                API Token based authentication.

                 tokenSecretResource
                    The secret key for the API token. Example:
                    projects/<project>/secrets/<secret>/versions/<version>.

                 username
                    The username for the API token.

         connection
            The DeveloperConnect connection full resource name, relative
            resource name or resource URL to be indexed.

         sourceConfig
            The source configuration for the resource.

             confluenceConfig
                Confluence source configuration.

                 pageId
                    The optional page ID of the Confluence page.

                 spaceKey
                    The space key of the Confluence space.

                 uri
                    The host address of the Confluence instance.

         type
            The type of the 3p resource.

        Shorthand Example:

            --resources=authConfig={apiToken={tokenSecretResource=string,username=string}},connection=string,sourceConfig={confluenceConfig={pageId=string,spaceKey=string,uri=string}},type=string --resources=authConfig={apiToken={tokenSecretResource=string,username=string}},connection=string,sourceConfig={confluenceConfig={pageId=string,spaceKey=string,uri=string}},type=string

        JSON Example:

            --resources='[{"authConfig": {"apiToken": {"tokenSecretResource": "string", "username": "string"}}, "connection": "string", "sourceConfig": {"confluenceConfig": {"pageId": "string", "spaceKey": "string", "uri": "string"}}, "type": "string"}]'

        File Example:

            --resources=path_to_file.(yaml|json)

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud gemini code-repository-indexes repository-groups create my-repository-group \
    --code-repository-index=CODE_REPOSITORY_INDEX_ID \
    --project=PROJECT_ID \
    --location=us-central1 \
    --repositories='branchPattern=.*,resource=developerconnect.googleapis.com/projects/PROJECT/locations/LOCATION/connections/CONNECTION/gitRepositoryLinks/REPOSITORY'

gcloud gemini code-repository-indexes repository-groups create projects/PROJECT_ID/locations/us-central1/codeRepositoryIndexes/CODE_REPOSITORY_INDEX_ID/repositoryGroups/my-repository-group \
    --repositories='branchPattern=.*,resource=developerconnect.googleapis.com/projects/PROJECT/locations/LOCATION/connections/CONNECTION/gitRepositoryLinks/REPOSITORY'

gcloud gemini code-repository-indexes repository-groups create my-repository-group \
    --code-repository-index=CODE_REPOSITORY_INDEX_ID \
    --project=PROJECT_ID \
    --location=us-central1 \
    --repositories=/path/to/repositories.json
```

### gcloud gemini code-repository-indexes repository-groups delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CODE_REPOSITORY_INDEX_ID`, `REPOSITORY_GROUP_ID`), and adds `--location=us-central1`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini code-repository-indexes repository-groups delete - delete a
        repository group from a given code repository index instance

SYNOPSIS
    gcloud gemini code-repository-indexes repository-groups delete
        (REPOSITORY_GROUP
          : --code-repository-index=CODE_REPOSITORY_INDEX --location=LOCATION)
        [--async] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a repository group from a given code repository index instance.

EXAMPLES
    To delete a repository group REPOSITORY_GROUP_ID from a code repository
    index instance CODE_REPOSITORY_INDEX_ID in project PROJECT_ID and location us-central1
    with a fully qualified name, run:

        $ gcloud gemini code-repository-indexes repository-groups delete \
            REPOSITORY_GROUP_ID --code-repository-index=CODE_REPOSITORY_INDEX_ID \
            --project=PROJECT_ID \
            --location=us-central1

POSITIONAL ARGUMENTS
     RepositoryGroup resource - Name of the resource The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument repository_group on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REPOSITORY_GROUP
          ID of the repositoryGroup or fully qualified identifier for the
          repositoryGroup.

          To set the repository_group attribute:
          + provide the argument repository_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --code-repository-index=CODE_REPOSITORY_INDEX
          The codeRepositoryIndex id of the repositoryGroup resource.

          To set the code-repository-index attribute:
          + provide the argument repository_group on the command line with a
            fully specified name;
          + provide the argument --code-repository-index on the command line.

       --location=LOCATION
          The location id of the repositoryGroup resource.

          To set the location attribute:
          + provide the argument repository_group on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes after the first request.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

### gcloud gemini code-repository-indexes repository-groups describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CODE_REPOSITORY_INDEX_ID`, `REPOSITORY_GROUP_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini code-repository-indexes repository-groups describe - get
        details of a code repository index instance

SYNOPSIS
    gcloud gemini code-repository-indexes repository-groups describe
        (REPOSITORY_GROUP
          : --code-repository-index=CODE_REPOSITORY_INDEX --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get details of a code repository index instance.

EXAMPLES
    To get the details of repository group REPOSITORY_GROUP_ID of a code
    repository index instance CODE_REPOSITORY_INDEX_ID in project PROJECT_ID and location
    us-central1, run:

        $ gcloud gemini code-repository-indexes repository-groups describe \
            REPOSITORY_GROUP_ID --code-repository-index=CODE_REPOSITORY_INDEX_ID \
            --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     RepositoryGroup resource - Name of the resource The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument repository_group on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REPOSITORY_GROUP
          ID of the repositoryGroup or fully qualified identifier for the
          repositoryGroup.

          To set the repository_group attribute:
          + provide the argument repository_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --code-repository-index=CODE_REPOSITORY_INDEX
          The codeRepositoryIndex id of the repositoryGroup resource.

          To set the code-repository-index attribute:
          + provide the argument repository_group on the command line with a
            fully specified name;
          + provide the argument --code-repository-index on the command line.

       --location=LOCATION
          The location id of the repositoryGroup resource.

          To set the location attribute:
          + provide the argument repository_group on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

### gcloud gemini code-repository-indexes repository-groups get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and add `--location=LOCATION`, which the SYNOPSIS requires with the short ID (Notes); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CODE_REPOSITORY_INDEX_ID`, `REPOSITORY_GROUP_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini code-repository-indexes repository-groups get-iam-policy -
        get the IAM policy for a code repository index repository group

SYNOPSIS
    gcloud gemini code-repository-indexes repository-groups get-iam-policy
        (REPOSITORY_GROUP
          : --code-repository-index=CODE_REPOSITORY_INDEX --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud gemini code-repository-indexes repository-groups get-iam-policy
    displays the IAM policy associated with a code repository index repository
    group. If formatted as JSON, the output can be edited and used as a policy
    file for set-iam-policy. The output includes an "etag" field identifying
    the version emitted and allowing detection of concurrent policy updates;
    see $ gcloud gemini code-repository-indexes repository-groups
    set-iam-policy for additional details.

EXAMPLES
    To print the IAM policy for a target REPOSITORY_GROUP_ID, run:

        $ gcloud gemini code-repository-indexes repository-groups \
            get-iam-policy REPOSITORY_GROUP_ID --region=us-central1 \
            --code-repository-index=CODE_REPOSITORY_INDEX_ID \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Repository group resource - The repository group for which to display the
     IAM policy. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument repository_group on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REPOSITORY_GROUP
          ID of the repository_group or fully qualified identifier for the
          repository_group.

          To set the repository_group attribute:
          + provide the argument repository_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --code-repository-index=CODE_REPOSITORY_INDEX
          ID of the code repository index resource.

          To set the code-repository-index attribute:
          + provide the argument repository_group on the command line with a
            fully specified name;
          + provide the argument --code-repository-index on the command line.

       --location=LOCATION
          Location of the Gemini resource.

          To set the location attribute:
          + provide the argument repository_group on the command line with a
            fully specified name;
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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud gemini code-repository-indexes repository-groups get-iam-policy REPOSITORY_GROUP_ID \
    --location=us-central1 \
    --code-repository-index=CODE_REPOSITORY_INDEX_ID \
    --project=PROJECT_ID
```

### gcloud gemini code-repository-indexes repository-groups list

```text
NAME
    gcloud gemini code-repository-indexes repository-groups list - list all
        repository group for a given code repository index instance

SYNOPSIS
    gcloud gemini code-repository-indexes repository-groups list
        (--code-repository-index=CODE_REPOSITORY_INDEX : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all repository group for a given code repository index instance.

EXAMPLES
    To list all repository groups of a code repository index instance
    my-instance in project my-project and location us-central1, run:

        $ gcloud gemini code-repository-indexes repository-groups list \
            --code-repository-index=my-instance --project=my-project \
            --location=us-central1

REQUIRED FLAGS
     CodeRepositoryIndex resource - Parent value for
     ListRepositoryGroupsRequest The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --code-repository-index on the command line with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --code-repository-index=CODE_REPOSITORY_INDEX
          ID of the codeRepositoryIndex or fully qualified identifier for the
          codeRepositoryIndex.

          To set the code-repository-index attribute:
          + provide the argument --code-repository-index on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location id of the codeRepositoryIndex resource.

          To set the location attribute:
          + provide the argument --code-repository-index on the command line
            with a fully specified name;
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
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

### gcloud gemini code-repository-indexes repository-groups set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the NAME line says that the command sets the IAM policy, as its DESCRIPTION does (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud gemini code-repository-indexes repository-groups set-iam-policy -
        set the IAM policy for a code repository index repository group

SYNOPSIS
    gcloud gemini code-repository-indexes repository-groups set-iam-policy
        (REPOSITORY_GROUP
          : --code-repository-index=CODE_REPOSITORY_INDEX --location=LOCATION)
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud gemini code-repository-indexes repository-groups set-iam-policy sets
    the IAM policy for a code repository index repository group as defined in a
    JSON or YAML file.

    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Repository group resource - The repository group for which to set the IAM
     policy. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument repository_group on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REPOSITORY_GROUP
          ID of the repository_group or fully qualified identifier for the
          repository_group.

          To set the repository_group attribute:
          + provide the argument repository_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --code-repository-index=CODE_REPOSITORY_INDEX
          ID of the code repository index resource.

          To set the code-repository-index attribute:
          + provide the argument repository_group on the command line with a
            fully specified name;
          + provide the argument --code-repository-index on the command line.

       --location=LOCATION
          Location of the Gemini resource.

          To set the location attribute:
          + provide the argument repository_group on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

### gcloud gemini code-repository-indexes repository-groups update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CODE_REPOSITORY_INDEX_ID`, `REPOSITORY_GROUP_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the description of the `repository-groups update` example says that the command replaces the whole list of repositories (Notes); the `--repositories` value is single-quoted, with upper-case placeholders instead of the angle-bracket ones (Notes); the rest of the help text is verbatim (see Notes).

Caution (not in the official docs): the `--repositories` flag of this example replaces the whole list of repositories of the group (the help: "Set repositories to new value. List of repositories to group."), so the repositories that the flag does not name are removed from the group. For a group with more than one repository, check the current list first with `gcloud gemini code-repository-indexes repository-groups describe` for the same group, and name every repository to keep in `--repositories`; the help also has `--add-repositories` ("Add new value to repositories list.") and `--remove-repositories` ("Remove existing value from repositories list.") (see Notes).

```text
NAME
    gcloud gemini code-repository-indexes repository-groups update - update the
        configuration of a repository group

SYNOPSIS
    gcloud gemini code-repository-indexes repository-groups update
        (REPOSITORY_GROUP
          : --code-repository-index=CODE_REPOSITORY_INDEX --location=LOCATION)
        [--async] [--request-id=REQUEST_ID]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS]
        [--repositories=[branchPattern=BRANCHPATTERN],[resource=RESOURCE]
          | --add-repositories=[branchPattern=BRANCHPATTERN],
          [resource=RESOURCE] --clear-repositories
          | --remove-repositories=[branchPattern=BRANCHPATTERN],
          [resource=RESOURCE]]
        [--resources=[authConfig=AUTHCONFIG],
          [connection=CONNECTION],[sourceConfig=SOURCECONFIG],[type=TYPE]
          | --add-resources=[authConfig=AUTHCONFIG],
          [connection=CONNECTION],[sourceConfig=SOURCECONFIG],[type=TYPE]
          --clear-resources
          | --remove-resources=[authConfig=AUTHCONFIG],
          [connection=CONNECTION],[sourceConfig=SOURCECONFIG],[type=TYPE]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the configuration of a repository group.

EXAMPLES
    To update repository group REPOSITORY_GROUP_ID of code repository index
    instance CODE_REPOSITORY_INDEX_ID in project PROJECT_ID and location us-central1 with a
    new branch pattern for one of the Git repositories (this replaces the
    whole list of repositories; see the Caution before this help text), run:

        $ gcloud gemini code-repository-indexes repository-groups update \
            REPOSITORY_GROUP_ID --code-repository-index=CODE_REPOSITORY_INDEX_ID \
            --project=PROJECT_ID --location=us-central1 \
            --repositories='branchPattern=new_branch,resource=developerconnect.googleapis.com/projects/PROJECT/locations/LOCATION/connections/CONNECTION/gitRepositoryLinks/REPOSITORY'

POSITIONAL ARGUMENTS
     RepositoryGroup resource - Identifier. name of resource The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument repository_group on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REPOSITORY_GROUP
          ID of the repositoryGroup or fully qualified identifier for the
          repositoryGroup.

          To set the repository_group attribute:
          + provide the argument repository_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --code-repository-index=CODE_REPOSITORY_INDEX
          The codeRepositoryIndex id of the repositoryGroup resource.

          To set the code-repository-index attribute:
          + provide the argument repository_group on the command line with a
            fully specified name;
          + provide the argument --code-repository-index on the command line.

       --location=LOCATION
          The location id of the repositoryGroup resource.

          To set the location attribute:
          + provide the argument repository_group on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes since the first request.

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

     Update repositories.

     At most one of these can be specified:

       --repositories=[branchPattern=BRANCHPATTERN],[resource=RESOURCE]
          Set repositories to new value. List of repositories to group.

           branchPattern
              The Git branch pattern used for indexing in RE2 syntax. See
              https://github.com/google/re2/wiki/syntax for syntax.

           resource
              The DeveloperConnect repository full resource name, relative
              resource name or resource URL to be indexed.

          Shorthand Example:

              --repositories=branchPattern=string,resource=string --repositories=branchPattern=string,resource=string

          JSON Example:

              --repositories='[{"branchPattern": "string", "resource": "string"}]'

          File Example:

              --repositories=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --add-repositories=[branchPattern=BRANCHPATTERN],[resource=RESOURCE]
            Add new value to repositories list. List of repositories to group.

             branchPattern
                The Git branch pattern used for indexing in RE2 syntax. See
                https://github.com/google/re2/wiki/syntax for syntax.

             resource
                The DeveloperConnect repository full resource name, relative
                resource name or resource URL to be indexed.

            Shorthand Example:

                --add-repositories=branchPattern=string,resource=string --add-repositories=branchPattern=string,resource=string

            JSON Example:

                --add-repositories='[{"branchPattern": "string", "resource": "string"}]'

            File Example:

                --add-repositories=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-repositories
              Clear repositories value and set to empty list.

           --remove-repositories=[branchPattern=BRANCHPATTERN],[resource=RESOURCE]
              Remove existing value from repositories list. List of
              repositories to group.

               branchPattern
                  The Git branch pattern used for indexing in RE2 syntax. See
                  https://github.com/google/re2/wiki/syntax for syntax.

               resource
                  The DeveloperConnect repository full resource name, relative
                  resource name or resource URL to be indexed.

              Shorthand Example:

                  --remove-repositories=branchPattern=string,resource=string --remove-repositories=branchPattern=string,resource=string

              JSON Example:

                  --remove-repositories='[{"branchPattern": "string", "resource": "string"}]'

              File Example:

                  --remove-repositories=path_to_file.(yaml|json)

     Update resources.

     At most one of these can be specified:

       --resources=[authConfig=AUTHCONFIG],[connection=CONNECTION],[sourceConfig=SOURCECONFIG],[type=TYPE]
          Set resources to new value. List of third party connection resources.

           authConfig
              The authentication configuration for the resource.

               apiToken
                  API Token based authentication.

                   tokenSecretResource
                      The secret key for the API token. Example:
                      projects/<project>/secrets/<secret>/versions/<version>.

                   username
                      The username for the API token.

           connection
              The DeveloperConnect connection full resource name, relative
              resource name or resource URL to be indexed.

           sourceConfig
              The source configuration for the resource.

               confluenceConfig
                  Confluence source configuration.

                   pageId
                      The optional page ID of the Confluence page.

                   spaceKey
                      The space key of the Confluence space.

                   uri
                      The host address of the Confluence instance.

           type
              The type of the 3p resource.

          Shorthand Example:

              --resources=authConfig={apiToken={tokenSecretResource=string,username=string}},connection=string,sourceConfig={confluenceConfig={pageId=string,spaceKey=string,uri=string}},type=string --resources=authConfig={apiToken={tokenSecretResource=string,username=string}},connection=string,sourceConfig={confluenceConfig={pageId=string,spaceKey=string,uri=string}},type=string

          JSON Example:

              --resources='[{"authConfig": {"apiToken": {"tokenSecretResource": "string", "username": "string"}}, "connection": "string", "sourceConfig": {"confluenceConfig": {"pageId": "string", "spaceKey": "string", "uri": "string"}}, "type": "string"}]'

          File Example:

              --resources=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --add-resources=[authConfig=AUTHCONFIG],[connection=CONNECTION],[sourceConfig=SOURCECONFIG],[type=TYPE]
            Add new value to resources list. List of third party connection
            resources.

             authConfig
                The authentication configuration for the resource.

                 apiToken
                    API Token based authentication.

                     tokenSecretResource
                        The secret key for the API token. Example:
                        projects/<project>/secrets/<secret>/versions/<version>.

                     username
                        The username for the API token.

             connection
                The DeveloperConnect connection full resource name, relative
                resource name or resource URL to be indexed.

             sourceConfig
                The source configuration for the resource.

                 confluenceConfig
                    Confluence source configuration.

                     pageId
                        The optional page ID of the Confluence page.

                     spaceKey
                        The space key of the Confluence space.

                     uri
                        The host address of the Confluence instance.

             type
                The type of the 3p resource.

            Shorthand Example:

                --add-resources=authConfig={apiToken={tokenSecretResource=string,username=string}},connection=string,sourceConfig={confluenceConfig={pageId=string,spaceKey=string,uri=string}},type=string --add-resources=authConfig={apiToken={tokenSecretResource=string,username=string}},connection=string,sourceConfig={confluenceConfig={pageId=string,spaceKey=string,uri=string}},type=string

            JSON Example:

                --add-resources='[{"authConfig": {"apiToken": {"tokenSecretResource": "string", "username": "string"}}, "connection": "string", "sourceConfig": {"confluenceConfig": {"pageId": "string", "spaceKey": "string", "uri": "string"}}, "type": "string"}]'

            File Example:

                --add-resources=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-resources
              Clear resources value and set to empty list.

           --remove-resources=[authConfig=AUTHCONFIG],[connection=CONNECTION],[sourceConfig=SOURCECONFIG],[type=TYPE]
              Remove existing value from resources list. List of third party
              connection resources.

               authConfig
                  The authentication configuration for the resource.

                   apiToken
                      API Token based authentication.

                       tokenSecretResource
                          The secret key for the API token. Example:
                          projects/<project>/secrets/<secret>/versions/<version>.

                       username
                          The username for the API token.

               connection
                  The DeveloperConnect connection full resource name, relative
                  resource name or resource URL to be indexed.

               sourceConfig
                  The source configuration for the resource.

                   confluenceConfig
                      Confluence source configuration.

                       pageId
                          The optional page ID of the Confluence page.

                       spaceKey
                          The space key of the Confluence space.

                       uri
                          The host address of the Confluence instance.

               type
                  The type of the 3p resource.

              Shorthand Example:

                  --remove-resources=authConfig={apiToken={tokenSecretResource=string,username=string}},connection=string,sourceConfig={confluenceConfig={pageId=string,spaceKey=string,uri=string}},type=string --remove-resources=authConfig={apiToken={tokenSecretResource=string,username=string}},connection=string,sourceConfig={confluenceConfig={pageId=string,spaceKey=string,uri=string}},type=string

              JSON Example:

                  --remove-resources='[{"authConfig": {"apiToken": {"tokenSecretResource": "string", "username": "string"}}, "connection": "string", "sourceConfig": {"confluenceConfig": {"pageId": "string", "spaceKey": "string", "uri": "string"}}, "type": "string"}]'

              File Example:

                  --remove-resources=path_to_file.(yaml|json)

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudaicompanion/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/gemini
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud gemini code-repository-indexes create` | `CODE_REPOSITORY_INDEX` | POSITIONAL ARGUMENTS | ID of the codeRepositoryIndex or fully qualified identifier for the codeRepositoryIndex. |
| `gcloud gemini code-repository-indexes create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the codeRepositoryIndex resource. |
| `gcloud gemini code-repository-indexes create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud gemini code-repository-indexes create` | `--kms-key=KMS_KEY` | FLAGS | Customer-managed encryption key name, in the format projects/\*/locations/\*/keyRings/\*/cryptoKeys/\*. |
| `gcloud gemini code-repository-indexes create` | `--labels=[LABELS,...]` | FLAGS | Labels as key value pairs. |
| `gcloud gemini code-repository-indexes create` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud gemini code-repository-indexes delete` | `CODE_REPOSITORY_INDEX` | POSITIONAL ARGUMENTS | ID of the codeRepositoryIndex or fully qualified identifier for the codeRepositoryIndex. |
| `gcloud gemini code-repository-indexes delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the codeRepositoryIndex resource. |
| `gcloud gemini code-repository-indexes delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud gemini code-repository-indexes delete` | `--force` | FLAGS | If set to true, any RepositoryGroups from this CodeRepositoryIndex will also be deleted. |
| `gcloud gemini code-repository-indexes delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud gemini code-repository-indexes describe` | `CODE_REPOSITORY_INDEX` | POSITIONAL ARGUMENTS | ID of the codeRepositoryIndex or fully qualified identifier for the codeRepositoryIndex. |
| `gcloud gemini code-repository-indexes describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the codeRepositoryIndex resource. |
| `gcloud gemini code-repository-indexes list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud gemini code-repository-indexes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud gemini code-repository-indexes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud gemini code-repository-indexes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud gemini code-repository-indexes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud gemini code-repository-indexes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud gemini code-repository-indexes repository-groups create` | `REPOSITORY_GROUP` | POSITIONAL ARGUMENTS | ID of the repositoryGroup or fully qualified identifier for the repositoryGroup. |
| `gcloud gemini code-repository-indexes repository-groups create` | `--code-repository-index=CODE_REPOSITORY_INDEX` | POSITIONAL ARGUMENTS | The codeRepositoryIndex id of the repositoryGroup resource. |
| `gcloud gemini code-repository-indexes repository-groups create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the repositoryGroup resource. |
| `gcloud gemini code-repository-indexes repository-groups create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud gemini code-repository-indexes repository-groups create` | `--labels=[LABELS,...]` | FLAGS | Labels as key value pairs. |
| `gcloud gemini code-repository-indexes repository-groups create` | `--repositories=[branchPattern=BRANCHPATTERN],[resource=RESOURCE]` | FLAGS | List of repositories to group. |
| `gcloud gemini code-repository-indexes repository-groups create` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud gemini code-repository-indexes repository-groups create` | `--resources=[authConfig=AUTHCONFIG],[connection=CONNECTION],[sourceConfig=SOURCECONFIG],[type=TYPE]` | FLAGS | List of third party connection resources. |
| `gcloud gemini code-repository-indexes repository-groups delete` | `REPOSITORY_GROUP` | POSITIONAL ARGUMENTS | ID of the repositoryGroup or fully qualified identifier for the repositoryGroup. |
| `gcloud gemini code-repository-indexes repository-groups delete` | `--code-repository-index=CODE_REPOSITORY_INDEX` | POSITIONAL ARGUMENTS | The codeRepositoryIndex id of the repositoryGroup resource. |
| `gcloud gemini code-repository-indexes repository-groups delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the repositoryGroup resource. |
| `gcloud gemini code-repository-indexes repository-groups delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud gemini code-repository-indexes repository-groups delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud gemini code-repository-indexes repository-groups describe` | `REPOSITORY_GROUP` | POSITIONAL ARGUMENTS | ID of the repositoryGroup or fully qualified identifier for the repositoryGroup. |
| `gcloud gemini code-repository-indexes repository-groups describe` | `--code-repository-index=CODE_REPOSITORY_INDEX` | POSITIONAL ARGUMENTS | The codeRepositoryIndex id of the repositoryGroup resource. |
| `gcloud gemini code-repository-indexes repository-groups describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the repositoryGroup resource. |
| `gcloud gemini code-repository-indexes repository-groups get-iam-policy` | `REPOSITORY_GROUP` | POSITIONAL ARGUMENTS | ID of the repository\_group or fully qualified identifier for the repository\_group. |
| `gcloud gemini code-repository-indexes repository-groups get-iam-policy` | `--code-repository-index=CODE_REPOSITORY_INDEX` | POSITIONAL ARGUMENTS | ID of the code repository index resource. |
| `gcloud gemini code-repository-indexes repository-groups get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Gemini resource. |
| `gcloud gemini code-repository-indexes repository-groups get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud gemini code-repository-indexes repository-groups get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud gemini code-repository-indexes repository-groups get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud gemini code-repository-indexes repository-groups get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud gemini code-repository-indexes repository-groups list` | `--code-repository-index=CODE_REPOSITORY_INDEX` | REQUIRED FLAGS | ID of the codeRepositoryIndex or fully qualified identifier for the codeRepositoryIndex. |
| `gcloud gemini code-repository-indexes repository-groups list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the codeRepositoryIndex resource. |
| `gcloud gemini code-repository-indexes repository-groups list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud gemini code-repository-indexes repository-groups list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud gemini code-repository-indexes repository-groups list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud gemini code-repository-indexes repository-groups list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud gemini code-repository-indexes repository-groups list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud gemini code-repository-indexes repository-groups set-iam-policy` | `REPOSITORY_GROUP` | POSITIONAL ARGUMENTS | ID of the repository\_group or fully qualified identifier for the repository\_group. |
| `gcloud gemini code-repository-indexes repository-groups set-iam-policy` | `--code-repository-index=CODE_REPOSITORY_INDEX` | POSITIONAL ARGUMENTS | ID of the code repository index resource. |
| `gcloud gemini code-repository-indexes repository-groups set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Gemini resource. |
| `gcloud gemini code-repository-indexes repository-groups set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud gemini code-repository-indexes repository-groups update` | `REPOSITORY_GROUP` | POSITIONAL ARGUMENTS | ID of the repositoryGroup or fully qualified identifier for the repositoryGroup. |
| `gcloud gemini code-repository-indexes repository-groups update` | `--code-repository-index=CODE_REPOSITORY_INDEX` | POSITIONAL ARGUMENTS | The codeRepositoryIndex id of the repositoryGroup resource. |
| `gcloud gemini code-repository-indexes repository-groups update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the repositoryGroup resource. |
| `gcloud gemini code-repository-indexes repository-groups update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud gemini code-repository-indexes repository-groups update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud gemini code-repository-indexes repository-groups update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud gemini code-repository-indexes repository-groups update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud gemini code-repository-indexes repository-groups update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud gemini code-repository-indexes repository-groups update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |
| `gcloud gemini code-repository-indexes repository-groups update` | `--repositories=[branchPattern=BRANCHPATTERN],[resource=RESOURCE]` | FLAGS | Set repositories to new value. |
| `gcloud gemini code-repository-indexes repository-groups update` | `--add-repositories=[branchPattern=BRANCHPATTERN],[resource=RESOURCE]` | FLAGS | Add new value to repositories list. |
| `gcloud gemini code-repository-indexes repository-groups update` | `--clear-repositories` | FLAGS | Clear repositories value and set to empty list. |
| `gcloud gemini code-repository-indexes repository-groups update` | `--remove-repositories=[branchPattern=BRANCHPATTERN],[resource=RESOURCE]` | FLAGS | Remove existing value from repositories list. |
| `gcloud gemini code-repository-indexes repository-groups update` | `--resources=[authConfig=AUTHCONFIG],[connection=CONNECTION],[sourceConfig=SOURCECONFIG],[type=TYPE]` | FLAGS | Set resources to new value. |
| `gcloud gemini code-repository-indexes repository-groups update` | `--add-resources=[authConfig=AUTHCONFIG],[connection=CONNECTION],[sourceConfig=SOURCECONFIG],[type=TYPE]` | FLAGS | Add new value to resources list. |
| `gcloud gemini code-repository-indexes repository-groups update` | `--clear-resources` | FLAGS | Clear resources value and set to empty list. |
| `gcloud gemini code-repository-indexes repository-groups update` | `--remove-resources=[authConfig=AUTHCONFIG],[connection=CONNECTION],[sourceConfig=SOURCECONFIG],[type=TYPE]` | FLAGS | Remove existing value from resources list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CODE_REPOSITORY_INDEX_ID`, `REPOSITORY_GROUP_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=us-central1`.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs: the `create` example passes `--kms-key=projects/*/locations/*/keyRings/*/cryptoKeys/*`, the format that the `--kms-key` description gives ("in the format projects/*/locations/*/keyRings/*/cryptoKeys/*"); unquoted, a shell expands the `*` as a glob (zsh stops with "no matches found"), and `*` is not a key name. This page writes `--kms-key=projects/PROJECT_ID/locations/KMS_LOCATION/keyRings/KEYRING/cryptoKeys/KEY` (the full resource name of a key, with the same placeholders as the other pages of this skill) (Adapted).
- Corrected from the official docs: the `describe` and `list` examples of `gcloud gemini code-repository-indexes` say "location us-central" in their descriptions, but the commands pass `--location=us-central1`; this page writes "location us-central1" in those descriptions, the location that the commands pass (Adapted).
- Corrected from the official docs: the `repository-groups create` and `update` examples write the Developer Connect repository as `projects/<PROJECT>/locations/<LOCATION>/connections/<CONNECTION>/gitRepositoryLinks/<REPOSITORY>` in an unquoted `--repositories` value; the angle-bracket placeholders are shell redirections when pasted into a shell (and `branchPattern=.*` is a glob pattern), so this page writes them as upper-case placeholders (`PROJECT`, `LOCATION`, `CONNECTION`, `REPOSITORY`) and single-quotes the value, in the examples and in the runnable form where one follows (Adapted).
- Corrected from the official docs: the NAME line of `gcloud gemini code-repository-indexes repository-groups set-iam-policy` says "get the IAM policy for a code repository index repository group" (`brief` in `surface/gemini/code_repository_indexes/repository_groups/set_iam_policy.yaml` of Google Cloud CLI 593.0.0), the summary of `get-iam-policy`. The command sets the policy: its DESCRIPTION says that it "sets the IAM policy for a code repository index repository group as defined in a JSON or YAML file", and its resource is "The repository group for which to set the IAM policy." This page writes "set the IAM policy for a code repository index repository group" in the NAME line (Adapted).
- Corrected from the official docs: the `repository-groups update` example says that it updates the repository group "with a new branch pattern for one of the Git repositories", but it passes `--repositories`, which the help describes as "Set repositories to new value. List of repositories to group."; the list in the flag replaces the whole list of the group, so a repository that the command does not name is removed from the group. This page adds a Caution before the help text and a short phrase to the description of the example (Adapted); the command is left as the help gives it. Before running it on a group with more than one repository, check the current list with `gcloud gemini code-repository-indexes repository-groups describe` for the same group and name every repository to keep; the help also has `--add-repositories` and `--remove-repositories`, which change the list instead of replacing it.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: a `--region` / `--location` that this page adds where the SYNOPSIS requires it takes the value of the full resource name in the example before an "Or with flags" example, or the region or location that the description of the example names; the `REGION` / `LOCATION` placeholder is used only when neither gives one.
- Corrected from the official docs (IAM policy examples): the `gcloud gemini code-repository-indexes repository-groups get-iam-policy` example names the resource by a short ID and omits `--location`, which the SYNOPSIS requires with it (the "To set the ... attribute" list of the help gives only a fully specified name, the flag or a property, and no default); the example here adds `--location=LOCATION` (Adapted).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `repository-groups create` and `update` examples write the Developer Connect repository as `projects/<PROJECT>/locations/<LOCATION>/connections/<CONNECTION>/gitRepositoryLinks/<REPOSITORY>` in an unquoted `--repositories` value; the angle-bracket placeholders are shell redirections when pasted into bash (and `branchPattern=.*` is a glob pattern), so the runnable form writes them as upper-case placeholders (`PROJECT`, `LOCATION`, `CONNECTION`, `REPOSITORY`) and single-quotes the value.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `repository-groups get-iam-policy` example passes `--region=us-central1`, but this command takes the location with `--location` (SYNOPSIS `(REPOSITORY_GROUP : --code-repository-index=CODE_REPOSITORY_INDEX --location=LOCATION)`) and has no `--region` (gcloud 593.0.0: "unrecognized arguments: --region=us-central1"); the runnable form uses `--location=us-central1`.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the file example passes `--repositories=@/path/to/repositories.json`; the flag description gives the file form as `--repositories=path_to_file.(yaml|json)`, without `@`, and gcloud 593.0.0 takes the `@` as part of the path ("Unable to read file [@/path/to/repositories.json]"); the runnable form drops the `@`.
- Text taken verbatim (except the examples, flag descriptions and NAME lines marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/gemini/code-repository-indexes (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
