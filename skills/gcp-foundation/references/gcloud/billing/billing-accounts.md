---
source: https://docs.cloud.google.com/sdk/gcloud/reference/billing/accounts
---

# gcloud billing accounts

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud billing accounts add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud billing accounts add-iam-policy-binding - add an IAM policy binding
        to a Cloud Billing account

SYNOPSIS
    gcloud billing accounts add-iam-policy-binding ACCOUNT --member=PRINCIPAL
        --role=ROLE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add an IAM policy binding to the IAM policy of a Cloud Billing account. A
    binding consists of a member and a role.

EXAMPLES
    To add someone@example.com as a Billing Account Administrator for billing
    account 123456-789876-543210, run:

        $ gcloud billing accounts add-iam-policy-binding \
            123456-789876-543210 --member='user:someone@example.com' \
            --role='roles/billing.admin' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Account resource - Name of the Cloud Billing account for which to add the
     IAM policy binding. This represents a Cloud resource.

     This must be specified.

       ACCOUNT
          ID of the account or fully qualified identifier for the account.

          To set the account attribute:
          + provide the argument account on the command line.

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
    This command uses the cloudbilling/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/billing/docs/apis

NOTES
    These variants are also available:

        $ gcloud alpha billing accounts add-iam-policy-binding

        $ gcloud beta billing accounts add-iam-policy-binding
```

### gcloud billing accounts describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud billing accounts describe - show metadata for a billing account

SYNOPSIS
    gcloud billing accounts describe ACCOUNT_ID [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command shows info for a billing account, given its ID.

    This call can fail for the following reasons:

      o The account specified does not exist.
      o The active user does not have permission to access the given account.

EXAMPLES
    To see details for billing account 0X0X0X-0X0X0X-0X0X0X, run:

        $ gcloud billing accounts describe 0X0X0X-0X0X0X-0X0X0X \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ACCOUNT_ID
        Specify a billing account ID. Billing account IDs are of the form
        0X0X0X-0X0X0X-0X0X0X. To see available IDs, run $ gcloud billing
        accounts list.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudbilling/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/billing/v1/getting-started

NOTES
    These variants are also available:

        $ gcloud alpha billing accounts describe

        $ gcloud beta billing accounts describe
```

### gcloud billing accounts get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ACCOUNT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud billing accounts get-iam-policy - get the IAM policy for a Cloud
        Billing account

