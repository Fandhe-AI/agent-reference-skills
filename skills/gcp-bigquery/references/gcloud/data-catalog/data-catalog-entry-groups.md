---
source: https://docs.cloud.google.com/sdk/gcloud/reference/data-catalog/entry-groups
---

# gcloud data-catalog entry-groups

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud data-catalog entry-groups add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud data-catalog entry-groups add-iam-policy-binding - add an IAM policy
        binding to a Data Catalog entry group

SYNOPSIS
    gcloud data-catalog entry-groups add-iam-policy-binding
        (ENTRY_GROUP : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) This command is deprecated. Please use gcloud dataplex
    entry-groups instead.

    Add an IAM policy binding to a Data Catalog entry group.

EXAMPLES
    To add an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' with entry group 'group1' and location 'us-central1',
    run:

        $ gcloud data-catalog entry-groups add-iam-policy-binding group1 \
            --location='us-central1' --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Entry group resource - Entry group for which to add an IAM policy binding.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument entry_group on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENTRY_GROUP
          ID of the entry group or fully qualified identifier for the entry
          group.

          To set the entry_group attribute:
          + provide the argument entry_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the entry group.

          To set the location attribute:
          + provide the argument entry_group on the command line with a fully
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

API REFERENCE
    This command uses the datacatalog/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/data-catalog/docs/

NOTES
    These variants are also available:

        $ gcloud alpha data-catalog entry-groups add-iam-policy-binding

        $ gcloud beta data-catalog entry-groups add-iam-policy-binding
```

### gcloud data-catalog entry-groups create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud data-catalog entry-groups create - create a Data Catalog entry group

SYNOPSIS
    gcloud data-catalog entry-groups create (ENTRY_GROUP : --location=LOCATION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) This command is deprecated. Please use gcloud dataplex
    entry-groups instead.

    Create a Data Catalog entry group.

EXAMPLES
    To create an entry group for some data, run:

        $ gcloud data-catalog entry-groups create group1 \
            --location=us-central1 \
            --display-name="analytics data - jan 2011" \
            --description="Entries related to January 2011 analytics data." \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Entry group resource - Entry group to create. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument entry_group on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENTRY_GROUP
          ID of the entry group or fully qualified identifier for the entry
          group.

          To set the entry_group attribute:
          + provide the argument entry_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the entry group.

          To set the location attribute:
          + provide the argument entry_group on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --description=DESCRIPTION
        Description of the entry group.

     --display-name=DISPLAY_NAME
        Human-readable name of the entry group.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datacatalog/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/data-catalog/docs/

NOTES
    These variants are also available:

        $ gcloud alpha data-catalog entry-groups create

        $ gcloud beta data-catalog entry-groups create
```

### gcloud data-catalog entry-groups delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud data-catalog entry-groups delete - delete a Data Catalog entry group

SYNOPSIS
    gcloud data-catalog entry-groups delete (ENTRY_GROUP : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) This command is deprecated. Please use gcloud dataplex
    entry-groups instead.

    Delete a Data Catalog entry group.

EXAMPLES
    To delete an entry group for some data, run:

        $ gcloud data-catalog entry-groups delete group1 \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Entry group resource - Entry group to delete. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument entry_group on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENTRY_GROUP
          ID of the entry group or fully qualified identifier for the entry
          group.

          To set the entry_group attribute:
          + provide the argument entry_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the entry group.

          To set the location attribute:
          + provide the argument entry_group on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datacatalog/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/data-catalog/docs/

NOTES
    These variants are also available:

        $ gcloud alpha data-catalog entry-groups delete

        $ gcloud beta data-catalog entry-groups delete
```

### gcloud data-catalog entry-groups describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud data-catalog entry-groups describe - describe a Data Catalog entry
        group

SYNOPSIS
    gcloud data-catalog entry-groups describe
        (ENTRY_GROUP : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) This command is deprecated. Please use gcloud dataplex
    entry-groups instead.

    Describe a Data Catalog entry group.

EXAMPLES
    To describe an entry group for some data, run:

        $ gcloud data-catalog entry-groups describe group1 \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Entry group resource - Entry group to describe. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument entry_group on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENTRY_GROUP
          ID of the entry group or fully qualified identifier for the entry
          group.

          To set the entry_group attribute:
          + provide the argument entry_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the entry group.

          To set the location attribute:
          + provide the argument entry_group on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datacatalog/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/data-catalog/docs/

NOTES
    These variants are also available:

        $ gcloud alpha data-catalog entry-groups describe

        $ gcloud beta data-catalog entry-groups describe
```

