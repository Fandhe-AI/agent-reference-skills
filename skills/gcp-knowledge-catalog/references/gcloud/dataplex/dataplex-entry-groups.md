---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/entry-groups
---

# gcloud dataplex entry-groups

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataplex entry-groups add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples use placeholders for principals on real email domains; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex entry-groups add-iam-policy-binding - add IAM policy
        binding to a Dataplex Entry Group

SYNOPSIS
    gcloud dataplex entry-groups add-iam-policy-binding
        (ENTRY_GROUP : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add IAM policy binding to a Dataplex Entry Group.

EXAMPLES
    To add an IAM policy binding for the role of roles/dataplex.viewer for the
    user test-user@example.com to Entry Group test-entry-group in project
    test-project and in location us-central1, run:

        $ gcloud dataplex entry-groups add-iam-policy-binding \
            test-entry-group --project=test-project --location=us-central1 \
            --role=roles/dataplex.viewer --member=user:PRINCIPAL_EMAIL

    See https://cloud.google.com/dataplex/docs/iam-roles for details of policy
    role and member types.

POSITIONAL ARGUMENTS
     Entry group resource - Arguments and flags that define the Dataplex entry
     group you want to add IAM policy binding to. The arguments in this group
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

          To set the entry-group attribute:
          + provide the argument entry_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataplex resource.

          To set the location attribute:
          + provide the argument entry_group on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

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
    This variant is also available:

        $ gcloud alpha dataplex entry-groups add-iam-policy-binding
```

### gcloud dataplex entry-groups create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex entry-groups create - create a Dataplex Entry Group

SYNOPSIS
    gcloud dataplex entry-groups create (ENTRY_GROUP : --location=LOCATION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--labels=[KEY=VALUE,...]] [--async | --validate-only]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Entry Group acts as a logical container used to organize Entries.

EXAMPLES
    To create Entry Group test-entry-group in project test-dataplex at location
    us-central1, with description test description and displayName test display
    name, run:

        $ gcloud dataplex entry-groups create test-entry-group \
            --location=us-central1 --project=PROJECT_ID \
            --description='test description' \
            --display-name='test display name'

POSITIONAL ARGUMENTS
     Entry group resource - Arguments and flags that define the Dataplex entry
     group you want to create. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument entry_group on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENTRY_GROUP
          ID of the entry group or fully qualified identifier for the entry
          group.

          To set the entry-group attribute:
          + provide the argument entry_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataplex resource.

          To set the location attribute:
          + provide the argument entry_group on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

FLAGS
     --description=DESCRIPTION
        Description of the Entry Group.

     --display-name=DISPLAY_NAME
        Display name of the Entry Group.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --async
          Return immediately, without waiting for the operation in progress to
          complete.

       --validate-only
          Validate the create action, but don't actually perform it.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataplex entry-groups create
```

### gcloud dataplex entry-groups delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex entry-groups delete - delete a Dataplex Entry Group

SYNOPSIS
    gcloud dataplex entry-groups delete (ENTRY_GROUP : --location=LOCATION)
        [--async] [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Dataplex Entry Group.

EXAMPLES
    To delete Entry Group test-entry-group in project PROJECT_ID and in
    location us-central1, run:

        $ gcloud dataplex entry-groups delete test-entry-group \
          --location=us-central1 --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Entry group resource - Arguments and flags that define the Dataplex Entry
     Group you want to delete. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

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
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument entry_group on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --etag=ETAG
        etag for the Entry Group you want to delete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex entry-groups delete
```

### gcloud dataplex entry-groups describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex entry-groups describe - describe a Dataplex Entry Group

SYNOPSIS
    gcloud dataplex entry-groups describe (ENTRY_GROUP : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Displays all details of an Entry Group given a valid Entry Group ID.

EXAMPLES
    To describe a Dataplex Entry Group test-entry-group in location us-central1
    and in project PROJECT_ID, run:

        $ gcloud dataplex entry-groups describe test-entry-group \
           --location=us-central1 --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Entry group resource - Arguments and flags that define the Dataplex Entry
     Group you want to retrieve. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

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
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument entry_group on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex entry-groups describe
```

### gcloud dataplex entry-groups get-iam-policy

Adapted (not in the official docs): in this help text, the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex entry-groups get-iam-policy - retrieve a Dataplex Entry
        Group IAM policy

SYNOPSIS
    gcloud dataplex entry-groups get-iam-policy
        (ENTRY_GROUP : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Displays the IAM policy associated with a Dataplex Entry Group resource. If
    formatted as JSON, the output can be edited and used as a policy file for
    set-iam-policy. The output includes an "etag" field identifying the version
    emitted and allowing detection of concurrent policy updates.

EXAMPLES
    To get the IAM policy of a Dataplex Entry Group test-entry-group in project
    PROJECT_ID under location us-central1, run:

        $ gcloud dataplex entry-groups get-iam-policy test-entry-group \
            --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     Entry group resource - Arguments and flags that define the Dataplex Entry
     Group IAM policy you want to retrieve. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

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
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument entry_group on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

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
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex entry-groups get-iam-policy
```

### gcloud dataplex entry-groups list

```text
NAME
    gcloud dataplex entry-groups list - list Dataplex Entry Groups

SYNOPSIS
    gcloud dataplex entry-groups list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Dataplex Entry Groups based on project and location.

    gcloud dataplex entry-groups list --project={project_id}
    --location={location}

EXAMPLES
    To list Entry Groups in project test-dataplex at location us-central1

        $ gcloud dataplex entry-groups list --location=us-central1 \
          --project=test-dataplex

FLAGS
     Location resource - Location to list Entry Groups in. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property dataplex/location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property dataplex/location.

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
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex entry-groups list
```

### gcloud dataplex entry-groups remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples use placeholders for principals on real email domains; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex entry-groups remove-iam-policy-binding - remove IAM policy
        binding from a Dataplex Entry Group

SYNOPSIS
    gcloud dataplex entry-groups remove-iam-policy-binding
        (ENTRY_GROUP : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove IAM policy binding from a Dataplex Entry Group.

EXAMPLES
    To remove an IAM policy binding for the role roles/dataplex.viewer for the
    user PRINCIPAL_EMAIL from an entry group test-entry-group in project
    test-project and in location us-central1, run:

        $ gcloud dataplex entry-groups remove-iam-policy-binding \
            test-entry-group --project=test-project --location=us-central1 \
            --role=roles/dataplex.viewer --member=user:PRINCIPAL_EMAIL

    See https://cloud.google.com/dataplex/docs/iam-roles for details of policy
    role and member types.

POSITIONAL ARGUMENTS
     Entry group resource - Arguments and flags that define the Dataplex entry
     group you want to remove IAM policy binding from The arguments in this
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

          To set the entry-group attribute:
          + provide the argument entry_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataplex resource.

          To set the location attribute:
          + provide the argument entry_group on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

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
    This variant is also available:

        $ gcloud alpha dataplex entry-groups remove-iam-policy-binding
```

### gcloud dataplex entry-groups set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex entry-groups set-iam-policy - set an IAM policy binding for
        a Dataplex Entry Group as defined in a JSON or YAML file

SYNOPSIS
    gcloud dataplex entry-groups set-iam-policy
        (ENTRY_GROUP : --location=LOCATION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

EXAMPLES
        where policy.json is the relative path to the JSON file.

POSITIONAL ARGUMENTS
     Entry group resource - Arguments and flags that define the Dataplex entry
     group you want to set IAM policy to. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument entry_group on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENTRY_GROUP
          ID of the entry group or fully qualified identifier for the entry
          group.

          To set the entry-group attribute:
          + provide the argument entry_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataplex resource.

          To set the location attribute:
          + provide the argument entry_group on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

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

NOTES
    This variant is also available:

        $ gcloud alpha dataplex entry-groups set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud dataplex entry-groups get-iam-policy test-entry-group \
    --project=PROJECT_ID \
    --location=us-central1
```

### gcloud dataplex entry-groups update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex entry-groups update - update a Dataplex Entry Group

SYNOPSIS
    gcloud dataplex entry-groups update (ENTRY_GROUP : --location=LOCATION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME] [--etag=ETAG]
        [--labels=[KEY=VALUE,...]] [--async | --validate-only]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Dataplex Entry Group.

EXAMPLES
    To update Entry Group test-entry-group in project PROJECT_ID at location
    us-central1, with description updated description and display name updated
    display name, run:

        $ gcloud dataplex entry-groups update test-entry-group \
            --location=us-central1 --project=PROJECT_ID \
            --description='updated description' \
            --display-name='updated display name'

POSITIONAL ARGUMENTS
     Entry group resource - Arguments and flags that define the Dataplex entry
     group you want to update. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument entry_group on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENTRY_GROUP
          ID of the entry group or fully qualified identifier for the entry
          group.

          To set the entry-group attribute:
          + provide the argument entry_group on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataplex resource.

          To set the location attribute:
          + provide the argument entry_group on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

FLAGS
     --description=DESCRIPTION
        Description of the Entry Group.

     --display-name=DISPLAY_NAME
        Display name of the Entry Group.

     --etag=ETAG
        etag value for particular Entry Group.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --async
          Return immediately, without waiting for the operation in progress to
          complete.

       --validate-only
          Validate the update action, but don't actually perform it.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataplex entry-groups update
```

### gcloud alpha dataplex entry-groups add-iam-policy-binding

```text
NAME
    gcloud alpha dataplex entry-groups add-iam-policy-binding - add IAM policy
        binding to a Dataplex Entry Group

SYNOPSIS
    gcloud alpha dataplex entry-groups add-iam-policy-binding
        (ENTRY_GROUP : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex entry-groups batch-change-metadata

Adapted (not in the official docs): in this help text, the `batch-change-metadata` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENTRY_GROUP_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dataplex entry-groups batch-change-metadata - apply a batch of
        metadata changes to a Dataplex entry group

SYNOPSIS
    gcloud alpha dataplex entry-groups batch-change-metadata
        (ENTRY_GROUP : --location=LOCATION) --changes=YAML_OR_JSON_FILE
        [--async] [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To apply the changes in changes.yaml to the entry group ENTRY_GROUP_ID in
    location us-central1, run:

        $ gcloud alpha dataplex entry-groups batch-change-metadata \
            ENTRY_GROUP_ID --location=us-central1 --changes=changes.yaml \
            --project=PROJECT_ID

    To include a description with the batch change, run:

        $ gcloud alpha dataplex entry-groups batch-change-metadata \
            ENTRY_GROUP_ID --location=us-central1 --changes=changes.yaml \
            --description="Nightly metadata sync" \
            --project=PROJECT_ID

    To start applying the changes without waiting for the operation to finish,
    run:

        $ gcloud alpha dataplex entry-groups batch-change-metadata \
            ENTRY_GROUP_ID --location=us-central1 --changes=changes.yaml --async \
            --project=PROJECT_ID

    For example, the following changes.yaml creates an entry, sets an aspect on
    another entry, and deletes an entry link, as shown below:

        - createEntryRequest:
            entryId: my-entry
            entry:
              entryType: projects/my-project/locations/global/entryTypes/my-type
        - updateEntryRequest:
            updateMask: aspects
            entry:
              name: projects/my-project/locations/us-central1/entryGroups/my-group/entries/other-entry
              aspects:
                my-project.global.my-aspect-type:
                  data:
                    owner: data-team
        - deleteEntryLinkRequest:
            name: projects/my-project/locations/us-central1/entryGroups/my-group/entryLinks/my-link
```

### gcloud alpha dataplex entry-groups create

```text
NAME
    gcloud alpha dataplex entry-groups create - create a Dataplex Entry Group

SYNOPSIS
    gcloud alpha dataplex entry-groups create
        (ENTRY_GROUP : --location=LOCATION) [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--labels=[KEY=VALUE,...]] [--type=TYPE]
        [--async | --validate-only] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex entry-groups delete

```text
NAME
    gcloud alpha dataplex entry-groups delete - delete a Dataplex Entry Group

SYNOPSIS
    gcloud alpha dataplex entry-groups delete
        (ENTRY_GROUP : --location=LOCATION) [--async] [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex entry-groups describe

```text
NAME
    gcloud alpha dataplex entry-groups describe - describe a Dataplex Entry
        Group

SYNOPSIS
    gcloud alpha dataplex entry-groups describe
        (ENTRY_GROUP : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex entry-groups get-iam-policy

```text
NAME
    gcloud alpha dataplex entry-groups get-iam-policy - retrieve a Dataplex
        Entry Group IAM policy

SYNOPSIS
    gcloud alpha dataplex entry-groups get-iam-policy
        (ENTRY_GROUP : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex entry-groups list

```text
NAME
    gcloud alpha dataplex entry-groups list - list Dataplex Entry Groups

SYNOPSIS
    gcloud alpha dataplex entry-groups list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex entry-groups remove-iam-policy-binding

```text
NAME
    gcloud alpha dataplex entry-groups remove-iam-policy-binding - remove IAM
        policy binding from a Dataplex Entry Group

SYNOPSIS
    gcloud alpha dataplex entry-groups remove-iam-policy-binding
        (ENTRY_GROUP : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex entry-groups set-iam-policy

```text
NAME
    gcloud alpha dataplex entry-groups set-iam-policy - set an IAM policy
        binding for a Dataplex Entry Group as defined in a JSON or YAML file

SYNOPSIS
    gcloud alpha dataplex entry-groups set-iam-policy
        (ENTRY_GROUP : --location=LOCATION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex entry-groups update

```text
NAME
    gcloud alpha dataplex entry-groups update - update a Dataplex Entry Group

SYNOPSIS
    gcloud alpha dataplex entry-groups update
        (ENTRY_GROUP : --location=LOCATION) [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--etag=ETAG] [--labels=[KEY=VALUE,...]]
        [--async | --validate-only] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataplex entry-groups add-iam-policy-binding` | `ENTRY_GROUP` | POSITIONAL ARGUMENTS | ID of the entry group or fully qualified identifier for the entry group. |
| `gcloud dataplex entry-groups add-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud dataplex entry-groups add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud dataplex entry-groups add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud dataplex entry-groups create` | `ENTRY_GROUP` | POSITIONAL ARGUMENTS | ID of the entry group or fully qualified identifier for the entry group. |
| `gcloud dataplex entry-groups create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud dataplex entry-groups create` | `--description=DESCRIPTION` | FLAGS | Description of the Entry Group. |
| `gcloud dataplex entry-groups create` | `--display-name=DISPLAY_NAME` | FLAGS | Display name of the Entry Group. |
| `gcloud dataplex entry-groups create` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataplex entry-groups create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataplex entry-groups create` | `--validate-only` | FLAGS | Validate the create action, but don't actually perform it. |
| `gcloud dataplex entry-groups delete` | `ENTRY_GROUP` | POSITIONAL ARGUMENTS | ID of the entry group or fully qualified identifier for the entry group. |
| `gcloud dataplex entry-groups delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex entry-groups delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataplex entry-groups delete` | `--etag=ETAG` | FLAGS | etag for the Entry Group you want to delete. |
| `gcloud dataplex entry-groups describe` | `ENTRY_GROUP` | POSITIONAL ARGUMENTS | ID of the entry group or fully qualified identifier for the entry group. |
| `gcloud dataplex entry-groups describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex entry-groups get-iam-policy` | `ENTRY_GROUP` | POSITIONAL ARGUMENTS | ID of the entry group or fully qualified identifier for the entry group. |
| `gcloud dataplex entry-groups get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex entry-groups get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud dataplex entry-groups get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud dataplex entry-groups get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud dataplex entry-groups get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud dataplex entry-groups list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud dataplex entry-groups list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud dataplex entry-groups list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud dataplex entry-groups list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud dataplex entry-groups list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud dataplex entry-groups list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud dataplex entry-groups remove-iam-policy-binding` | `ENTRY_GROUP` | POSITIONAL ARGUMENTS | ID of the entry group or fully qualified identifier for the entry group. |
| `gcloud dataplex entry-groups remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud dataplex entry-groups remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud dataplex entry-groups remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud dataplex entry-groups set-iam-policy` | `ENTRY_GROUP` | POSITIONAL ARGUMENTS | ID of the entry group or fully qualified identifier for the entry group. |
| `gcloud dataplex entry-groups set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud dataplex entry-groups set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud dataplex entry-groups update` | `ENTRY_GROUP` | POSITIONAL ARGUMENTS | ID of the entry group or fully qualified identifier for the entry group. |
| `gcloud dataplex entry-groups update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud dataplex entry-groups update` | `--description=DESCRIPTION` | FLAGS | Description of the Entry Group. |
| `gcloud dataplex entry-groups update` | `--display-name=DISPLAY_NAME` | FLAGS | Display name of the Entry Group. |
| `gcloud dataplex entry-groups update` | `--etag=ETAG` | FLAGS | etag value for particular Entry Group. |
| `gcloud dataplex entry-groups update` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataplex entry-groups update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataplex entry-groups update` | `--validate-only` | FLAGS | Validate the update action, but don't actually perform it. |
| `gcloud alpha dataplex entry-groups batch-change-metadata` | `ENTRY_GROUP` | POSITIONAL ARGUMENTS | ID of the entry group or fully qualified identifier for the entry group. |
| `gcloud alpha dataplex entry-groups batch-change-metadata` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud alpha dataplex entry-groups batch-change-metadata` | `--changes=YAML_OR_JSON_FILE` | REQUIRED FLAGS | Path to a YAML or JSON file that contains the list of changes to apply, or - to read the list from standard input. |
| `gcloud alpha dataplex entry-groups batch-change-metadata` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha dataplex entry-groups batch-change-metadata` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Text description of the batch change. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `batch-change-metadata` / `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`ENTRY_GROUP_ID`), also in their descriptions.
- The `changes.yaml` example in the `batch-change-metadata` help text is verbatim, so the replacements described above do not apply to it: `my-project`, `my-group`, `my-entry`, `other-entry`, `my-type`, `my-aspect-type` and `my-link` are example names, not placeholders. Its `updateEntryRequest` and `deleteEntryLinkRequest` act on existing resources; replace every project, resource name and value with your own and check the targets before you run the command.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `foo@gmail.com`, `testuser@gmail.com`, addresses on real email domains rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `foo@gmail.com`, `PRINCIPAL_EMAIL` for `testuser@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/entry-groups (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
