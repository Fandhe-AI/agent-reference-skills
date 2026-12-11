---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai-platform/models
---

# gcloud ai-platform models

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ai-platform models add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and name the existing resources with placeholders (`MODEL_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud ai-platform models add-iam-policy-binding - add IAM policy binding
        for a model

SYNOPSIS
    gcloud ai-platform models add-iam-policy-binding MODEL --member=PRINCIPAL
        --role=ROLE [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add IAM policy binding to a model.

EXAMPLES
    To add an IAM policy binding for the role of roles/ml.admin for the user
    PRINCIPAL_EMAIL on a model with identifier MODEL_ID, run:

        $ gcloud ai-platform models add-iam-policy-binding MODEL_ID \
            --member='user:PRINCIPAL_EMAIL' --role='roles/ml.admin' \
            --project=PROJECT_ID

    To add an IAM policy binding for the role of roles/ml.admin to the service
    account SERVICE_ACCOUNT_EMAIL, run:

        $ gcloud ai-platform models add-iam-policy-binding MODEL_ID \
            --member='serviceAccount:SERVICE_ACCOUNT_EMAIL' \
            --role='roles/ml.admin' \
            --project=PROJECT_ID

    To add an IAM policy binding for the role of roles/ml.admin for all
    authenticated users on a model with identifier MODEL_ID, run:

        $ gcloud ai-platform models add-iam-policy-binding MODEL_ID \
            --member='allAuthenticatedUsers' --role='roles/ml.admin' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and principal types.

POSITIONAL ARGUMENTS
     MODEL
        Name of the model.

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
     --region=REGION
        Google Cloud region of the regional endpoint to use for this command.
        For the global endpoint, the region needs to be specified as global.

        Learn more about regional endpoints and see a list of available
        regions:
        https://cloud.google.com/ai-platform/prediction/docs/regional-endpoints

        REGION must be one of: global, asia-east1, asia-northeast1,
        asia-southeast1, australia-southeast1, europe-west1, europe-west2,
        europe-west3, europe-west4, northamerica-northeast1, us-central1,
        us-east1, us-east4, us-west1.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai-platform models add-iam-policy-binding

        $ gcloud beta ai-platform models add-iam-policy-binding
```

### gcloud ai-platform models create

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud ai-platform models create - create a new AI Platform model

SYNOPSIS
    gcloud ai-platform models create MODEL [--description=DESCRIPTION]
        [--enable-logging] [--labels=[KEY=VALUE,...]]
        [--region=REGION | --regions=REGION,[REGION,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new AI Platform model.

POSITIONAL ARGUMENTS
     MODEL
        Name of the model.

FLAGS
     --description=DESCRIPTION
        Description of the model.

     --enable-logging
        If set, enables StackDriver Logging for online prediction. These logs
        are like standard server access logs, containing information such as
        timestamps and latency for each request.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --region=REGION
          Google Cloud region of the regional endpoint to use for this command.

          If you specify this flag, do not specify --regions.

          If you specify --region=global, the model will be deployed to
          'us-central1' by default using the global endpoint. Please use
          --regions only if you want to change the region where the model will
          be deployed against the global endpoint.

          If both flags are unspecified and you don't set ai_platform/region,
          you will be prompted for region of the regional endpoint.

          Learn more about regional endpoints and see a list of available
          regions:
          https://cloud.google.com/ai-platform/prediction/docs/regional-endpoints

          REGION must be one of: global, asia-east1, asia-northeast1,
          asia-southeast1, australia-southeast1, europe-west1, europe-west2,
          europe-west3, europe-west4, northamerica-northeast1, us-central1,
          us-east1, us-east4, us-west1.

       --regions=REGION,[REGION,...]
          The Google Cloud region where the model will be deployed (currently
          only a single region is supported) against the global endpoint.

          If you specify this flag, do not specify --region.

          Defaults to 'us-central1' while using the global endpoint.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai-platform models create

        $ gcloud beta ai-platform models create
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; syntax reference only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (Caution above and Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```bash
gcloud ai-platform models create MODEL_ID
```

### gcloud ai-platform models delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud ai-platform models delete - delete an existing AI Platform model

SYNOPSIS
    gcloud ai-platform models delete MODEL [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete all models matching the regular expression vision[0-9]+, run:

        $ gcloud ai-platform models list --uri \
          --filter 'name ~ vision[0-9]+' | xargs -n 1 gcloud ai-platform \
          models delete \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     MODEL
        Name of the model.

FLAGS
     --region=REGION
        Google Cloud region of the regional endpoint to use for this command.
        For the global endpoint, the region needs to be specified as global.

        Learn more about regional endpoints and see a list of available
        regions:
        https://cloud.google.com/ai-platform/prediction/docs/regional-endpoints

        REGION must be one of: global, asia-east1, asia-northeast1,
        asia-southeast1, australia-southeast1, europe-west1, europe-west2,
        europe-west3, europe-west4, northamerica-northeast1, us-central1,
        us-east1, us-east4, us-west1.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai-platform models delete

        $ gcloud beta ai-platform models delete
```

### gcloud ai-platform models describe

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud ai-platform models describe - describe an existing AI Platform model

SYNOPSIS
    gcloud ai-platform models describe MODEL [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an existing AI Platform model.

    If you would like to see all versions of a model, use gcloud ai-platform
    versions list.

POSITIONAL ARGUMENTS
     MODEL
        Name of the model.

FLAGS
     --region=REGION
        Google Cloud region of the regional endpoint to use for this command.
        For the global endpoint, the region needs to be specified as global.

        Learn more about regional endpoints and see a list of available
        regions:
        https://cloud.google.com/ai-platform/prediction/docs/regional-endpoints

        REGION must be one of: global, asia-east1, asia-northeast1,
        asia-southeast1, australia-southeast1, europe-west1, europe-west2,
        europe-west3, europe-west4, northamerica-northeast1, us-central1,
        us-east1, us-east4, us-west1.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai-platform models describe

        $ gcloud beta ai-platform models describe
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; syntax reference only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (Caution above and Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```bash
gcloud ai-platform models describe MODEL_ID
```

### gcloud ai-platform models get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MODEL_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud ai-platform models get-iam-policy - get the IAM policy for a model

SYNOPSIS
    gcloud ai-platform models get-iam-policy MODEL [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gets the IAM policy for the given model.

    Returns an empty policy if the resource does not have a policy set.

EXAMPLES
    The following command gets the IAM policy for the model MODEL_ID:

        $ gcloud ai-platform models get-iam-policy MODEL_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Model resource - The AI Platform model to set IAM policy for. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument model on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MODEL
          ID of the model or fully qualified identifier for the model.

          To set the name attribute:
          + provide the argument model on the command line.

FLAGS
     --region=REGION
        Google Cloud region of the regional endpoint to use for this command.
        For the global endpoint, the region needs to be specified as global.

        Learn more about regional endpoints and see a list of available
        regions:
        https://cloud.google.com/ai-platform/prediction/docs/regional-endpoints

        REGION must be one of: global, asia-east1, asia-northeast1,
        asia-southeast1, australia-southeast1, europe-west1, europe-west2,
        europe-west3, europe-west4, northamerica-northeast1, us-central1,
        us-east1, us-east4, us-west1.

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

        $ gcloud alpha ai-platform models get-iam-policy

        $ gcloud beta ai-platform models get-iam-policy
```

### gcloud ai-platform models list

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud ai-platform models list - list existing AI Platform models

SYNOPSIS
    gcloud ai-platform models list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List existing AI Platform models.

FLAGS
     --region=REGION
        Google Cloud region of the regional endpoint to use for this command.
        For the global endpoint, the region needs to be specified as global.

        Learn more about regional endpoints and see a list of available
        regions:
        https://cloud.google.com/ai-platform/prediction/docs/regional-endpoints

        REGION must be one of: global, asia-east1, asia-northeast1,
        asia-southeast1, australia-southeast1, europe-west1, europe-west2,
        europe-west3, europe-west4, northamerica-northeast1, us-central1,
        us-east1, us-east4, us-west1.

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

        $ gcloud alpha ai-platform models list

        $ gcloud beta ai-platform models list
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; syntax reference only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (Caution above and Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```bash
gcloud ai-platform models list
```

### gcloud ai-platform models remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains and name the existing resources with placeholders (`MODEL_ID`), also in their descriptions; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud ai-platform models remove-iam-policy-binding - remove IAM policy
        binding for a model

SYNOPSIS
    gcloud ai-platform models remove-iam-policy-binding MODEL
        --member=PRINCIPAL --role=ROLE [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Removes a policy binding from an AI Platform Model. One binding consists of
    a member, a role and an optional condition. See $ gcloud ai-platform models
    get-iam-policy for examples of how to specify a model resource.

EXAMPLES
    To remove an IAM policy binding for the role of roles/ml.admin for the user
    PRINCIPAL_EMAIL on model with identifier MODEL_ID, run:

        $ gcloud ai-platform models remove-iam-policy-binding MODEL_ID \
            --member='user:PRINCIPAL_EMAIL' --role='roles/ml.admin' \
            --project=PROJECT_ID

    To remove an IAM policy binding for the role of roles/ml.admin from all
    authenticated users on model MODEL_ID, run:

        $ gcloud ai-platform models remove-iam-policy-binding MODEL_ID \
            --member='allAuthenticatedUsers' --role='roles/ml.admin' \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Model resource - The AI Platform model for which to remove IAM policy
     binding from. This represents a Cloud resource. (NOTE) Some attributes are
     not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument model on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MODEL
          ID of the model or fully qualified identifier for the model.

          To set the name attribute:
          + provide the argument model on the command line.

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
     --region=REGION
        Google Cloud region of the regional endpoint to use for this command.
        For the global endpoint, the region needs to be specified as global.

        Learn more about regional endpoints and see a list of available
        regions:
        https://cloud.google.com/ai-platform/prediction/docs/regional-endpoints

        REGION must be one of: global, asia-east1, asia-northeast1,
        asia-southeast1, australia-southeast1, europe-west1, europe-west2,
        europe-west3, europe-west4, northamerica-northeast1, us-central1,
        us-east1, us-east4, us-west1.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai-platform models remove-iam-policy-binding

        $ gcloud beta ai-platform models remove-iam-policy-binding
```

### gcloud ai-platform models set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud ai-platform models set-iam-policy - set the IAM policy for a model

SYNOPSIS
    gcloud ai-platform models set-iam-policy MODEL POLICY_FILE
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for the given model as defined in a JSON or YAML file.

    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Model resource - The AI Platform model to set IAM policy for. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument model on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MODEL
          ID of the model or fully qualified identifier for the model.

          To set the name attribute:
          + provide the argument model on the command line.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

FLAGS
     --region=REGION
        Google Cloud region of the regional endpoint to use for this command.
        For the global endpoint, the region needs to be specified as global.

        Learn more about regional endpoints and see a list of available
        regions:
        https://cloud.google.com/ai-platform/prediction/docs/regional-endpoints

        REGION must be one of: global, asia-east1, asia-northeast1,
        asia-southeast1, australia-southeast1, europe-west1, europe-west2,
        europe-west3, europe-west4, northamerica-northeast1, us-central1,
        us-east1, us-east4, us-west1.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai-platform models set-iam-policy

        $ gcloud beta ai-platform models set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud ai-platform models get-iam-policy MODEL_ID \
    --project=PROJECT_ID
```

### gcloud ai-platform models update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`MODEL --project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud ai-platform models update - update an existing AI Platform model

SYNOPSIS
    gcloud ai-platform models update MODEL [--description=DESCRIPTION]
        [--region=REGION] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an existing AI Platform model.

POSITIONAL ARGUMENTS
     MODEL
        Name of the model.

FLAGS
     --description=DESCRIPTION
        Description of the model.

     --region=REGION
        Google Cloud region of the regional endpoint to use for this command.
        For the global endpoint, the region needs to be specified as global.

        Learn more about regional endpoints and see a list of available
        regions:
        https://cloud.google.com/ai-platform/prediction/docs/regional-endpoints

        REGION must be one of: global, asia-east1, asia-northeast1,
        asia-southeast1, australia-southeast1, europe-west1, europe-west2,
        europe-west3, europe-west4, northamerica-northeast1, us-central1,
        us-east1, us-east4, us-west1.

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

              $ gcloud ai-platform models update MODEL --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud ai-platform models update MODEL --project=PROJECT_ID --clear-labels \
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

NOTES
    These variants are also available:

        $ gcloud alpha ai-platform models update

        $ gcloud beta ai-platform models update
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; it also passes `--description=DESCRIPTION`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; syntax reference only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (Caution above and Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```bash
gcloud ai-platform models update MODEL_ID \
    --description=DESCRIPTION
```

### gcloud beta ai-platform models add-iam-policy-binding

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform models add-iam-policy-binding - add IAM policy
        binding for a model

SYNOPSIS
    gcloud beta ai-platform models add-iam-policy-binding MODEL
        --member=PRINCIPAL --role=ROLE [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai-platform models create

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform models create - create a new AI Platform model

SYNOPSIS
    gcloud beta ai-platform models create MODEL [--description=DESCRIPTION]
        [--enable-console-logging] [--enable-logging]
        [--labels=[KEY=VALUE,...]]
        [--region=REGION | --regions=REGION,[REGION,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai-platform models delete

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform models delete - delete an existing AI Platform
        model

SYNOPSIS
    gcloud beta ai-platform models delete MODEL [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai-platform models describe

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform models describe - describe an existing AI Platform
        model

SYNOPSIS
    gcloud beta ai-platform models describe MODEL [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai-platform models get-iam-policy

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform models get-iam-policy - get the IAM policy for a
        model

SYNOPSIS
    gcloud beta ai-platform models get-iam-policy MODEL [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai-platform models list

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform models list - list existing AI Platform models

SYNOPSIS
    gcloud beta ai-platform models list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai-platform models remove-iam-policy-binding

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform models remove-iam-policy-binding - remove IAM
        policy binding for a model

SYNOPSIS
    gcloud beta ai-platform models remove-iam-policy-binding MODEL
        --member=PRINCIPAL --role=ROLE [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai-platform models set-iam-policy

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform models set-iam-policy - set the IAM policy for a
        model

SYNOPSIS
    gcloud beta ai-platform models set-iam-policy MODEL POLICY_FILE
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai-platform models update

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform models update - update an existing AI Platform
        model

SYNOPSIS
    gcloud beta ai-platform models update MODEL [--description=DESCRIPTION]
        [--region=REGION] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai-platform models add-iam-policy-binding

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform models add-iam-policy-binding - add IAM policy
        binding for a model

SYNOPSIS
    gcloud alpha ai-platform models add-iam-policy-binding MODEL
        --member=PRINCIPAL --role=ROLE [--region=REGION]
        [--condition=[KEY=VALUE,...] | --condition-from-file=PATH_TO_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai-platform models create

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform models create - create a new AI Platform model

SYNOPSIS
    gcloud alpha ai-platform models create MODEL [--description=DESCRIPTION]
        [--enable-console-logging] [--enable-logging]
        [--labels=[KEY=VALUE,...]]
        [--region=REGION | --regions=REGION,[REGION,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai-platform models delete

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform models delete - delete an existing AI Platform
        model

SYNOPSIS
    gcloud alpha ai-platform models delete MODEL [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai-platform models describe

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform models describe - describe an existing AI Platform
        model

SYNOPSIS
    gcloud alpha ai-platform models describe MODEL [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai-platform models get-iam-policy

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform models get-iam-policy - get the IAM policy for a
        model

SYNOPSIS
    gcloud alpha ai-platform models get-iam-policy MODEL [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai-platform models list

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform models list - list existing AI Platform models

SYNOPSIS
    gcloud alpha ai-platform models list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai-platform models remove-iam-policy-binding

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform models remove-iam-policy-binding - remove IAM
        policy binding for a model

SYNOPSIS
    gcloud alpha ai-platform models remove-iam-policy-binding MODEL
        --member=PRINCIPAL --role=ROLE [--region=REGION]
        [--all | --condition=[KEY=VALUE,...]
          | --condition-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai-platform models set-iam-policy

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform models set-iam-policy - set the IAM policy for a
        model

SYNOPSIS
    gcloud alpha ai-platform models set-iam-policy MODEL POLICY_FILE
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai-platform models update

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform models update - update an existing AI Platform
        model

SYNOPSIS
    gcloud alpha ai-platform models update MODEL [--description=DESCRIPTION]
        [--region=REGION] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ai-platform models add-iam-policy-binding` | `MODEL` | POSITIONAL ARGUMENTS | Name of the model. |
| `gcloud ai-platform models add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud ai-platform models add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud ai-platform models add-iam-policy-binding` | `--region=REGION` | OPTIONAL FLAGS | Google Cloud region of the regional endpoint to use for this command. |
| `gcloud ai-platform models create` | `MODEL` | POSITIONAL ARGUMENTS | Name of the model. |
| `gcloud ai-platform models create` | `--description=DESCRIPTION` | FLAGS | Description of the model. |
| `gcloud ai-platform models create` | `--enable-logging` | FLAGS | If set, enables StackDriver Logging for online prediction. |
| `gcloud ai-platform models create` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud ai-platform models create` | `--region=REGION` | FLAGS | Google Cloud region of the regional endpoint to use for this command. |
| `gcloud ai-platform models create` | `--regions=REGION,[REGION,...]` | FLAGS | The Google Cloud region where the model will be deployed (currently only a single region is supported) against the global endpoint. |
| `gcloud ai-platform models delete` | `MODEL` | POSITIONAL ARGUMENTS | Name of the model. |
| `gcloud ai-platform models delete` | `--region=REGION` | FLAGS | Google Cloud region of the regional endpoint to use for this command. |
| `gcloud ai-platform models describe` | `MODEL` | POSITIONAL ARGUMENTS | Name of the model. |
| `gcloud ai-platform models describe` | `--region=REGION` | FLAGS | Google Cloud region of the regional endpoint to use for this command. |
| `gcloud ai-platform models get-iam-policy` | `MODEL` | POSITIONAL ARGUMENTS | ID of the model or fully qualified identifier for the model. |
| `gcloud ai-platform models get-iam-policy` | `--region=REGION` | FLAGS | Google Cloud region of the regional endpoint to use for this command. |
| `gcloud ai-platform models get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud ai-platform models get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud ai-platform models get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud ai-platform models get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud ai-platform models list` | `--region=REGION` | FLAGS | Google Cloud region of the regional endpoint to use for this command. |
| `gcloud ai-platform models list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud ai-platform models list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud ai-platform models list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud ai-platform models list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud ai-platform models list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud ai-platform models remove-iam-policy-binding` | `MODEL` | POSITIONAL ARGUMENTS | ID of the model or fully qualified identifier for the model. |
| `gcloud ai-platform models remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud ai-platform models remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud ai-platform models remove-iam-policy-binding` | `--region=REGION` | OPTIONAL FLAGS | Google Cloud region of the regional endpoint to use for this command. |
| `gcloud ai-platform models set-iam-policy` | `MODEL` | POSITIONAL ARGUMENTS | ID of the model or fully qualified identifier for the model. |
| `gcloud ai-platform models set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud ai-platform models set-iam-policy` | `--region=REGION` | FLAGS | Google Cloud region of the regional endpoint to use for this command. |
| `gcloud ai-platform models update` | `MODEL` | POSITIONAL ARGUMENTS | Name of the model. |
| `gcloud ai-platform models update` | `--description=DESCRIPTION` | FLAGS | Description of the model. |
| `gcloud ai-platform models update` | `--region=REGION` | FLAGS | Google Cloud region of the regional endpoint to use for this command. |
| `gcloud ai-platform models update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud ai-platform models update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud ai-platform models update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud ai-platform models create` / `gcloud ai-platform models describe` / `gcloud ai-platform models list` / `gcloud ai-platform models update` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. These examples, like the help text, are a reference for the command syntax only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (see the Caution lines and the About line); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill). The minimal example of `gcloud ai-platform models update` also passes `--description=DESCRIPTION`, the first update flag in the SYNOPSIS that takes a single value, as the field to change; use the update flags on this page for other fields.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`MODEL_ID`), also in their descriptions.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. On this page the examples are a reference for the command syntax only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (see the Caution lines and the About line); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud ai-platform models update` (added: `MODEL --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- About `gcloud ai-platform`: its commands manage resources of AI Platform Training & Prediction (`ml.googleapis.com`; `api_lib/ml_engine` of Google Cloud CLI 593.0.0 calls `apis.GetClientInstance('ml', 'v1')`, and the group docstring in `surface/ai_platform/__init__.py` is "Manage AI Platform jobs and models."). The service has been shut down: the VPC Service Controls page of supported products (https://docs.cloud.google.com/vpc-service-controls/docs/supported-products, retrieved 2026-11-27) says for AI Platform Prediction "This legacy version of AI Platform Prediction is deprecated and will no longer be available on Google Cloud after January 31, 2025. All models, associated metadata, and deployments will be deleted after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform to get new machine learning features that are unavailable in AI Platform." and for AI Platform Training "This legacy version of AI Platform Training is deprecated and will no longer be available on Google Cloud after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform Managed Training to get new machine learning features that are unavailable in AI Platform." The examples on this page are a reference for the command syntax of Google Cloud CLI 593.0.0, which still has the `ai-platform` group; they cannot be run against the service after January 31, 2025. For resources of Agent Platform (Vertex AI, `aiplatform.googleapis.com`), use the `gcloud ai` commands such as `custom-jobs`, `models` and `endpoints` (the `gcloud/ai/` category of this skill). The AI Platform documentation (for example https://docs.cloud.google.com/ai-platform/training/docs/overview) redirected to https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning when checked on 2026-11-27 (HTTP 301).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, `test-proj1@example.domain.com`, addresses on real email domains rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com`, `SERVICE_ACCOUNT_EMAIL` for `test-proj1@example.domain.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Broad access: the third `add-iam-policy-binding` example ("for all authenticated users on a model with identifier my_model") grants `roles/ml.admin` to `allAuthenticatedUsers`, which the `--member` description defines as anyone who is authenticated with a Google account or a service account; for real models grant the role to a specific `user:` or `serviceAccount:` principal as in the first two examples.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai-platform/models (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