SYNOPSIS
    gcloud billing accounts get-iam-policy ACCOUNT [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud billing accounts get-iam-policy displays the IAM policy associated
    with a Cloud Billing account. If formatted as JSON, the output can be
    edited and used as a policy file for set-iam-policy. The output includes an
    "etag" field identifying the version emitted and allowing detection of
    concurrent policy updates; see $ {parent} set-iam-policy for additional
    details.

EXAMPLES
    To print the IAM policy for a given Cloud Billing account, run:

        $ gcloud billing accounts get-iam-policy ACCOUNT_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Account resource - The Cloud Billing account for which to display the IAM
     policy. This represents a Cloud resource.

     This must be specified.

       ACCOUNT
          ID of the account or fully qualified identifier for the account.

          To set the account attribute:
          + provide the argument account on the command line.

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
    This command uses the cloudbilling/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/billing/docs/apis

NOTES
    These variants are also available:

        $ gcloud alpha billing accounts get-iam-policy

        $ gcloud beta billing accounts get-iam-policy
```

### gcloud billing accounts list

```text
NAME
    gcloud billing accounts list - list all active billing accounts

SYNOPSIS
    gcloud billing accounts list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud billing accounts list lists all billing accounts and subaccounts
    owned by the currently authenticated user. Subaccounts have a non-empty
    MASTER_ACCOUNT_ID value.

EXAMPLES
    To list only open billing accounts, run:

        $ gcloud billing accounts list --filter=open=true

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
    This command uses the cloudbilling/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/billing/v1/getting-started

NOTES
    These variants are also available:

        $ gcloud alpha billing accounts list

        $ gcloud beta billing accounts list
```

### gcloud billing accounts remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud billing accounts remove-iam-policy-binding - remove an IAM policy
        binding from a Cloud Billing account

SYNOPSIS
    gcloud billing accounts remove-iam-policy-binding ACCOUNT
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an IAM policy binding to the IAM policy from a Cloud Billing
    account. A binding consists of a member and a role.

EXAMPLES
    To remove someone@example.com as a Billing Account Administrator from
    billing account 123456-789876-543210, run:

        $ gcloud billing accounts remove-iam-policy-binding \
            123456-789876-543210 --member='user:someone@example.com' \
            --role='roles/billing.admin' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Account resource - Name of the Cloud Billing account for which to remove
     the IAM policy binding. This represents a Cloud resource.

     This must be specified.

       ACCOUNT
          ID of the account or fully qualified identifier for the account.

          To set the account attribute:
          + provide the argument account on the command line.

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
    This command uses the cloudbilling/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/billing/docs/apis

NOTES
    These variants are also available:

        $ gcloud alpha billing accounts remove-iam-policy-binding

        $ gcloud beta billing accounts remove-iam-policy-binding
```

### gcloud billing accounts set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud billing accounts set-iam-policy - set the IAM policy for a Cloud
        Billing account

SYNOPSIS
    gcloud billing accounts set-iam-policy ACCOUNT POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud billing accounts set-iam-policy sets the IAM policy for a Cloud
    Billing account given an account ID and a JSON or YAML file that describes
    the IAM policy.

    Note: Setting the IAM policy for a Cloud Billing account replaces existing
    IAM bindings for that account.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for policy file
    format and content details.

POSITIONAL ARGUMENTS
     Account resource - The Cloud Billing account for which to display the IAM
     policy. This represents a Cloud resource.

     This must be specified.

       ACCOUNT
          ID of the account or fully qualified identifier for the account.

          To set the account attribute:
          + provide the argument account on the command line.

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
    This command uses the cloudbilling/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/billing/docs/apis

NOTES
    These variants are also available:

        $ gcloud alpha billing accounts set-iam-policy

        $ gcloud beta billing accounts set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud billing accounts get-iam-policy 123456-789876-543210 \
    --project=PROJECT_ID
```

### gcloud beta billing accounts add-iam-policy-binding

```text
NAME
    gcloud beta billing accounts add-iam-policy-binding - add an IAM policy
        binding to a Cloud Billing account

SYNOPSIS
    gcloud beta billing accounts add-iam-policy-binding ACCOUNT
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta billing accounts describe

```text
NAME
    gcloud beta billing accounts describe - show metadata for a billing account

SYNOPSIS
    gcloud beta billing accounts describe ACCOUNT_ID [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta billing accounts get-iam-policy

```text
NAME
    gcloud beta billing accounts get-iam-policy - get the IAM policy for a
        Cloud Billing account

SYNOPSIS
    gcloud beta billing accounts get-iam-policy ACCOUNT [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta billing accounts list

```text
NAME
    gcloud beta billing accounts list - list all active billing accounts

SYNOPSIS
    gcloud beta billing accounts list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta billing accounts remove-iam-policy-binding

```text
NAME
    gcloud beta billing accounts remove-iam-policy-binding - remove an IAM
        policy binding from a Cloud Billing account

SYNOPSIS
    gcloud beta billing accounts remove-iam-policy-binding ACCOUNT
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta billing accounts set-iam-policy

```text
NAME
    gcloud beta billing accounts set-iam-policy - set the IAM policy for a
        Cloud Billing account

SYNOPSIS
    gcloud beta billing accounts set-iam-policy ACCOUNT POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha billing accounts add-iam-policy-binding

```text
NAME
    gcloud alpha billing accounts add-iam-policy-binding - add an IAM policy
        binding to a Cloud Billing account

SYNOPSIS
    gcloud alpha billing accounts add-iam-policy-binding ACCOUNT
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha billing accounts describe

```text
NAME
    gcloud alpha billing accounts describe - show metadata for a billing
        account

SYNOPSIS
    gcloud alpha billing accounts describe ACCOUNT_ID [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha billing accounts get-iam-policy

```text
NAME
    gcloud alpha billing accounts get-iam-policy - get the IAM policy for a
        Cloud Billing account

SYNOPSIS
    gcloud alpha billing accounts get-iam-policy ACCOUNT [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha billing accounts list

```text
NAME
    gcloud alpha billing accounts list - list all active billing accounts

SYNOPSIS
    gcloud alpha billing accounts list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha billing accounts projects describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PROJECT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha billing accounts projects describe - show detailed billing
        information for a project

SYNOPSIS
    gcloud alpha billing accounts projects describe PROJECT_ID
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To see detailed billing information for a project PROJECT_ID, run:

        $ gcloud alpha billing accounts projects describe PROJECT_ID \
            --project=PROJECT_ID
```

### gcloud alpha billing accounts projects link

Adapted (not in the official docs): in this help text, the `link` example names the existing resources with placeholders (`PROJECT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha billing accounts projects link - link a project with a billing
        account

SYNOPSIS
    gcloud alpha billing accounts projects link PROJECT_ID
        (--account-id=ACCOUNT_ID | --billing-account=ACCOUNT_ID)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To link a billing account 0X0X0X-0X0X0X-0X0X0X with a project PROJECT_ID,
    run:

        $ gcloud alpha billing accounts projects link PROJECT_ID \
            --billing-account=0X0X0X-0X0X0X-0X0X0X \
            --project=PROJECT_ID
```

### gcloud alpha billing accounts projects list

```text
NAME
    gcloud alpha billing accounts projects list - list all active projects
        associated with the specified billing account

SYNOPSIS
    gcloud alpha billing accounts projects list
        ([ACCOUNT_ID] --billing-account=ACCOUNT_ID) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list projects linked to billing account 0X0X0X-0X0X0X-0X0X0X, run:

        $ gcloud alpha billing accounts projects list 0X0X0X-0X0X0X-0X0X0X
```

### gcloud alpha billing accounts projects unlink

Adapted (not in the official docs): in this help text, the `unlink` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha billing accounts projects unlink - unlink the account (if any)
        linked with a project

SYNOPSIS
    gcloud alpha billing accounts projects unlink PROJECT_ID
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To unlink the project PROJECT_ID from its linked billing account, run:

        $ gcloud alpha billing accounts projects unlink PROJECT_ID \
            --project=PROJECT_ID
```

### gcloud alpha billing accounts remove-iam-policy-binding

```text
NAME
    gcloud alpha billing accounts remove-iam-policy-binding - remove an IAM
        policy binding from a Cloud Billing account

SYNOPSIS
    gcloud alpha billing accounts remove-iam-policy-binding ACCOUNT
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha billing accounts set-iam-policy

```text
NAME
    gcloud alpha billing accounts set-iam-policy - set the IAM policy for a
        Cloud Billing account

SYNOPSIS
    gcloud alpha billing accounts set-iam-policy ACCOUNT POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud billing accounts add-iam-policy-binding` | `ACCOUNT` | POSITIONAL ARGUMENTS | ID of the account or fully qualified identifier for the account. |
| `gcloud billing accounts add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud billing accounts add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud billing accounts describe` | `ACCOUNT_ID` | POSITIONAL ARGUMENTS | Specify a billing account ID. |
| `gcloud billing accounts get-iam-policy` | `ACCOUNT` | POSITIONAL ARGUMENTS | ID of the account or fully qualified identifier for the account. |
| `gcloud billing accounts get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud billing accounts get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud billing accounts get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud billing accounts get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud billing accounts list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud billing accounts list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud billing accounts list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud billing accounts list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud billing accounts list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud billing accounts remove-iam-policy-binding` | `ACCOUNT` | POSITIONAL ARGUMENTS | ID of the account or fully qualified identifier for the account. |
| `gcloud billing accounts remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud billing accounts remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud billing accounts set-iam-policy` | `ACCOUNT` | POSITIONAL ARGUMENTS | ID of the account or fully qualified identifier for the account. |
| `gcloud billing accounts set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud alpha billing accounts projects describe` | `PROJECT_ID` | POSITIONAL ARGUMENTS | Specify a project id. |
| `gcloud alpha billing accounts projects link` | `PROJECT_ID` | POSITIONAL ARGUMENTS | Specify a project id. |
| `gcloud alpha billing accounts projects link` | `--account-id=ACCOUNT_ID` | REQUIRED FLAGS | (DEPRECATED) Specify a billing account ID. |
| `gcloud alpha billing accounts projects link` | `--billing-account=ACCOUNT_ID` | REQUIRED FLAGS | Specify a billing account ID. |
| `gcloud alpha billing accounts projects list` | `[ACCOUNT_ID]` | POSITIONAL ARGUMENTS | (DEPRECATED) Specify a billing account ID. |
| `gcloud alpha billing accounts projects list` | `--billing-account=ACCOUNT_ID` | POSITIONAL ARGUMENTS | Specify a billing account ID. |
| `gcloud alpha billing accounts projects list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha billing accounts projects list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha billing accounts projects list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha billing accounts projects list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha billing accounts projects unlink` | `PROJECT_ID` | POSITIONAL ARGUMENTS | Specify a project id. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `unlink` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PROJECT_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Deprecated alpha / beta commands (the 593.0.0 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud alpha billing accounts projects describe`: "The gcloud alpha billing accounts projects group has been moved to gcloud billing projects. Please use the new, shorter commands instead."; `gcloud alpha billing accounts projects link`: "The gcloud alpha billing accounts projects group has been moved to gcloud billing projects. Please use the new, shorter commands instead."; `gcloud alpha billing accounts projects list`: "List all active projects associated with the specified billing account."; `gcloud alpha billing accounts projects unlink`: "The gcloud alpha billing accounts projects group has been moved to gcloud billing projects. Please use the new, shorter commands instead.". Do not start new work with them; use the command that the quote names, where it names one.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/billing/accounts (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