### gcloud data-catalog entry-groups get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud data-catalog entry-groups get-iam-policy - get the IAM policy for a
        Data Catalog entry group

SYNOPSIS
    gcloud data-catalog entry-groups get-iam-policy
        (ENTRY_GROUP : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) This command is deprecated. Please use gcloud dataplex
    entry-groups instead.

    gcloud data-catalog entry-groups get-iam-policy displays the IAM policy
    associated with a Data Catalog entry group. If formatted as JSON, the
    output can be edited and used as a policy file for set-iam-policy. The
    output includes an "etag" field identifying the version emitted and
    allowing detection of concurrent policy updates; see $ gcloud data-catalog
    entry-groups set-iam-policy for additional details.

EXAMPLES
    To print the IAM policy for entry group 'group1' in 'us-central1', run:

        $ gcloud data-catalog entry-groups get-iam-policy \
            --location=us-central1 group1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Entry group resource - Entry group for which to display the IAM policy.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument entry_group on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENTRY_GROUP
          ID of the entry group or fully qualified identifier for the entry
          group.

          To set the entry_group attribute:
          + provide the argument entry_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the entry group.

          To set the location attribute:
          + provide the argument entry_group on the command line with a fully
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

API REFERENCE
    This command uses the datacatalog/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/data-catalog/docs/

NOTES
    These variants are also available:

        $ gcloud alpha data-catalog entry-groups get-iam-policy

        $ gcloud beta data-catalog entry-groups get-iam-policy
```

### gcloud data-catalog entry-groups list

```text
NAME
    gcloud data-catalog entry-groups list - list all entry groups in a Data
        Catalog location

SYNOPSIS
    gcloud data-catalog entry-groups list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) This command is deprecated. Please use gcloud dataplex
    entry-groups instead.

    List all entries in a Data Catalog location.

EXAMPLES
    To list all entry groups in us-central1, run:

        $ gcloud data-catalog entry-groups list --location=us-central1

REQUIRED FLAGS
     Location resource - The location to list entry groups from. This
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
    This command uses the datacatalog/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/data-catalog/docs/

NOTES
    These variants are also available:

        $ gcloud alpha data-catalog entry-groups list

        $ gcloud beta data-catalog entry-groups list
```

### gcloud data-catalog entry-groups remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud data-catalog entry-groups remove-iam-policy-binding - remove an IAM
        policy binding from a Data Catalog entry group

SYNOPSIS
    gcloud data-catalog entry-groups remove-iam-policy-binding
        (ENTRY_GROUP : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) This command is deprecated. Please use gcloud dataplex
    entry-groups instead.

    Remove an IAM policy binding from a Data Catalog entry group.

EXAMPLES
    To remove an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on entry group 'group1' with location 'us-central1',
    run:

        $ gcloud data-catalog entry-groups remove-iam-policy-binding \
            --location=us-central1 group1 \
            --member='user:PRINCIPAL_EMAIL' --role='ROLE_ID' \
            --project=PROJECT_ID

    To remove an IAM policy binding for the role of 'ROLE_ID' from all
    authenticated users on entry group 'group1' with location 'us-central1',
    run:

        $ gcloud data-catalog entry-groups remove-iam-policy-binding \
            --location=us-central1 group1 --member='allAuthenticatedUsers' \
            --role='ROLE_ID' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Entry group resource - Entry group from which to remove the IAM policy
     binding. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument entry_group on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENTRY_GROUP
          ID of the entry group or fully qualified identifier for the entry
          group.

          To set the entry_group attribute:
          + provide the argument entry_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the entry group.

          To set the location attribute:
          + provide the argument entry_group on the command line with a fully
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

API REFERENCE
    This command uses the datacatalog/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/data-catalog/docs/

NOTES
    These variants are also available:

        $ gcloud alpha data-catalog entry-groups remove-iam-policy-binding

        $ gcloud beta data-catalog entry-groups remove-iam-policy-binding
```

### gcloud data-catalog entry-groups set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud data-catalog entry-groups set-iam-policy - set the IAM policy for a
        Data Catalog entry group

