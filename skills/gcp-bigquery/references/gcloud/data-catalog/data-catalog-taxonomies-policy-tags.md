---
source: https://docs.cloud.google.com/sdk/gcloud/reference/data-catalog/taxonomies/policy-tags
---

# gcloud data-catalog taxonomies policy-tags

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud data-catalog taxonomies policy-tags add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud data-catalog taxonomies policy-tags add-iam-policy-binding - add an
        IAM policy binding to a Data Catalog policy tag

SYNOPSIS
    gcloud data-catalog taxonomies policy-tags add-iam-policy-binding
        (POLICY_TAG : --location=LOCATION --taxonomy=TAXONOMY)
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add an IAM policy binding to a Data Catalog policy tag.

EXAMPLES
    To add an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' with policy tag 'POLICY_TAG' in location 'LOCATION'
    and taxonomy 'TAXONOMY', run:

        $ gcloud data-catalog taxonomies policy-tags \
            add-iam-policy-binding POLICY_TAG --location='LOCATION' \
            --taxonomy='TAXONOMY' --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Policy tag resource - Policy tag for which to add an IAM policy binding.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument policy_tag on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       POLICY_TAG
          ID of the policy tag or fully qualified identifier for the policy
          tag.

          To set the policy_tag attribute:
          + provide the argument policy_tag on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the policy tag.

          To set the location attribute:
          + provide the argument policy_tag on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --taxonomy=TAXONOMY
          Taxonomy of the policy tag.

          To set the taxonomy attribute:
          + provide the argument policy_tag on the command line with a fully
            specified name;
          + provide the argument --taxonomy on the command line.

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

        $ gcloud alpha data-catalog taxonomies policy-tags \
            add-iam-policy-binding

        $ gcloud beta data-catalog taxonomies policy-tags \
            add-iam-policy-binding
```

### gcloud data-catalog taxonomies policy-tags describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud data-catalog taxonomies policy-tags describe - describe a Policy Tag
        Manager Policy tag

SYNOPSIS
    gcloud data-catalog taxonomies policy-tags describe
        (POLICY_TAG : --location=LOCATION --taxonomy=TAXONOMY)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Policy Tag Manager Policy tag.

EXAMPLES
    To describe the Policy Tag 'POLICY_TAG' in the taxonomy 'TAXONOMY', run:

        $ gcloud data-catalog taxonomies policy-tags describe POLICY_TAG \
            --taxonomy='TAXONOMY' --location='LOCATION' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Policy tag resource - Policy tag to describe. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument policy_tag on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       POLICY_TAG
          ID of the policy tag or fully qualified identifier for the policy
          tag.

          To set the policy_tag attribute:
          + provide the argument policy_tag on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the policy tag.

          To set the location attribute:
          + provide the argument policy_tag on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --taxonomy=TAXONOMY
          Taxonomy of the policy tag.

          To set the taxonomy attribute:
          + provide the argument policy_tag on the command line with a fully
            specified name;
          + provide the argument --taxonomy on the command line.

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

        $ gcloud alpha data-catalog taxonomies policy-tags describe

        $ gcloud beta data-catalog taxonomies policy-tags describe
```

### gcloud data-catalog taxonomies policy-tags get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud data-catalog taxonomies policy-tags get-iam-policy - get the IAM
        policy for a Data Catalog Policy Tag

SYNOPSIS
    gcloud data-catalog taxonomies policy-tags get-iam-policy
        (POLICY_TAG : --location=LOCATION --taxonomy=TAXONOMY)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud data-catalog taxonomies policy-tags get-iam-policy displays the IAM
    policy associated with a Data Catalog Policy Tag. If formatted as JSON, the
    output can be edited and used as a policy file for set-iam-policy. The
    output includes an "etag" field identifying the version emitted and
    allowing detection of concurrent policy updates; see $ gcloud data-catalog
    taxonomies policy-tags set-iam-policy for additional details.

EXAMPLES
    To print the IAM policy for 'POLICY_TAG' in 'LOCATION' and 'TAXONOMY', run:

        $ gcloud data-catalog taxonomies policy-tags get-iam-policy \
            POLICY_TAG --taxonomy='TAXONOMY' --location='LOCATION' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Policy tag resource - Policy tag for which to display the IAM policy. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument policy_tag on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       POLICY_TAG
          ID of the policy tag or fully qualified identifier for the policy
          tag.

          To set the policy_tag attribute:
          + provide the argument policy_tag on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the policy tag.

          To set the location attribute:
          + provide the argument policy_tag on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --taxonomy=TAXONOMY
          Taxonomy of the policy tag.

          To set the taxonomy attribute:
          + provide the argument policy_tag on the command line with a fully
            specified name;
          + provide the argument --taxonomy on the command line.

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

        $ gcloud alpha data-catalog taxonomies policy-tags get-iam-policy

        $ gcloud beta data-catalog taxonomies policy-tags get-iam-policy
