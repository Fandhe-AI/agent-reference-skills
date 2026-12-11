---
source: https://docs.cloud.google.com/sdk/gcloud/reference/resource-manager/org-policies
---

# gcloud resource-manager org-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud resource-manager org-policies allow

Adapted (not in the official docs): in this help text, the `allow` example adds `--project=PROJECT_ID` as the target project, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager org-policies allow - add values to an Organization
        Policy allowed_values list policy

SYNOPSIS
    gcloud resource-manager org-policies allow ORG_POLICY_ID ALLOWED_VALUE
        [ALLOWED_VALUE ...]
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Adds one or more values to the specified Organization Policy allowed_values
    list policy associated with the specified resource.

EXAMPLES
    The following command adds devEnv and prodEnv to an Organization Policy
    allowed_values list policy for constraint serviceuser.services on project
    PROJECT_ID:

        $ gcloud resource-manager org-policies allow serviceuser.services \
            --project=PROJECT_ID devEnv prodEnv

POSITIONAL ARGUMENTS
     ORG_POLICY_ID
        The Org Policy constraint name.

     ALLOWED_VALUE [ALLOWED_VALUE ...]
        The values to add to the allowed_values list policy.

REQUIRED FLAGS
     Resource that is associated with the organization policy.

     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder ID.

       --organization=ORGANIZATION_ID
          Organization ID.

       --project=PROJECT_ID
          Project ID. Overrides the default core/project property value for
          this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager org-policies allow

        $ gcloud beta resource-manager org-policies allow
```

### gcloud resource-manager org-policies delete

Adapted (not in the official docs): in this help text, the `delete` example adds `--project=PROJECT_ID` as the target project, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager org-policies delete - delete an Organization Policy

SYNOPSIS
    gcloud resource-manager org-policies delete ORG_POLICY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes an Organization Policy associated with the specified resource.

EXAMPLES
    The following command clears an Organization Policy for constraint
    serviceuser.services on project PROJECT_ID:

        $ gcloud resource-manager org-policies delete serviceuser.services \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ORG_POLICY_ID
        The Org Policy constraint name.

REQUIRED FLAGS
     Resource that is associated with the organization policy.

     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder ID.

       --organization=ORGANIZATION_ID
          Organization ID.

       --project=PROJECT_ID
          Project ID. Overrides the default core/project property value for
          this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager org-policies delete

        $ gcloud beta resource-manager org-policies delete
```

### gcloud resource-manager org-policies deny

Adapted (not in the official docs): in this help text, the `deny` example adds `--project=PROJECT_ID` as the target project, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager org-policies deny - add values to an Organization
        Policy denied_values list policy

SYNOPSIS
    gcloud resource-manager org-policies deny ORG_POLICY_ID DENIED_VALUE
        [DENIED_VALUE ...]
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Adds one or more values to the specified Organization Policy denied_values
    list policy associated with the specified resource.

EXAMPLES
    The following command adds devEnv and prodEnv to an Organization Policy
    denied_values list policy for constraint serviceuser.services on project
    PROJECT_ID:

        $ gcloud resource-manager org-policies deny serviceuser.services \
            --project=PROJECT_ID devEnv prodEnv

POSITIONAL ARGUMENTS
     ORG_POLICY_ID
        The Org Policy constraint name.

     DENIED_VALUE [DENIED_VALUE ...]
        The values to add to the denied_values list policy.

REQUIRED FLAGS
     Resource that is associated with the organization policy.

     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder ID.

       --organization=ORGANIZATION_ID
          Organization ID.

       --project=PROJECT_ID
          Project ID. Overrides the default core/project property value for
          this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager org-policies deny

        $ gcloud beta resource-manager org-policies deny
```

### gcloud resource-manager org-policies describe

Adapted (not in the official docs): in this help text, the `describe` example adds `--project=PROJECT_ID` as the target project, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager org-policies describe - describe an Organization
        Policy

SYNOPSIS
    gcloud resource-manager org-policies describe ORG_POLICY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--effective] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describes an Organization Policy associated with the specified resource.

EXAMPLES
    The following command retrieves an Organization Policy for constraint
    serviceuser.services on project PROJECT_ID:

        $ gcloud resource-manager org-policies describe \
            serviceuser.services --project=PROJECT_ID

    The following command retrieves the effective Organization Policy for
    constraint serviceuser.services on project PROJECT_ID:

        $ gcloud resource-manager org-policies describe \
            serviceuser.services --project=PROJECT_ID --effective

POSITIONAL ARGUMENTS
     ORG_POLICY_ID
        The Org Policy constraint name.

REQUIRED FLAGS
     Resource that is associated with the organization policy.

     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder ID.

       --organization=ORGANIZATION_ID
          Organization ID.

       --project=PROJECT_ID
          Project ID. Overrides the default core/project property value for
          this command invocation.

OPTIONAL FLAGS
     --effective
        Show the effective policy.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager org-policies describe

        $ gcloud beta resource-manager org-policies describe
```

