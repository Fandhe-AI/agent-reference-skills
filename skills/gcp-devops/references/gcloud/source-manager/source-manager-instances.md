---
source: https://docs.cloud.google.com/sdk/gcloud/reference/source-manager/instances
---

# gcloud source-manager instances

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud source-manager instances add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes) and name the existing resources with placeholders (`INSTANCE_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager instances add-iam-policy-binding - add an IAM policy
        binding to a Secure Source Manager instance

SYNOPSIS
    gcloud source-manager instances add-iam-policy-binding
        (INSTANCE : --region=REGION) --member=PRINCIPAL --role=ROLE
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add an IAM policy binding to a Secure Source Manager instance.

EXAMPLES
    To add an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' with instance named 'INSTANCE_ID' and location
    'us-central1', run:

        $ gcloud source-manager instances add-iam-policy-binding \
            INSTANCE_ID --region='us-central1' \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Instance resource - The instance for which to add the IAM policy binding.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument instance on the command line with a fully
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

        $ gcloud alpha source-manager instances add-iam-policy-binding

        $ gcloud beta source-manager instances add-iam-policy-binding
```

### gcloud source-manager instances create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager instances create - create a Secure Source Manager
        instance

SYNOPSIS
    gcloud source-manager instances create (INSTANCE : --region=REGION)
        [--async] [--enable-workforce-identity-federation]
        [--endpoint-mode=ENDPOINT_MODE] [--kms-key=KMS_KEY]
        [--max-wait=MAX_WAIT; default="60m"]
        [--is-private : --ca-pool=CA_POOL --psc-allowed-projects=[PROJECTS,...]
          --custom-hostname-api=CUSTOM_HOSTNAME_API
          --custom-hostname-git-http=CUSTOM_HOSTNAME_GIT_HTTP
          --custom-hostname-git-ssh=CUSTOM_HOSTNAME_GIT_SSH
          --custom-hostname-html=CUSTOM_HOSTNAME_HTML] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Secure Source Manager instance.

EXAMPLES
    To create a Secure Source Manager instance named 'my-instance' in location
    'us-central1' asynchronously, run:

        $ gcloud source-manager instances create my-instance \
            --region=us-central1 \
            --project=PROJECT_ID

    To create a Secure Source Manager instance named 'my-instance' in location
    'us-central1' synchronously, and wait a maximum of 30 minutes for it to
    finish being created, run:

        $ gcloud source-manager instances create my-instance \
            --region=us-central1 --no-async --max-wait=30m \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - The Secure Source Manager instance to create. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --enable-workforce-identity-federation
        Bool indicator for workforce identity federation instance.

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

     --kms-key=KMS_KEY
        KMS key used to encrypt instance optionally.

     --max-wait=MAX_WAIT; default="60m"
        Time to synchronously wait for the operation to complete, after which
        the operation continues asynchronously. Ignored if --no-async isn't
        specified. See $ gcloud topic datetimes for information on time
        formats.

     Private instance configuration.

     --is-private
        Bool indicator for private instance.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --ca-pool=CA_POOL
        CA Pool path for private instance.

     --psc-allowed-projects=[PROJECTS,...]
        List of additional projects allowed to connect to the instance via
        private service connect.

     Custom hostname configuration.

     --custom-hostname-api=CUSTOM_HOSTNAME_API
        Custom hostname for api.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --custom-hostname-git-http=CUSTOM_HOSTNAME_GIT_HTTP
        Custom hostname for git http.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --custom-hostname-git-ssh=CUSTOM_HOSTNAME_GIT_SSH
        Custom hostname for git ssh.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --custom-hostname-html=CUSTOM_HOSTNAME_HTML
        Custom hostname for html.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha source-manager instances create

        $ gcloud beta source-manager instances create
```

### gcloud source-manager instances delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager instances delete - delete a Secure Source Manager
        instance

SYNOPSIS
    gcloud source-manager instances delete (INSTANCE : --region=REGION)
        [--async] [--endpoint-mode=ENDPOINT_MODE]
        [--max-wait=MAX_WAIT; default="60m"] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Secure Source Manager instance.

EXAMPLES
    To delete a Secure Source Manager instance named 'INSTANCE_ID' in location
    'us-central1' asynchronously, run:

        $ gcloud source-manager instances delete INSTANCE_ID \
            --region=us-central1 \
            --project=PROJECT_ID

    To delete a Secure Source Manager instance named 'INSTANCE_ID' in location
    'us-central1' synchronously, and wait a maximum of 30 minutes for it to
    finish being deleted, run:

        $ gcloud source-manager instances delete INSTANCE_ID \
            --region=us-central1 --no-async --max-wait=30m \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - The Secure Source Manager instance to delete. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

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

     --max-wait=MAX_WAIT; default="60m"
        Time to synchronously wait for the operation to complete, after which
        the operation continues asynchronously. Ignored if --no-async isn't
        specified. See $ gcloud topic datetimes for information on time
        formats.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha source-manager instances delete

        $ gcloud beta source-manager instances delete
```

### gcloud source-manager instances describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager instances describe - describe a Secure Source Manager
        instance

SYNOPSIS
    gcloud source-manager instances describe (INSTANCE : --region=REGION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get details of a Secure Source Manager instance.

EXAMPLES
    To describe a Secure Source Manager instance named 'INSTANCE_ID' in
    location 'us-central1' under the current project, run:

        $ gcloud source-manager instances describe INSTANCE_ID \
            --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - The instance you want to describe. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument instance on the command line with a fully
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

        $ gcloud alpha source-manager instances describe

        $ gcloud beta source-manager instances describe
```

### gcloud source-manager instances get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager instances get-iam-policy - get the IAM policy for a
        Secure Source Manager instance

SYNOPSIS
    gcloud source-manager instances get-iam-policy (INSTANCE : --region=REGION)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the IAM policy for a Secure Source Manager instance.

EXAMPLES
    To get the IAM policy for an instance named 'INSTANCE_ID' in location
    'us-central1', run:

        $ gcloud source-manager instances get-iam-policy INSTANCE_ID \
            --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - The Secure Source Manager instance for which to get
     the IAM policy. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument instance on the command line with a fully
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

        $ gcloud alpha source-manager instances get-iam-policy

        $ gcloud beta source-manager instances get-iam-policy
```

### gcloud source-manager instances list

```text
NAME
    gcloud source-manager instances list - list Secure Source Manager instances

SYNOPSIS
    gcloud source-manager instances list --region=REGION
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all instances on your Secure Source Manager.

EXAMPLES
    To list all Secure Source Manager instances in location 'us-central1' under
    the current project, run:

        $ gcloud source-manager instances list --region=us-central1

REQUIRED FLAGS
     Location resource - The location you want to list the instances for. This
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

        $ gcloud alpha source-manager instances list

        $ gcloud beta source-manager instances list
```

### gcloud source-manager instances remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes) and name the existing resources with placeholders (`INSTANCE_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager instances remove-iam-policy-binding - remove an IAM
        policy binding to a Secure Source Manager instance

SYNOPSIS
    gcloud source-manager instances remove-iam-policy-binding
        (INSTANCE : --region=REGION) --member=PRINCIPAL --role=ROLE
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an IAM policy binding to a Secure Source Manager instance.

EXAMPLES
    To remove an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' with instance named 'INSTANCE_ID' and location
    'us-central1', run:

        $ gcloud source-manager instances remove-iam-policy-binding \
            INSTANCE_ID --region='us-central1' \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Instance resource - The instance for which to remove the IAM policy
     binding. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument instance on the command line with a fully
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

        $ gcloud alpha source-manager instances remove-iam-policy-binding

        $ gcloud beta source-manager instances remove-iam-policy-binding
```

### gcloud source-manager instances set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager instances set-iam-policy - set the IAM policy for a
        Secure Source Manager instance

SYNOPSIS
    gcloud source-manager instances set-iam-policy (INSTANCE : --region=REGION)
        POLICY_FILE [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Set the IAM policy for a Secure Source Manager instance.

POSITIONAL ARGUMENTS
     Instance resource - The Secure Source Manager instance for which to set
     the IAM policy. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument instance on the command line with a fully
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

        $ gcloud alpha source-manager instances set-iam-policy

        $ gcloud beta source-manager instances set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud source-manager instances get-iam-policy INSTANCE_ID \
    --region=us-central1 \
    --project=PROJECT_ID
```

### gcloud beta source-manager instances add-iam-policy-binding

```text
NAME
    gcloud beta source-manager instances add-iam-policy-binding - add an IAM
        policy binding to a Secure Source Manager instance

SYNOPSIS
    gcloud beta source-manager instances add-iam-policy-binding
        (INSTANCE : --region=REGION) --member=PRINCIPAL --role=ROLE
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager instances create

```text
NAME
    gcloud beta source-manager instances create - create a Secure Source
        Manager instance

SYNOPSIS
    gcloud beta source-manager instances create (INSTANCE : --region=REGION)
        [--async] [--enable-workforce-identity-federation]
        [--endpoint-mode=ENDPOINT_MODE] [--kms-key=KMS_KEY]
        [--max-wait=MAX_WAIT; default="60m"]
        [--is-private : --ca-pool=CA_POOL --psc-allowed-projects=[PROJECTS,...]
          --custom-hostname-api=CUSTOM_HOSTNAME_API
          --custom-hostname-git-http=CUSTOM_HOSTNAME_GIT_HTTP
          --custom-hostname-git-ssh=CUSTOM_HOSTNAME_GIT_SSH
          --custom-hostname-html=CUSTOM_HOSTNAME_HTML] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager instances delete

```text
NAME
    gcloud beta source-manager instances delete - delete a Secure Source
        Manager instance

SYNOPSIS
    gcloud beta source-manager instances delete (INSTANCE : --region=REGION)
        [--async] [--endpoint-mode=ENDPOINT_MODE]
        [--max-wait=MAX_WAIT; default="60m"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager instances describe

```text
NAME
    gcloud beta source-manager instances describe - describe a Secure Source
        Manager instance

SYNOPSIS
    gcloud beta source-manager instances describe (INSTANCE : --region=REGION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager instances get-iam-policy

```text
NAME
    gcloud beta source-manager instances get-iam-policy - get the IAM policy
        for a Secure Source Manager instance

SYNOPSIS
    gcloud beta source-manager instances get-iam-policy
        (INSTANCE : --region=REGION) [--endpoint-mode=ENDPOINT_MODE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager instances list

```text
NAME
    gcloud beta source-manager instances list - list Secure Source Manager
        instances

SYNOPSIS
    gcloud beta source-manager instances list --region=REGION
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager instances remove-iam-policy-binding

```text
NAME
    gcloud beta source-manager instances remove-iam-policy-binding - remove an
        IAM policy binding to a Secure Source Manager instance

SYNOPSIS
    gcloud beta source-manager instances remove-iam-policy-binding
        (INSTANCE : --region=REGION) --member=PRINCIPAL --role=ROLE
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta source-manager instances set-iam-policy

```text
NAME
    gcloud beta source-manager instances set-iam-policy - set the IAM policy
        for a Secure Source Manager instance

SYNOPSIS
    gcloud beta source-manager instances set-iam-policy
        (INSTANCE : --region=REGION) POLICY_FILE
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager instances add-iam-policy-binding

```text
NAME
    gcloud alpha source-manager instances add-iam-policy-binding - add an IAM
        policy binding to a Secure Source Manager instance

SYNOPSIS
    gcloud alpha source-manager instances add-iam-policy-binding
        (INSTANCE : --region=REGION) --member=PRINCIPAL --role=ROLE
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager instances create

```text
NAME
    gcloud alpha source-manager instances create - create a Secure Source
        Manager instance

SYNOPSIS
    gcloud alpha source-manager instances create (INSTANCE : --region=REGION)
        [--async] [--enable-workforce-identity-federation]
        [--endpoint-mode=ENDPOINT_MODE] [--kms-key=KMS_KEY]
        [--max-wait=MAX_WAIT; default="60m"]
        [--is-private : --ca-pool=CA_POOL --psc-allowed-projects=[PROJECTS,...]
          --custom-hostname-api=CUSTOM_HOSTNAME_API
          --custom-hostname-git-http=CUSTOM_HOSTNAME_GIT_HTTP
          --custom-hostname-git-ssh=CUSTOM_HOSTNAME_GIT_SSH
          --custom-hostname-html=CUSTOM_HOSTNAME_HTML] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager instances delete

```text
NAME
    gcloud alpha source-manager instances delete - delete a Secure Source
        Manager instance

SYNOPSIS
    gcloud alpha source-manager instances delete (INSTANCE : --region=REGION)
        [--async] [--endpoint-mode=ENDPOINT_MODE]
        [--max-wait=MAX_WAIT; default="60m"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager instances describe

```text
NAME
    gcloud alpha source-manager instances describe - describe a Secure Source
        Manager instance

SYNOPSIS
    gcloud alpha source-manager instances describe (INSTANCE : --region=REGION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager instances get-iam-policy

```text
NAME
    gcloud alpha source-manager instances get-iam-policy - get the IAM policy
        for a Secure Source Manager instance

SYNOPSIS
    gcloud alpha source-manager instances get-iam-policy
        (INSTANCE : --region=REGION) [--endpoint-mode=ENDPOINT_MODE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager instances list

```text
NAME
    gcloud alpha source-manager instances list - list Secure Source Manager
        instances

SYNOPSIS
    gcloud alpha source-manager instances list --region=REGION
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager instances remove-iam-policy-binding

```text
NAME
    gcloud alpha source-manager instances remove-iam-policy-binding - remove an
        IAM policy binding to a Secure Source Manager instance

SYNOPSIS
    gcloud alpha source-manager instances remove-iam-policy-binding
        (INSTANCE : --region=REGION) --member=PRINCIPAL --role=ROLE
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager instances set-iam-policy

```text
NAME
    gcloud alpha source-manager instances set-iam-policy - set the IAM policy
        for a Secure Source Manager instance

SYNOPSIS
    gcloud alpha source-manager instances set-iam-policy
        (INSTANCE : --region=REGION) POLICY_FILE
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud source-manager instances add-iam-policy-binding` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud source-manager instances add-iam-policy-binding` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager instances add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud source-manager instances add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud source-manager instances add-iam-policy-binding` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager instances create` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud source-manager instances create` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager instances create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud source-manager instances create` | `--enable-workforce-identity-federation` | FLAGS | Bool indicator for workforce identity federation instance. |
| `gcloud source-manager instances create` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager instances create` | `--kms-key=KMS_KEY` | FLAGS | KMS key used to encrypt instance optionally. |
| `gcloud source-manager instances create` | `--max-wait=MAX_WAIT` | FLAGS | Time to synchronously wait for the operation to complete, after which the operation continues asynchronously. Default: "60m". |
| `gcloud source-manager instances create` | `--is-private` | FLAGS | Bool indicator for private instance. |
| `gcloud source-manager instances create` | `--ca-pool=CA_POOL` | FLAGS | CA Pool path for private instance. |
| `gcloud source-manager instances create` | `--psc-allowed-projects=[PROJECTS,...]` | FLAGS | List of additional projects allowed to connect to the instance via private service connect. |
| `gcloud source-manager instances create` | `--custom-hostname-api=CUSTOM_HOSTNAME_API` | FLAGS | Custom hostname for api. |
| `gcloud source-manager instances create` | `--custom-hostname-git-http=CUSTOM_HOSTNAME_GIT_HTTP` | FLAGS | Custom hostname for git http. |
| `gcloud source-manager instances create` | `--custom-hostname-git-ssh=CUSTOM_HOSTNAME_GIT_SSH` | FLAGS | Custom hostname for git ssh. |
| `gcloud source-manager instances create` | `--custom-hostname-html=CUSTOM_HOSTNAME_HTML` | FLAGS | Custom hostname for html. |
| `gcloud source-manager instances delete` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud source-manager instances delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager instances delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud source-manager instances delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager instances delete` | `--max-wait=MAX_WAIT` | FLAGS | Time to synchronously wait for the operation to complete, after which the operation continues asynchronously. Default: "60m". |
| `gcloud source-manager instances describe` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud source-manager instances describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager instances describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager instances get-iam-policy` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud source-manager instances get-iam-policy` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager instances get-iam-policy` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager instances get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud source-manager instances get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud source-manager instances get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud source-manager instances get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud source-manager instances list` | `--region=REGION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud source-manager instances list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager instances list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud source-manager instances list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud source-manager instances list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud source-manager instances list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud source-manager instances list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud source-manager instances remove-iam-policy-binding` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud source-manager instances remove-iam-policy-binding` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager instances remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud source-manager instances remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud source-manager instances remove-iam-policy-binding` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud source-manager instances set-iam-policy` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud source-manager instances set-iam-policy` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager instances set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud source-manager instances set-iam-policy` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`INSTANCE_ID`), also in their descriptions.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Role ID: `gcloud help` writes `roles/editor` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/source-manager/instances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
