---
source: https://docs.cloud.google.com/sdk/gcloud/reference/privateca/pools
---

# gcloud privateca pools

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud privateca pools add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and name the existing resources with placeholders (`POOL_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud privateca pools add-iam-policy-binding - add IAM policy binding for
        a CA pool

SYNOPSIS
    gcloud privateca pools add-iam-policy-binding (POOL : --location=LOCATION)
        --member=PRINCIPAL --role=ROLE
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Adds a policy binding to the IAM policy of a CA pool. One binding consists
    of a member and a role.

    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

EXAMPLES
    To add an IAM policy binding for the role of
    'roles/privateca.certificateManager' for the user 'PRINCIPAL_EMAIL' on
    the CA pool 'POOL_ID' with the location 'us-west1', run:

        $ gcloud privateca pools add-iam-policy-binding POOL_ID \
            --location='us-west1' --member='user:PRINCIPAL_EMAIL' \
            --role='roles/privateca.certificateManager' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CA Pool resource - The CA pool for which to add the IAM policy binding.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument pool on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       POOL
          ID of the CA Pool or fully qualified identifier for the CA Pool.

          To set the pool attribute:
          + provide the argument pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the CA Pool.

          To set the location attribute:
          + provide the argument pool on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property privateca/location.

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
    This command uses the privateca/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/
```

### gcloud privateca pools create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CA_POOL_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud privateca pools create - create a new CA Pool

SYNOPSIS
    gcloud privateca pools create (CA_POOL : --location=LOCATION)
        [--encryption-key=ENCRYPTION_KEY] [--issuance-policy=ISSUANCE_POLICY]
        [--labels=[KEY=VALUE,...]] [--no-publish-ca-cert] [--no-publish-crl]
        [--publishing-encoding-format=PUBLISHING_ENCODING_FORMAT;
          default="pem"] [--tier=TIER; default="enterprise"]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a CA pool in the dev ops tier:

        $ gcloud privateca pools create CA_POOL_ID --location=us-west1 \
          --tier=devops \
          --project=PROJECT_ID

    To create a CA pool and restrict what it can issue:

        $ gcloud privateca pools create CA_POOL_ID --location=us-west1 \
          --issuance-policy=policy.yaml \
          --project=PROJECT_ID

    To create a CA pool that doesn't publicly publish CA certificates and CRLs:

        $ gcloud privateca pools create CA_POOL_ID --location=us-west1 \
          --issuance-policy=policy.yaml --no-publish-ca-cert \
          --no-publish-crl \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CA POOL resource - The ca pool to create. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument CA_POOL on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CA_POOL
          ID of the CA_POOL or fully qualified identifier for the CA_POOL.

          To set the pool attribute:
          + provide the argument CA_POOL on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the CA_POOL.

          To set the location attribute:
          + provide the argument CA_POOL on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property privateca/location.

FLAGS
     --encryption-key=ENCRYPTION_KEY
        The full resource name of the Cloud KMS key to use for encrypting
        certificate data at rest. The key must be in the same region as the CA
        pool.

     --issuance-policy=ISSUANCE_POLICY
        A YAML file describing this CA Pool's issuance policy.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --publish-ca-cert
        If this is enabled, the following will happen: 1) The CA certificates
        will be written to a known location within the CA distribution point.
        2) The AIA extension in all issued certificates will point to the CA
        cert URL in that distribition point.

        Note that the same bucket may be used for the CRLs if --publish-crl is
        set.

        Enabled by default, use --no-publish-ca-cert to disable.

     --publish-crl
        If this gets enabled, the following will happen: 1) CRLs will be
        written to a known location within the CA distribution point. 2) The
        CDP extension in all future issued certificates will point to the CRL
        URL in that distribution point.

        Note that the same bucket may be used for the CA cert if
        --publish-ca-cert is set.

        CRL publication is not supported for CAs in the DevOps tier.

        Enabled by default, use --no-publish-crl to disable.

     --publishing-encoding-format=PUBLISHING_ENCODING_FORMAT; default="pem"
        The encoding format of the content published to storage buckets.
        PUBLISHING_ENCODING_FORMAT must be one of: der, pem.

     --tier=TIER; default="enterprise"
        The tier for the Certificate Authority. TIER must be one of: devops,
        enterprise.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud privateca pools delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CA_POOL_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud privateca pools delete - delete a CA pool

