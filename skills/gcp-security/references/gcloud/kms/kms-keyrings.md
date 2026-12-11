---
source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/keyrings
---

# gcloud kms keyrings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud kms keyrings add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms keyrings add-iam-policy-binding - add IAM policy binding for a
        kms keyring

SYNOPSIS
    gcloud kms keyrings add-iam-policy-binding (KEYRING : --location=LOCATION)
        --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Adds a policy binding to the IAM policy of a kms keyring. A binding
    consists of at least one member, a role, and an optional condition.

EXAMPLES
    To add an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on the keyring fellowship with location global, run:

        $ gcloud kms keyrings add-iam-policy-binding fellowship \
            --location='global' --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID' \
            --project=PROJECT_ID

    To add an IAM policy binding which expires at the end of the year 2018 for
    the role of 'roles/cloudkms.signer' and the user 'PRINCIPAL_EMAIL' on
    the keyring fellowship and location global, run:

        $ gcloud kms keyrings add-iam-policy-binding fellowship \
            --location='global' --member='user:PRINCIPAL_EMAIL' \
            --role='roles/cloudkms.signer' \
            --condition='expression=request.time <
         timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Keyring resource - The keyring to add the IAM policy binding. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument keyring on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       KEYRING
          ID of the keyring or fully qualified identifier for the keyring.

          To set the keyring attribute:
          + provide the argument keyring on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the resource.

          To set the location attribute:
          + provide the argument keyring on the command line with a fully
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

API REFERENCE
    This command uses the cloudkms/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/kms/

NOTES
    These variants are also available:

        $ gcloud alpha kms keyrings add-iam-policy-binding

        $ gcloud beta kms keyrings add-iam-policy-binding
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud kms keyrings add-iam-policy-binding fellowship \
    --location='global' \
    --member='user:PRINCIPAL_EMAIL' \
    --role='roles/cloudkms.signer' \
    --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31' \
    --project=PROJECT_ID
```

### gcloud kms keyrings create

```text
NAME
    gcloud kms keyrings create - create a new keyring

