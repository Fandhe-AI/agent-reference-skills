---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/oauth-clients
---

# gcloud iam oauth-clients

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam oauth-clients create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam oauth-clients create - create an OAuth client

SYNOPSIS
    gcloud iam oauth-clients create (OAUTH_CLIENT : --location=LOCATION)
        --allowed-grant-types=[ALLOWED_GRANT_TYPES,...]
        --allowed-redirect-uris=[ALLOWED_REDIRECT_URIS,...]
        --allowed-scopes=[ALLOWED_SCOPES,...] --client-type=CLIENT_TYPE
        [--description=DESCRIPTION] [--disabled] [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new OAuth client.

EXAMPLES
    The following command creates a disabled OAuth client with ID
    my-oauth-client in the default project:

        $ gcloud iam oauth-clients create my-oauth-client \
            --location="global" --client-type="confidential-client" \
            --display-name="My oauth client" \
            --description="My oauth client description" --disabled \
            --allowed-grant-types="authorization-code-grant,refresh-token-grant" \
            --allowed-scopes="https://www.googleapis.com/auth/cloud-platform,openid" --allowed-redirect-uris="https://example.com" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Oauth client resource - The OAuth client to create. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument oauth_client on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OAUTH_CLIENT
          ID of the oauth client or fully qualified identifier for the oauth
          client.

          To set the oauth_client attribute:
          + provide the argument oauth_client on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument oauth_client on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --allowed-grant-types=[ALLOWED_GRANT_TYPES,...]
        A list of OAuth grant types that are allowed for the OAuth client.

        The following grant types are currently supported:

        * authorization-code-grant

        * refresh-token-grant

     --allowed-redirect-uris=[ALLOWED_REDIRECT_URIS,...]
        A list of redirect uris that is allowed for redirecting when the
        authorization is completed.

     --allowed-scopes=[ALLOWED_SCOPES,...]
        A list of scopes that the OAuth client is allowed to request during
        OAuth flows.

        The following scopes are currently supported:

        * https://www.googleapis.com/auth/cloud-platform: View, edit,
          configure, and delete your Google Cloud data, and view the email
          address for your Google Account.

        * openid: Associate you with your personal info on Google Cloud.

        * email: The OAuth client can read a federated identity's email
          address.

        * groups: The OAuth client can read a federated identity's groups.

     --client-type=CLIENT_TYPE
        The type of OAuth client. CLIENT_TYPE must be one of:
        confidential-client, public-client.

OPTIONAL FLAGS
     --description=DESCRIPTION
        A description of the OAuth client. Cannot exceed 256 characters.

     --disabled
        Disables the OAuth client. You cannot use a disabled OAuth client for
        login. Include --no-disabled to enable a disabled OAuth client.

     --display-name=DISPLAY_NAME
        A display name for the OAuth client. Cannot exceed 32 characters.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    This variant is also available:

        $ gcloud alpha iam oauth-clients create
```

### gcloud iam oauth-clients credentials create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam oauth-clients credentials create - create an OAuth client
        credential

SYNOPSIS
    gcloud iam oauth-clients credentials create
        (CREDENTIAL : --location=LOCATION --oauth-client=OAUTH_CLIENT)
        [--disabled] [--display-name=DISPLAY_NAME] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new OAuth client credential.

EXAMPLES
    To create a disabled OAuth client credential with ID
    my-oauth-client-credential in the default project, run:

        $ gcloud iam oauth-clients credentials create \
            my-oauth-client-credential --location="global" \
            --oauth-client="my-oauth-client" \
            --display-name="My OAuth client credential" --disabled \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Oauth client credential resource - The OAuth client credential to create.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument credential on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CREDENTIAL
          ID of the oauth client credential or fully qualified identifier for
          the oauth client credential.

          To set the credential attribute:
          + provide the argument credential on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument credential on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --oauth-client=OAUTH_CLIENT
          ID to use for the OAuth client, which becomes the final component of
          the resource name. This value should be 4-32 characters, and may
          contain the characters [a-z0-9-]. The prefix gcp- is reserved for use
          by Google, and may not be specified.

          To set the oauth-client attribute:
          + provide the argument credential on the command line with a fully
            specified name;
          + provide the argument --oauth-client on the command line.

FLAGS
     --disabled
        Disables the OAuth client credential. You cannot use a disabled OAuth
        client credential for OAuth. Include --no-disabled to enable a disabled
        OAuth client credential.

     --display-name=DISPLAY_NAME
        A display name for the OAuth client credential. Cannot exceed 32
        characters.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    This variant is also available:

        $ gcloud alpha iam oauth-clients credentials create
```

### gcloud iam oauth-clients credentials delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CREDENTIAL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam oauth-clients credentials delete - delete an OAuth client
        credential

SYNOPSIS
    gcloud iam oauth-clients credentials delete
        (CREDENTIAL : --location=LOCATION --oauth-client=OAUTH_CLIENT)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an OAuth client credential.

EXAMPLES
    To delete the OAuth client credential with ID CREDENTIAL_ID in
    the default project, run:

        $ gcloud iam oauth-clients credentials delete \
            CREDENTIAL_ID --location="global" \
            --oauth-client="my-oauth-client" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Oauth client credential resource - The OAuth client credential to delete.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument credential on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CREDENTIAL
          ID of the oauth client credential or fully qualified identifier for
          the oauth client credential.

          To set the credential attribute:
          + provide the argument credential on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument credential on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --oauth-client=OAUTH_CLIENT
          ID to use for the OAuth client, which becomes the final component of
          the resource name. This value should be 4-32 characters, and may
          contain the characters [a-z0-9-]. The prefix gcp- is reserved for use
          by Google, and may not be specified.

          To set the oauth-client attribute:
          + provide the argument credential on the command line with a fully
            specified name;
          + provide the argument --oauth-client on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    This variant is also available:

        $ gcloud alpha iam oauth-clients credentials delete
```

### gcloud iam oauth-clients credentials describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CREDENTIAL_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam oauth-clients credentials describe - describe an OAuth client
        credential

SYNOPSIS
    gcloud iam oauth-clients credentials describe
        (CREDENTIAL : --location=LOCATION --oauth-client=OAUTH_CLIENT)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an OAuth client credential.

EXAMPLES
    To describe the OAuth client credential with ID CREDENTIAL_ID
    in the default project, run:

        $ gcloud iam oauth-clients credentials describe \
            CREDENTIAL_ID --location="global" \
            --oauth-client="my-oauth-client" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Oauth client credential resource - The OAuth client credential you want to
     describe. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument credential on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CREDENTIAL
          ID of the oauth client credential or fully qualified identifier for
          the oauth client credential.

          To set the credential attribute:
          + provide the argument credential on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument credential on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --oauth-client=OAUTH_CLIENT
          ID to use for the OAuth client, which becomes the final component of
          the resource name. This value should be 4-32 characters, and may
          contain the characters [a-z0-9-]. The prefix gcp- is reserved for use
          by Google, and may not be specified.

          To set the oauth-client attribute:
          + provide the argument credential on the command line with a fully
            specified name;
          + provide the argument --oauth-client on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    This variant is also available:

        $ gcloud alpha iam oauth-clients credentials describe
```

### gcloud iam oauth-clients credentials list

```text
NAME
    gcloud iam oauth-clients credentials list - list OAuth client credentials

SYNOPSIS
    gcloud iam oauth-clients credentials list
        (--oauth-client=OAUTH_CLIENT : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List OAuth client credentials.

EXAMPLES
    To list all OAuth client credentials in the default project, run:

        $ gcloud iam oauth-clients credentials list --location="global" \
            --oauth-client="my-oauth-client"

REQUIRED FLAGS
     Oauth client resource - The OAuth client you want to list credentials for.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --oauth-client on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --oauth-client=OAUTH_CLIENT
          ID of the oauth client or fully qualified identifier for the oauth
          client.

          To set the oauth-client attribute:
          + provide the argument --oauth-client on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument --oauth-client on the command line with a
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
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    This variant is also available:

        $ gcloud alpha iam oauth-clients credentials list
```

### gcloud iam oauth-clients credentials update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CREDENTIAL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam oauth-clients credentials update - update an OAuth client
        credential

SYNOPSIS
    gcloud iam oauth-clients credentials update
        (CREDENTIAL : --location=LOCATION --oauth-client=OAUTH_CLIENT)
        [--disabled] [--display-name=DISPLAY_NAME] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an OAuth client credential.

EXAMPLES
    To update the OAuth client credential with ID CREDENTIAL_ID in
    the default project, run:

        $ gcloud iam oauth-clients credentials update \
            CREDENTIAL_ID --location="global" \
            --oauth-client="my-oauth-client" \
            --display-name="My OAuth client credential" --disabled \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Oauth client credential resource - The OAuth client credential to update.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument credential on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CREDENTIAL
          ID of the oauth client credential or fully qualified identifier for
          the oauth client credential.

          To set the credential attribute:
          + provide the argument credential on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument credential on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --oauth-client=OAUTH_CLIENT
          ID to use for the OAuth client, which becomes the final component of
          the resource name. This value should be 4-32 characters, and may
          contain the characters [a-z0-9-]. The prefix gcp- is reserved for use
          by Google, and may not be specified.

          To set the oauth-client attribute:
          + provide the argument credential on the command line with a fully
            specified name;
          + provide the argument --oauth-client on the command line.

FLAGS
     --disabled
        Disables the OAuth client credential. You cannot use a disabled OAuth
        client credential for OAuth. Include --no-disabled to enable a disabled
        OAuth client credential.

     --display-name=DISPLAY_NAME
        A display name for the OAuth client credential. Cannot exceed 32
        characters.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    This variant is also available:

        $ gcloud alpha iam oauth-clients credentials update
```

### gcloud iam oauth-clients delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`OAUTH_CLIENT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam oauth-clients delete - delete an OAuth client

SYNOPSIS
    gcloud iam oauth-clients delete (OAUTH_CLIENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an OAuth client.

EXAMPLES
    The following command deletes the OAuth client with the ID OAUTH_CLIENT_ID
    in the default project:

        $ gcloud iam oauth-clients delete OAUTH_CLIENT_ID --location="global" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Oauth client resource - The OAuth client to delete. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument oauth_client on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OAUTH_CLIENT
          ID of the oauth client or fully qualified identifier for the oauth
          client.

          To set the oauth_client attribute:
          + provide the argument oauth_client on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument oauth_client on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    This variant is also available:

        $ gcloud alpha iam oauth-clients delete
```

### gcloud iam oauth-clients describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`OAUTH_CLIENT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam oauth-clients describe - describe an OAuth client

SYNOPSIS
    gcloud iam oauth-clients describe (OAUTH_CLIENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an OAuth client.

EXAMPLES
    The following command describes the OAuth client with the ID
    OAUTH_CLIENT_ID in the default project:

        $ gcloud iam oauth-clients describe OAUTH_CLIENT_ID \
            --location="global" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Oauth client resource - The OAuth client you want to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument oauth_client on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OAUTH_CLIENT
          ID of the oauth client or fully qualified identifier for the oauth
          client.

          To set the oauth_client attribute:
          + provide the argument oauth_client on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument oauth_client on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    This variant is also available:

        $ gcloud alpha iam oauth-clients describe
```

### gcloud iam oauth-clients list

```text
NAME
    gcloud iam oauth-clients list - list OAuth clients

SYNOPSIS
    gcloud iam oauth-clients list --location=LOCATION [--show-deleted]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List OAuth clients.

EXAMPLES
    The following command lists all OAuth clients in the default project,
    including the soft-deleted ones:

        $ gcloud iam oauth-clients list --location="global" --show-deleted

REQUIRED FLAGS
     Location resource - The location you want to list OAuth clients for. This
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

FLAGS
     --show-deleted
        Whether to return soft-deleted OAuth clients.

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
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    This variant is also available:

        $ gcloud alpha iam oauth-clients list
```

### gcloud iam oauth-clients undelete

Adapted (not in the official docs): in this help text, the `undelete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`OAUTH_CLIENT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam oauth-clients undelete - undelete an OAuth client

SYNOPSIS
    gcloud iam oauth-clients undelete (OAUTH_CLIENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Undelete an OAuth client.

EXAMPLES
    The following command undeletes the OAuth client with the ID
    OAUTH_CLIENT_ID in the default project:

        $ gcloud iam oauth-clients undelete OAUTH_CLIENT_ID \
            --location="global" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Oauth client resource - The OAuth client to undelete. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument oauth_client on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OAUTH_CLIENT
          ID of the oauth client or fully qualified identifier for the oauth
          client.

          To set the oauth_client attribute:
          + provide the argument oauth_client on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument oauth_client on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    This variant is also available:

        $ gcloud alpha iam oauth-clients undelete
```

### gcloud iam oauth-clients update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`OAUTH_CLIENT_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam oauth-clients update - update an OAuth client

SYNOPSIS
    gcloud iam oauth-clients update (OAUTH_CLIENT : --location=LOCATION)
        [--allowed-grant-types=[ALLOWED_GRANT_TYPES,...]]
        [--allowed-redirect-uris=[ALLOWED_REDIRECT_URIS,...]]
        [--allowed-scopes=[ALLOWED_SCOPES,...]] [--description=DESCRIPTION]
        [--disabled] [--display-name=DISPLAY_NAME] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an OAuth Client.

EXAMPLES
    The following command updates the OAuth client with ID OAUTH_CLIENT_ID in
    the default project:

        $ gcloud iam oauth-clients update OAUTH_CLIENT_ID \
            --location="global" --display-name="My oauth client" \
            --description="My oauth client description" --disabled \
            --allowed-grant-types="authorization-code-grant,refresh-token-grant" \
            --allowed-scopes="https://www.googleapis.com/auth/cloud-platform,openid" --allowed-redirect-uris="http://localhost/" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Oauth client resource - The OAuth client to update. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument oauth_client on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OAUTH_CLIENT
          ID of the oauth client or fully qualified identifier for the oauth
          client.

          To set the oauth_client attribute:
          + provide the argument oauth_client on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument oauth_client on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --allowed-grant-types=[ALLOWED_GRANT_TYPES,...]
        A list of OAuth grant types that are allowed for the OAuth client.

        The following grant types are currently supported:

        * authorization-code-grant

        * refresh-token-grant

     --allowed-redirect-uris=[ALLOWED_REDIRECT_URIS,...]
        A list of redirect uris that is allowed for redirecting when the
        authorization is completed.

     --allowed-scopes=[ALLOWED_SCOPES,...]
        A list of scopes that the OAuth client is allowed to request during
        OAuth flows.

        The following scopes are currently supported:

        * https://www.googleapis.com/auth/cloud-platform: View, edit,
          configure, and delete your Google Cloud data, and view the email
          address for your Google Account.

        * openid: Associate you with your personal info on Google Cloud.

        * email: The OAuth client can read a federated identity's email
          address.

        * groups: The OAuth client can read a federated identity's groups.

     --description=DESCRIPTION
        A description of the OAuth client. Cannot exceed 256 characters.

     --disabled
        Disables the OAuth client. You cannot use a disabled OAuth client for
        login. Include --no-disabled to enable a disabled OAuth client.

     --display-name=DISPLAY_NAME
        A display name for the OAuth client. Cannot exceed 32 characters.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    This variant is also available:

        $ gcloud alpha iam oauth-clients update
```

### gcloud alpha iam oauth-clients create

```text
NAME
    gcloud alpha iam oauth-clients create - create an OAuth client

SYNOPSIS
    gcloud alpha iam oauth-clients create (OAUTH_CLIENT : --location=LOCATION)
        --allowed-grant-types=[ALLOWED_GRANT_TYPES,...]
        --allowed-redirect-uris=[ALLOWED_REDIRECT_URIS,...]
        --allowed-scopes=[ALLOWED_SCOPES,...] --client-type=CLIENT_TYPE
        [--description=DESCRIPTION] [--disabled] [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam oauth-clients credentials create

```text
NAME
    gcloud alpha iam oauth-clients credentials create - create an OAuth client
        credential

SYNOPSIS
    gcloud alpha iam oauth-clients credentials create
        (CREDENTIAL : --location=LOCATION --oauth-client=OAUTH_CLIENT)
        [--disabled] [--display-name=DISPLAY_NAME] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam oauth-clients credentials delete

```text
NAME
    gcloud alpha iam oauth-clients credentials delete - delete an OAuth client
        credential

SYNOPSIS
    gcloud alpha iam oauth-clients credentials delete
        (CREDENTIAL : --location=LOCATION --oauth-client=OAUTH_CLIENT)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam oauth-clients credentials describe

```text
NAME
    gcloud alpha iam oauth-clients credentials describe - describe an OAuth
        client credential

SYNOPSIS
    gcloud alpha iam oauth-clients credentials describe
        (CREDENTIAL : --location=LOCATION --oauth-client=OAUTH_CLIENT)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam oauth-clients credentials list

```text
NAME
    gcloud alpha iam oauth-clients credentials list - list OAuth client
        credentials

SYNOPSIS
    gcloud alpha iam oauth-clients credentials list
        (--oauth-client=OAUTH_CLIENT : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam oauth-clients credentials update

```text
NAME
    gcloud alpha iam oauth-clients credentials update - update an OAuth client
        credential

SYNOPSIS
    gcloud alpha iam oauth-clients credentials update
        (CREDENTIAL : --location=LOCATION --oauth-client=OAUTH_CLIENT)
        [--disabled] [--display-name=DISPLAY_NAME] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam oauth-clients delete

```text
NAME
    gcloud alpha iam oauth-clients delete - delete an OAuth client

SYNOPSIS
    gcloud alpha iam oauth-clients delete (OAUTH_CLIENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam oauth-clients describe

```text
NAME
    gcloud alpha iam oauth-clients describe - describe an OAuth client

SYNOPSIS
    gcloud alpha iam oauth-clients describe
        (OAUTH_CLIENT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam oauth-clients list

```text
NAME
    gcloud alpha iam oauth-clients list - list OAuth clients

SYNOPSIS
    gcloud alpha iam oauth-clients list --location=LOCATION [--show-deleted]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam oauth-clients undelete

```text
NAME
    gcloud alpha iam oauth-clients undelete - undelete an OAuth client

SYNOPSIS
    gcloud alpha iam oauth-clients undelete
        (OAUTH_CLIENT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam oauth-clients update

```text
NAME
    gcloud alpha iam oauth-clients update - update an OAuth client

SYNOPSIS
    gcloud alpha iam oauth-clients update (OAUTH_CLIENT : --location=LOCATION)
        [--allowed-grant-types=[ALLOWED_GRANT_TYPES,...]]
        [--allowed-redirect-uris=[ALLOWED_REDIRECT_URIS,...]]
        [--allowed-scopes=[ALLOWED_SCOPES,...]] [--description=DESCRIPTION]
        [--disabled] [--display-name=DISPLAY_NAME] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam oauth-clients create` | `OAUTH_CLIENT` | POSITIONAL ARGUMENTS | ID of the oauth client or fully qualified identifier for the oauth client. |
| `gcloud iam oauth-clients create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud iam oauth-clients create` | `--allowed-grant-types=[ALLOWED_GRANT_TYPES,...]` | REQUIRED FLAGS | A list of OAuth grant types that are allowed for the OAuth client. |
| `gcloud iam oauth-clients create` | `--allowed-redirect-uris=[ALLOWED_REDIRECT_URIS,...]` | REQUIRED FLAGS | A list of redirect uris that is allowed for redirecting when the authorization is completed. |
| `gcloud iam oauth-clients create` | `--allowed-scopes=[ALLOWED_SCOPES,...]` | REQUIRED FLAGS | A list of scopes that the OAuth client is allowed to request during OAuth flows. |
| `gcloud iam oauth-clients create` | `--client-type=CLIENT_TYPE` | REQUIRED FLAGS | The type of OAuth client. |
| `gcloud iam oauth-clients create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A description of the OAuth client. |
| `gcloud iam oauth-clients create` | `--disabled` | OPTIONAL FLAGS | Disables the OAuth client. |
| `gcloud iam oauth-clients create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | A display name for the OAuth client. |
| `gcloud iam oauth-clients credentials create` | `CREDENTIAL` | POSITIONAL ARGUMENTS | ID of the oauth client credential or fully qualified identifier for the oauth client credential. |
| `gcloud iam oauth-clients credentials create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud iam oauth-clients credentials create` | `--oauth-client=OAUTH_CLIENT` | POSITIONAL ARGUMENTS | ID to use for the OAuth client, which becomes the final component of the resource name. |
| `gcloud iam oauth-clients credentials create` | `--disabled` | FLAGS | Disables the OAuth client credential. |
| `gcloud iam oauth-clients credentials create` | `--display-name=DISPLAY_NAME` | FLAGS | A display name for the OAuth client credential. |
| `gcloud iam oauth-clients credentials delete` | `CREDENTIAL` | POSITIONAL ARGUMENTS | ID of the oauth client credential or fully qualified identifier for the oauth client credential. |
| `gcloud iam oauth-clients credentials delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud iam oauth-clients credentials delete` | `--oauth-client=OAUTH_CLIENT` | POSITIONAL ARGUMENTS | ID to use for the OAuth client, which becomes the final component of the resource name. |
| `gcloud iam oauth-clients credentials describe` | `CREDENTIAL` | POSITIONAL ARGUMENTS | ID of the oauth client credential or fully qualified identifier for the oauth client credential. |
| `gcloud iam oauth-clients credentials describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud iam oauth-clients credentials describe` | `--oauth-client=OAUTH_CLIENT` | POSITIONAL ARGUMENTS | ID to use for the OAuth client, which becomes the final component of the resource name. |
| `gcloud iam oauth-clients credentials list` | `--oauth-client=OAUTH_CLIENT` | REQUIRED FLAGS | ID of the oauth client or fully qualified identifier for the oauth client. |
| `gcloud iam oauth-clients credentials list` | `--location=LOCATION` | REQUIRED FLAGS | The location name. |
| `gcloud iam oauth-clients credentials list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud iam oauth-clients credentials list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud iam oauth-clients credentials list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud iam oauth-clients credentials update` | `CREDENTIAL` | POSITIONAL ARGUMENTS | ID of the oauth client credential or fully qualified identifier for the oauth client credential. |
| `gcloud iam oauth-clients credentials update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud iam oauth-clients credentials update` | `--oauth-client=OAUTH_CLIENT` | POSITIONAL ARGUMENTS | ID to use for the OAuth client, which becomes the final component of the resource name. |
| `gcloud iam oauth-clients credentials update` | `--disabled` | FLAGS | Disables the OAuth client credential. |
| `gcloud iam oauth-clients credentials update` | `--display-name=DISPLAY_NAME` | FLAGS | A display name for the OAuth client credential. |
| `gcloud iam oauth-clients delete` | `OAUTH_CLIENT` | POSITIONAL ARGUMENTS | ID of the oauth client or fully qualified identifier for the oauth client. |
| `gcloud iam oauth-clients delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud iam oauth-clients describe` | `OAUTH_CLIENT` | POSITIONAL ARGUMENTS | ID of the oauth client or fully qualified identifier for the oauth client. |
| `gcloud iam oauth-clients describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud iam oauth-clients list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud iam oauth-clients list` | `--show-deleted` | FLAGS | Whether to return soft-deleted OAuth clients. |
| `gcloud iam oauth-clients list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud iam oauth-clients list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud iam oauth-clients list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud iam oauth-clients list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud iam oauth-clients undelete` | `OAUTH_CLIENT` | POSITIONAL ARGUMENTS | ID of the oauth client or fully qualified identifier for the oauth client. |
| `gcloud iam oauth-clients undelete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud iam oauth-clients update` | `OAUTH_CLIENT` | POSITIONAL ARGUMENTS | ID of the oauth client or fully qualified identifier for the oauth client. |
| `gcloud iam oauth-clients update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud iam oauth-clients update` | `--allowed-grant-types=[ALLOWED_GRANT_TYPES,...]` | FLAGS | A list of OAuth grant types that are allowed for the OAuth client. |
| `gcloud iam oauth-clients update` | `--allowed-redirect-uris=[ALLOWED_REDIRECT_URIS,...]` | FLAGS | A list of redirect uris that is allowed for redirecting when the authorization is completed. |
| `gcloud iam oauth-clients update` | `--allowed-scopes=[ALLOWED_SCOPES,...]` | FLAGS | A list of scopes that the OAuth client is allowed to request during OAuth flows. |
| `gcloud iam oauth-clients update` | `--description=DESCRIPTION` | FLAGS | A description of the OAuth client. |
| `gcloud iam oauth-clients update` | `--disabled` | FLAGS | Disables the OAuth client. |
| `gcloud iam oauth-clients update` | `--display-name=DISPLAY_NAME` | FLAGS | A display name for the OAuth client. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `undelete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CREDENTIAL_ID`, `OAUTH_CLIENT_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/oauth-clients (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
