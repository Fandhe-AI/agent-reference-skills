---
source: https://docs.cloud.google.com/sdk/gcloud/reference/api-gateway/apis
---

# gcloud api-gateway apis

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud api-gateway apis add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes) and name the existing resources with placeholders (`API_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the `add-iam-policy-binding` example closes the quote of `--role` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud api-gateway apis add-iam-policy-binding - add IAM policy binding to
        a gateway

SYNOPSIS
    gcloud api-gateway apis add-iam-policy-binding API --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add IAM policy binding to a gateway.

EXAMPLES
    To add an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on the API 'API_ID', run:

        $ gcloud api-gateway apis add-iam-policy-binding API_ID \
            --project=PROJECT_ID \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID'

POSITIONAL ARGUMENTS
     Api resource - Name for API which IAM policy binding will be added to.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument api on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument api on the command line with a fully specified
        name;
      * Location for API and API Configs. Defaults to global.

     This must be specified.

       API
          ID of the api or fully qualified identifier for the api.

          To set the api attribute:
          + provide the argument api on the command line.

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

        $ gcloud alpha api-gateway apis add-iam-policy-binding

        $ gcloud beta api-gateway apis add-iam-policy-binding
```

### gcloud api-gateway apis create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud api-gateway apis create - create a new API

SYNOPSIS
    gcloud api-gateway apis create API [--async] [--display-name=DISPLAY_NAME]
        [--labels=[KEY=VALUE,...]] [--managed-service=MANAGED_SERVICE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new API.

EXAMPLES
    To create an API, run:

        $ gcloud api-gateway apis create my-api \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Api resource - Name for API which created. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument api on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument api on the command line with a fully specified
        name;
      * Location for API and API Configs. Defaults to global.

     This must be specified.

       API
          ID of the api or fully qualified identifier for the api.

          To set the api attribute:
          + provide the argument api on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --display-name=DISPLAY_NAME
        Human readable name which can optionally be supplied.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --managed-service=MANAGED_SERVICE
        The name of a pre-existing Google Managed Service.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha api-gateway apis create

        $ gcloud beta api-gateway apis create
```

### gcloud api-gateway apis delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`API_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud api-gateway apis delete - deletes an API

SYNOPSIS
    gcloud api-gateway apis delete API [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes an API.

    NOTE: All API configs belonging to the API will need to be deleted before
    the API can be deleted.

EXAMPLES
    To delete an API 'API_ID', run:

        $ gcloud api-gateway apis delete API_ID \
            --project=PROJECT_ID

    NOTE: All API configs belonging to the API will need to be deleted before
    the API can be deleted.

POSITIONAL ARGUMENTS
     Api resource - Name for API which will be deleted. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument api on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument api on the command line with a fully specified
        name;
      * Location for API and API Configs. Defaults to global.

     This must be specified.

       API
          ID of the api or fully qualified identifier for the api.

          To set the api attribute:
          + provide the argument api on the command line.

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

        $ gcloud alpha api-gateway apis delete

        $ gcloud beta api-gateway apis delete
```

### gcloud api-gateway apis describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`API_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud api-gateway apis describe - show details about a specific API

SYNOPSIS
    gcloud api-gateway apis describe API [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show details about a specific API.

EXAMPLES
    To show details about an API, run:

        $ gcloud api-gateway apis describe API_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Api resource - Name for API which will be described. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument api on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument api on the command line with a fully specified
        name;
      * Location for API and API Configs. Defaults to global.

     This must be specified.

       API
          ID of the api or fully qualified identifier for the api.

          To set the api attribute:
          + provide the argument api on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha api-gateway apis describe

        $ gcloud beta api-gateway apis describe
```

### gcloud api-gateway apis get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`API_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud api-gateway apis get-iam-policy - get the IAM policy for an API

SYNOPSIS
    gcloud api-gateway apis get-iam-policy API [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the IAM policy for an API.

EXAMPLES
    To print the IAM policy for a given API, run:

        $ gcloud api-gateway apis get-iam-policy API_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Api resource - Name for API which for which to get IAM policy. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument api on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument api on the command line with a fully specified
        name;
      * Location for API and API Configs. Defaults to global.

     This must be specified.

       API
          ID of the api or fully qualified identifier for the api.

          To set the api attribute:
          + provide the argument api on the command line.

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

        $ gcloud alpha api-gateway apis get-iam-policy

        $ gcloud beta api-gateway apis get-iam-policy
```

### gcloud api-gateway apis list

```text
NAME
    gcloud api-gateway apis list - list APIs

SYNOPSIS
    gcloud api-gateway apis list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List APIs.

EXAMPLES
    To list all apis, run:

        $ gcloud api-gateway apis list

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

        $ gcloud alpha api-gateway apis list

        $ gcloud beta api-gateway apis list
```

### gcloud api-gateway apis remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes) and name the existing resources with placeholders (`API_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud api-gateway apis remove-iam-policy-binding - remove IAM policy
        binding to a gateway

SYNOPSIS
    gcloud api-gateway apis remove-iam-policy-binding API --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove IAM policy binding to a gateway.

EXAMPLES
    To remove an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on API 'API_ID', run:

        $ gcloud api-gateway apis remove-iam-policy-binding API_ID \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Api resource - Name for API which IAM policy binding will be added to.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument api on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument api on the command line with a fully specified
        name;
      * Location for API and API Configs. Defaults to global.

     This must be specified.

       API
          ID of the api or fully qualified identifier for the api.

          To set the api attribute:
          + provide the argument api on the command line.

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

        $ gcloud alpha api-gateway apis remove-iam-policy-binding

        $ gcloud beta api-gateway apis remove-iam-policy-binding
```

### gcloud api-gateway apis update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`API --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`API_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud api-gateway apis update - update an API Gateway API

SYNOPSIS
    gcloud api-gateway apis update API [--async] [--display-name=DISPLAY_NAME]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an API Gateway API.

    NOTE: Only the display name and labels attributes are mutable on an API.

EXAMPLES
    To update the display name of an API, run:

        $ gcloud api-gateway apis update API_ID \
            --display-name="New Display Name" \
            --project=PROJECT_ID

    NOTE: Only the display name and labels attributes are mutable on an API.

POSITIONAL ARGUMENTS
     Api resource - Name for API which updated. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument api on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument api on the command line with a fully specified
        name;
      * Location for API and API Configs. Defaults to global.

     This must be specified.

       API
          ID of the api or fully qualified identifier for the api.

          To set the api attribute:
          + provide the argument api on the command line.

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

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud api-gateway apis update API --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud api-gateway apis update API --project=PROJECT_ID --clear-labels \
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

        $ gcloud alpha api-gateway apis update

        $ gcloud beta api-gateway apis update
```

### gcloud beta api-gateway apis add-iam-policy-binding

```text
NAME
    gcloud beta api-gateway apis add-iam-policy-binding - add IAM policy
        binding to a gateway

SYNOPSIS
    gcloud beta api-gateway apis add-iam-policy-binding API --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta api-gateway apis create

```text
NAME
    gcloud beta api-gateway apis create - create a new API

SYNOPSIS
    gcloud beta api-gateway apis create API [--async]
        [--display-name=DISPLAY_NAME] [--labels=[KEY=VALUE,...]]
        [--managed-service=MANAGED_SERVICE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta api-gateway apis delete

```text
NAME
    gcloud beta api-gateway apis delete - deletes an API

SYNOPSIS
    gcloud beta api-gateway apis delete API [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta api-gateway apis describe

```text
NAME
    gcloud beta api-gateway apis describe - show details about a specific API

SYNOPSIS
    gcloud beta api-gateway apis describe API [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta api-gateway apis get-iam-policy

```text
NAME
    gcloud beta api-gateway apis get-iam-policy - get the IAM policy for an API

SYNOPSIS
    gcloud beta api-gateway apis get-iam-policy API [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta api-gateway apis list

```text
NAME
    gcloud beta api-gateway apis list - list APIs

SYNOPSIS
    gcloud beta api-gateway apis list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta api-gateway apis remove-iam-policy-binding

```text
NAME
    gcloud beta api-gateway apis remove-iam-policy-binding - remove IAM policy
        binding to a gateway

SYNOPSIS
    gcloud beta api-gateway apis remove-iam-policy-binding API
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta api-gateway apis update

```text
NAME
    gcloud beta api-gateway apis update - update an API Gateway API

SYNOPSIS
    gcloud beta api-gateway apis update API [--async]
        [--display-name=DISPLAY_NAME] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway apis add-iam-policy-binding

```text
NAME
    gcloud alpha api-gateway apis add-iam-policy-binding - add IAM policy
        binding to a gateway

SYNOPSIS
    gcloud alpha api-gateway apis add-iam-policy-binding API --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway apis create

```text
NAME
    gcloud alpha api-gateway apis create - create a new API

SYNOPSIS
    gcloud alpha api-gateway apis create API [--async]
        [--display-name=DISPLAY_NAME] [--labels=[KEY=VALUE,...]]
        [--managed-service=MANAGED_SERVICE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway apis delete

```text
NAME
    gcloud alpha api-gateway apis delete - deletes an API

SYNOPSIS
    gcloud alpha api-gateway apis delete API [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway apis describe

```text
NAME
    gcloud alpha api-gateway apis describe - show details about a specific API

SYNOPSIS
    gcloud alpha api-gateway apis describe API [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway apis get-iam-policy

```text
NAME
    gcloud alpha api-gateway apis get-iam-policy - get the IAM policy for an
        API

SYNOPSIS
    gcloud alpha api-gateway apis get-iam-policy API [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway apis list

```text
NAME
    gcloud alpha api-gateway apis list - list APIs

SYNOPSIS
    gcloud alpha api-gateway apis list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway apis remove-iam-policy-binding

```text
NAME
    gcloud alpha api-gateway apis remove-iam-policy-binding - remove IAM policy
        binding to a gateway

SYNOPSIS
    gcloud alpha api-gateway apis remove-iam-policy-binding API
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha api-gateway apis update

```text
NAME
    gcloud alpha api-gateway apis update - update an API Gateway API

SYNOPSIS
    gcloud alpha api-gateway apis update API [--async]
        [--display-name=DISPLAY_NAME] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud api-gateway apis add-iam-policy-binding` | `API` | POSITIONAL ARGUMENTS | ID of the api or fully qualified identifier for the api. |
| `gcloud api-gateway apis add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud api-gateway apis add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud api-gateway apis create` | `API` | POSITIONAL ARGUMENTS | ID of the api or fully qualified identifier for the api. |
| `gcloud api-gateway apis create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud api-gateway apis create` | `--display-name=DISPLAY_NAME` | FLAGS | Human readable name which can optionally be supplied. |
| `gcloud api-gateway apis create` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud api-gateway apis create` | `--managed-service=MANAGED_SERVICE` | FLAGS | The name of a pre-existing Google Managed Service. |
| `gcloud api-gateway apis delete` | `API` | POSITIONAL ARGUMENTS | ID of the api or fully qualified identifier for the api. |
| `gcloud api-gateway apis delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud api-gateway apis describe` | `API` | POSITIONAL ARGUMENTS | ID of the api or fully qualified identifier for the api. |
| `gcloud api-gateway apis get-iam-policy` | `API` | POSITIONAL ARGUMENTS | ID of the api or fully qualified identifier for the api. |
| `gcloud api-gateway apis get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud api-gateway apis get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud api-gateway apis get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud api-gateway apis get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud api-gateway apis list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud api-gateway apis list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud api-gateway apis list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud api-gateway apis list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud api-gateway apis remove-iam-policy-binding` | `API` | POSITIONAL ARGUMENTS | ID of the api or fully qualified identifier for the api. |
| `gcloud api-gateway apis remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud api-gateway apis remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud api-gateway apis update` | `API` | POSITIONAL ARGUMENTS | ID of the api or fully qualified identifier for the api. |
| `gcloud api-gateway apis update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud api-gateway apis update` | `--display-name=DISPLAY_NAME` | FLAGS | Human readable name which can optionally be supplied. |
| `gcloud api-gateway apis update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud api-gateway apis update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud api-gateway apis update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`API_ID`), also in their descriptions.
- Role ID: `gcloud help` writes `roles/editor` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`API_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud api-gateway apis update` (added: `API --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs: the `add-iam-policy-binding` example of `gcloud api-gateway apis add-iam-policy-binding` in `gcloud help` does not close the quote of `--role='ROLE_ID`, so a shell waits for more input (gcloud 593.0.0 parse: "No closing quotation"). This page closes the quote (Adapted).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/api-gateway/apis (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