SYNOPSIS
    gcloud data-catalog entry-groups set-iam-policy
        (ENTRY_GROUP : --location=LOCATION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) This command is deprecated. Please use gcloud dataplex
    entry-groups instead.

    Set the IAM policy for the given Data Catalog entry group as defined in a
    JSON or YAML file.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Entry group resource - Entry group for which to set the IAM policy. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument entry_group on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENTRY_GROUP
          ID of the entry group or fully qualified identifier for the entry
          group.

          To set the entry_group attribute:
          + provide the argument entry_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the entry group.

          To set the location attribute:
          + provide the argument entry_group on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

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
    This command uses the datacatalog/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/data-catalog/docs/

NOTES
    These variants are also available:

        $ gcloud alpha data-catalog entry-groups set-iam-policy

        $ gcloud beta data-catalog entry-groups set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud data-catalog entry-groups get-iam-policy group1 \
    --location=us-central1 \
    --project=PROJECT_ID
```

### gcloud data-catalog entry-groups update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud data-catalog entry-groups update - update a Data Catalog entry group

SYNOPSIS
    gcloud data-catalog entry-groups update (ENTRY_GROUP : --location=LOCATION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) This command is deprecated. Please use gcloud dataplex
    entry-groups instead.

    Update a Data Catalog entry group.

EXAMPLES
    To update the description of entry group 'group1' , run:

        $ gcloud data-catalog entry-groups update group1 \
            --location=us-central1 --description="new description" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Entry group resource - Entry group to update. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument entry_group on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENTRY_GROUP
          ID of the entry group or fully qualified identifier for the entry
          group.

          To set the entry_group attribute:
          + provide the argument entry_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the entry group.

          To set the location attribute:
          + provide the argument entry_group on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --description=DESCRIPTION
        Description of the entry group.

     --display-name=DISPLAY_NAME
        Human-readable name of the entry group.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the datacatalog/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/data-catalog/docs/

NOTES
    These variants are also available:

        $ gcloud alpha data-catalog entry-groups update

        $ gcloud beta data-catalog entry-groups update
```

### gcloud beta data-catalog entry-groups add-iam-policy-binding

```text
NAME
    gcloud beta data-catalog entry-groups add-iam-policy-binding - add an IAM
        policy binding to a Data Catalog entry group

SYNOPSIS
    gcloud beta data-catalog entry-groups add-iam-policy-binding
        (ENTRY_GROUP : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta data-catalog entry-groups create

```text
NAME
    gcloud beta data-catalog entry-groups create - create a Data Catalog entry
        group