### gcloud resource-manager org-policies disable-enforce

Adapted (not in the official docs): in this help text, the `disable-enforce` example adds `--project=PROJECT_ID` as the target project, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager org-policies disable-enforce - turns off
        enforcement of boolean Organization Policy constraint

SYNOPSIS
    gcloud resource-manager org-policies disable-enforce ORG_POLICY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Turns off enforcement of a boolean Organization Policy constraint at the
    specified resource.

EXAMPLES
    The following command disables enforcement of the Organization Policy
    boolean constraint compute.disableSerialPortAccess on project PROJECT_ID:

        $ gcloud resource-manager org-policies disable-enforce \
            compute.disableSerialPortAccess --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ORG_POLICY_ID
        The Org Policy constraint name.

REQUIRED FLAGS
     Resource that is associated with the organization policy.

     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder ID.

       --organization=ORGANIZATION_ID
          Organization ID.

       --project=PROJECT_ID
          Project ID. Overrides the default core/project property value for
          this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager org-policies disable-enforce

        $ gcloud beta resource-manager org-policies disable-enforce
```

### gcloud resource-manager org-policies enable-enforce

Adapted (not in the official docs): in this help text, the `enable-enforce` example adds `--project=PROJECT_ID` as the target project, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager org-policies enable-enforce - turns on enforcement
        of boolean Organization Policy constraint

SYNOPSIS
    gcloud resource-manager org-policies enable-enforce ORG_POLICY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Turns on enforcement of a boolean Organization Policy constraint at the
    specified resource.

EXAMPLES
    The following command enables enforcement of the Organization Policy
    boolean constraint compute.disableSerialPortAccess on project PROJECT_ID:

        $ gcloud resource-manager org-policies enable-enforce \
            compute.disableSerialPortAccess --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ORG_POLICY_ID
        The Org Policy constraint name.

REQUIRED FLAGS
     Resource that is associated with the organization policy.

     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder ID.

       --organization=ORGANIZATION_ID
          Organization ID.

       --project=PROJECT_ID
          Project ID. Overrides the default core/project property value for
          this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager org-policies enable-enforce

        $ gcloud beta resource-manager org-policies enable-enforce
```

### gcloud resource-manager org-policies list

```text
NAME
    gcloud resource-manager org-policies list - list Organization Policies
        associated with the specified resource

SYNOPSIS
    gcloud resource-manager org-policies list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--show-unset] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command lists all set Organization Policies associated with
    project foo-project:

        $ gcloud resource-manager org-policies list --project=foo-project

    The following command lists all available constraints in addition to set
    Organization Policies associated with project foo-project:

        $ gcloud resource-manager org-policies list --project=foo-project \
            --show-unset

REQUIRED FLAGS
     Resource that is associated with the organization policy.

     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder ID.

       --organization=ORGANIZATION_ID
          Organization ID.

       --project=PROJECT_ID
          Project ID. Overrides the default core/project property value for
          this command invocation.

FLAGS
     --show-unset
        Show available constraints. For more information about constraints, see
        https://cloud.google.com/resource-manager/docs/organization-policy/understanding-constraints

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

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager org-policies list

        $ gcloud beta resource-manager org-policies list
```

### gcloud resource-manager org-policies set-policy

Adapted (not in the official docs): in this help text, the `set-policy` example adds `--project=PROJECT_ID` as the target project, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud resource-manager org-policies set-policy - set Organization Policy

SYNOPSIS
    gcloud resource-manager org-policies set-policy POLICY_FILE
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets an Organization Policy associated with the specified resource from a
    file that contains the JSON or YAML encoded Organization Policy.

EXAMPLES
    Organization policy list constraint YAML file example:

        constraint: constraints/CONSTRAINT_NAME
        listPolicy:
          deniedValues:
          - VALUE_A

    Organization policy list constraint JSON file example:

        {
          "constraint": "constraints/CONSTRAINT_NAME",
          "listPolicy": {
            "deniedValues": ["VALUE_A"]
          }
        }

    The following command sets an Organization Policy for a constraint on
    project PROJECT_ID from file /tmp/policy.yaml:

        $ gcloud resource-manager org-policies set-policy \
            --project=PROJECT_ID /tmp/policy.yaml

