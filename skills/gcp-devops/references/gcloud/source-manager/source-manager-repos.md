---
source: https://docs.cloud.google.com/sdk/gcloud/reference/source-manager/repos
---

# gcloud source-manager repos

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud source-manager repos add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and name the existing resources with placeholders (`REPOSITORY_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager repos add-iam-policy-binding - add an IAM policy
        binding to a Secure Source Manager repository

SYNOPSIS
    gcloud source-manager repos add-iam-policy-binding
        (REPOSITORY : --region=REGION) --member=PRINCIPAL --role=ROLE
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add an IAM policy binding to a Secure Source Manager repository.

EXAMPLES
    To add an IAM policy binding for the Repository Admin role
    (roles/securesourcemanager.repoAdmin) for the user PRINCIPAL_EMAIL in a
    repository named REPOSITORY_ID and location us-central1, run the following
    command:

        $ gcloud source-manager repos add-iam-policy-binding REPOSITORY_ID \
            --region=us-central1 --member=user:PRINCIPAL_EMAIL \
            --role=roles/securesourcemanager.repoAdmin \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Repository resource - Secure Source Manager repository to add the IAM
     policy binding to. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument repository on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REPOSITORY
          ID of the repository or fully qualified identifier for the
          repository.

          To set the repository attribute:
          + provide the argument repository on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument repository on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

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
    This command uses the securesourcemanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/secure-source-manager

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha source-manager repos add-iam-policy-binding

        $ gcloud beta source-manager repos add-iam-policy-binding
```

### gcloud source-manager repos create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager repos create - create a Secure Source Manager
        repository

SYNOPSIS
    gcloud source-manager repos create (REPOSITORY : --region=REGION)
        --instance=INSTANCE [--description=DESCRIPTION]
        [--[no-]enable-vulnerability-scanning] [--endpoint-mode=ENDPOINT_MODE]
        [--service-account=SERVICE_ACCOUNT]
        [--default-branch=DEFAULT_BRANCH
          --gitignores=[GITIGNORES,...] --license=LICENSE --readme=README]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Secure Source Manager repository.

EXAMPLES
    To create a repository called 'my-repo' in location 'us-central1' in
    instance 'INSTANCE_ID', run the following command:

        $ gcloud source-manager repos create my-repo --region=us-central1 \
            --instance=INSTANCE_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Repository resource - The Secure Source Manager repository to create. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument repository on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REPOSITORY
          ID of the repository or fully qualified identifier for the
          repository.

          To set the repository attribute:
          + provide the argument repository on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument repository on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

REQUIRED FLAGS
     --instance=INSTANCE
        A Secure Source Manager instance ID.

OPTIONAL FLAGS
     --description=DESCRIPTION
        Description of the repository. Cannot exceed 500 characters.

     --[no-]enable-vulnerability-scanning
        Enable vulnerability scanning on the repository. Use
        --enable-vulnerability-scanning to enable and
        --no-enable-vulnerability-scanning to disable.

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

     --service-account=SERVICE_ACCOUNT
        The service account to attach to the repository.

     Repository initialization configuration.

     --default-branch=DEFAULT_BRANCH
        Default branch name of the repository.

     --gitignores=[GITIGNORES,...]
        List of gitignore template names user can choose from. Full list can be
        found here:
        https://cloud.google.com/secure-source-manager/docs/reference/rest/v1/projects.locations.repositories#InitialConfig

     --license=LICENSE
        License template name user can choose from. Full list can be found
        here:
        https://cloud.google.com/secure-source-manager/docs/reference/rest/v1/projects.locations.repositories#InitialConfig

     --readme=README
        README template name. Valid template name(s) are: default.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha source-manager repos create

        $ gcloud beta source-manager repos create
```

### gcloud source-manager repos delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`REPOSITORY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager repos delete - delete a Secure Source Manager
        repository

SYNOPSIS
    gcloud source-manager repos delete (REPOSITORY : --region=REGION)
        [--allow-missing] [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Secure Source Manager repository.

EXAMPLES
    To delete a repository called REPOSITORY_ID in location us-central1, run the
    following command:

        $ gcloud source-manager repos delete REPOSITORY_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Repository resource - The Secure Source Manager repository to delete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument repository on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REPOSITORY
          ID of the repository or fully qualified identifier for the
          repository.

          To set the repository attribute:
          + provide the argument repository on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument repository on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

FLAGS
     --allow-missing
        If set to true, and the resource is not found, the request will succeed
        but no action will be taken on the server.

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

NOTES
    These variants are also available:

        $ gcloud alpha source-manager repos delete

        $ gcloud beta source-manager repos delete
```

### gcloud source-manager repos describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`REPOSITORY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager repos describe - describe a Secure Source Manager
        repository

SYNOPSIS
    gcloud source-manager repos describe (REPOSITORY : --region=REGION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get metadata of a Secure Source Manager repository.

EXAMPLES
    To describe a repository called REPOSITORY_ID in location us-central1, run the
    following command:

        $ gcloud source-manager repos describe REPOSITORY_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Repository resource - The Secure Source Manager repository to describe.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument repository on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REPOSITORY
          ID of the repository or fully qualified identifier for the
          repository.

          To set the repository attribute:
          + provide the argument repository on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument repository on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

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
    This command uses the securesourcemanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/secure-source-manager

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha source-manager repos describe

        $ gcloud beta source-manager repos describe
```

### gcloud source-manager repos get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`REPOSITORY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager repos get-iam-policy - get the IAM policy for a
        Secure Source Manager repository

SYNOPSIS
    gcloud source-manager repos get-iam-policy (REPOSITORY : --region=REGION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the IAM policy for a Secure Source Manager repository.

EXAMPLES
    To get the IAM policy for an repository named REPOSITORY_ID in location
    us-central1, run the following command:

        $ gcloud source-manager repos get-iam-policy REPOSITORY_ID \
            --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Repository resource - Secure Source Manager repository to get the IAM
     policy from. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument repository on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REPOSITORY
          ID of the repository or fully qualified identifier for the
          repository.

          To set the repository attribute:
          + provide the argument repository on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument repository on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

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
    This command uses the securesourcemanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/secure-source-manager

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha source-manager repos get-iam-policy

        $ gcloud beta source-manager repos get-iam-policy
```

### gcloud source-manager repos list

```text
NAME
    gcloud source-manager repos list - list all repositories under a Secure
        Source Manager instance

SYNOPSIS
    gcloud source-manager repos list --instance=INSTANCE --region=REGION
        [--endpoint-mode=ENDPOINT_MODE] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Secure Source Manager repositories.

EXAMPLES
    To list repositories in location us-central1 under instance my-instance,
    run the following command:

        $ gcloud source-manager repos list --region=us-central1 \
            --instance=my-instance

REQUIRED FLAGS
     --instance=INSTANCE
        A Secure Source Manager instance ID.

     Location resource - The Secure Source Manager location to list. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --region=REGION
          ID of the location or fully qualified identifier for the location.

          To set the region attribute:
          + provide the argument --region on the command line.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha source-manager repos list

        $ gcloud beta source-manager repos list
```

### gcloud source-manager repos remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and name the existing resources with placeholders (`REPOSITORY_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager repos remove-iam-policy-binding - remove an IAM
        policy binding from a Secure Source Manager repository

SYNOPSIS
    gcloud source-manager repos remove-iam-policy-binding
        (REPOSITORY : --region=REGION) --member=PRINCIPAL --role=ROLE
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an IAM policy binding to a Secure Source Manager repository.

EXAMPLES
    To remove the Repository Admin IAM role
    (roles/securesourcemanager.repoAdmin) binding from the user
    PRINCIPAL_EMAIL in a repository named REPOSITORY_ID and location us-central1,
    run the following command:

        $ gcloud source-manager repos remove-iam-policy-binding REPOSITORY_ID \
            --region=us-central1 --member=user:PRINCIPAL_EMAIL \
            --role=roles/securesourcemanager.repoAdmin \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Repository resource - Secure Source Manager repository to remove the IAM
     policy binding from. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument repository on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REPOSITORY
          ID of the repository or fully qualified identifier for the
          repository.

          To set the repository attribute:
          + provide the argument repository on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument repository on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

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
    This command uses the securesourcemanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/secure-source-manager

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha source-manager repos remove-iam-policy-binding

        $ gcloud beta source-manager repos remove-iam-policy-binding
```

### gcloud source-manager repos set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager repos set-iam-policy - set the IAM policy for a
        Secure Source Manager repository

SYNOPSIS
    gcloud source-manager repos set-iam-policy (REPOSITORY : --region=REGION)
        POLICY_FILE [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Set the IAM policy for a Secure Source Manager repository.

POSITIONAL ARGUMENTS
     Repository resource - Secure Source Manager repository to set the IAM
     policy on. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument repository on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REPOSITORY
          ID of the repository or fully qualified identifier for the
          repository.

          To set the repository attribute:
          + provide the argument repository on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument repository on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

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
    This command uses the securesourcemanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/secure-source-manager

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha source-manager repos set-iam-policy

        $ gcloud beta source-manager repos set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud source-manager repos get-iam-policy REPOSITORY_ID \
    --region=us-central1 \
    --project=PROJECT_ID
```

### gcloud source-manager repos update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`REPOSITORY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager repos update - update a Secure Source Manager
        repository

SYNOPSIS
    gcloud source-manager repos update (REPOSITORY : --region=REGION)
        [--description=DESCRIPTION] [--[no-]enable-vulnerability-scanning]
        [--endpoint-mode=ENDPOINT_MODE] [--service-account=SERVICE_ACCOUNT]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Secure Source Manager repository.

EXAMPLES
    To update the description of a repository called REPOSITORY_ID in location
    us-central1, run the following command:

        $ gcloud source-manager repos update REPOSITORY_ID \
            --description="new description" --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Repository resource - The Secure Source Manager repository to update. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument repository on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REPOSITORY
          ID of the repository or fully qualified identifier for the
          repository.

          To set the repository attribute:
          + provide the argument repository on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument repository on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

FLAGS
     --description=DESCRIPTION
        Description of the repository. Cannot exceed 500 characters.

     --[no-]enable-vulnerability-scanning
        Enable vulnerability scanning on the repository. Use
        --enable-vulnerability-scanning to enable and
        --no-enable-vulnerability-scanning to disable.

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

     --service-account=SERVICE_ACCOUNT
        The service account to attach to the repository.

     --validate-only
        If set to true, the request is validated and the user is provided with
        an expected result, but no actual change is made.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha source-manager repos update

        $ gcloud beta source-manager repos update
```

### gcloud beta source-manager repos add-iam-policy-binding

```text
NAME
    gcloud beta source-manager repos add-iam-policy-binding - add an IAM policy
        binding to a Secure Source Manager repository

SYNOPSIS
    gcloud beta source-manager repos add-iam-policy-binding
        (REPOSITORY : --region=REGION) --member=PRINCIPAL --role=ROLE
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager repos create

```text
NAME
    gcloud beta source-manager repos create - create a Secure Source Manager
        repository

SYNOPSIS
    gcloud beta source-manager repos create (REPOSITORY : --region=REGION)
        --instance=INSTANCE [--description=DESCRIPTION]
        [--[no-]enable-vulnerability-scanning] [--endpoint-mode=ENDPOINT_MODE]
        [--service-account=SERVICE_ACCOUNT]
        [--default-branch=DEFAULT_BRANCH
          --gitignores=[GITIGNORES,...] --license=LICENSE --readme=README]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager repos delete

```text
NAME
    gcloud beta source-manager repos delete - delete a Secure Source Manager
        repository

SYNOPSIS
    gcloud beta source-manager repos delete (REPOSITORY : --region=REGION)
        [--allow-missing] [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager repos describe

```text
NAME
    gcloud beta source-manager repos describe - describe a Secure Source
        Manager repository

SYNOPSIS
    gcloud beta source-manager repos describe (REPOSITORY : --region=REGION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager repos get-iam-policy

```text
NAME
    gcloud beta source-manager repos get-iam-policy - get the IAM policy for a
        Secure Source Manager repository

SYNOPSIS
    gcloud beta source-manager repos get-iam-policy
        (REPOSITORY : --region=REGION) [--endpoint-mode=ENDPOINT_MODE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager repos list

```text
NAME
    gcloud beta source-manager repos list - list all repositories under a
        Secure Source Manager instance

SYNOPSIS
    gcloud beta source-manager repos list --instance=INSTANCE --region=REGION
        [--endpoint-mode=ENDPOINT_MODE] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager repos remove-iam-policy-binding

```text
NAME
    gcloud beta source-manager repos remove-iam-policy-binding - remove an IAM
        policy binding from a Secure Source Manager repository

SYNOPSIS
    gcloud beta source-manager repos remove-iam-policy-binding
        (REPOSITORY : --region=REGION) --member=PRINCIPAL --role=ROLE
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager repos set-iam-policy

```text
NAME
    gcloud beta source-manager repos set-iam-policy - set the IAM policy for a
        Secure Source Manager repository

SYNOPSIS
    gcloud beta source-manager repos set-iam-policy
        (REPOSITORY : --region=REGION) POLICY_FILE
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager repos update

```text
NAME
    gcloud beta source-manager repos update - update a Secure Source Manager
        repository

SYNOPSIS
    gcloud beta source-manager repos update (REPOSITORY : --region=REGION)
        [--description=DESCRIPTION] [--[no-]enable-vulnerability-scanning]
        [--endpoint-mode=ENDPOINT_MODE] [--service-account=SERVICE_ACCOUNT]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager repos add-iam-policy-binding

```text
NAME
    gcloud alpha source-manager repos add-iam-policy-binding - add an IAM
        policy binding to a Secure Source Manager repository

SYNOPSIS
    gcloud alpha source-manager repos add-iam-policy-binding
        (REPOSITORY : --region=REGION) --member=PRINCIPAL --role=ROLE
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager repos create

```text
NAME
    gcloud alpha source-manager repos create - create a Secure Source Manager
        repository

SYNOPSIS
    gcloud alpha source-manager repos create (REPOSITORY : --region=REGION)
        --instance=INSTANCE [--description=DESCRIPTION]
        [--[no-]enable-vulnerability-scanning] [--endpoint-mode=ENDPOINT_MODE]
        [--service-account=SERVICE_ACCOUNT]
        [--default-branch=DEFAULT_BRANCH
          --gitignores=[GITIGNORES,...] --license=LICENSE --readme=README]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager repos delete

```text
NAME
    gcloud alpha source-manager repos delete - delete a Secure Source Manager
        repository

SYNOPSIS
    gcloud alpha source-manager repos delete (REPOSITORY : --region=REGION)
        [--allow-missing] [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager repos describe

```text
NAME
    gcloud alpha source-manager repos describe - describe a Secure Source
        Manager repository

SYNOPSIS
    gcloud alpha source-manager repos describe (REPOSITORY : --region=REGION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager repos get-iam-policy

```text
NAME
    gcloud alpha source-manager repos get-iam-policy - get the IAM policy for a
        Secure Source Manager repository

SYNOPSIS
    gcloud alpha source-manager repos get-iam-policy
        (REPOSITORY : --region=REGION) [--endpoint-mode=ENDPOINT_MODE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager repos list

```text
NAME
    gcloud alpha source-manager repos list - list all repositories under a
        Secure Source Manager instance

SYNOPSIS
    gcloud alpha source-manager repos list --instance=INSTANCE --region=REGION
        [--endpoint-mode=ENDPOINT_MODE] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager repos remove-iam-policy-binding

```text
NAME
    gcloud alpha source-manager repos remove-iam-policy-binding - remove an IAM
        policy binding from a Secure Source Manager repository

SYNOPSIS
    gcloud alpha source-manager repos remove-iam-policy-binding
        (REPOSITORY : --region=REGION) --member=PRINCIPAL --role=ROLE
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager repos set-iam-policy

```text
NAME
    gcloud alpha source-manager repos set-iam-policy - set the IAM policy for a
        Secure Source Manager repository

SYNOPSIS
    gcloud alpha source-manager repos set-iam-policy
        (REPOSITORY : --region=REGION) POLICY_FILE
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager repos update

```text
NAME
    gcloud alpha source-manager repos update - update a Secure Source Manager
        repository

SYNOPSIS
    gcloud alpha source-manager repos update (REPOSITORY : --region=REGION)
        [--description=DESCRIPTION] [--[no-]enable-vulnerability-scanning]
        [--endpoint-mode=ENDPOINT_MODE] [--service-account=SERVICE_ACCOUNT]
        [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud source-manager repos add-iam-policy-binding` | `REPOSITORY` | POSITIONAL ARGUMENTS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud source-manager repos add-iam-policy-binding` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager repos add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud source-manager repos add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud source-manager repos add-iam-policy-binding` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager repos create` | `REPOSITORY` | POSITIONAL ARGUMENTS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud source-manager repos create` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager repos create` | `--instance=INSTANCE` | REQUIRED FLAGS | A Secure Source Manager instance ID. |
| `gcloud source-manager repos create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the repository. |
| `gcloud source-manager repos create` | `--[no-]enable-vulnerability-scanning` | OPTIONAL FLAGS | Enable vulnerability scanning on the repository. |
| `gcloud source-manager repos create` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager repos create` | `--service-account=SERVICE_ACCOUNT` | OPTIONAL FLAGS | The service account to attach to the repository. |
| `gcloud source-manager repos create` | `--default-branch=DEFAULT_BRANCH` | OPTIONAL FLAGS | Default branch name of the repository. |
| `gcloud source-manager repos create` | `--gitignores=[GITIGNORES,...]` | OPTIONAL FLAGS | List of gitignore template names user can choose from. |
| `gcloud source-manager repos create` | `--license=LICENSE` | OPTIONAL FLAGS | License template name user can choose from. |
| `gcloud source-manager repos create` | `--readme=README` | OPTIONAL FLAGS | README template name. |
| `gcloud source-manager repos delete` | `REPOSITORY` | POSITIONAL ARGUMENTS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud source-manager repos delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager repos delete` | `--allow-missing` | FLAGS | If set to true, and the resource is not found, the request will succeed but no action will be taken on the server. |
| `gcloud source-manager repos delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager repos describe` | `REPOSITORY` | POSITIONAL ARGUMENTS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud source-manager repos describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager repos describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager repos get-iam-policy` | `REPOSITORY` | POSITIONAL ARGUMENTS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud source-manager repos get-iam-policy` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager repos get-iam-policy` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager repos get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud source-manager repos get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud source-manager repos get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud source-manager repos get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud source-manager repos list` | `--instance=INSTANCE` | REQUIRED FLAGS | A Secure Source Manager instance ID. |
| `gcloud source-manager repos list` | `--region=REGION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud source-manager repos list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager repos list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud source-manager repos list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud source-manager repos remove-iam-policy-binding` | `REPOSITORY` | POSITIONAL ARGUMENTS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud source-manager repos remove-iam-policy-binding` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager repos remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud source-manager repos remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud source-manager repos remove-iam-policy-binding` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager repos set-iam-policy` | `REPOSITORY` | POSITIONAL ARGUMENTS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud source-manager repos set-iam-policy` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager repos set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud source-manager repos set-iam-policy` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager repos update` | `REPOSITORY` | POSITIONAL ARGUMENTS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud source-manager repos update` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager repos update` | `--description=DESCRIPTION` | FLAGS | Description of the repository. |
| `gcloud source-manager repos update` | `--[no-]enable-vulnerability-scanning` | FLAGS | Enable vulnerability scanning on the repository. |
| `gcloud source-manager repos update` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager repos update` | `--service-account=SERVICE_ACCOUNT` | FLAGS | The service account to attach to the repository. |
| `gcloud source-manager repos update` | `--validate-only` | FLAGS | If set to true, the request is validated and the user is provided with an expected result, but no actual change is made. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`REPOSITORY_ID`), also in their descriptions.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`, `REPOSITORY_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/source-manager/repos (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