```

### gcloud data-catalog taxonomies policy-tags list

```text
NAME
    gcloud data-catalog taxonomies policy-tags list - list Cloud Policy Tag
        Manager policy tags

SYNOPSIS
    gcloud data-catalog taxonomies policy-tags list
        (--taxonomy=TAXONOMY : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Cloud Policy Tag Manager policy tags.

EXAMPLES
    List the policy tags for a Cloud Policy Tag Manager taxonomy 'TAXONOMY':

        $ gcloud data-catalog taxonomies policy-tags list \
            --taxonomy='TAXONOMY' --location='LOCATION'

REQUIRED FLAGS
     Taxonomy resource - Policy Tag Manager Taxonomy in which to list policy
     tags. The arguments in this group can be used to specify the attributes of
     this resource. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --taxonomy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --taxonomy=TAXONOMY
          ID of the taxonomy or fully qualified identifier for the taxonomy.

          To set the taxonomy attribute:
          + provide the argument --taxonomy on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          Location of the taxonomy.

          To set the location attribute:
          + provide the argument --taxonomy on the command line with a fully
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

        $ gcloud alpha data-catalog taxonomies policy-tags list

        $ gcloud beta data-catalog taxonomies policy-tags list
```

### gcloud data-catalog taxonomies policy-tags remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud data-catalog taxonomies policy-tags remove-iam-policy-binding -
        remove an IAM policy binding from a Data Catalog policy tag

SYNOPSIS
    gcloud data-catalog taxonomies policy-tags remove-iam-policy-binding
        (POLICY_TAG : --location=LOCATION --taxonomy=TAXONOMY)
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an IAM policy binding from a Data Catalog policy tag.

EXAMPLES
    To remove an IAM policy binding for the role of 'ROLE_ID' for the user
    'PRINCIPAL_EMAIL' on policy tag 'POLICY_TAG' in location 'LOCATION' and
    taxonomy 'TAXONOMY', run:

        $ gcloud data-catalog taxonomies policy-tags \
            remove-iam-policy-binding POLICY_TAG --location='LOCATION' \
            --taxonomy='TAXONOMY' --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID' \
            --project=PROJECT_ID

    To remove an IAM policy binding for the role of 'ROLE_ID' from all
    authenticated users on policy tag 'POLICY_TAG' in location 'LOCATION' and
    taxonomy 'TAXONOMY', run:

        $ gcloud data-catalog taxonomies policy-tags \
            remove-iam-policy-binding POLICY_TAG --location='LOCATION' \
            --taxonomy='TAXONOMY' --member='allAuthenticatedUsers' \
            --role='ROLE_ID' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Policy tag resource - Policy tag from which to remove the IAM policy
     binding. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument policy_tag on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       POLICY_TAG
          ID of the policy tag or fully qualified identifier for the policy
          tag.

          To set the policy_tag attribute:
          + provide the argument policy_tag on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the policy tag.

          To set the location attribute:
          + provide the argument policy_tag on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --taxonomy=TAXONOMY
          Taxonomy of the policy tag.

          To set the taxonomy attribute:
          + provide the argument policy_tag on the command line with a fully
            specified name;
          + provide the argument --taxonomy on the command line.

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

        $ gcloud alpha data-catalog taxonomies policy-tags \
            remove-iam-policy-binding

        $ gcloud beta data-catalog taxonomies policy-tags \
            remove-iam-policy-binding
```

### gcloud data-catalog taxonomies policy-tags set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud data-catalog taxonomies policy-tags set-iam-policy - set the IAM
        policy for a Data Catalog Policy Tag

SYNOPSIS
    gcloud data-catalog taxonomies policy-tags set-iam-policy
        (POLICY_TAG : --location=LOCATION --taxonomy=TAXONOMY) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Set the IAM policy for the given Data Catalog Policy Tag as defined in a
    JSON or YAML file.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Policy tag resource - Policy tag for which to set the IAM policy. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument policy_tag on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       POLICY_TAG
          ID of the policy tag or fully qualified identifier for the policy
          tag.

          To set the policy_tag attribute:
          + provide the argument policy_tag on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the policy tag.

          To set the location attribute:
          + provide the argument policy_tag on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --taxonomy=TAXONOMY
          Taxonomy of the policy tag.

          To set the taxonomy attribute:
          + provide the argument policy_tag on the command line with a fully
            specified name;
          + provide the argument --taxonomy on the command line.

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

        $ gcloud alpha data-catalog taxonomies policy-tags set-iam-policy

        $ gcloud beta data-catalog taxonomies policy-tags set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud data-catalog taxonomies policy-tags get-iam-policy POLICY_TAG \
    --location=LOCATION \
    --taxonomy=TAXONOMY \
    --project=PROJECT_ID
```

### gcloud beta data-catalog taxonomies policy-tags add-iam-policy-binding

```text
NAME
    gcloud beta data-catalog taxonomies policy-tags add-iam-policy-binding -
        add an IAM policy binding to a Data Catalog policy tag

SYNOPSIS
    gcloud beta data-catalog taxonomies policy-tags add-iam-policy-binding
        (POLICY_TAG : --location=LOCATION --taxonomy=TAXONOMY)
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta data-catalog taxonomies policy-tags describe

```text
NAME
    gcloud beta data-catalog taxonomies policy-tags describe - describe a
        Policy Tag Manager Policy tag

SYNOPSIS
    gcloud beta data-catalog taxonomies policy-tags describe
        (POLICY_TAG : --location=LOCATION --taxonomy=TAXONOMY)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta data-catalog taxonomies policy-tags get-iam-policy

```text
NAME
    gcloud beta data-catalog taxonomies policy-tags get-iam-policy - get the
        IAM policy for a Data Catalog Policy Tag

SYNOPSIS
    gcloud beta data-catalog taxonomies policy-tags get-iam-policy
        (POLICY_TAG : --location=LOCATION --taxonomy=TAXONOMY)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta data-catalog taxonomies policy-tags list

```text
NAME
    gcloud beta data-catalog taxonomies policy-tags list - list Cloud Policy
        Tag Manager policy tags

SYNOPSIS
    gcloud beta data-catalog taxonomies policy-tags list
        (--taxonomy=TAXONOMY : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta data-catalog taxonomies policy-tags remove-iam-policy-binding

```text
NAME
    gcloud beta data-catalog taxonomies policy-tags remove-iam-policy-binding -
        remove an IAM policy binding from a Data Catalog policy tag

SYNOPSIS
    gcloud beta data-catalog taxonomies policy-tags remove-iam-policy-binding
        (POLICY_TAG : --location=LOCATION --taxonomy=TAXONOMY)
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta data-catalog taxonomies policy-tags set-iam-policy

```text
NAME
    gcloud beta data-catalog taxonomies policy-tags set-iam-policy - set the
        IAM policy for a Data Catalog Policy Tag

SYNOPSIS
    gcloud beta data-catalog taxonomies policy-tags set-iam-policy
        (POLICY_TAG : --location=LOCATION --taxonomy=TAXONOMY) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha data-catalog taxonomies policy-tags add-iam-policy-binding

```text
NAME
    gcloud alpha data-catalog taxonomies policy-tags add-iam-policy-binding -
        add an IAM policy binding to a Data Catalog policy tag

SYNOPSIS
    gcloud alpha data-catalog taxonomies policy-tags add-iam-policy-binding
        (POLICY_TAG : --location=LOCATION --taxonomy=TAXONOMY)
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha data-catalog taxonomies policy-tags describe

```text
NAME
    gcloud alpha data-catalog taxonomies policy-tags describe - describe a
        Policy Tag Manager Policy tag

SYNOPSIS
    gcloud alpha data-catalog taxonomies policy-tags describe
        (POLICY_TAG : --location=LOCATION --taxonomy=TAXONOMY)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha data-catalog taxonomies policy-tags get-iam-policy

```text
NAME
    gcloud alpha data-catalog taxonomies policy-tags get-iam-policy - get the
        IAM policy for a Data Catalog Policy Tag

SYNOPSIS
    gcloud alpha data-catalog taxonomies policy-tags get-iam-policy
        (POLICY_TAG : --location=LOCATION --taxonomy=TAXONOMY)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha data-catalog taxonomies policy-tags list

```text
NAME
    gcloud alpha data-catalog taxonomies policy-tags list - list Cloud Policy
        Tag Manager policy tags

SYNOPSIS
    gcloud alpha data-catalog taxonomies policy-tags list
        (--taxonomy=TAXONOMY : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha data-catalog taxonomies policy-tags remove-iam-policy-binding

```text
NAME
    gcloud alpha data-catalog taxonomies policy-tags remove-iam-policy-binding
        - remove an IAM policy binding from a Data Catalog policy tag

SYNOPSIS
    gcloud alpha data-catalog taxonomies policy-tags remove-iam-policy-binding
        (POLICY_TAG : --location=LOCATION --taxonomy=TAXONOMY)
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha data-catalog taxonomies policy-tags set-iam-policy

```text
NAME
    gcloud alpha data-catalog taxonomies policy-tags set-iam-policy - set the
        IAM policy for a Data Catalog Policy Tag

SYNOPSIS
    gcloud alpha data-catalog taxonomies policy-tags set-iam-policy
        (POLICY_TAG : --location=LOCATION --taxonomy=TAXONOMY) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud data-catalog taxonomies policy-tags add-iam-policy-binding` | `POLICY_TAG` | POSITIONAL ARGUMENTS | ID of the policy tag or fully qualified identifier for the policy tag. |
| `gcloud data-catalog taxonomies policy-tags add-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the policy tag. |
| `gcloud data-catalog taxonomies policy-tags add-iam-policy-binding` | `--taxonomy=TAXONOMY` | POSITIONAL ARGUMENTS | Taxonomy of the policy tag. |
| `gcloud data-catalog taxonomies policy-tags add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud data-catalog taxonomies policy-tags add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud data-catalog taxonomies policy-tags describe` | `POLICY_TAG` | POSITIONAL ARGUMENTS | ID of the policy tag or fully qualified identifier for the policy tag. |
| `gcloud data-catalog taxonomies policy-tags describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the policy tag. |
| `gcloud data-catalog taxonomies policy-tags describe` | `--taxonomy=TAXONOMY` | POSITIONAL ARGUMENTS | Taxonomy of the policy tag. |
| `gcloud data-catalog taxonomies policy-tags get-iam-policy` | `POLICY_TAG` | POSITIONAL ARGUMENTS | ID of the policy tag or fully qualified identifier for the policy tag. |
| `gcloud data-catalog taxonomies policy-tags get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the policy tag. |
| `gcloud data-catalog taxonomies policy-tags get-iam-policy` | `--taxonomy=TAXONOMY` | POSITIONAL ARGUMENTS | Taxonomy of the policy tag. |
| `gcloud data-catalog taxonomies policy-tags get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud data-catalog taxonomies policy-tags get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud data-catalog taxonomies policy-tags get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud data-catalog taxonomies policy-tags get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud data-catalog taxonomies policy-tags list` | `--taxonomy=TAXONOMY` | REQUIRED FLAGS | ID of the taxonomy or fully qualified identifier for the taxonomy. |
| `gcloud data-catalog taxonomies policy-tags list` | `--location=LOCATION` | REQUIRED FLAGS | Location of the taxonomy. |
| `gcloud data-catalog taxonomies policy-tags list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud data-catalog taxonomies policy-tags list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud data-catalog taxonomies policy-tags list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud data-catalog taxonomies policy-tags list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud data-catalog taxonomies policy-tags list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud data-catalog taxonomies policy-tags remove-iam-policy-binding` | `POLICY_TAG` | POSITIONAL ARGUMENTS | ID of the policy tag or fully qualified identifier for the policy tag. |
| `gcloud data-catalog taxonomies policy-tags remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the policy tag. |
| `gcloud data-catalog taxonomies policy-tags remove-iam-policy-binding` | `--taxonomy=TAXONOMY` | POSITIONAL ARGUMENTS | Taxonomy of the policy tag. |
| `gcloud data-catalog taxonomies policy-tags remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud data-catalog taxonomies policy-tags remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud data-catalog taxonomies policy-tags set-iam-policy` | `POLICY_TAG` | POSITIONAL ARGUMENTS | ID of the policy tag or fully qualified identifier for the policy tag. |
| `gcloud data-catalog taxonomies policy-tags set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the policy tag. |
| `gcloud data-catalog taxonomies policy-tags set-iam-policy` | `--taxonomy=TAXONOMY` | POSITIONAL ARGUMENTS | Taxonomy of the policy tag. |
| `gcloud data-catalog taxonomies policy-tags set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Role ID: `gcloud help` writes `roles/editor` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Not deprecated: the commands on this page manage Policy Tag Manager taxonomies and policy tags; the Data Catalog deprecations page lists Data Catalog with deprecated date "February 3, 2025" and shutdown date "June 1, 2026", and says "This deprecation applies to Data Catalog metadata search and cataloging features (such as custom entries, entry groups, and tag templates). The Policy Tag Manager service (taxonomies and policy tags), which is used for column-level access control and dynamic data masking in BigQuery, isn't deprecated and continues to be served under the `datacatalog.googleapis.com` API endpoint. The `datacatalog.googleapis.com` API must remain enabled for projects that use BigQuery policy tags."; for metadata search and cataloging it points to Knowledge Catalog (https://docs.cloud.google.com/dataplex/docs/transition-to-dataplex-catalog) (https://docs.cloud.google.com/data-catalog/docs/deprecations, retrieved 2026-11-19).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/data-catalog/taxonomies/policy-tags (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