SYNOPSIS
    gcloud kms keyrings create (KEYRING : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a new keyring within the given location.

POSITIONAL ARGUMENTS
     Keyring resource - The KMS keyring resource. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument keyring on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       KEYRING
          ID of the keyring or fully qualified identifier for the keyring.

          To set the keyring attribute:
          + provide the argument keyring on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Google Cloud location for the keyring.

          To set the location attribute:
          + provide the argument keyring on the command line with a fully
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

        $ gcloud alpha kms keyrings create

        $ gcloud beta kms keyrings create
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud kms keyrings create KEYRING_ID \
    --location=LOCATION \
    --project=PROJECT_ID
```

### gcloud kms keyrings delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms keyrings delete - delete a keyring

SYNOPSIS
    gcloud kms keyrings delete (KEYRING : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a keyring within the given location.

EXAMPLES
    The following command deletes the keyring fellowship within location
    us-east1:

        $ gcloud kms keyrings delete fellowship --location=us-east1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Keyring resource - The KMS keyring resource. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument keyring on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       KEYRING
          ID of the keyring or fully qualified identifier for the keyring.

          To set the keyring attribute:
          + provide the argument keyring on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Google Cloud location for the keyring.

          To set the location attribute:
          + provide the argument keyring on the command line with a fully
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

        $ gcloud alpha kms keyrings delete

        $ gcloud beta kms keyrings delete
```

### gcloud kms keyrings describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms keyrings describe - get metadata for a keyring

SYNOPSIS
    gcloud kms keyrings describe (KEYRING : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Returns metadata for the given keyring.

EXAMPLES
    The following command returns the metadata for the keyring towers in the
    location us-east1:

        $ gcloud kms keyrings describe towers --location=us-east1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Keyring resource - The KMS keyring resource. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument keyring on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       KEYRING
          ID of the keyring or fully qualified identifier for the keyring.

          To set the keyring attribute:
          + provide the argument keyring on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Google Cloud location for the keyring.

          To set the location attribute:
          + provide the argument keyring on the command line with a fully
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

        $ gcloud alpha kms keyrings describe

        $ gcloud beta kms keyrings describe
```

### gcloud kms keyrings get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms keyrings get-iam-policy - get the IAM policy for a keyring

SYNOPSIS
    gcloud kms keyrings get-iam-policy KEYRING [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gets the IAM policy for the given keyring.

    Returns an empty policy if the resource does not have a policy set.

EXAMPLES
    The following command gets the IAM policy for the keyring fellowship within
    the location us-central1:

        $ gcloud kms keyrings get-iam-policy fellowship \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     KEYRING
        Name of the key ring whose IAM policy to fetch.

FLAGS
     --location=LOCATION
        Location of the keyring.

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

        $ gcloud alpha kms keyrings get-iam-policy

        $ gcloud beta kms keyrings get-iam-policy
```

### gcloud kms keyrings list

```text
NAME
    gcloud kms keyrings list - list keyrings within a location

SYNOPSIS
    gcloud kms keyrings list --location=LOCATION [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists all keyrings within the given location.

EXAMPLES
    The following command lists a maximum of five keyrings in the location
    global:

        $ gcloud kms keyrings list --location=global --limit=5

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

        $ gcloud alpha kms keyrings list

        $ gcloud beta kms keyrings list
```

### gcloud kms keyrings remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and use placeholders for principals on real email domains; the other email addresses and domains on real email domains use the reserved `example.com` domain; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms keyrings remove-iam-policy-binding - remove IAM policy binding
        for a kms keyring

SYNOPSIS
    gcloud kms keyrings remove-iam-policy-binding
        (KEYRING : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Removes a policy binding from the IAM policy of a kms keyring. A binding
    consists of at least one member, a role, and an optional condition.

EXAMPLES
    To remove an IAM policy binding for the role of 'roles/cloudkms.signer' for
    the user 'PRINCIPAL_EMAIL' on the keyring fellowship with location
    global, run:

        $ gcloud kms keyrings remove-iam-policy-binding fellowship \
            --location='global' --member='user:PRINCIPAL_EMAIL' \
            --role='roles/cloudkms.signer' \
            --project=PROJECT_ID

    To remove an IAM policy binding with a condition of
    expression='request.time < timestamp("2019-01-01T00:00:00Z")',
    title='expires_end_of_2018', and description='Expires at midnight on
    2018-12-31' for the role of 'roles/cloudkms.signer' for the user
    'PRINCIPAL_EMAIL' on the keyring fellowship with location global, run:

        $ gcloud kms keyrings remove-iam-policy-binding fellowship \
            --location='global' --member='user:PRINCIPAL_EMAIL' \
            --role='roles/cloudkms.signer' \
            --condition='expression=request.time <
         timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31' \
            --project=PROJECT_ID

    To remove all IAM policy bindings regardless of the condition for the role
    of 'roles/cloudkms.signer' and for the user 'PRINCIPAL_EMAIL' on the
    keyring fellowship with location global, run:

        $ gcloud kms keyrings remove-iam-policy-binding fellowship \
            --location='global' --member='user:PRINCIPAL_EMAIL' \
            --role='roles/cloudkms.signer' --all \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Keyring resource - The keyring to remove the IAM policy binding. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument keyring on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       KEYRING
          ID of the keyring or fully qualified identifier for the keyring.

          To set the keyring attribute:
          + provide the argument keyring on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the resource.

          To set the location attribute:
          + provide the argument keyring on the command line with a fully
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

API REFERENCE
    This command uses the cloudkms/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/kms/

NOTES
    These variants are also available:

        $ gcloud alpha kms keyrings remove-iam-policy-binding

        $ gcloud beta kms keyrings remove-iam-policy-binding
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud kms keyrings remove-iam-policy-binding fellowship \
    --location='global' \
    --member='user:PRINCIPAL_EMAIL' \
    --role='roles/cloudkms.signer' \
    --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31' \
    --project=PROJECT_ID
```

### gcloud kms keyrings set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms keyrings set-iam-policy - set the IAM policy for a keyring

SYNOPSIS
    gcloud kms keyrings set-iam-policy KEYRING POLICY_FILE
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for the given keyring as defined in a JSON or YAML
    file.

    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     KEYRING
        Name of the key ring whose IAM policy to update.

     POLICY_FILE
        JSON or YAML file with the IAM policy

FLAGS
     --location=LOCATION
        Location of the keyring.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms keyrings set-iam-policy

        $ gcloud beta kms keyrings set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud kms keyrings get-iam-policy fellowship \
    --location=global \
    --project=PROJECT_ID
```

### gcloud beta kms keyrings add-iam-policy-binding

```text
NAME
    gcloud beta kms keyrings add-iam-policy-binding - add IAM policy binding
        for a kms keyring

SYNOPSIS
    gcloud beta kms keyrings add-iam-policy-binding
        (KEYRING : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms keyrings create

```text
NAME
    gcloud beta kms keyrings create - create a new keyring

SYNOPSIS
    gcloud beta kms keyrings create (KEYRING : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms keyrings delete

```text
NAME
    gcloud beta kms keyrings delete - delete a keyring

SYNOPSIS
    gcloud beta kms keyrings delete (KEYRING : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms keyrings describe

```text
NAME
    gcloud beta kms keyrings describe - get metadata for a keyring

SYNOPSIS
    gcloud beta kms keyrings describe (KEYRING : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms keyrings get-iam-policy

```text
NAME
    gcloud beta kms keyrings get-iam-policy - get the IAM policy for a keyring

SYNOPSIS
    gcloud beta kms keyrings get-iam-policy KEYRING [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms keyrings list

```text
NAME
    gcloud beta kms keyrings list - list keyrings within a location

SYNOPSIS
    gcloud beta kms keyrings list --location=LOCATION [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms keyrings remove-iam-policy-binding

```text
NAME
    gcloud beta kms keyrings remove-iam-policy-binding - remove IAM policy
        binding for a kms keyring

SYNOPSIS
    gcloud beta kms keyrings remove-iam-policy-binding
        (KEYRING : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta kms keyrings set-iam-policy

```text
NAME
    gcloud beta kms keyrings set-iam-policy - set the IAM policy for a keyring

SYNOPSIS
    gcloud beta kms keyrings set-iam-policy KEYRING POLICY_FILE
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keyrings add-iam-policy-binding

```text
NAME
    gcloud alpha kms keyrings add-iam-policy-binding - add IAM policy binding
        for a kms keyring

SYNOPSIS
    gcloud alpha kms keyrings add-iam-policy-binding
        (KEYRING : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keyrings config export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha kms keyrings config export - export the configuration for a
        Cloud KMS key ring

SYNOPSIS
    gcloud alpha kms keyrings config export
        ([KEYRING : --location=LOCATION] --all) [--path=PATH; default="-"]
        [--resource-format=RESOURCE_FORMAT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a key ring, run:

        $ gcloud alpha kms keyrings config export my-key-ring \
            --project=PROJECT_ID \
            --location=LOCATION

    To export the configuration for a key ring to a file, run:

        $ gcloud alpha kms keyrings config export my-key-ring \
            --path=/path/to/dir/ \
            --project=PROJECT_ID \
            --location=LOCATION

    To export the configuration for a key ring in Terraform HCL format, run:

        $ gcloud alpha kms keyrings config export my-key-ring \
            --resource-format=terraform \
            --project=PROJECT_ID \
            --location=LOCATION

    To export the configurations for all key rings within a project, run:

        $ gcloud alpha kms keyrings config export --all \
            --project=PROJECT_ID
```

### gcloud alpha kms keyrings create

```text
NAME
    gcloud alpha kms keyrings create - create a new keyring

SYNOPSIS
    gcloud alpha kms keyrings create (KEYRING : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keyrings delete

```text
NAME
    gcloud alpha kms keyrings delete - delete a keyring

SYNOPSIS
    gcloud alpha kms keyrings delete (KEYRING : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keyrings describe

```text
NAME
    gcloud alpha kms keyrings describe - get metadata for a keyring

SYNOPSIS
    gcloud alpha kms keyrings describe (KEYRING : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keyrings get-iam-policy

```text
NAME
    gcloud alpha kms keyrings get-iam-policy - get the IAM policy for a keyring

SYNOPSIS
    gcloud alpha kms keyrings get-iam-policy KEYRING [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keyrings list

```text
NAME
    gcloud alpha kms keyrings list - list keyrings within a location

SYNOPSIS
    gcloud alpha kms keyrings list --location=LOCATION [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keyrings remove-iam-policy-binding

```text
NAME
    gcloud alpha kms keyrings remove-iam-policy-binding - remove IAM policy
        binding for a kms keyring

SYNOPSIS
    gcloud alpha kms keyrings remove-iam-policy-binding
        (KEYRING : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keyrings set-iam-policy

```text
NAME
    gcloud alpha kms keyrings set-iam-policy - set the IAM policy for a keyring

SYNOPSIS
    gcloud alpha kms keyrings set-iam-policy KEYRING POLICY_FILE
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud kms keyrings add-iam-policy-binding` | `KEYRING` | POSITIONAL ARGUMENTS | ID of the keyring or fully qualified identifier for the keyring. |
| `gcloud kms keyrings add-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the resource. |
| `gcloud kms keyrings add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud kms keyrings add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud kms keyrings add-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | A condition to include in the binding. |
| `gcloud kms keyrings add-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud kms keyrings create` | `KEYRING` | POSITIONAL ARGUMENTS | ID of the keyring or fully qualified identifier for the keyring. |
| `gcloud kms keyrings create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Google Cloud location for the keyring. |
| `gcloud kms keyrings delete` | `KEYRING` | POSITIONAL ARGUMENTS | ID of the keyring or fully qualified identifier for the keyring. |
| `gcloud kms keyrings delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Google Cloud location for the keyring. |
| `gcloud kms keyrings describe` | `KEYRING` | POSITIONAL ARGUMENTS | ID of the keyring or fully qualified identifier for the keyring. |
| `gcloud kms keyrings describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Google Cloud location for the keyring. |
| `gcloud kms keyrings get-iam-policy` | `KEYRING` | POSITIONAL ARGUMENTS | Name of the key ring whose IAM policy to fetch. |
| `gcloud kms keyrings get-iam-policy` | `--location=LOCATION` | FLAGS | Location of the keyring. |
| `gcloud kms keyrings get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud kms keyrings get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud kms keyrings get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud kms keyrings get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud kms keyrings list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud kms keyrings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud kms keyrings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud kms keyrings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud kms keyrings list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud kms keyrings list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud kms keyrings remove-iam-policy-binding` | `KEYRING` | POSITIONAL ARGUMENTS | ID of the keyring or fully qualified identifier for the keyring. |
| `gcloud kms keyrings remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the resource. |
| `gcloud kms keyrings remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud kms keyrings remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud kms keyrings remove-iam-policy-binding` | `--all` | OPTIONAL FLAGS | Remove all bindings with this role and principal, irrespective of any conditions. |
| `gcloud kms keyrings remove-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | The condition of the binding that you want to remove. |
| `gcloud kms keyrings remove-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud kms keyrings set-iam-policy` | `KEYRING` | POSITIONAL ARGUMENTS | Name of the key ring whose IAM policy to update. |
| `gcloud kms keyrings set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | JSON or YAML file with the IAM policy |
| `gcloud kms keyrings set-iam-policy` | `--location=LOCATION` | FLAGS | Location of the keyring. |
| `gcloud alpha kms keyrings config export` | `KEYRING` | POSITIONAL ARGUMENTS | ID of the keyring or fully qualified identifier for the keyring. |
| `gcloud alpha kms keyrings config export` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the resource. |
| `gcloud alpha kms keyrings config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha kms keyrings config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha kms keyrings config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud kms keyrings create` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud kms keyrings create`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Role ID: `gcloud help` writes `roles/editor` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/keyrings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
