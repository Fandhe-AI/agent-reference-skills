---
source: https://docs.cloud.google.com/sdk/gcloud/reference/endpoints/services
---

# gcloud endpoints services

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud endpoints services add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and name the existing resources with placeholders (`SERVICE_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud endpoints services add-iam-policy-binding - add IAM policy binding
        to a service

SYNOPSIS
    gcloud endpoints services add-iam-policy-binding SERVICE --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add an IAM policy binding to a service.

    Note: The 'roles/servicemanagement.serviceConsumer' role can only be added
    to a member which is a user, group, or service account.

EXAMPLES
    To add an IAM policy binding with the role of
    'roles/servicemanagement.serviceConsumer' for the user
    'test-user@example.com' on the service 'SERVICE_ID', run:

        $ gcloud endpoints services add-iam-policy-binding SERVICE_ID \
            --member='user:test-user@example.com' \
            --role='roles/servicemanagement.serviceConsumer' \
            --project=PROJECT_ID

    To add an IAM policy binding with the role of
    'roles/servicemanagement.serviceConsumer' for the service account
    'my-iam-account@my-project.iam.gserviceaccount.com' on the service
    'SERVICE_ID', run:

        $ gcloud endpoints services add-iam-policy-binding SERVICE_ID \
            --member='serviceAccount:my-iam-account@my-project.iam.gserviceaccount.com' --role='roles/servicemanagement.serviceConsumer' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Service resource - The service for which to add IAM policy binding to.
     This represents a Cloud resource.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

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

API REFERENCE
    This command uses the servicemanagement/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/service-management/

NOTES
    These variants are also available:

        $ gcloud alpha endpoints services add-iam-policy-binding

        $ gcloud beta endpoints services add-iam-policy-binding
```

### gcloud endpoints services check-iam-policy

```text
NAME
    gcloud endpoints services check-iam-policy - returns information about a
        principal's permissions on a service

SYNOPSIS
    gcloud endpoints services check-iam-policy SERVICE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command lists the permissions that the current authenticated gcloud
    user has for a service. For example, if the authenticated user is able to
    delete the service, servicemanagement.services.delete will be among the
    returned permissions.

EXAMPLES
    To check the permissions for the currently authenticated gcloud, run:

        $ gcloud endpoints services check-iam-policy my_produced_service_name

POSITIONAL ARGUMENTS
     SERVICE
        The name of the service for which to check the IAM policy.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha endpoints services check-iam-policy

        $ gcloud beta endpoints services check-iam-policy
```

### gcloud endpoints services delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud endpoints services delete - deletes a service from Google Service
        Management

SYNOPSIS
    gcloud endpoints services delete SERVICE [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Services that are deleted will be retained in the system for 30 days. If a
    deleted service is still within this retention window, it can be undeleted
    with the undelete command.

EXAMPLES
    To delete a service named SERVICE_ID, run:

        $ gcloud endpoints services delete SERVICE_ID \
            --project=PROJECT_ID

    To run the same command asynchronously (non-blocking), run:

        $ gcloud endpoints services delete SERVICE_ID --async \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SERVICE
        The name of the service to delete.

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

        $ gcloud alpha endpoints services delete

        $ gcloud beta endpoints services delete
```

### gcloud endpoints services deploy

Adapted (not in the official docs): in this help text, the `deploy` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud endpoints services deploy - deploys a service configuration for the
        given service name

SYNOPSIS
    gcloud endpoints services deploy SERVICE_CONFIG_FILE
        [SERVICE_CONFIG_FILE ...] [--async] [--force, -f] [--validate-only]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command is used to deploy a service configuration for a service to
    Google Service Management. As input, it takes one or more paths to service
    configurations that should be uploaded. These configuration files can be
    Proto Descriptors, Open API (Swagger) specifications, or Google Service
    Configuration files in JSON or YAML formats.

    If a service name is present in multiple configuration files (given in the
    host field in OpenAPI specifications or the name field in Google Service
    Configuration files), the first one will take precedence.

    This command will block until deployment is complete unless the --async
    flag is passed.

EXAMPLES
    To deploy a single Open API service configuration, run:

        $ gcloud endpoints services deploy ~/my_app/openapi.json \
            --project=PROJECT_ID

    To run the deployment asynchronously (non-blocking), run:

        $ gcloud endpoints services deploy ~/my_app/openapi.json --async \
            --project=PROJECT_ID

    To deploy a service config with a Proto, run:

        $ gcloud endpoints services deploy ~/my_app/service-config.yaml \
            ~/my_app/service-protos.pb \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SERVICE_CONFIG_FILE [SERVICE_CONFIG_FILE ...]
        The service configuration file (or files) containing the API
        specification to upload. Proto Descriptors, Open API (Swagger)
        specifications, and Google Service Configuration files in JSON and YAML
        formats are acceptable.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --force, -f
        Force the deployment even if any hazardous changes to the service
        configuration are detected.

     --validate-only
        If included, the command validates the service configuration(s), but
        does not deploy them. The service must exist in order to validate the
        configuration(s).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha endpoints services deploy

        $ gcloud beta endpoints services deploy
```

### gcloud endpoints services describe

```text
NAME
    gcloud endpoints services describe - describes a service given a service
        name

SYNOPSIS
    gcloud endpoints services describe SERVICE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describes a service given a service name.

POSITIONAL ARGUMENTS
     SERVICE
        The name of the service to describe.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha endpoints services describe

        $ gcloud beta endpoints services describe
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud endpoints services describe SERVICE_ID \
    --project=PROJECT_ID
```

### gcloud endpoints services get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud endpoints services get-iam-policy - describes the IAM policy for a
        service

SYNOPSIS
    gcloud endpoints services get-iam-policy SERVICE [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gets the IAM policy for a produced service, given the service name.

EXAMPLES
    To print the IAM policy for a service named SERVICE_ID, run:

        $ gcloud endpoints services get-iam-policy SERVICE_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SERVICE
        The name of the service whose IAM policy is to be described.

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

        $ gcloud alpha endpoints services get-iam-policy

        $ gcloud beta endpoints services get-iam-policy
```

### gcloud endpoints services list

```text
NAME
    gcloud endpoints services list - list services for a project

SYNOPSIS
    gcloud endpoints services list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command lists the services that are produced by a project.

EXAMPLES
    To list the services the current project produces, run:

        $ gcloud endpoints services list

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

        $ gcloud alpha endpoints services list

        $ gcloud beta endpoints services list
```

### gcloud endpoints services remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and name the existing resources with placeholders (`SERVICE_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the positional argument description of `remove-iam-policy-binding` names the service (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud endpoints services remove-iam-policy-binding - remove IAM policy
        binding from a service

SYNOPSIS
    gcloud endpoints services remove-iam-policy-binding SERVICE
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an IAM policy binding from a service.

    Note: The 'roles/servicemanagement.serviceConsumer' role can only exist on
    a member which is a user, group, or service account.

EXAMPLES
    To remove an IAM policy binding for the role of
    'roles/servicemanagement.serviceConsumer' for the user
    'PRINCIPAL_EMAIL' with service 'SERVICE_ID', run:

        $ gcloud endpoints services remove-iam-policy-binding SERVICE_ID \
            --member='user:PRINCIPAL_EMAIL' \
            --role='roles/servicemanagement.serviceConsumer' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Service resource - The service for which to remove IAM policy
     binding from. This represents a Cloud resource.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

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

API REFERENCE
    This command uses the servicemanagement/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/service-management/

NOTES
    These variants are also available:

        $ gcloud alpha endpoints services remove-iam-policy-binding

        $ gcloud beta endpoints services remove-iam-policy-binding
```

### gcloud endpoints services undelete

Adapted (not in the official docs): in this help text, the `undelete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud endpoints services undelete - undeletes a service configuration that
        was previously deleted

SYNOPSIS
    gcloud endpoints services undelete SERVICE [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Services that are deleted will be retained in the system for 30 days. If a
    deleted service is still within this retention window, it can be undeleted
    with this command.

    Note that this means that this command will not be effective for service
    configurations marked for deletion more than 30 days ago.

EXAMPLES
    To undelete a service named SERVICE_ID, run:

        $ gcloud endpoints services undelete SERVICE_ID \
            --project=PROJECT_ID

    To run the same command asynchronously (non-blocking), run:

        $ gcloud endpoints services undelete SERVICE_ID --async \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SERVICE
        The name of the service to undelete.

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

        $ gcloud alpha endpoints services undelete

        $ gcloud beta endpoints services undelete
```

### gcloud beta endpoints services add-iam-policy-binding

```text
NAME
    gcloud beta endpoints services add-iam-policy-binding - add IAM policy
        binding to a service

SYNOPSIS
    gcloud beta endpoints services add-iam-policy-binding SERVICE
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta endpoints services check-iam-policy

```text
NAME
    gcloud beta endpoints services check-iam-policy - returns information about
        a principal's permissions on a service

SYNOPSIS
    gcloud beta endpoints services check-iam-policy SERVICE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta endpoints services delete

```text
NAME
    gcloud beta endpoints services delete - deletes a service from Google
        Service Management

SYNOPSIS
    gcloud beta endpoints services delete SERVICE [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta endpoints services deploy

```text
NAME
    gcloud beta endpoints services deploy - deploys a service configuration for
        the given service name

SYNOPSIS
    gcloud beta endpoints services deploy SERVICE_CONFIG_FILE
        [SERVICE_CONFIG_FILE ...] [--async] [--force, -f] [--validate-only]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta endpoints services describe

```text
NAME
    gcloud beta endpoints services describe - describes a service given a
        service name

SYNOPSIS
    gcloud beta endpoints services describe SERVICE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta endpoints services get-iam-policy

```text
NAME
    gcloud beta endpoints services get-iam-policy - describes the IAM policy
        for a service

SYNOPSIS
    gcloud beta endpoints services get-iam-policy SERVICE [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta endpoints services list

```text
NAME
    gcloud beta endpoints services list - list services for a project

SYNOPSIS
    gcloud beta endpoints services list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta endpoints services remove-iam-policy-binding

```text
NAME
    gcloud beta endpoints services remove-iam-policy-binding - remove IAM
        policy binding from a service

SYNOPSIS
    gcloud beta endpoints services remove-iam-policy-binding SERVICE
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta endpoints services undelete

```text
NAME
    gcloud beta endpoints services undelete - undeletes a service configuration
        that was previously deleted

SYNOPSIS
    gcloud beta endpoints services undelete SERVICE [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha endpoints services add-iam-policy-binding

```text
NAME
    gcloud alpha endpoints services add-iam-policy-binding - add IAM policy
        binding to a service

SYNOPSIS
    gcloud alpha endpoints services add-iam-policy-binding SERVICE
        --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha endpoints services check-iam-policy

```text
NAME
    gcloud alpha endpoints services check-iam-policy - returns information
        about a principal's permissions on a service

SYNOPSIS
    gcloud alpha endpoints services check-iam-policy SERVICE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha endpoints services delete

```text
NAME
    gcloud alpha endpoints services delete - deletes a service from Google
        Service Management

SYNOPSIS
    gcloud alpha endpoints services delete SERVICE [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha endpoints services deploy

```text
NAME
    gcloud alpha endpoints services deploy - deploys a service configuration
        for the given service name

SYNOPSIS
    gcloud alpha endpoints services deploy SERVICE_CONFIG_FILE
        [SERVICE_CONFIG_FILE ...] [--async] [--force, -f] [--validate-only]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha endpoints services describe

```text
NAME
    gcloud alpha endpoints services describe - describes a service given a
        service name

SYNOPSIS
    gcloud alpha endpoints services describe SERVICE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha endpoints services get-iam-policy

```text
NAME
    gcloud alpha endpoints services get-iam-policy - get the IAM policy for a
        service

SYNOPSIS
    gcloud alpha endpoints services get-iam-policy SERVICE
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha endpoints services list

```text
NAME
    gcloud alpha endpoints services list - list services for a project

SYNOPSIS
    gcloud alpha endpoints services list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha endpoints services remove-iam-policy-binding

```text
NAME
    gcloud alpha endpoints services remove-iam-policy-binding - remove IAM
        policy binding of a service

SYNOPSIS
    gcloud alpha endpoints services remove-iam-policy-binding SERVICE
        --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha endpoints services undelete

```text
NAME
    gcloud alpha endpoints services undelete - undeletes a service
        configuration that was previously deleted

SYNOPSIS
    gcloud alpha endpoints services undelete SERVICE [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud endpoints services add-iam-policy-binding` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud endpoints services add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud endpoints services add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud endpoints services check-iam-policy` | `SERVICE` | POSITIONAL ARGUMENTS | The name of the service for which to check the IAM policy. |
| `gcloud endpoints services delete` | `SERVICE` | POSITIONAL ARGUMENTS | The name of the service to delete. |
| `gcloud endpoints services delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud endpoints services deploy` | `SERVICE_CONFIG_FILE [SERVICE_CONFIG_FILE ...]` | POSITIONAL ARGUMENTS | The service configuration file (or files) containing the API specification to upload. |
| `gcloud endpoints services deploy` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud endpoints services deploy` | `--force, -f` | FLAGS | Force the deployment even if any hazardous changes to the service configuration are detected. |
| `gcloud endpoints services deploy` | `--validate-only` | FLAGS | If included, the command validates the service configuration(s), but does not deploy them. |
| `gcloud endpoints services describe` | `SERVICE` | POSITIONAL ARGUMENTS | The name of the service to describe. |
| `gcloud endpoints services get-iam-policy` | `SERVICE` | POSITIONAL ARGUMENTS | The name of the service whose IAM policy is to be described. |
| `gcloud endpoints services get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud endpoints services get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud endpoints services get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud endpoints services get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud endpoints services list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud endpoints services list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud endpoints services list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud endpoints services list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud endpoints services remove-iam-policy-binding` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud endpoints services remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud endpoints services remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud endpoints services undelete` | `SERVICE` | POSITIONAL ARGUMENTS | The name of the service to undelete. |
| `gcloud endpoints services undelete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud endpoints services describe` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`SERVICE_ID`), also in their descriptions.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `deploy` / `undelete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SERVICE_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs: the positional argument description of `gcloud endpoints services remove-iam-policy-binding` in `gcloud help` (593.0.0; the beta and alpha help are the same) reads "Service resource - The device registry for which to remove IAM policy binding from.", naming a device registry although the resource is an Endpoints service (the SYNOPSIS argument is `SERVICE`, "ID of the service or fully qualified identifier for the service", and the `add-iam-policy-binding` help reads "The service for which to add IAM policy binding to."). This page writes "The service" (Adapted).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/endpoints/services (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
