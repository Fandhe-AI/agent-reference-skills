---
source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-identity/auth-providers/authorizations
---

# gcloud agent-identity auth-providers authorizations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud agent-identity auth-providers authorizations add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes) and name the existing resources with placeholders (`AUTHORIZATION_ID`, `AUTH_PROVIDER_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-identity auth-providers authorizations add-iam-policy-binding
        - add IAM policy binding to an Agent Identity authorization

SYNOPSIS
    gcloud agent-identity auth-providers authorizations add-iam-policy-binding
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        --member=PRINCIPAL --role=ROLE [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add an IAM policy binding to the IAM policy of an Agent Identity
    authorization. One binding consists of a member, and a role.

EXAMPLES
    To add an IAM policy binding for the role of 'ROLE_ID' for
    the user 'PRINCIPAL_EMAIL' with authorization 'AUTHORIZATION_ID', authProvider
    'AUTH_PROVIDER_ID' and location 'us-central1', run:

        $ gcloud agent-identity auth-providers authorizations \
            add-iam-policy-binding AUTHORIZATION_ID \
            --auth-provider=AUTH_PROVIDER_ID --location='us-central1' \
            --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Authorization resource - The authorization for which to add the IAM policy
     binding. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument authorization on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTHORIZATION
          ID of the authorization or fully qualified identifier for the
          authorization.

          To set the authorization attribute:
          + provide the argument authorization on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --auth-provider=AUTH_PROVIDER
          The authProvider id of the authorization resource.

          To set the auth-provider attribute:
          + provide the argument authorization on the command line with a
            fully specified name;
          + provide the argument --auth-provider on the command line.

       --location=LOCATION
          The location id of the authorization resource.

          To set the location attribute:
          + provide the argument authorization on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --member=PRINCIPAL
        The principal to add the binding for. Should be of the form
        user|group|serviceAccount:email or domain:domain.

        Examples: user:test-user@example.com, group:admins@example.com,
        serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com, or
        domain:example.com.

        Some resources also accept the following special values:
        * allUsers - Special identifier that represents anyone who is on the
          internet, with or without a Google account.
        * allAuthenticatedUsers - Special identifier that represents anyone
          who is authenticated with a Google account or a service account.

     --role=ROLE
        Role name to assign to the principal. The role name is the complete
        path of a predefined role, such as roles/logging.viewer, or the role ID
        for a custom role, such as
        organizations/{ORGANIZATION_ID}/roles/logging.viewer.

OPTIONAL FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the agentidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/iam/docs/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha agent-identity auth-providers authorizations \
            add-iam-policy-binding

        $ gcloud beta agent-identity auth-providers authorizations \
            add-iam-policy-binding
```

### gcloud agent-identity auth-providers authorizations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTHORIZATION_ID`, `AUTH_PROVIDER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-identity auth-providers authorizations delete - delete an
        authorization

SYNOPSIS
    gcloud agent-identity auth-providers authorizations delete
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a single authorization.

EXAMPLES
    To delete authorization 'AUTHORIZATION_ID' for auth provider 'AUTH_PROVIDER_ID' in
    location 'us-central1' and project 'PROJECT_ID', run:

        $ gcloud agent-identity auth-providers authorizations delete \
            AUTHORIZATION_ID --auth-provider=AUTH_PROVIDER_ID \
            --location=us-central1 --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Authorization resource - The resource name of the authorization to delete.
     Format:
     projects/{project}/locations/{location}/authProviders/{auth_provider}/authorizations/{authorization}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument authorization on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTHORIZATION
          ID of the authorization or fully qualified identifier for the
          authorization.

          To set the authorization attribute:
          + provide the argument authorization on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --auth-provider=AUTH_PROVIDER
          The authProvider id of the authorization resource.

          To set the auth-provider attribute:
          + provide the argument authorization on the command line with a
            fully specified name;
          + provide the argument --auth-provider on the command line.

       --location=LOCATION
          The location id of the authorization resource.

          To set the location attribute:
          + provide the argument authorization on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes after the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the agentidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/iam/docs/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha agent-identity auth-providers authorizations delete

        $ gcloud beta agent-identity auth-providers authorizations delete
```

### gcloud agent-identity auth-providers authorizations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTHORIZATION_ID`, `AUTH_PROVIDER_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-identity auth-providers authorizations describe - describe an
        authorization

SYNOPSIS
    gcloud agent-identity auth-providers authorizations describe
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get details of a single authorization.

EXAMPLES
    To describe authorization 'AUTHORIZATION_ID' for auth provider 'AUTH_PROVIDER_ID' in
    location 'us-central1' and project 'PROJECT_ID', run:

        $ gcloud agent-identity auth-providers authorizations describe \
            AUTHORIZATION_ID --auth-provider=AUTH_PROVIDER_ID \
            --location=us-central1 --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Authorization resource - The resource name of the authorization. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument authorization on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTHORIZATION
          ID of the authorization or fully qualified identifier for the
          authorization.

          To set the authorization attribute:
          + provide the argument authorization on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --auth-provider=AUTH_PROVIDER
          The authProvider id of the authorization resource.

          To set the auth-provider attribute:
          + provide the argument authorization on the command line with a
            fully specified name;
          + provide the argument --auth-provider on the command line.

       --location=LOCATION
          The location id of the authorization resource.

          To set the location attribute:
          + provide the argument authorization on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the agentidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/iam/docs/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha agent-identity auth-providers authorizations describe

        $ gcloud beta agent-identity auth-providers authorizations describe
```

### gcloud agent-identity auth-providers authorizations get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTHORIZATION_ID`, `AUTH_PROVIDER_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-identity auth-providers authorizations get-iam-policy - get
        the IAM policy for an Agent Identity authorization

SYNOPSIS
    gcloud agent-identity auth-providers authorizations get-iam-policy
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command gets the IAM policy for an authorization.

EXAMPLES
    To print the IAM policy for a given authorization, run:

        $ gcloud agent-identity auth-providers authorizations \
            get-iam-policy AUTHORIZATION_ID --auth-provider=AUTH_PROVIDER_ID \
            --location=LOCATION \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Authorization resource - The authorization for which to display the IAM
     policy. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument authorization on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTHORIZATION
          ID of the authorization or fully qualified identifier for the
          authorization.

          To set the authorization attribute:
          + provide the argument authorization on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --auth-provider=AUTH_PROVIDER
          The authProvider id of the authorization resource.

          To set the auth-provider attribute:
          + provide the argument authorization on the command line with a
            fully specified name;
          + provide the argument --auth-provider on the command line.

       --location=LOCATION
          The location id of the authorization resource.

          To set the location attribute:
          + provide the argument authorization on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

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
    This command uses the agentidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/iam/docs/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha agent-identity auth-providers authorizations \
            get-iam-policy

        $ gcloud beta agent-identity auth-providers authorizations \
            get-iam-policy
```

### gcloud agent-identity auth-providers authorizations list

```text
NAME
    gcloud agent-identity auth-providers authorizations list - list
        authorizations

SYNOPSIS
    gcloud agent-identity auth-providers authorizations list
        (--auth-provider=AUTH_PROVIDER : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List authorizations for a given auth provider in a project and location.

EXAMPLES
    To list authorizations for auth provider 'my-auth-provider' in location
    'us-central1' and project 'my-project', run:

        $ gcloud agent-identity auth-providers authorizations list \
            --auth-provider=my-auth-provider --location=us-central1 \
            --project=my-project

REQUIRED FLAGS
     AuthProvider resource - The parent resource where the search is performed.
     Format:
     projects/{project}/locations/{location}/authProviders/{auth_provider} The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --auth-provider on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --auth-provider=AUTH_PROVIDER
          ID of the authProvider or fully qualified identifier for the
          authProvider.

          To set the auth-provider attribute:
          + provide the argument --auth-provider on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location id of the authProvider resource.

          To set the location attribute:
          + provide the argument --auth-provider on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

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
    This command uses the agentidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/iam/docs/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha agent-identity auth-providers authorizations list

        $ gcloud beta agent-identity auth-providers authorizations list
```

### gcloud agent-identity auth-providers authorizations remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes) and name the existing resources with placeholders (`AUTHORIZATION_ID`, `AUTH_PROVIDER_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-identity auth-providers authorizations
        remove-iam-policy-binding - remove IAM policy binding from an Agent
        Identity authorization

SYNOPSIS
    gcloud agent-identity auth-providers authorizations
        remove-iam-policy-binding
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        --member=PRINCIPAL --role=ROLE [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an IAM policy binding from the IAM policy of an Agent Identity
    authorization. One binding consists of a member, and a role.

EXAMPLES
    To remove an IAM policy binding for the role of 'ROLE_ID'
    for the user 'PRINCIPAL_EMAIL' with authorization 'AUTHORIZATION_ID',
    authProvider 'AUTH_PROVIDER_ID' and location 'us-central1', run:

        $ gcloud agent-identity auth-providers authorizations \
            remove-iam-policy-binding AUTHORIZATION_ID \
            --auth-provider=AUTH_PROVIDER_ID --location='us-central1' \
            --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Authorization resource - The authorization for which to remove the IAM
     policy binding. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument authorization on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTHORIZATION
          ID of the authorization or fully qualified identifier for the
          authorization.

          To set the authorization attribute:
          + provide the argument authorization on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --auth-provider=AUTH_PROVIDER
          The authProvider id of the authorization resource.

          To set the auth-provider attribute:
          + provide the argument authorization on the command line with a
            fully specified name;
          + provide the argument --auth-provider on the command line.

       --location=LOCATION
          The location id of the authorization resource.

          To set the location attribute:
          + provide the argument authorization on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --member=PRINCIPAL
        The principal to remove the binding for. Should be of the form
        user|group|serviceAccount:email or domain:domain.

        Examples: user:test-user@example.com, group:admins@example.com,
        serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com, or
        domain:example.com.

        Deleted principals have an additional deleted: prefix and a ?uid=UID
        suffix, where UID is a unique identifier for the principal. Example:
        deleted:user:test-user@example.com?uid=123456789012345678901.

        Some resources also accept the following special values:
        * allUsers - Special identifier that represents anyone who is on the
          internet, with or without a Google account.
        * allAuthenticatedUsers - Special identifier that represents anyone
          who is authenticated with a Google account or a service account.

     --role=ROLE
        The role to remove the principal from.

OPTIONAL FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the agentidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/iam/docs/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha agent-identity auth-providers authorizations \
            remove-iam-policy-binding

        $ gcloud beta agent-identity auth-providers authorizations \
            remove-iam-policy-binding
```

### gcloud agent-identity auth-providers authorizations set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-identity auth-providers authorizations set-iam-policy - set
        the IAM policy for an Agent Identity authorization

SYNOPSIS
    gcloud agent-identity auth-providers authorizations set-iam-policy
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        POLICY_FILE [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command replaces the existing IAM policy for an authorization, given
    an authorization and a file encoded in JSON or YAML that contains the IAM
    policy.

POSITIONAL ARGUMENTS
     Authorization resource - The authorization for which to set the IAM
     policy. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument authorization on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTHORIZATION
          ID of the authorization or fully qualified identifier for the
          authorization.

          To set the authorization attribute:
          + provide the argument authorization on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --auth-provider=AUTH_PROVIDER
          The authProvider id of the authorization resource.

          To set the auth-provider attribute:
          + provide the argument authorization on the command line with a
            fully specified name;
          + provide the argument --auth-provider on the command line.

       --location=LOCATION
          The location id of the authorization resource.

          To set the location attribute:
          + provide the argument authorization on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the agentidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/iam/docs/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha agent-identity auth-providers authorizations \
            set-iam-policy

        $ gcloud beta agent-identity auth-providers authorizations \
            set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud agent-identity auth-providers authorizations get-iam-policy AUTHORIZATION_ID \
    --auth-provider=AUTH_PROVIDER_ID \
    --location=us-central1 \
    --project=PROJECT_ID
```

### gcloud agent-identity auth-providers authorizations test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-identity auth-providers authorizations test-iam-permissions -
        test IAM permissions for an Agent Identity authorization

SYNOPSIS
    gcloud agent-identity auth-providers authorizations test-iam-permissions
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        --permissions=[PERMISSIONS,...] [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Returns permissions that a caller has on the specified resource.

EXAMPLES
    To test if the caller has 'agentidentity.authorizations.get' permission on
    an authorization, run:

        $ gcloud agent-identity auth-providers authorizations \
            test-iam-permissions my-auth --auth-provider=my-auth-provider \
            --location=us-central1 \
            --permissions=agentidentity.authorizations.get \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Authorization resource - The authorization for which to test permissions.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument authorization on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTHORIZATION
          ID of the authorization or fully qualified identifier for the
          authorization.

          To set the authorization attribute:
          + provide the argument authorization on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --auth-provider=AUTH_PROVIDER
          The authProvider id of the authorization resource.

          To set the auth-provider attribute:
          + provide the argument authorization on the command line with a
            fully specified name;
          + provide the argument --auth-provider on the command line.

       --location=LOCATION
          The location id of the authorization resource.

          To set the location attribute:
          + provide the argument authorization on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --permissions=[PERMISSIONS,...]
        The permissions to test.

OPTIONAL FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the agentidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/iam/docs/

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha agent-identity auth-providers authorizations \
            test-iam-permissions

        $ gcloud beta agent-identity auth-providers authorizations \
            test-iam-permissions
```

### gcloud beta agent-identity auth-providers authorizations add-iam-policy-binding

```text
NAME
    gcloud beta agent-identity auth-providers authorizations
        add-iam-policy-binding - add IAM policy binding to an Agent Identity
        authorization

SYNOPSIS
    gcloud beta agent-identity auth-providers authorizations
        add-iam-policy-binding
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        --member=PRINCIPAL --role=ROLE [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta agent-identity auth-providers authorizations delete

```text
NAME
    gcloud beta agent-identity auth-providers authorizations delete - delete an
        authorization

SYNOPSIS
    gcloud beta agent-identity auth-providers authorizations delete
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta agent-identity auth-providers authorizations describe

```text
NAME
    gcloud beta agent-identity auth-providers authorizations describe -
        describe an authorization

SYNOPSIS
    gcloud beta agent-identity auth-providers authorizations describe
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta agent-identity auth-providers authorizations get-iam-policy

```text
NAME
    gcloud beta agent-identity auth-providers authorizations get-iam-policy -
        get the IAM policy for an Agent Identity authorization

SYNOPSIS
    gcloud beta agent-identity auth-providers authorizations get-iam-policy
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta agent-identity auth-providers authorizations list

```text
NAME
    gcloud beta agent-identity auth-providers authorizations list - list
        authorizations

SYNOPSIS
    gcloud beta agent-identity auth-providers authorizations list
        (--auth-provider=AUTH_PROVIDER : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta agent-identity auth-providers authorizations remove-iam-policy-binding

```text
NAME
    gcloud beta agent-identity auth-providers authorizations
        remove-iam-policy-binding - remove IAM policy binding from an Agent
        Identity authorization

SYNOPSIS
    gcloud beta agent-identity auth-providers authorizations
        remove-iam-policy-binding
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        --member=PRINCIPAL --role=ROLE [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta agent-identity auth-providers authorizations set-iam-policy

```text
NAME
    gcloud beta agent-identity auth-providers authorizations set-iam-policy -
        set the IAM policy for an Agent Identity authorization

SYNOPSIS
    gcloud beta agent-identity auth-providers authorizations set-iam-policy
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        POLICY_FILE [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta agent-identity auth-providers authorizations test-iam-permissions

```text
NAME
    gcloud beta agent-identity auth-providers authorizations
        test-iam-permissions - test IAM permissions for an Agent Identity
        authorization

SYNOPSIS
    gcloud beta agent-identity auth-providers authorizations
        test-iam-permissions
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        --permissions=[PERMISSIONS,...] [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-identity auth-providers authorizations add-iam-policy-binding

```text
NAME
    gcloud alpha agent-identity auth-providers authorizations
        add-iam-policy-binding - add IAM policy binding to an Agent Identity
        authorization

SYNOPSIS
    gcloud alpha agent-identity auth-providers authorizations
        add-iam-policy-binding
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        --member=PRINCIPAL --role=ROLE [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-identity auth-providers authorizations delete

```text
NAME
    gcloud alpha agent-identity auth-providers authorizations delete - delete
        an authorization

SYNOPSIS
    gcloud alpha agent-identity auth-providers authorizations delete
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-identity auth-providers authorizations describe

```text
NAME
    gcloud alpha agent-identity auth-providers authorizations describe -
        describe an authorization

SYNOPSIS
    gcloud alpha agent-identity auth-providers authorizations describe
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-identity auth-providers authorizations get-iam-policy

```text
NAME
    gcloud alpha agent-identity auth-providers authorizations get-iam-policy -
        get the IAM policy for an Agent Identity authorization

SYNOPSIS
    gcloud alpha agent-identity auth-providers authorizations get-iam-policy
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-identity auth-providers authorizations list

```text
NAME
    gcloud alpha agent-identity auth-providers authorizations list - list
        authorizations

SYNOPSIS
    gcloud alpha agent-identity auth-providers authorizations list
        (--auth-provider=AUTH_PROVIDER : --location=LOCATION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-identity auth-providers authorizations remove-iam-policy-binding

```text
NAME
    gcloud alpha agent-identity auth-providers authorizations
        remove-iam-policy-binding - remove IAM policy binding from an Agent
        Identity authorization

SYNOPSIS
    gcloud alpha agent-identity auth-providers authorizations
        remove-iam-policy-binding
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        --member=PRINCIPAL --role=ROLE [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-identity auth-providers authorizations set-iam-policy

```text
NAME
    gcloud alpha agent-identity auth-providers authorizations set-iam-policy -
        set the IAM policy for an Agent Identity authorization

SYNOPSIS
    gcloud alpha agent-identity auth-providers authorizations set-iam-policy
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        POLICY_FILE [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-identity auth-providers authorizations test-iam-permissions

```text
NAME
    gcloud alpha agent-identity auth-providers authorizations
        test-iam-permissions - test IAM permissions for an Agent Identity
        authorization

SYNOPSIS
    gcloud alpha agent-identity auth-providers authorizations
        test-iam-permissions
        (AUTHORIZATION : --auth-provider=AUTH_PROVIDER --location=LOCATION)
        --permissions=[PERMISSIONS,...] [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud agent-identity auth-providers authorizations add-iam-policy-binding` | `AUTHORIZATION` | POSITIONAL ARGUMENTS | ID of the authorization or fully qualified identifier for the authorization. |
| `gcloud agent-identity auth-providers authorizations add-iam-policy-binding` | `--auth-provider=AUTH_PROVIDER` | POSITIONAL ARGUMENTS | The authProvider id of the authorization resource. |
| `gcloud agent-identity auth-providers authorizations add-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the authorization resource. |
| `gcloud agent-identity auth-providers authorizations add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud agent-identity auth-providers authorizations add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud agent-identity auth-providers authorizations add-iam-policy-binding` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud agent-identity auth-providers authorizations delete` | `AUTHORIZATION` | POSITIONAL ARGUMENTS | ID of the authorization or fully qualified identifier for the authorization. |
| `gcloud agent-identity auth-providers authorizations delete` | `--auth-provider=AUTH_PROVIDER` | POSITIONAL ARGUMENTS | The authProvider id of the authorization resource. |
| `gcloud agent-identity auth-providers authorizations delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the authorization resource. |
| `gcloud agent-identity auth-providers authorizations delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud agent-identity auth-providers authorizations delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud agent-identity auth-providers authorizations describe` | `AUTHORIZATION` | POSITIONAL ARGUMENTS | ID of the authorization or fully qualified identifier for the authorization. |
| `gcloud agent-identity auth-providers authorizations describe` | `--auth-provider=AUTH_PROVIDER` | POSITIONAL ARGUMENTS | The authProvider id of the authorization resource. |
| `gcloud agent-identity auth-providers authorizations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the authorization resource. |
| `gcloud agent-identity auth-providers authorizations describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud agent-identity auth-providers authorizations get-iam-policy` | `AUTHORIZATION` | POSITIONAL ARGUMENTS | ID of the authorization or fully qualified identifier for the authorization. |
| `gcloud agent-identity auth-providers authorizations get-iam-policy` | `--auth-provider=AUTH_PROVIDER` | POSITIONAL ARGUMENTS | The authProvider id of the authorization resource. |
| `gcloud agent-identity auth-providers authorizations get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the authorization resource. |
| `gcloud agent-identity auth-providers authorizations get-iam-policy` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud agent-identity auth-providers authorizations get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud agent-identity auth-providers authorizations get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud agent-identity auth-providers authorizations get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud agent-identity auth-providers authorizations get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud agent-identity auth-providers authorizations list` | `--auth-provider=AUTH_PROVIDER` | REQUIRED FLAGS | ID of the authProvider or fully qualified identifier for the authProvider. |
| `gcloud agent-identity auth-providers authorizations list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the authProvider resource. |
| `gcloud agent-identity auth-providers authorizations list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud agent-identity auth-providers authorizations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud agent-identity auth-providers authorizations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud agent-identity auth-providers authorizations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud agent-identity auth-providers authorizations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud agent-identity auth-providers authorizations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud agent-identity auth-providers authorizations remove-iam-policy-binding` | `AUTHORIZATION` | POSITIONAL ARGUMENTS | ID of the authorization or fully qualified identifier for the authorization. |
| `gcloud agent-identity auth-providers authorizations remove-iam-policy-binding` | `--auth-provider=AUTH_PROVIDER` | POSITIONAL ARGUMENTS | The authProvider id of the authorization resource. |
| `gcloud agent-identity auth-providers authorizations remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the authorization resource. |
| `gcloud agent-identity auth-providers authorizations remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud agent-identity auth-providers authorizations remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud agent-identity auth-providers authorizations remove-iam-policy-binding` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud agent-identity auth-providers authorizations set-iam-policy` | `AUTHORIZATION` | POSITIONAL ARGUMENTS | ID of the authorization or fully qualified identifier for the authorization. |
| `gcloud agent-identity auth-providers authorizations set-iam-policy` | `--auth-provider=AUTH_PROVIDER` | POSITIONAL ARGUMENTS | The authProvider id of the authorization resource. |
| `gcloud agent-identity auth-providers authorizations set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the authorization resource. |
| `gcloud agent-identity auth-providers authorizations set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud agent-identity auth-providers authorizations set-iam-policy` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud agent-identity auth-providers authorizations test-iam-permissions` | `AUTHORIZATION` | POSITIONAL ARGUMENTS | ID of the authorization or fully qualified identifier for the authorization. |
| `gcloud agent-identity auth-providers authorizations test-iam-permissions` | `--auth-provider=AUTH_PROVIDER` | POSITIONAL ARGUMENTS | The authProvider id of the authorization resource. |
| `gcloud agent-identity auth-providers authorizations test-iam-permissions` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the authorization resource. |
| `gcloud agent-identity auth-providers authorizations test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | The permissions to test. |
| `gcloud agent-identity auth-providers authorizations test-iam-permissions` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`AUTHORIZATION_ID`, `AUTH_PROVIDER_ID`), also in their descriptions.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Role ID: `gcloud help` writes `roles/agentidentity.user` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`AUTHORIZATION_ID`, `AUTH_PROVIDER_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` / `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-identity/auth-providers/authorizations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
