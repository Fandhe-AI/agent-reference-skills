---
source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/ekm-config
---

# gcloud kms ekm-config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud kms ekm-config add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms ekm-config add-iam-policy-binding - add IAM policy binding to an
        EkmConfig

SYNOPSIS
    gcloud kms ekm-config add-iam-policy-binding --location=LOCATION
        --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Adds a policy binding to the IAM policy of a kms EkmConfig. A binding
    consists of at least one member, a role, and an optional condition.

EXAMPLES
    To add an IAM policy binding for the role of 'ROLE_ID' for the user
    PRINCIPAL_EMAIL on the EkmConfig with location us-central1, run:

        $ gcloud kms ekm-config add-iam-policy-binding \
            --location='us-central1' --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID' \
            --project=PROJECT_ID

    To add an IAM policy binding which expires at the end of the year 2022 for
    the role of 'ROLE_ID' and the user PRINCIPAL_EMAIL and location
    us-central1, run:

        $ gcloud kms ekm-config add-iam-policy-binding \
            --location='us-central1' --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID' --condition='expression=request.time <
        timestamp("2023-01-01T00:00:00Z"),title=expires_end_of_2022,description=Expires
        at midnight on 2022-12-31' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

REQUIRED FLAGS
     Location resource - The KMS location resource. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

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
     At most one of these can be specified:

       --condition=[KEY=VALUE,...]
          A condition to include in the binding. When the condition is
          explicitly specified as None (--condition=None), a binding without a
          condition is added. When the condition is specified and is not None,
          --role cannot be a basic role. Basic roles are roles/editor,
          roles/owner, and roles/viewer. For more on conditions, refer to the
          conditions overview guide:
          https://cloud.google.com/iam/docs/conditions-overview

          When using the --condition flag, include the following key-value
          pairs:

           expression
              (Required) Condition expression that evaluates to True or False.
              This uses a subset of Common Expression Language syntax.

              If the condition expression includes a comma, use a different
              delimiter to separate the key-value pairs. Specify the delimiter
              before listing the key-value pairs. For example, to specify a
              colon (:) as the delimiter, do the following:
              --condition=^:^title=TITLE:expression=EXPRESSION. For more
              information, see
              https://cloud.google.com/sdk/gcloud/reference/topic/escaping.

           title
              (Required) A short string describing the purpose of the
              expression.

           description
              (Optional) Additional description for the expression.

       --condition-from-file=PATH_TO_FILE
          Path to a local JSON or YAML file that defines the condition. To see
          available fields, see the help for --condition. Use a full or
          relative path to a local file containing the value of condition.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms ekm-config add-iam-policy-binding

        $ gcloud beta kms ekm-config add-iam-policy-binding
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud kms ekm-config add-iam-policy-binding \
    --location='us-central1' \
    --member='user:PRINCIPAL_EMAIL' \
    --role='roles/cloudkms.ekmConnectionsAdmin' \
    --condition='expression=request.time < timestamp("2023-01-01T00:00:00Z"),title=expires_end_of_2022,description=Expires at midnight on 2022-12-31' \
    --project=PROJECT_ID
```

### gcloud kms ekm-config describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms ekm-config describe - describe the EkmConfig

SYNOPSIS
    gcloud kms ekm-config describe --location=LOCATION [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud kms ekm-config describe can be used to retrieve the EkmConfig.

EXAMPLES
    The following command retrieves the EkmConfig in us-east1 for the current
    project:

        $ gcloud kms ekm-config describe --location=us-east1 \
            --project=PROJECT_ID

    The following command retrieves the EkmConfig for its project foo and
    location us-east1:

        $ gcloud kms ekm-config describe \
            --location="projects/foo/locations/us-east1"

REQUIRED FLAGS
     Location resource - The KMS location resource. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms ekm-config describe

        $ gcloud beta kms ekm-config describe
```

### gcloud kms ekm-config get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms ekm-config get-iam-policy - get the IAM policy for an EkmConfig

SYNOPSIS
    gcloud kms ekm-config get-iam-policy --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gets the IAM policy for the given location.

    Returns an empty policy if the resource does not have a policy set.

EXAMPLES
    The following command gets the IAM policy for the EkmConfig within the
    location us-central1:

        $ gcloud kms ekm-config get-iam-policy --location=us-central1 \
            --project=PROJECT_ID

REQUIRED FLAGS
     Location resource - The KMS location resource. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms ekm-config get-iam-policy

        $ gcloud beta kms ekm-config get-iam-policy