SYNOPSIS
    gcloud privateca pools delete (CA_POOL : --location=LOCATION)
        [--ignore-dependent-resources] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Note that all certificate authorities must be removed from the CA Pool
    before the CA pool can be deleted.

EXAMPLES
    To delete a CA pool:

        $ gcloud privateca pools delete CA_POOL_ID --location=us-west1 \
            --project=PROJECT_ID

    To delete a CA pool while skipping the confirmation input:

        $ gcloud privateca pools delete CA_POOL_ID --location=us-west1 --quiet \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CA POOL resource - The ca pool to delete. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument CA_POOL on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CA_POOL
          ID of the CA_POOL or fully qualified identifier for the CA_POOL.

          To set the pool attribute:
          + provide the argument CA_POOL on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the CA_POOL.

          To set the location attribute:
          + provide the argument CA_POOL on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property privateca/location.

FLAGS
     --ignore-dependent-resources
        This field skips the integrity check that would normally prevent
        breaking a CA Pool if it is used by another cloud resource and allows
        the CA Pool to be in a state where it is not able to issue
        certificates. Doing so may result in unintended and unrecoverable
        effects on any dependent resource(s) since the CA Pool would not be
        able to issue certificates.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud privateca pools describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`POOL_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud privateca pools describe - get metadata for a CA pool

SYNOPSIS
    gcloud privateca pools describe (POOL : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Returns metadata for the given CA pool.

EXAMPLES
    To get metadata for the CA pool 'POOL_ID' in location 'us-west1':

        $ gcloud privateca pools describe POOL_ID --location=us-west1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CA Pool resource - The CA pool for which to obtain metadata. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument pool on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       POOL
          ID of the CA Pool or fully qualified identifier for the CA Pool.

          To set the pool attribute:
          + provide the argument pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the CA Pool.

          To set the location attribute:
          + provide the argument pool on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property privateca/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the privateca/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/
```

### gcloud privateca pools get-ca-certs

```text
NAME
    gcloud privateca pools get-ca-certs - get the root CA certs for all active
        CAs in the CA pool

SYNOPSIS
    gcloud privateca pools get-ca-certs (CA_POOL : --location=LOCATION)
        --output-file=OUTPUT_FILE [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the root CA certs for all active CAs in the CA pool:

        $ gcloud privateca pools get-ca-certs my-pool \
            --output-file=ca-certificates.pem --location=us-west1

POSITIONAL ARGUMENTS
     CA POOL resource - The ca pool whose CA certificates should be fetched.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument CA_POOL on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CA_POOL
          ID of the CA_POOL or fully qualified identifier for the CA_POOL.

          To set the pool attribute:
          + provide the argument CA_POOL on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the CA_POOL.

          To set the location attribute:
          + provide the argument CA_POOL on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property privateca/location.

REQUIRED FLAGS
     --output-file=OUTPUT_FILE
        The path where the concatenated PEM certificates will be written. This
        will include the root CA certificate for each active CA in the CA pool.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud privateca pools get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`POOL_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud privateca pools get-iam-policy - get the IAM policy for a CA pool