POSITIONAL ARGUMENTS
     POLICY_FILE
        JSON or YAML file with the Organization Policy.

REQUIRED FLAGS
     Resource that is associated with the organization policy.

     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder ID.

       --organization=ORGANIZATION_ID
          Organization ID.

       --project=PROJECT_ID
          Project ID. Overrides the default core/project property value for
          this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha resource-manager org-policies set-policy

        $ gcloud beta resource-manager org-policies set-policy
```

### gcloud beta resource-manager org-policies allow

```text
NAME
    gcloud beta resource-manager org-policies allow - add values to an
        Organization Policy allowed_values list policy

SYNOPSIS
    gcloud beta resource-manager org-policies allow ORG_POLICY_ID ALLOWED_VALUE
        [ALLOWED_VALUE ...]
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager org-policies delete

```text
NAME
    gcloud beta resource-manager org-policies delete - delete an Organization
        Policy

SYNOPSIS
    gcloud beta resource-manager org-policies delete ORG_POLICY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager org-policies deny

```text
NAME
    gcloud beta resource-manager org-policies deny - add values to an
        Organization Policy denied_values list policy

SYNOPSIS
    gcloud beta resource-manager org-policies deny ORG_POLICY_ID DENIED_VALUE
        [DENIED_VALUE ...]
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager org-policies describe

```text
NAME
    gcloud beta resource-manager org-policies describe - describe an
        Organization Policy

SYNOPSIS
    gcloud beta resource-manager org-policies describe ORG_POLICY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--effective] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager org-policies disable-enforce

```text
NAME
    gcloud beta resource-manager org-policies disable-enforce - turns off
        enforcement of boolean Organization Policy constraint

SYNOPSIS
    gcloud beta resource-manager org-policies disable-enforce ORG_POLICY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager org-policies enable-enforce

```text
NAME
    gcloud beta resource-manager org-policies enable-enforce - turns on
        enforcement of boolean Organization Policy constraint

SYNOPSIS
    gcloud beta resource-manager org-policies enable-enforce ORG_POLICY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager org-policies list

```text
NAME
    gcloud beta resource-manager org-policies list - list Organization Policies
        associated with the specified resource

SYNOPSIS
    gcloud beta resource-manager org-policies list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--show-unset] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta resource-manager org-policies set-policy

```text
NAME
    gcloud beta resource-manager org-policies set-policy - set Organization
        Policy

SYNOPSIS
    gcloud beta resource-manager org-policies set-policy POLICY_FILE
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager org-policies allow

```text
NAME
    gcloud alpha resource-manager org-policies allow - add values to an
        Organization Policy allowed_values list policy

SYNOPSIS
    gcloud alpha resource-manager org-policies allow ORG_POLICY_ID
        ALLOWED_VALUE [ALLOWED_VALUE ...]
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager org-policies delete

```text
NAME
    gcloud alpha resource-manager org-policies delete - delete an Organization
        Policy

SYNOPSIS
    gcloud alpha resource-manager org-policies delete ORG_POLICY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager org-policies deny

```text
NAME
    gcloud alpha resource-manager org-policies deny - add values to an
        Organization Policy denied_values list policy

SYNOPSIS
    gcloud alpha resource-manager org-policies deny ORG_POLICY_ID DENIED_VALUE
        [DENIED_VALUE ...]
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager org-policies describe

```text
NAME
    gcloud alpha resource-manager org-policies describe - describe an
        Organization Policy

SYNOPSIS
    gcloud alpha resource-manager org-policies describe ORG_POLICY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--effective] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager org-policies disable-enforce

```text
NAME
    gcloud alpha resource-manager org-policies disable-enforce - turns off
        enforcement of boolean Organization Policy constraint

SYNOPSIS
    gcloud alpha resource-manager org-policies disable-enforce ORG_POLICY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager org-policies enable-enforce

```text
NAME
    gcloud alpha resource-manager org-policies enable-enforce - turns on
        enforcement of boolean Organization Policy constraint

SYNOPSIS
    gcloud alpha resource-manager org-policies enable-enforce ORG_POLICY_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager org-policies list

```text
NAME
    gcloud alpha resource-manager org-policies list - list Organization
        Policies associated with the specified resource