```

### gcloud kms ekm-config remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms ekm-config remove-iam-policy-binding - remove IAM policy binding
        from an EkmConfig

SYNOPSIS
    gcloud kms ekm-config remove-iam-policy-binding --location=LOCATION
        --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Removes a policy binding from the IAM policy of a kms EkmConfig. A binding
    consists of at least one member, a role, and an optional condition.

EXAMPLES
    To remove an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on the EkmConfig with location us-central1, run:

        $ gcloud kms ekm-config remove-iam-policy-binding \
            --location='us-central1' --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID' \
            --project=PROJECT_ID

    To remove an IAM policy binding with a condition of
    expression='request.time < timestamp("2023-01-01T00:00:00Z")',
    title='expires_end_of_2022', and description='Expires at midnight on
    2022-12-31' for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on the EkmConfig with location us-central1, run:

        $ gcloud kms ekm-config remove-iam-policy-binding \
            --location='us-central1' --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID' --condition='expression=request.time <
        timestamp("2023-01-01T00:00:00Z"),title=expires_end_of_2022,description=Expires
        at midnight on 2022-12-31' \
            --project=PROJECT_ID

    To remove all IAM policy bindings regardless of the condition for the role
    of 'ROLE_ID' and for the user 'PRINCIPAL_EMAIL' on the EkmConfig
    with location us-central1, run:

        $ gcloud kms ekm-config remove-iam-policy-binding laplace \
            --location='us-central1' --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID' --all \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

REQUIRED FLAGS
     Location resource - The KMS location resource. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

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
     At most one of these can be specified:

       --all
          Remove all bindings with this role and principal, irrespective of any
          conditions.

       --condition=[KEY=VALUE,...]
          The condition of the binding that you want to remove. When the
          condition is explicitly specified as None (--condition=None), a
          binding without a condition is removed. Otherwise, only a binding
          with a condition that exactly matches the specified condition
          (including the optional description) is removed. For more on
          conditions, refer to the conditions overview guide:
          https://cloud.google.com/iam/docs/conditions-overview

          When using the --condition flag, include the following key-value
          pairs:

           expression
              (Required) Condition expression that evaluates to True or False.
              This uses a subset of Common Expression Language syntax.

              If the condition expression includes a comma, use a different
              delimiter to separate the key-value pairs. Specify the delimiter
              before listing the key-value pairs. For example, to specify a
              colon (:) as the delimiter, do the following:
              --condition=^:^title=TITLE:expression=EXPRESSION. For more
              information, see
              https://cloud.google.com/sdk/gcloud/reference/topic/escaping.

           title
              (Required) A short string describing the purpose of the
              expression.

           description
              (Optional) Additional description for the expression.

       --condition-from-file=PATH_TO_FILE
          Path to a local JSON or YAML file that defines the condition. To see
          available fields, see the help for --condition. Use a full or
          relative path to a local file containing the value of condition.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms ekm-config remove-iam-policy-binding

        $ gcloud beta kms ekm-config remove-iam-policy-binding
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud kms ekm-config remove-iam-policy-binding \
    --location='us-central1' \
    --member='user:PRINCIPAL_EMAIL' \
    --role='roles/cloudkms.ekmConnectionsAdmin' \
    --condition='expression=request.time < timestamp("2023-01-01T00:00:00Z"),title=expires_end_of_2022,description=Expires at midnight on 2022-12-31' \
    --project=PROJECT_ID

gcloud kms ekm-config remove-iam-policy-binding \
    --location='us-central1' \
    --member='user:PRINCIPAL_EMAIL' \
    --role='ROLE_ID' \
    --all \
    --project=PROJECT_ID
```

### gcloud kms ekm-config set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms ekm-config set-iam-policy - set the IAM policy for an EkmConfig

SYNOPSIS
    gcloud kms ekm-config set-iam-policy POLICY_FILE --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for the EkmConfig in a location as defined in a JSON or
    YAML file.

    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     POLICY_FILE
        JSON or YAML file with the IAM policy

REQUIRED FLAGS
     Location resource - The KMS location resource. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms ekm-config set-iam-policy

        $ gcloud beta kms ekm-config set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud kms ekm-config get-iam-policy \
    --location=us-central1 \
    --project=PROJECT_ID
```

### gcloud kms ekm-config update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms ekm-config update - update the EkmConfig

SYNOPSIS
    gcloud kms ekm-config update --location=LOCATION
        [--default-ekm-connection=DEFAULT_EKM_CONNECTION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud kms ekm-config update can be used to update the EkmConfig. Applies
    to all CryptoKeys and CryptoKeyVersions with a protection level of external
    vpc.

EXAMPLES
    The following command sets the default ekm-connection to laplace for its
    project foo and location us-east1:

        $ gcloud kms ekm-config update --location=us-east1 \
            --default-ekm-connection="projects/foo/locations/us-east1/ekmConnections/laplace" \
            --project=PROJECT_ID

    The following command removes the default-ekm-connection in us-east1 for
    the current project:

        $ gcloud kms ekm-config update --location=us-east1 \
            --default-ekm-connection="" \
            --project=PROJECT_ID

REQUIRED FLAGS
     Location resource - The KMS location resource. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

OPTIONAL FLAGS
     --default-ekm-connection=DEFAULT_EKM_CONNECTION
        The resource name of the EkmConnection to be used as the default
        EkmConnection for all external-vpc CryptoKeys in a project and
        location. Can be an empty string to remove the default EkmConnection.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms ekm-config update

        $ gcloud beta kms ekm-config update
```

### gcloud beta kms ekm-config add-iam-policy-binding

```text
NAME
    gcloud beta kms ekm-config add-iam-policy-binding - add IAM policy binding
        to an EkmConfig

SYNOPSIS
    gcloud beta kms ekm-config add-iam-policy-binding --location=LOCATION
        --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms ekm-config describe

```text
NAME
    gcloud beta kms ekm-config describe - describe the EkmConfig

