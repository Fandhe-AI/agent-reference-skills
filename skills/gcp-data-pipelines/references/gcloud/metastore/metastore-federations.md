---
source: https://docs.cloud.google.com/sdk/gcloud/reference/metastore/federations
---

# gcloud metastore federations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud metastore federations add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, name the existing resources with placeholders (`FEDERATION_ID`), also in their descriptions and add `--location=LOCATION`, which the SYNOPSIS requires with the short ID (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore federations add-iam-policy-binding - add an IAM policy
        binding to a federation

SYNOPSIS
    gcloud metastore federations add-iam-policy-binding
        (FEDERATION : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add an IAM policy binding to a federation.

EXAMPLES
    To add an IAM policy binding for the role of roles/metastore.admin for the
    user PRINCIPAL_EMAIL, run:

        $ gcloud metastore federations add-iam-policy-binding \
            FEDERATION_ID --member='user:PRINCIPAL_EMAIL' \
            --role='roles/metastore.admin' \
            --project=PROJECT_ID \
            --location=LOCATION

    See https://cloud.google.com/dataproc-metastore/docs/iam-and-access-control
    for details of policy role and member types.

POSITIONAL ARGUMENTS
     Federation resource - Federation for which to add the IAM policy to. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument federation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       FEDERATION
          ID of the federation or fully qualified identifier for the
          federation.

          To set the federation attribute:
          + provide the argument federation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument federation on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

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
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore federations add-iam-policy-binding

        $ gcloud beta metastore federations add-iam-policy-binding
```

### gcloud metastore federations create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore federations create - create a Dataproc Metastore
        federation

SYNOPSIS
    gcloud metastore federations create (FEDERATION : --location=LOCATION)
        --backends=RANK=BACKEND [--async]
        [--hive-metastore-version=HIVE_METASTORE_VERSION]
        [--labels=[KEY=VALUE,...]] [--tags=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Dataproc Metastore federation with the given name and
    configurations.

    If run asynchronously with --async, exits after printing one operation name
    that can be used to poll the status of the creation via:

        gcloud metastore operations describe

EXAMPLES
    To create a Dataproc Metastore federation with the name
    my-metastore-federation in location us-central with two backends dpms1 and
    dpms2, run:

        $ gcloud metastore federations create my-metastore-federation \
          --location=us-central1 \
          --backends=1=dpms:dpms1,2=dpms:projects/PROJECT_ID/locations/us-central1/services/dpms2 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Federation resource - Arguments and flags that specify the Dataproc
     Metastore federation you want to create. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument federation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       FEDERATION
          ID of the federation or fully qualified identifier for the
          federation.

          To set the federation attribute:
          + provide the argument federation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument federation on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

REQUIRED FLAGS
     --backends=RANK=BACKEND
        Backends from which the federation service serves metadata at query
        time. The backends are specified as a comma-separated list of
        RANK=BACKEND pairs. For example:
        1=dpms:dpms1,2=dpms:projects/my-project/locations/us-central1/services/dpms2.
        RANK represents the rank of the backend metastore and is used to
        resolve database name collisions. BACKEND is specified as
        METASTORE_TYPE:METASTORE_NAME where METASTORE_TYPE is the type of
        backend metastore and METASTORE_NAME is the relative resource name of
        the metastore. If only the name of the metastore is specified (e.g.
        dpms1), project and location will be inferred from the project and
        location used to create the federation.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --hive-metastore-version=HIVE_METASTORE_VERSION
        Hive metastore schema version of the Metastore federation.
        HIVE_METASTORE_VERSION must be one of: 2.3.6, 3.1.2.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --tags=[KEY=VALUE,...]
        List of tag KEY=VALUE pairs to add.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore federations create

        $ gcloud beta metastore federations create
```

### gcloud metastore federations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore federations delete - delete one or more Dataproc Metastore
        federations

SYNOPSIS
    gcloud metastore federations delete
        (FEDERATIONS [FEDERATIONS ...] : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    If run asynchronously with --async, exits after printing one or more
    operation names that can be used to poll the status of the deletion(s) via:

        gcloud metastore operations describe

EXAMPLES
    To delete a Dataproc Metastore federation with the name
    my-metastore-federation in location us-central1, run:

        $ gcloud metastore federations delete my-metastore-federation \
            --location=us-central1 \
            --project=PROJECT_ID

    To delete multiple Dataproc Metastore federations with the name
    federation-1 and federation-2 in the same location us-central1, run:

        $ gcloud metastore federations delete federation-1 federation-2 \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Federation resource - The federations to delete. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument federations on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       FEDERATIONS [FEDERATIONS ...]
          IDs of the federations or fully qualified identifiers for the
          federations.

          To set the federation attribute:
          + provide the argument federations on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location to which the federations belongs.

          To set the location attribute:
          + provide the argument federations on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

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

        $ gcloud alpha metastore federations delete

        $ gcloud beta metastore federations delete
```

### gcloud metastore federations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FEDERATION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore federations describe - describe a Dataproc Metastore
        federation

SYNOPSIS
    gcloud metastore federations describe (FEDERATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Dataproc Metastore federation.

    Displays all details of a Dataproc Metastore federation given a valid
    federation ID.

EXAMPLES
    To describe a Dataproc Metastore federation with the ID
    FEDERATION_ID in us-central1, run:

        $ gcloud metastore federations describe FEDERATION_ID \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Federation resource - Arguments and flags that specify the Metastore
     federation you want to describe. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument federation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       FEDERATION
          ID of the federation or fully qualified identifier for the
          federation.

          To set the federation attribute:
          + provide the argument federation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument federation on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore federations describe

        $ gcloud beta metastore federations describe
```

### gcloud metastore federations get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and add `--location=LOCATION`, which the SYNOPSIS requires with the short ID (Notes); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FEDERATION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

Caution (not in the official docs): the DESCRIPTION below says that the "etag" field "should be removed to be used as set-iam-policy input", while the same paragraph says that the etag allows "detection of concurrent policy updates". A policy file without the etag is not checked against the version you read, so a change that someone else made after your `get-iam-policy` can be overwritten; keep the etag in the file (see Notes).

```text
NAME
    gcloud metastore federations get-iam-policy - get the IAM policy for the
        federation

SYNOPSIS
    gcloud metastore federations get-iam-policy
        (FEDERATION : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud metastore federations get-iam-policy displays the IAM policy
    associated with the federation. If formatted as JSON, the output can be
    edited and used as a policy file for set-iam-policy. The output includes an
    "etag" field identifying the version emitted and allowing detection of
    concurrent policy updates. The "etag" field should be removed to be used as
    set-iam-policy input; see gcloud metastore federations set-iam-policy for
    additional details.

EXAMPLES
    To print the IAM policy for a given federation, run:

        $ gcloud metastore federations get-iam-policy FEDERATION_ID \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Federation resource - Federation for which to display the IAM policy. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument federation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       FEDERATION
          ID of the federation or fully qualified identifier for the
          federation.

          To set the federation attribute:
          + provide the argument federation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument federation on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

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
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore federations get-iam-policy

        $ gcloud beta metastore federations get-iam-policy
```

### gcloud metastore federations list

```text
NAME
    gcloud metastore federations list - list Dataproc Metastore federations

SYNOPSIS
    gcloud metastore federations list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists all federations under the specified project and location.

EXAMPLES
    To list all Dataproc Metastore federations in location us-central1, run:

        $ gcloud metastore federations list --location=us-central1

    To list all Dataproc Metastore federations in all locations, run:

        $ gcloud metastore federations list --location=-

FLAGS
     Location resource - The location of the federations to list. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property metastore/location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property metastore/location.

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
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore federations list

        $ gcloud beta metastore federations list
```

### gcloud metastore federations remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, name the existing resources with placeholders (`FEDERATION_ID`), also in their descriptions and add `--location=LOCATION`, which the SYNOPSIS requires with the short ID (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore federations remove-iam-policy-binding - remove an IAM
        policy binding from a federation

SYNOPSIS
    gcloud metastore federations remove-iam-policy-binding
        (FEDERATION : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an IAM policy binding from a federation.

EXAMPLES
    To remove an IAM policy binding for the role of roles/metastore.admin for
    the user PRINCIPAL_EMAIL, run:

        $ gcloud metastore federations remove-iam-policy-binding \
            FEDERATION_ID --member='user:PRINCIPAL_EMAIL' \
            --role='roles/metastore.admin' \
            --project=PROJECT_ID \
            --location=LOCATION

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Federation resource - Federation for which to remove the IAM policy from.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument federation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       FEDERATION
          ID of the federation or fully qualified identifier for the
          federation.

          To set the federation attribute:
          + provide the argument federation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument federation on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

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
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore federations remove-iam-policy-binding

        $ gcloud beta metastore federations remove-iam-policy-binding
```

### gcloud metastore federations set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore federations set-iam-policy - set the IAM policy for the
        federation

SYNOPSIS
    gcloud metastore federations set-iam-policy
        (FEDERATION : --location=LOCATION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for the given federation as defined in a JSON or YAML
    file.

    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Federation resource - Federation for which to display the IAM policy. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument federation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       FEDERATION
          ID of the federation or fully qualified identifier for the
          federation.

          To set the federation attribute:
          + provide the argument federation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument federation on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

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
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore federations set-iam-policy

        $ gcloud beta metastore federations set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud metastore federations get-iam-policy FEDERATION_ID \
    --project=PROJECT_ID \
    --location=LOCATION
```

### gcloud metastore federations update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions are removed, because the SYNOPSIS also requires `(--update-backends=RANK=BACKEND --clear-backends | --remove-backends=RANK)`, which changes more than the labels (Notes); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FEDERATION_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore federations update - update a Dataproc Metastore
        federation

SYNOPSIS
    gcloud metastore federations update (FEDERATION : --location=LOCATION)
        (--update-backends=RANK=BACKEND --clear-backends
          | --remove-backends=RANK) [--async] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the metadata and/or configuration parameters of a Dataproc Metastore
    federation.

    If run asynchronously with --async, exits after printing one operation name
    that can be used to poll the status of the update via:

        gcloud metastore operations describe

EXAMPLES
    To update a Dataproc Metastore federation with the name
    FEDERATION_ID in location us-central with two backends dpms1 and
    dpms2, run:

        $ gcloud metastore federations update FEDERATION_ID \
          --location=us-central1 \
          --update-backends=1=dpms:dpms1,2=dpms:projects/PROJECT_ID/locations/us-central1/services/dpms2 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Federation resource - Arguments and flags that specify the Dataproc
     Metastore federation you want to update. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument federation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       FEDERATION
          ID of the federation or fully qualified identifier for the
          federation.

          To set the federation attribute:
          + provide the argument federation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument federation on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

REQUIRED FLAGS
     Update the backend metastores by passing key-value pairs in through the
     flags.

     At least one of these must be specified:

       --update-backends=RANK=BACKEND
          Comma-separated list of metastore backends specified as a list of
          RANK=BACKEND pairs. For example:
          1=dpms:dpms1,2=dpms:projects/my-project/locations/us-central1/services/dpms2.
          RANK represents the rank of the backend metastore and is used to
          resolve database name collisions. BACKEND is specified as
          METASTORE_TYPE:METASTORE_NAME where METASTORE_TYPE is the type of
          backend metastore and METASTORE_NAME is the relative resource name of
          the metastore. If only the name of the metastore is specified (e.g.
          dpms1), project and location will be inferred from the project and
          location used to create the federation.

       At most one of these can be specified:

         --clear-backends
            Clear existing metastore backends. --clear-backends must be used
            with --update-backends.

         --remove-backends=RANK
            Comma-separated list of metastore backend keys to remove with the
            form RANK1,RANK2. The Key represents the rank of the backend
            metastore and is used to resolve database name collisions. If a
            RANK does not exist then it is sliently ignored. If
            --update-backends is also specified, then --remove-backends is
            applied first.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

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

API REFERENCE
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore federations update

        $ gcloud beta metastore federations update
```

### gcloud beta metastore federations add-iam-policy-binding

```text
NAME
    gcloud beta metastore federations add-iam-policy-binding - add an IAM
        policy binding to a federation

SYNOPSIS
    gcloud beta metastore federations add-iam-policy-binding
        (FEDERATION : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta metastore federations create

```text
NAME
    gcloud beta metastore federations create - create a Dataproc Metastore
        federation

SYNOPSIS
    gcloud beta metastore federations create (FEDERATION : --location=LOCATION)
        --backends=RANK=BACKEND [--async]
        [--hive-metastore-version=HIVE_METASTORE_VERSION]
        [--labels=[KEY=VALUE,...]] [--tags=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta metastore federations delete

```text
NAME
    gcloud beta metastore federations delete - delete one or more Dataproc
        Metastore federations

SYNOPSIS
    gcloud beta metastore federations delete
        (FEDERATIONS [FEDERATIONS ...] : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta metastore federations describe

```text
NAME
    gcloud beta metastore federations describe - describe a Dataproc Metastore
        federation

SYNOPSIS
    gcloud beta metastore federations describe
        (FEDERATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta metastore federations get-iam-policy

```text
NAME
    gcloud beta metastore federations get-iam-policy - get the IAM policy for
        the federation

SYNOPSIS
    gcloud beta metastore federations get-iam-policy
        (FEDERATION : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta metastore federations list

```text
NAME
    gcloud beta metastore federations list - list Dataproc Metastore
        federations

SYNOPSIS
    gcloud beta metastore federations list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta metastore federations remove-iam-policy-binding

```text
NAME
    gcloud beta metastore federations remove-iam-policy-binding - remove an IAM
        policy binding from a federation

SYNOPSIS
    gcloud beta metastore federations remove-iam-policy-binding
        (FEDERATION : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta metastore federations set-iam-policy

```text
NAME
    gcloud beta metastore federations set-iam-policy - set the IAM policy for
        the federation

SYNOPSIS
    gcloud beta metastore federations set-iam-policy
        (FEDERATION : --location=LOCATION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta metastore federations update

```text
NAME
    gcloud beta metastore federations update - update a Dataproc Metastore
        federation

SYNOPSIS
    gcloud beta metastore federations update (FEDERATION : --location=LOCATION)
        (--update-backends=RANK=BACKEND --clear-backends
          | --remove-backends=RANK) [--async] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore federations add-iam-policy-binding

```text
NAME
    gcloud alpha metastore federations add-iam-policy-binding - add an IAM
        policy binding to a federation

SYNOPSIS
    gcloud alpha metastore federations add-iam-policy-binding
        (FEDERATION : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore federations create

```text
NAME
    gcloud alpha metastore federations create - create a Dataproc Metastore
        federation

SYNOPSIS
    gcloud alpha metastore federations create
        (FEDERATION : --location=LOCATION) --backends=RANK=BACKEND [--async]
        [--hive-metastore-version=HIVE_METASTORE_VERSION]
        [--labels=[KEY=VALUE,...]] [--tags=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore federations delete

```text
NAME
    gcloud alpha metastore federations delete - delete one or more Dataproc
        Metastore federations

SYNOPSIS
    gcloud alpha metastore federations delete
        (FEDERATIONS [FEDERATIONS ...] : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore federations describe

```text
NAME
    gcloud alpha metastore federations describe - describe a Dataproc Metastore
        federation

SYNOPSIS
    gcloud alpha metastore federations describe
        (FEDERATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore federations get-iam-policy

```text
NAME
    gcloud alpha metastore federations get-iam-policy - get the IAM policy for
        the federation

SYNOPSIS
    gcloud alpha metastore federations get-iam-policy
        (FEDERATION : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore federations list

```text
NAME
    gcloud alpha metastore federations list - list Dataproc Metastore
        federations

SYNOPSIS
    gcloud alpha metastore federations list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore federations remove-iam-policy-binding

```text
NAME
    gcloud alpha metastore federations remove-iam-policy-binding - remove an
        IAM policy binding from a federation

SYNOPSIS
    gcloud alpha metastore federations remove-iam-policy-binding
        (FEDERATION : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore federations set-iam-policy

```text
NAME
    gcloud alpha metastore federations set-iam-policy - set the IAM policy for
        the federation

SYNOPSIS
    gcloud alpha metastore federations set-iam-policy
        (FEDERATION : --location=LOCATION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore federations update

```text
NAME
    gcloud alpha metastore federations update - update a Dataproc Metastore
        federation

SYNOPSIS
    gcloud alpha metastore federations update
        (FEDERATION : --location=LOCATION)
        (--update-backends=RANK=BACKEND --clear-backends
          | --remove-backends=RANK) [--async] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud metastore federations add-iam-policy-binding` | `FEDERATION` | POSITIONAL ARGUMENTS | ID of the federation or fully qualified identifier for the federation. |
| `gcloud metastore federations add-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud metastore federations add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud metastore federations add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud metastore federations create` | `FEDERATION` | POSITIONAL ARGUMENTS | ID of the federation or fully qualified identifier for the federation. |
| `gcloud metastore federations create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud metastore federations create` | `--backends=RANK=BACKEND` | REQUIRED FLAGS | Backends from which the federation service serves metadata at query time. |
| `gcloud metastore federations create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud metastore federations create` | `--hive-metastore-version=HIVE_METASTORE_VERSION` | OPTIONAL FLAGS | Hive metastore schema version of the Metastore federation. |
| `gcloud metastore federations create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud metastore federations create` | `--tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of tag KEY=VALUE pairs to add. |
| `gcloud metastore federations delete` | `FEDERATIONS [FEDERATIONS ...]` | POSITIONAL ARGUMENTS | IDs of the federations or fully qualified identifiers for the federations. |
| `gcloud metastore federations delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location to which the federations belongs. |
| `gcloud metastore federations delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud metastore federations describe` | `FEDERATION` | POSITIONAL ARGUMENTS | ID of the federation or fully qualified identifier for the federation. |
| `gcloud metastore federations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud metastore federations get-iam-policy` | `FEDERATION` | POSITIONAL ARGUMENTS | ID of the federation or fully qualified identifier for the federation. |
| `gcloud metastore federations get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud metastore federations get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud metastore federations get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud metastore federations get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud metastore federations get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud metastore federations list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud metastore federations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud metastore federations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud metastore federations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud metastore federations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud metastore federations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud metastore federations remove-iam-policy-binding` | `FEDERATION` | POSITIONAL ARGUMENTS | ID of the federation or fully qualified identifier for the federation. |
| `gcloud metastore federations remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud metastore federations remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud metastore federations remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud metastore federations set-iam-policy` | `FEDERATION` | POSITIONAL ARGUMENTS | ID of the federation or fully qualified identifier for the federation. |
| `gcloud metastore federations set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud metastore federations set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud metastore federations update` | `FEDERATION` | POSITIONAL ARGUMENTS | ID of the federation or fully qualified identifier for the federation. |
| `gcloud metastore federations update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud metastore federations update` | `--update-backends=RANK=BACKEND` | REQUIRED FLAGS | Comma-separated list of metastore backends specified as a list of RANK=BACKEND pairs. |
| `gcloud metastore federations update` | `--clear-backends` | REQUIRED FLAGS | Clear existing metastore backends. --clear-backends must be used with --update-backends. |
| `gcloud metastore federations update` | `--remove-backends=RANK` | REQUIRED FLAGS | Comma-separated list of metastore backend keys to remove with the form RANK1,RANK2. |
| `gcloud metastore federations update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud metastore federations update` | `--update-labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud metastore federations update` | `--clear-labels` | OPTIONAL FLAGS | Remove all labels. |
| `gcloud metastore federations update` | `--remove-labels=[KEY,...]` | OPTIONAL FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`FEDERATION_ID`), also in their descriptions.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`FEDERATION_ID`), also in their descriptions.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs (IAM policy examples): the `gcloud metastore federations add-iam-policy-binding` / `gcloud metastore federations get-iam-policy` / `gcloud metastore federations remove-iam-policy-binding` examples name the resource by a short ID and omit `--location`, which the SYNOPSIS requires with it (the "To set the ... attribute" list of the help gives only a fully specified name, the flag or a property, and no default); these examples here add `--location=LOCATION` (Adapted).
- Caution (not in the official docs): the DESCRIPTION of `gcloud metastore federations get-iam-policy` says "The "etag" field should be removed to be used as set-iam-policy input". The `Policy` schema of the Dataproc Metastore API (`metastore` v1 Discovery document, revision 20260916) says "etag is used for optimistic concurrency control as a way to help prevent simultaneous updates of a policy from overwriting each other.", "systems are expected to put that etag in the request to setIamPolicy to ensure that their change will be applied to the same version of the policy." and "If you use IAM Conditions, you must include the etag field whenever you call setIamPolicy." This page keeps the help text verbatim and adds the Caution line before it; the `set-iam-policy` examples of the same group are removed (see the Removed line where the page has one). To replace a whole policy, keep the `etag` from `get-iam-policy` and follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies).
- Removed from the official examples: the `--clear-labels` examples in the flag descriptions of `gcloud metastore federations update` (`$ gcloud metastore federations update --clear-labels` and the one that adds `--update-labels`) give only the label flags, but the SYNOPSIS also requires `(--update-backends=RANK=BACKEND --clear-backends | --remove-backends=RANK)`, a group of which one must be specified; completing the examples would add `--update-backends` and `--clear-backends`, which change more than the labels (the help: "Clear existing metastore backends. --clear-backends must be used with --update-backends."). The examples are removed; to change the labels, run `update` with the change of that group that you intend, after checking the current values with `describe`.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/metastore/federations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