SYNOPSIS
    gcloud privateca pools get-iam-policy (POOL : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gets the IAM policy for the given CA pool.

        Returns an empty policy if the resource does not have a policy
        set.

EXAMPLES
    To get the IAM policy for the CA pool 'POOL_ID' with the location
    'us-west1', run:

        $ gcloud privateca pools get-iam-policy POOL_ID --location=us-west1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CA Pool resource - The CA pool for which to display the IAM policy. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument pool on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       POOL
          ID of the CA Pool or fully qualified identifier for the CA Pool.

          To set the pool attribute:
          + provide the argument pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the CA Pool.

          To set the location attribute:
          + provide the argument pool on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property privateca/location.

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
    This command uses the privateca/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/
```

### gcloud privateca pools list

```text
NAME
    gcloud privateca pools list - list CA pools within a project

SYNOPSIS
    gcloud privateca pools list [--location=LOCATION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE; default=100]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list the CA Pools within a project:

        $ gcloud privateca pools list

    To list the CA Pools within a project and region 'us-west1':

        $ gcloud privateca pools list --location=us-west1

FLAGS
     --location=LOCATION
        Location of the CA pools. If this is not specified, CA pools across all
        locations will be listed.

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

     --page-size=PAGE_SIZE; default=100
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is 100.
        Paging may be applied before or after --filter and --limit depending on
        the service.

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
```

### gcloud privateca pools remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and name the existing resources with placeholders (`POOL_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud privateca pools remove-iam-policy-binding - remove IAM policy
        binding for a CA pool

SYNOPSIS
    gcloud privateca pools remove-iam-policy-binding
        (POOL : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Removes a policy binding to the IAM policy of a CA pool. One binding
    consists of a member and a role.

    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

EXAMPLES
    To remove an IAM policy binding for the role of
    'roles/privateca.certificateManager' for the user 'PRINCIPAL_EMAIL' on
    the CA pool 'POOL_ID' with the location 'us-west1', run:

        $ gcloud privateca pools remove-iam-policy-binding POOL_ID \
            --location=us-west1 --member='user:PRINCIPAL_EMAIL' \
            --role='roles/privateca.certificateManager' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CA Pool resource - The CA pool for which to remove the IAM policy binding.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument pool on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       POOL
          ID of the CA Pool or fully qualified identifier for the CA Pool.

          To set the pool attribute:
          + provide the argument pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the CA Pool.

          To set the location attribute:
          + provide the argument pool on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property privateca/location.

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
    This command uses the privateca/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/
```

### gcloud privateca pools set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud privateca pools set-iam-policy - set the IAM policy for a CA pool

SYNOPSIS
    gcloud privateca pools set-iam-policy (POOL : --location=LOCATION)
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for the given CA pool as defined in a JSON or YAML
    file.

    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     CA Pool resource - The CA pool for which to update the IAM policy. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument pool on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       POOL
          ID of the CA Pool or fully qualified identifier for the CA Pool.

          To set the pool attribute:
          + provide the argument pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the CA Pool.

          To set the location attribute:
          + provide the argument pool on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property privateca/location.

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
    This command uses the privateca/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud privateca pools get-iam-policy POOL_ID \
    --location=us-west1 \
    --project=PROJECT_ID
```

### gcloud privateca pools update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`CA_POOL_ID --location=LOCATION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CA_POOL_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud privateca pools update - update an existing CA Pool

SYNOPSIS
    gcloud privateca pools update (CA_POOL : --location=LOCATION)
        [--encryption-key=ENCRYPTION_KEY] [--issuance-policy=ISSUANCE_POLICY]
        [--no-publish-ca-cert] [--no-publish-crl]
        [--publishing-encoding-format=PUBLISHING_ENCODING_FORMAT;
          default="pem"] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update labels on a CA pool:

        $ gcloud privateca pools update CA_POOL_ID --location=us-west1 \
            --update-labels=foo=bar \
            --project=PROJECT_ID

    To disable publishing CRLs on a CA pool:

        $ gcloud privateca pools update CA_POOL_ID --location=us-west1 \
            --no-publish-crl \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CA POOL resource - The ca pool to update. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument CA_POOL on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CA_POOL
          ID of the CA_POOL or fully qualified identifier for the CA_POOL.

          To set the pool attribute:
          + provide the argument CA_POOL on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the CA_POOL.

          To set the location attribute:
          + provide the argument CA_POOL on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property privateca/location.

FLAGS
     --encryption-key=ENCRYPTION_KEY
        The full resource name of the Cloud KMS key to use for encrypting
        certificate data at rest. The key must be in the same region as the CA
        pool.

     --issuance-policy=ISSUANCE_POLICY
        A YAML file describing this CA Pool's issuance policy.

     --publish-ca-cert
        If this is enabled, the following will happen: 1) The CA certificates
        will be written to a known location within the CA distribution point.
        2) The AIA extension in all issued certificates will point to the CA
        cert URL in that distribution point.

        If this gets disabled, the AIA extension will not be written to any
        future certificates issued by this CA. However, an existing bucket will
        not be deleted, and the CA certificates will not be removed from that
        bucket.

        Note that the same bucket may be used for the CRLs if --publish-crl is
        set.

        Enabled by default, use --no-publish-ca-cert to disable.

     --publish-crl
        If this gets enabled, the following will happen: 1) CRLs will be
        written to a known location within the CA distribution point. 2) The
        CDP extension in all future issued certificates will point to the CRL
        URL in that distribution point.

        If this gets disabled, the CDP extension will not be written to any
        future certificates issued by CAs in this pool, and new CRLs will not
        be published to that bucket (which affects existing certs). However, an
        existing bucket will not be deleted, and any existing CRLs will not be
        removed from that bucket.

        Note that the same bucket may be used for the CA cert if
        --publish-ca-cert is set.

        CRL publication is not supported for CAs in the DevOps tier.

        Enabled by default, use --no-publish-crl to disable.

     --publishing-encoding-format=PUBLISHING_ENCODING_FORMAT; default="pem"
        The encoding format of the content published to storage buckets.
        PUBLISHING_ENCODING_FORMAT must be one of: der, pem.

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

              $ gcloud privateca pools update CA_POOL_ID --location=LOCATION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud privateca pools update CA_POOL_ID --location=LOCATION --project=PROJECT_ID --clear-labels \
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
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud privateca pools add-iam-policy-binding` | `POOL` | POSITIONAL ARGUMENTS | ID of the CA Pool or fully qualified identifier for the CA Pool. |
| `gcloud privateca pools add-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the CA Pool. |
| `gcloud privateca pools add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud privateca pools add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud privateca pools add-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | A condition to include in the binding. |
| `gcloud privateca pools add-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud privateca pools create` | `CA_POOL` | POSITIONAL ARGUMENTS | ID of the CA\_POOL or fully qualified identifier for the CA\_POOL. |
| `gcloud privateca pools create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the CA\_POOL. |
| `gcloud privateca pools create` | `--encryption-key=ENCRYPTION_KEY` | FLAGS | The full resource name of the Cloud KMS key to use for encrypting certificate data at rest. |
| `gcloud privateca pools create` | `--issuance-policy=ISSUANCE_POLICY` | FLAGS | A YAML file describing this CA Pool's issuance policy. |
| `gcloud privateca pools create` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud privateca pools create` | `--publish-ca-cert` | FLAGS | If this is enabled, the following will happen: 1) The CA certificates will be written to a known location within the CA distribution point. 2) The AIA extension in all issued certificates will point to the CA cert URL in that distribition point. |
| `gcloud privateca pools create` | `--publish-crl` | FLAGS | If this gets enabled, the following will happen: 1) CRLs will be written to a known location within the CA distribution point. 2) The CDP extension in all future issued certificates will point to the CRL URL in that distribution point. |
| `gcloud privateca pools create` | `--publishing-encoding-format=PUBLISHING_ENCODING_FORMAT` | FLAGS | The encoding format of the content published to storage buckets. Default: "pem". |
| `gcloud privateca pools create` | `--tier=TIER` | FLAGS | The tier for the Certificate Authority. Default: "enterprise". |
| `gcloud privateca pools delete` | `CA_POOL` | POSITIONAL ARGUMENTS | ID of the CA\_POOL or fully qualified identifier for the CA\_POOL. |
| `gcloud privateca pools delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the CA\_POOL. |
| `gcloud privateca pools delete` | `--ignore-dependent-resources` | FLAGS | This field skips the integrity check that would normally prevent breaking a CA Pool if it is used by another cloud resource and allows the CA Pool to be in a state where it is not able to issue certificates. |
| `gcloud privateca pools describe` | `POOL` | POSITIONAL ARGUMENTS | ID of the CA Pool or fully qualified identifier for the CA Pool. |
| `gcloud privateca pools describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the CA Pool. |
| `gcloud privateca pools get-ca-certs` | `CA_POOL` | POSITIONAL ARGUMENTS | ID of the CA\_POOL or fully qualified identifier for the CA\_POOL. |
| `gcloud privateca pools get-ca-certs` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the CA\_POOL. |
| `gcloud privateca pools get-ca-certs` | `--output-file=OUTPUT_FILE` | REQUIRED FLAGS | The path where the concatenated PEM certificates will be written. |
| `gcloud privateca pools get-iam-policy` | `POOL` | POSITIONAL ARGUMENTS | ID of the CA Pool or fully qualified identifier for the CA Pool. |
| `gcloud privateca pools get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the CA Pool. |
| `gcloud privateca pools get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud privateca pools get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud privateca pools get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud privateca pools get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud privateca pools list` | `--location=LOCATION` | FLAGS | Location of the CA pools. |
| `gcloud privateca pools list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud privateca pools list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud privateca pools list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. Default: 100. |
| `gcloud privateca pools list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud privateca pools list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud privateca pools remove-iam-policy-binding` | `POOL` | POSITIONAL ARGUMENTS | ID of the CA Pool or fully qualified identifier for the CA Pool. |
| `gcloud privateca pools remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the CA Pool. |
| `gcloud privateca pools remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud privateca pools remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud privateca pools remove-iam-policy-binding` | `--all` | OPTIONAL FLAGS | Remove all bindings with this role and principal, irrespective of any conditions. |
| `gcloud privateca pools remove-iam-policy-binding` | `--condition=[KEY=VALUE,...]` | OPTIONAL FLAGS | The condition of the binding that you want to remove. |
| `gcloud privateca pools remove-iam-policy-binding` | `--condition-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a local JSON or YAML file that defines the condition. |
| `gcloud privateca pools set-iam-policy` | `POOL` | POSITIONAL ARGUMENTS | ID of the CA Pool or fully qualified identifier for the CA Pool. |
| `gcloud privateca pools set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the CA Pool. |
| `gcloud privateca pools set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud privateca pools update` | `CA_POOL` | POSITIONAL ARGUMENTS | ID of the CA\_POOL or fully qualified identifier for the CA\_POOL. |
| `gcloud privateca pools update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the CA\_POOL. |
| `gcloud privateca pools update` | `--encryption-key=ENCRYPTION_KEY` | FLAGS | The full resource name of the Cloud KMS key to use for encrypting certificate data at rest. |
| `gcloud privateca pools update` | `--issuance-policy=ISSUANCE_POLICY` | FLAGS | A YAML file describing this CA Pool's issuance policy. |
| `gcloud privateca pools update` | `--publish-ca-cert` | FLAGS | If this is enabled, the following will happen: 1) The CA certificates will be written to a known location within the CA distribution point. 2) The AIA extension in all issued certificates will point to the CA cert URL in that distribution point. |
| `gcloud privateca pools update` | `--publish-crl` | FLAGS | If this gets enabled, the following will happen: 1) CRLs will be written to a known location within the CA distribution point. 2) The CDP extension in all future issued certificates will point to the CRL URL in that distribution point. |
| `gcloud privateca pools update` | `--publishing-encoding-format=PUBLISHING_ENCODING_FORMAT` | FLAGS | The encoding format of the content published to storage buckets. Default: "pem". |
| `gcloud privateca pools update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud privateca pools update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud privateca pools update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`POOL_ID`), also in their descriptions.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CA_POOL_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud privateca pools update` (added: `CA_POOL_ID --location=LOCATION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/privateca/pools (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