SYNOPSIS
    gcloud beta kms ekm-config describe --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms ekm-config get-iam-policy

```text
NAME
    gcloud beta kms ekm-config get-iam-policy - get the IAM policy for an
        EkmConfig

SYNOPSIS
    gcloud beta kms ekm-config get-iam-policy --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms ekm-config remove-iam-policy-binding

```text
NAME
    gcloud beta kms ekm-config remove-iam-policy-binding - remove IAM policy
        binding from an EkmConfig

SYNOPSIS
    gcloud beta kms ekm-config remove-iam-policy-binding --location=LOCATION
        --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms ekm-config set-iam-policy

```text
NAME
    gcloud beta kms ekm-config set-iam-policy - set the IAM policy for an
        EkmConfig

SYNOPSIS
    gcloud beta kms ekm-config set-iam-policy POLICY_FILE --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms ekm-config update

```text
NAME
    gcloud beta kms ekm-config update - update the EkmConfig

SYNOPSIS
    gcloud beta kms ekm-config update --location=LOCATION
        [--default-ekm-connection=DEFAULT_EKM_CONNECTION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms ekm-config add-iam-policy-binding

```text
NAME
    gcloud alpha kms ekm-config add-iam-policy-binding - add IAM policy binding
        to an EkmConfig

SYNOPSIS
    gcloud alpha kms ekm-config add-iam-policy-binding --location=LOCATION
        --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms ekm-config describe

```text
NAME
    gcloud alpha kms ekm-config describe - describe the EkmConfig

SYNOPSIS
    gcloud alpha kms ekm-config describe --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms ekm-config get-iam-policy

```text
NAME
    gcloud alpha kms ekm-config get-iam-policy - get the IAM policy for an
        EkmConfig

SYNOPSIS
    gcloud alpha kms ekm-config get-iam-policy --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms ekm-config remove-iam-policy-binding

```text
NAME
    gcloud alpha kms ekm-config remove-iam-policy-binding - remove IAM policy
        binding from an EkmConfig

SYNOPSIS
    gcloud alpha kms ekm-config remove-iam-policy-binding --location=LOCATION
        --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms ekm-config set-iam-policy

```text
NAME
    gcloud alpha kms ekm-config set-iam-policy - set the IAM policy for an
        EkmConfig

SYNOPSIS
    gcloud alpha kms ekm-config set-iam-policy POLICY_FILE --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms ekm-config update

```text
NAME
    gcloud alpha kms ekm-config update - update the EkmConfig

SYNOPSIS
    gcloud alpha kms ekm-config update --location=LOCATION
        [--default-ekm-connection=DEFAULT_EKM_CONNECTION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud kms ekm-config add-iam-policy-binding` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud kms ekm-config add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud kms ekm-config add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud kms ekm-config add-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | A condition to include in the binding. |
| `gcloud kms ekm-config add-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud kms ekm-config describe` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud kms ekm-config get-iam-policy` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud kms ekm-config get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud kms ekm-config get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud kms ekm-config get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud kms ekm-config get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud kms ekm-config remove-iam-policy-binding` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud kms ekm-config remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud kms ekm-config remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud kms ekm-config remove-iam-policy-binding` | `--all` | OPTIONAL FLAGS | Remove all bindings with this role and principal, irrespective of any conditions. |
| `gcloud kms ekm-config remove-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | The condition of the binding that you want to remove. |
| `gcloud kms ekm-config remove-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud kms ekm-config set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | JSON or YAML file with the IAM policy |
| `gcloud kms ekm-config set-iam-policy` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud kms ekm-config update` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud kms ekm-config update` | `--default-ekm-connection=DEFAULT_EKM_CONNECTION` | OPTIONAL FLAGS | The resource name of the EkmConnection to be used as the default EkmConnection for all external-vpc CryptoKeys in a project and location. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Role ID: `gcloud help` writes `roles/editor` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `remove-iam-policy-binding` example with `--all` passes `laplace` as a positional argument, but the SYNOPSIS (`gcloud kms ekm-config remove-iam-policy-binding --location=LOCATION --member=PRINCIPAL --role=ROLE ...`) takes no positional arguments (gcloud 593.0.0: "unrecognized arguments: laplace"); the runnable form drops it.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the conditional binding examples grant `roles/editor`, but the `--condition` description on this page says that with a condition `--role cannot be a basic role` (`roles/editor`, `roles/owner`, `roles/viewer`), and gcloud 593.0.0 rejects the `add-iam-policy-binding` example ("Binding with a condition and a basic role is not allowed"); the runnable forms of `add-iam-policy-binding` and the matching `remove-iam-policy-binding` use `roles/cloudkms.ekmConnectionsAdmin` (Cloud KMS EkmConnections Admin, which includes `cloudkms.ekmConfigs.get`, `cloudkms.ekmConfigs.update` and the `cloudkms.ekmConnections.*` permissions; see `iam/cloudkms.md`).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/ekm-config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