SYNOPSIS
    gcloud alpha resource-manager org-policies list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--show-unset] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha resource-manager org-policies set-policy

```text
NAME
    gcloud alpha resource-manager org-policies set-policy - set Organization
        Policy

SYNOPSIS
    gcloud alpha resource-manager org-policies set-policy POLICY_FILE
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud resource-manager org-policies allow` | `ORG_POLICY_ID` | POSITIONAL ARGUMENTS | The Org Policy constraint name. |
| `gcloud resource-manager org-policies allow` | `ALLOWED_VALUE [ALLOWED_VALUE ...]` | POSITIONAL ARGUMENTS | The values to add to the allowed\_values list policy. |
| `gcloud resource-manager org-policies allow` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder ID. |
| `gcloud resource-manager org-policies allow` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization ID. |
| `gcloud resource-manager org-policies allow` | `--project=PROJECT_ID` | REQUIRED FLAGS | Project ID. |
| `gcloud resource-manager org-policies delete` | `ORG_POLICY_ID` | POSITIONAL ARGUMENTS | The Org Policy constraint name. |
| `gcloud resource-manager org-policies delete` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder ID. |
| `gcloud resource-manager org-policies delete` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization ID. |
| `gcloud resource-manager org-policies delete` | `--project=PROJECT_ID` | REQUIRED FLAGS | Project ID. |
| `gcloud resource-manager org-policies deny` | `ORG_POLICY_ID` | POSITIONAL ARGUMENTS | The Org Policy constraint name. |
| `gcloud resource-manager org-policies deny` | `DENIED_VALUE [DENIED_VALUE ...]` | POSITIONAL ARGUMENTS | The values to add to the denied\_values list policy. |
| `gcloud resource-manager org-policies deny` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder ID. |
| `gcloud resource-manager org-policies deny` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization ID. |
| `gcloud resource-manager org-policies deny` | `--project=PROJECT_ID` | REQUIRED FLAGS | Project ID. |
| `gcloud resource-manager org-policies describe` | `ORG_POLICY_ID` | POSITIONAL ARGUMENTS | The Org Policy constraint name. |
| `gcloud resource-manager org-policies describe` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder ID. |
| `gcloud resource-manager org-policies describe` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization ID. |
| `gcloud resource-manager org-policies describe` | `--project=PROJECT_ID` | REQUIRED FLAGS | Project ID. |
| `gcloud resource-manager org-policies describe` | `--effective` | OPTIONAL FLAGS | Show the effective policy. |
| `gcloud resource-manager org-policies disable-enforce` | `ORG_POLICY_ID` | POSITIONAL ARGUMENTS | The Org Policy constraint name. |
| `gcloud resource-manager org-policies disable-enforce` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder ID. |
| `gcloud resource-manager org-policies disable-enforce` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization ID. |
| `gcloud resource-manager org-policies disable-enforce` | `--project=PROJECT_ID` | REQUIRED FLAGS | Project ID. |
| `gcloud resource-manager org-policies enable-enforce` | `ORG_POLICY_ID` | POSITIONAL ARGUMENTS | The Org Policy constraint name. |
| `gcloud resource-manager org-policies enable-enforce` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder ID. |
| `gcloud resource-manager org-policies enable-enforce` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization ID. |
| `gcloud resource-manager org-policies enable-enforce` | `--project=PROJECT_ID` | REQUIRED FLAGS | Project ID. |
| `gcloud resource-manager org-policies list` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder ID. |
| `gcloud resource-manager org-policies list` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization ID. |
| `gcloud resource-manager org-policies list` | `--project=PROJECT_ID` | REQUIRED FLAGS | Project ID. |
| `gcloud resource-manager org-policies list` | `--show-unset` | FLAGS | Show available constraints. |
| `gcloud resource-manager org-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud resource-manager org-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud resource-manager org-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud resource-manager org-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud resource-manager org-policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud resource-manager org-policies set-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | JSON or YAML file with the Organization Policy. |
| `gcloud resource-manager org-policies set-policy` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder ID. |
| `gcloud resource-manager org-policies set-policy` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization ID. |
| `gcloud resource-manager org-policies set-policy` | `--project=PROJECT_ID` | REQUIRED FLAGS | Project ID. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `allow` / `delete` / `deny` / `disable-enforce` / `enable-enforce` / `set-policy` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (resource IDs are written as placeholders only where the Adapted line of the example says so; otherwise they are kept as the help gives them), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/resource-manager/org-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
