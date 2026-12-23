---
source: https://docs.cloud.google.com/sdk/gcloud/reference/api-gateway/gateways
---

# gcloud api-gateway gateways

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud api-gateway gateways add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes), name the existing resources with placeholders (`GATEWAY_ID`), also in their descriptions and add `--location=LOCATION`, which the SYNOPSIS requires with the short ID (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the `add-iam-policy-binding` example closes the quote of `--role` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud api-gateway gateways add-iam-policy-binding - add IAM policy binding
        to a gateway

SYNOPSIS
    gcloud api-gateway gateways add-iam-policy-binding
        (GATEWAY : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add IAM policy binding to a gateway.

EXAMPLES
    To add an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on the gateway 'GATEWAY_ID', run:

        $ gcloud api-gateway gateways add-iam-policy-binding GATEWAY_ID \
            --project=PROJECT_ID \
            --location=LOCATION \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID'

POSITIONAL ARGUMENTS
     Gateway resource - Name for gateway which will be IAM policy binding will
     be added to. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument gateway on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GATEWAY
          ID of the gateway or fully qualified identifier for the gateway.

          To set the gateway attribute:
          + provide the argument gateway on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Cloud location for gateway.

          To set the location attribute:
          + provide the argument gateway on the command line with a fully
            specified name;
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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha api-gateway gateways add-iam-policy-binding

        $ gcloud beta api-gateway gateways add-iam-policy-binding
```

### gcloud api-gateway gateways create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`API_CONFIG_ID`, `API_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud api-gateway gateways create - create a new gateway

SYNOPSIS
    gcloud api-gateway gateways create (GATEWAY : --location=LOCATION)
        (--api-config=API_CONFIG : --api=API) [--async]
        [--display-name=DISPLAY_NAME] [--enable-streaming]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new gateway.

EXAMPLES
    To create a gateway in 'us-central1' run:

        $ gcloud api-gateway gateways create my-gateway --api=API_ID \
            --api-config=API_CONFIG_ID --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Gateway resource - Name for gateway which will be created. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument gateway on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GATEWAY
          ID of the gateway or fully qualified identifier for the gateway.

          To set the gateway attribute:
          + provide the argument gateway on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Cloud location for gateway.

          To set the location attribute:
          + provide the argument gateway on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     Api config resource - Resource name for API config the gateway will use.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --api-config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --api-config on the command line with a fully
        specified name;
      * Location for API and API Configs. Defaults to global.

     This must be specified.

       --api-config=API_CONFIG
          ID of the api-config or fully qualified identifier for the
          api-config.

          To set the api-config attribute:
          + provide the argument --api-config on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --api=API
          API ID.

          To set the api attribute:
          + provide the argument --api-config on the command line with a
            fully specified name;
          + provide the argument --api on the command line.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --display-name=DISPLAY_NAME
        Human readable name which can optionally be supplied.

     --enable-streaming
        Creates the gateway with streaming enabled, which supports Server-Sent
        Events (SSE), HTTP/2 streaming, HTTP chunked transfer, WebSockets, and
        gRPC bidirectional streaming.

        This can only be set when the gateway is created and cannot be changed
        afterwards. When omitted, API Gateway selects the streaming mode.

        A gateway created without this flag that reuses the ID, project, and
        location of a non-streaming gateway deleted in the last 34 days is
        created as a non-streaming gateway and keeps the hostname it had
        before. This does not apply when the API config configures a Model
        Router. Otherwise, within that 34-day window, a backend deadline over
        600 seconds requires --enable-streaming or the create fails. With this
        flag, the gateway is created as a streaming gateway, which gets a
        different hostname. This override is one-way: later recreates without
        this flag follow the default mode and may not get the earlier hostname
        back.

        The API config's backend deadline field governs how long a request
        (unary or streaming) may run.

        Enabling streaming on a gateway does not change how the deadline field
        behaves on an SSE or chunked-transfer path. The deadline remains a
        wall-clock bound on the complete response, so a stream is cut once the
        deadline elapses regardless of how much data it is sending. The default
        is 15 seconds and the maximum is 3,600 seconds.

        On gRPC streaming and WebSockets, deadline bounds the gap between
        messages instead: default 300 seconds; set deadline to change it, up to
        3,600 seconds. On WebSockets, a deadline of less than 300 seconds is
        ignored and a 300-second minimum applies. The maximum total request
        duration is always 3,600 seconds, not configurable.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha api-gateway gateways create

        $ gcloud beta api-gateway gateways create
```

### gcloud api-gateway gateways delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GATEWAY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud api-gateway gateways delete - delete an API Gateway

SYNOPSIS
    gcloud api-gateway gateways delete (GATEWAY : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an API Gateway.

EXAMPLES
    To delete a gateway 'GATEWAY_ID' in 'us-central1', run:

        $ gcloud api-gateway gateways delete GATEWAY_ID \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Gateway resource - Name for gateway which will be deleted. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument gateway on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GATEWAY
          ID of the gateway or fully qualified identifier for the gateway.

          To set the gateway attribute:
          + provide the argument gateway on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Cloud location for gateway.

          To set the location attribute:
          + provide the argument gateway on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha api-gateway gateways delete

        $ gcloud beta api-gateway gateways delete
```

### gcloud api-gateway gateways describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GATEWAY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud api-gateway gateways describe - show details about a specific
        gateway

SYNOPSIS
    gcloud api-gateway gateways describe (GATEWAY : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about a specific gateway.

EXAMPLES
    To show details about a Gateway in us-central1, run:

        $ gcloud api-gateway gateways describe GATEWAY_ID \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Gateway resource - Name for gateway which will be created. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument gateway on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GATEWAY
          ID of the gateway or fully qualified identifier for the gateway.

          To set the gateway attribute:
          + provide the argument gateway on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Cloud location for gateway.

          To set the location attribute:
          + provide the argument gateway on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha api-gateway gateways describe

        $ gcloud beta api-gateway gateways describe
```

### gcloud api-gateway gateways get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GATEWAY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud api-gateway gateways get-iam-policy - get the IAM policy for a
        gateway

SYNOPSIS
    gcloud api-gateway gateways get-iam-policy (GATEWAY : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the IAM policy for a gateway.

EXAMPLES
    To print the IAM policy for a given gateway, run:

        $ gcloud api-gateway gateways get-iam-policy GATEWAY_ID \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Gateway resource - Name for gateway which will be for which to get IAM
     policy. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument gateway on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GATEWAY
          ID of the gateway or fully qualified identifier for the gateway.

          To set the gateway attribute:
          + provide the argument gateway on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Cloud location for gateway.

          To set the location attribute:
          + provide the argument gateway on the command line with a fully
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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha api-gateway gateways get-iam-policy

        $ gcloud beta api-gateway gateways get-iam-policy
```

### gcloud api-gateway gateways list

```text
NAME
    gcloud api-gateway gateways list - list API Gateways

SYNOPSIS
    gcloud api-gateway gateways list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List API Gateways.

EXAMPLES
    To list all gateways, run:

        $ gcloud api-gateway gateways list

    To list all gateways within the 'us-central1' location:

        $ gcloud api-gateway gateways list --location=us-central1

FLAGS
     Location resource - Parent location which gateways will be listed from.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * Location for API and API Configs. Defaults to a wildcard with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * Location for API and API Configs. Defaults to a wildcard.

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

NOTES
    These variants are also available:

        $ gcloud alpha api-gateway gateways list

        $ gcloud beta api-gateway gateways list
```

### gcloud api-gateway gateways remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes) and name the existing resources with placeholders (`GATEWAY_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud api-gateway gateways remove-iam-policy-binding - remove IAM policy
        binding from a gateway

SYNOPSIS
    gcloud api-gateway gateways remove-iam-policy-binding
        (GATEWAY : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove IAM policy binding from a gateway.

EXAMPLES
    To remove an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on Gateway 'GATEWAY_ID' in us-central1, run:

        $ gcloud api-gateway gateways remove-iam-policy-binding GATEWAY_ID \
            --location='us-central1' --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Gateway resource - Name for gateway which will be IAM policy binding will
     be added to. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument gateway on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GATEWAY
          ID of the gateway or fully qualified identifier for the gateway.

          To set the gateway attribute:
          + provide the argument gateway on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Cloud location for gateway.

          To set the location attribute:
          + provide the argument gateway on the command line with a fully
            specified name;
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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha api-gateway gateways remove-iam-policy-binding

        $ gcloud beta api-gateway gateways remove-iam-policy-binding
```

### gcloud api-gateway gateways update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`GATEWAY_ID --location=LOCATION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`GATEWAY_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud api-gateway gateways update - update an API Gateway

SYNOPSIS
    gcloud api-gateway gateways update (GATEWAY : --location=LOCATION)
        [--async] [--display-name=DISPLAY_NAME]
        [--update-labels=[KEY=VALUE,...]] [--api-config=API_CONFIG : --api=API]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an API Gateway.

EXAMPLES
    To update the display name of a gateway, run:

        $ gcloud api-gateway gateways update GATEWAY_ID \
            --location=us-central1 --display-name="New Display Name" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Gateway resource - Name for gateway which will be updated. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument gateway on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       GATEWAY
          ID of the gateway or fully qualified identifier for the gateway.

          To set the gateway attribute:
          + provide the argument gateway on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Cloud location for gateway.

          To set the location attribute:
          + provide the argument gateway on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --display-name=DISPLAY_NAME
        Human readable name which can optionally be supplied.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     Api config resource - Resource name for API config the gateway will use.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --api-config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --api-config on the command line with a fully
        specified name;
      * Location for API and API Configs. Defaults to global.

     --api-config=API_CONFIG
        ID of the api-config or fully qualified identifier for the api-config.

        To set the api-config attribute:
        * provide the argument --api-config on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --api=API
        API ID.

        To set the api attribute:
        * provide the argument --api-config on the command line with a fully
          specified name;
        * provide the argument --api on the command line.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud api-gateway gateways update GATEWAY_ID --location=LOCATION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud api-gateway gateways update GATEWAY_ID --location=LOCATION --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha api-gateway gateways update

        $ gcloud beta api-gateway gateways update
```

### gcloud beta api-gateway gateways add-iam-policy-binding

```text
NAME
    gcloud beta api-gateway gateways add-iam-policy-binding - add IAM policy
        binding to a gateway

SYNOPSIS
    gcloud beta api-gateway gateways add-iam-policy-binding
        (GATEWAY : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta api-gateway gateways create

```text
NAME
    gcloud beta api-gateway gateways create - create a new gateway

SYNOPSIS
    gcloud beta api-gateway gateways create (GATEWAY : --location=LOCATION)
        (--api-config=API_CONFIG : --api=API) [--async]
        [--display-name=DISPLAY_NAME] [--enable-streaming]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta api-gateway gateways delete

```text
NAME
    gcloud beta api-gateway gateways delete - delete an API Gateway

SYNOPSIS
    gcloud beta api-gateway gateways delete (GATEWAY : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta api-gateway gateways describe

```text
NAME
    gcloud beta api-gateway gateways describe - show details about a specific
        gateway

SYNOPSIS
    gcloud beta api-gateway gateways describe (GATEWAY : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta api-gateway gateways get-iam-policy

```text
NAME
    gcloud beta api-gateway gateways get-iam-policy - get the IAM policy for a
        gateway

SYNOPSIS
    gcloud beta api-gateway gateways get-iam-policy
        (GATEWAY : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta api-gateway gateways list

```text
NAME
    gcloud beta api-gateway gateways list - list API Gateways

SYNOPSIS
    gcloud beta api-gateway gateways list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta api-gateway gateways remove-iam-policy-binding

```text
NAME
    gcloud beta api-gateway gateways remove-iam-policy-binding - remove IAM
        policy binding from a gateway

SYNOPSIS
    gcloud beta api-gateway gateways remove-iam-policy-binding
        (GATEWAY : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta api-gateway gateways update

```text
NAME
    gcloud beta api-gateway gateways update - update an API Gateway

SYNOPSIS
    gcloud beta api-gateway gateways update (GATEWAY : --location=LOCATION)
        [--async] [--display-name=DISPLAY_NAME]
        [--update-labels=[KEY=VALUE,...]] [--api-config=API_CONFIG : --api=API]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway gateways add-iam-policy-binding

```text
NAME
    gcloud alpha api-gateway gateways add-iam-policy-binding - add IAM policy
        binding to a gateway

SYNOPSIS
    gcloud alpha api-gateway gateways add-iam-policy-binding
        (GATEWAY : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway gateways create

```text
NAME
    gcloud alpha api-gateway gateways create - create a new gateway

SYNOPSIS
    gcloud alpha api-gateway gateways create (GATEWAY : --location=LOCATION)
        (--api-config=API_CONFIG : --api=API) [--async]
        [--display-name=DISPLAY_NAME] [--enable-streaming]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway gateways delete

```text
NAME
    gcloud alpha api-gateway gateways delete - delete an API Gateway

SYNOPSIS
    gcloud alpha api-gateway gateways delete (GATEWAY : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway gateways describe

```text
NAME
    gcloud alpha api-gateway gateways describe - show details about a specific
        gateway

SYNOPSIS
    gcloud alpha api-gateway gateways describe (GATEWAY : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway gateways get-iam-policy

```text
NAME
    gcloud alpha api-gateway gateways get-iam-policy - get the IAM policy for a
        gateway

SYNOPSIS
    gcloud alpha api-gateway gateways get-iam-policy
        (GATEWAY : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway gateways list

```text
NAME
    gcloud alpha api-gateway gateways list - list API Gateways

SYNOPSIS
    gcloud alpha api-gateway gateways list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway gateways remove-iam-policy-binding

```text
NAME
    gcloud alpha api-gateway gateways remove-iam-policy-binding - remove IAM
        policy binding from a gateway

SYNOPSIS
    gcloud alpha api-gateway gateways remove-iam-policy-binding
        (GATEWAY : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway gateways update

```text
NAME
    gcloud alpha api-gateway gateways update - update an API Gateway

SYNOPSIS
    gcloud alpha api-gateway gateways update (GATEWAY : --location=LOCATION)
        [--async] [--display-name=DISPLAY_NAME]
        [--update-labels=[KEY=VALUE,...]] [--api-config=API_CONFIG : --api=API]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud api-gateway gateways add-iam-policy-binding` | `GATEWAY` | POSITIONAL ARGUMENTS | ID of the gateway or fully qualified identifier for the gateway. |
| `gcloud api-gateway gateways add-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Cloud location for gateway. |
| `gcloud api-gateway gateways add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud api-gateway gateways add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud api-gateway gateways create` | `GATEWAY` | POSITIONAL ARGUMENTS | ID of the gateway or fully qualified identifier for the gateway. |
| `gcloud api-gateway gateways create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Cloud location for gateway. |
| `gcloud api-gateway gateways create` | `--api-config=API_CONFIG` | REQUIRED FLAGS | ID of the api-config or fully qualified identifier for the api-config. |
| `gcloud api-gateway gateways create` | `--api=API` | REQUIRED FLAGS | API ID. |
| `gcloud api-gateway gateways create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud api-gateway gateways create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Human readable name which can optionally be supplied. |
| `gcloud api-gateway gateways create` | `--enable-streaming` | OPTIONAL FLAGS | Creates the gateway with streaming enabled, which supports Server-Sent Events (SSE), HTTP/2 streaming, HTTP chunked transfer, WebSockets, and gRPC bidirectional streaming. |
| `gcloud api-gateway gateways create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud api-gateway gateways delete` | `GATEWAY` | POSITIONAL ARGUMENTS | ID of the gateway or fully qualified identifier for the gateway. |
| `gcloud api-gateway gateways delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Cloud location for gateway. |
| `gcloud api-gateway gateways delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud api-gateway gateways describe` | `GATEWAY` | POSITIONAL ARGUMENTS | ID of the gateway or fully qualified identifier for the gateway. |
| `gcloud api-gateway gateways describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Cloud location for gateway. |
| `gcloud api-gateway gateways get-iam-policy` | `GATEWAY` | POSITIONAL ARGUMENTS | ID of the gateway or fully qualified identifier for the gateway. |
| `gcloud api-gateway gateways get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Cloud location for gateway. |
| `gcloud api-gateway gateways get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud api-gateway gateways get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud api-gateway gateways get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud api-gateway gateways get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud api-gateway gateways list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud api-gateway gateways list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud api-gateway gateways list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud api-gateway gateways list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud api-gateway gateways list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud api-gateway gateways remove-iam-policy-binding` | `GATEWAY` | POSITIONAL ARGUMENTS | ID of the gateway or fully qualified identifier for the gateway. |
| `gcloud api-gateway gateways remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Cloud location for gateway. |
| `gcloud api-gateway gateways remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud api-gateway gateways remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud api-gateway gateways update` | `GATEWAY` | POSITIONAL ARGUMENTS | ID of the gateway or fully qualified identifier for the gateway. |
| `gcloud api-gateway gateways update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Cloud location for gateway. |
| `gcloud api-gateway gateways update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud api-gateway gateways update` | `--display-name=DISPLAY_NAME` | FLAGS | Human readable name which can optionally be supplied. |
| `gcloud api-gateway gateways update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud api-gateway gateways update` | `--api-config=API_CONFIG` | FLAGS | ID of the api-config or fully qualified identifier for the api-config. |
| `gcloud api-gateway gateways update` | `--api=API` | FLAGS | API ID. |
| `gcloud api-gateway gateways update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud api-gateway gateways update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`GATEWAY_ID`), also in their descriptions.
- Role ID: `gcloud help` writes `roles/editor` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`API_CONFIG_ID`, `API_ID`, `GATEWAY_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud api-gateway gateways update` (added: `GATEWAY_ID --location=LOCATION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs: the `add-iam-policy-binding` example of `gcloud api-gateway gateways add-iam-policy-binding` in `gcloud help` does not close the quote of `--role='ROLE_ID`, so a shell waits for more input (gcloud 593.0.0 parse: "No closing quotation"). This page closes the quote (Adapted).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs (IAM policy examples): the `gcloud api-gateway gateways add-iam-policy-binding` example names the resource by a short ID and omits `--location`, which the SYNOPSIS requires with it (the "To set the ... attribute" list of the help gives only a fully specified name, the flag or a property, and no default); the example here adds `--location=LOCATION` (Adapted). The `gcloud api-gateway gateways get-iam-policy` / `gcloud api-gateway gateways remove-iam-policy-binding` examples already give `--location` in the help and are unchanged.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/api-gateway/gateways (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