SYNOPSIS
    gcloud beta data-catalog entry-groups create
        (ENTRY_GROUP : --location=LOCATION) [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta data-catalog entry-groups delete

```text
NAME
    gcloud beta data-catalog entry-groups delete - delete a Data Catalog entry
        group

SYNOPSIS
    gcloud beta data-catalog entry-groups delete
        (ENTRY_GROUP : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta data-catalog entry-groups describe

```text
NAME
    gcloud beta data-catalog entry-groups describe - describe a Data Catalog
        entry group

SYNOPSIS
    gcloud beta data-catalog entry-groups describe
        (ENTRY_GROUP : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta data-catalog entry-groups get-iam-policy

```text
NAME
    gcloud beta data-catalog entry-groups get-iam-policy - get the IAM policy
        for a Data Catalog entry group

SYNOPSIS
    gcloud beta data-catalog entry-groups get-iam-policy
        (ENTRY_GROUP : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta data-catalog entry-groups list

```text
NAME
    gcloud beta data-catalog entry-groups list - list all entry groups in a
        Data Catalog location

SYNOPSIS
    gcloud beta data-catalog entry-groups list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta data-catalog entry-groups remove-iam-policy-binding

```text
NAME
    gcloud beta data-catalog entry-groups remove-iam-policy-binding - remove an
        IAM policy binding from a Data Catalog entry group

SYNOPSIS
    gcloud beta data-catalog entry-groups remove-iam-policy-binding
        (ENTRY_GROUP : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta data-catalog entry-groups set-iam-policy

```text
NAME
    gcloud beta data-catalog entry-groups set-iam-policy - set the IAM policy
        for a Data Catalog entry group

SYNOPSIS
    gcloud beta data-catalog entry-groups set-iam-policy
        (ENTRY_GROUP : --location=LOCATION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta data-catalog entry-groups update

```text
NAME
    gcloud beta data-catalog entry-groups update - update a Data Catalog entry
        group

SYNOPSIS
    gcloud beta data-catalog entry-groups update
        (ENTRY_GROUP : --location=LOCATION) [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha data-catalog entry-groups add-iam-policy-binding

```text
NAME
    gcloud alpha data-catalog entry-groups add-iam-policy-binding - add an IAM
        policy binding to a Data Catalog entry group

SYNOPSIS
    gcloud alpha data-catalog entry-groups add-iam-policy-binding
        (ENTRY_GROUP : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha data-catalog entry-groups create

```text
NAME
    gcloud alpha data-catalog entry-groups create - create a Data Catalog entry
        group

SYNOPSIS
    gcloud alpha data-catalog entry-groups create
        (ENTRY_GROUP : --location=LOCATION) [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha data-catalog entry-groups delete

```text
NAME
    gcloud alpha data-catalog entry-groups delete - delete a Data Catalog entry
        group

SYNOPSIS
    gcloud alpha data-catalog entry-groups delete
        (ENTRY_GROUP : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha data-catalog entry-groups describe

```text
NAME
    gcloud alpha data-catalog entry-groups describe - describe a Data Catalog
        entry group

SYNOPSIS
    gcloud alpha data-catalog entry-groups describe
        (ENTRY_GROUP : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha data-catalog entry-groups get-iam-policy

```text
NAME
    gcloud alpha data-catalog entry-groups get-iam-policy - get the IAM policy
        for a Data Catalog entry group

SYNOPSIS
    gcloud alpha data-catalog entry-groups get-iam-policy
        (ENTRY_GROUP : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha data-catalog entry-groups list

```text
NAME
    gcloud alpha data-catalog entry-groups list - list all entry groups in a
        Data Catalog location

SYNOPSIS
    gcloud alpha data-catalog entry-groups list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha data-catalog entry-groups remove-iam-policy-binding

```text
NAME
    gcloud alpha data-catalog entry-groups remove-iam-policy-binding - remove
        an IAM policy binding from a Data Catalog entry group

SYNOPSIS
    gcloud alpha data-catalog entry-groups remove-iam-policy-binding
        (ENTRY_GROUP : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha data-catalog entry-groups set-iam-policy

```text
NAME
    gcloud alpha data-catalog entry-groups set-iam-policy - set the IAM policy
        for a Data Catalog entry group

SYNOPSIS
    gcloud alpha data-catalog entry-groups set-iam-policy
        (ENTRY_GROUP : --location=LOCATION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha data-catalog entry-groups update

```text
NAME
    gcloud alpha data-catalog entry-groups update - update a Data Catalog entry
        group

SYNOPSIS
    gcloud alpha data-catalog entry-groups update
        (ENTRY_GROUP : --location=LOCATION) [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud data-catalog entry-groups add-iam-policy-binding` | `ENTRY_GROUP` | POSITIONAL ARGUMENTS | ID of the entry group or fully qualified identifier for the entry group. |
| `gcloud data-catalog entry-groups add-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the entry group. |
| `gcloud data-catalog entry-groups add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud data-catalog entry-groups add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud data-catalog entry-groups create` | `ENTRY_GROUP` | POSITIONAL ARGUMENTS | ID of the entry group or fully qualified identifier for the entry group. |
| `gcloud data-catalog entry-groups create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the entry group. |
| `gcloud data-catalog entry-groups create` | `--description=DESCRIPTION` | FLAGS | Description of the entry group. |
| `gcloud data-catalog entry-groups create` | `--display-name=DISPLAY_NAME` | FLAGS | Human-readable name of the entry group. |
| `gcloud data-catalog entry-groups delete` | `ENTRY_GROUP` | POSITIONAL ARGUMENTS | ID of the entry group or fully qualified identifier for the entry group. |
| `gcloud data-catalog entry-groups delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the entry group. |
| `gcloud data-catalog entry-groups describe` | `ENTRY_GROUP` | POSITIONAL ARGUMENTS | ID of the entry group or fully qualified identifier for the entry group. |
| `gcloud data-catalog entry-groups describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the entry group. |
| `gcloud data-catalog entry-groups get-iam-policy` | `ENTRY_GROUP` | POSITIONAL ARGUMENTS | ID of the entry group or fully qualified identifier for the entry group. |
| `gcloud data-catalog entry-groups get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the entry group. |
| `gcloud data-catalog entry-groups get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud data-catalog entry-groups get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud data-catalog entry-groups get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud data-catalog entry-groups get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud data-catalog entry-groups list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud data-catalog entry-groups list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud data-catalog entry-groups list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud data-catalog entry-groups list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud data-catalog entry-groups list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud data-catalog entry-groups list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud data-catalog entry-groups remove-iam-policy-binding` | `ENTRY_GROUP` | POSITIONAL ARGUMENTS | ID of the entry group or fully qualified identifier for the entry group. |
| `gcloud data-catalog entry-groups remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the entry group. |
| `gcloud data-catalog entry-groups remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud data-catalog entry-groups remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud data-catalog entry-groups set-iam-policy` | `ENTRY_GROUP` | POSITIONAL ARGUMENTS | ID of the entry group or fully qualified identifier for the entry group. |
| `gcloud data-catalog entry-groups set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the entry group. |
| `gcloud data-catalog entry-groups set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud data-catalog entry-groups update` | `ENTRY_GROUP` | POSITIONAL ARGUMENTS | ID of the entry group or fully qualified identifier for the entry group. |
| `gcloud data-catalog entry-groups update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the entry group. |
| `gcloud data-catalog entry-groups update` | `--description=DESCRIPTION` | FLAGS | Description of the entry group. |
| `gcloud data-catalog entry-groups update` | `--display-name=DISPLAY_NAME` | FLAGS | Human-readable name of the entry group. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Role ID: `gcloud help` writes `roles/editor` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud data-catalog entry-groups add-iam-policy-binding`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud data-catalog entry-groups create`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud data-catalog entry-groups delete`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud data-catalog entry-groups describe`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud data-catalog entry-groups get-iam-policy`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud data-catalog entry-groups list`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud data-catalog entry-groups remove-iam-policy-binding`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud data-catalog entry-groups set-iam-policy`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud data-catalog entry-groups update`: "This command is deprecated. Please use gcloud dataplex entry-groups instead.".
- Deprecated: the Data Catalog deprecations page lists Data Catalog with deprecated date "February 3, 2025" and shutdown date "June 1, 2026", and says "This deprecation applies to Data Catalog metadata search and cataloging features (such as custom entries, entry groups, and tag templates). The Policy Tag Manager service (taxonomies and policy tags), which is used for column-level access control and dynamic data masking in BigQuery, isn't deprecated and continues to be served under the `datacatalog.googleapis.com` API endpoint. The `datacatalog.googleapis.com` API must remain enabled for projects that use BigQuery policy tags."; for metadata search and cataloging it points to Knowledge Catalog (https://docs.cloud.google.com/dataplex/docs/transition-to-dataplex-catalog) (https://docs.cloud.google.com/data-catalog/docs/deprecations, retrieved 2026-11-19). The commands on this page belong to the deprecated metadata search and cataloging features; they are still in the gcloud 593.0.0 help.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Deprecated alpha / beta commands (the 593.0.0 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud beta data-catalog entry-groups add-iam-policy-binding`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud beta data-catalog entry-groups create`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud beta data-catalog entry-groups delete`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud beta data-catalog entry-groups describe`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud beta data-catalog entry-groups get-iam-policy`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud beta data-catalog entry-groups list`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud beta data-catalog entry-groups remove-iam-policy-binding`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud beta data-catalog entry-groups set-iam-policy`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud beta data-catalog entry-groups update`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud alpha data-catalog entry-groups add-iam-policy-binding`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud alpha data-catalog entry-groups create`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud alpha data-catalog entry-groups delete`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud alpha data-catalog entry-groups describe`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud alpha data-catalog entry-groups get-iam-policy`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud alpha data-catalog entry-groups list`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud alpha data-catalog entry-groups remove-iam-policy-binding`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud alpha data-catalog entry-groups set-iam-policy`: "This command is deprecated. Please use gcloud dataplex entry-groups instead."; `gcloud alpha data-catalog entry-groups update`: "This command is deprecated. Please use gcloud dataplex entry-groups instead.". Do not start new work with them; use the command that the quote names, where it names one.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/data-catalog/entry-groups (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
