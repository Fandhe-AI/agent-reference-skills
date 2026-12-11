---
source: https://docs.cloud.google.com/sdk/gcloud/reference/observability/buckets
---

# gcloud observability buckets

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud observability buckets create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability buckets create - create a bucket

SYNOPSIS
    gcloud observability buckets create (BUCKET : --location=LOCATION)
        [--async] [--cmek-settings-kms-key=CMEK_SETTINGS_KMS_KEY]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an Observability Bucket.

EXAMPLES
    To create a bucket, run:

        $ gcloud observability buckets create my-bucket \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Bucket resource - Identifier. Name of the bucket. The format is:

         projects/[PROJECT_ID]/locations/[LOCATION]/buckets/[BUCKET_ID] The arguments in this group can be used to specify the attributes of this resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument bucket on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BUCKET
          ID of the bucket or fully qualified identifier for the bucket.

          To set the bucket attribute:
          + provide the argument bucket on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the bucket resource.

          To set the location attribute:
          + provide the argument bucket on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     Settings for configuring CMEK for a bucket.

     --cmek-settings-kms-key=CMEK_SETTINGS_KMS_KEY
        The resource name for the configured Cloud KMS key. The format is:

            projects/[PROJECT_ID]/locations/[LOCATION]/keyRings/[KEYRING]/cryptoKeys/[KEY]

        For example:

            projects/my-project/locations/us-central1/keyRings/my-ring/cryptoKeys/my-key

     --description=DESCRIPTION
        Description of the bucket.

     --display-name=DISPLAY_NAME
        User friendly display name.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    This variant is also available:

        $ gcloud beta observability buckets create
```

### gcloud observability buckets datasets describe

Adapted (not in the official docs): in this help text, the `gcloud observability buckets datasets describe` example adds the arguments that the SYNOPSIS requires (`DATASET --bucket=BUCKET --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability buckets datasets describe - describe datasets

SYNOPSIS
    gcloud observability buckets datasets describe
        (DATASET : --bucket=BUCKET --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a dataset

EXAMPLES
    To describe the dataset, run:

        $ gcloud observability buckets datasets describe DATASET --bucket=BUCKET --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Dataset resource - Name of the dataset to retrieve. The format is:

         projects/[PROJECT_ID]/locations/[LOCATION]/buckets/[BUCKET_ID]/datasets/[DATASET_ID] The arguments in this group can be used to specify the attributes of this resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument dataset on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATASET
          ID of the dataset or fully qualified identifier for the dataset.

          To set the dataset attribute:
          + provide the argument dataset on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --bucket=BUCKET
          The bucket id of the dataset resource.

          To set the bucket attribute:
          + provide the argument dataset on the command line with a fully
            specified name;
          + provide the argument --bucket on the command line.

       --location=LOCATION
          The location id of the dataset resource.

          To set the location attribute:
          + provide the argument dataset on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    This variant is also available:

        $ gcloud beta observability buckets datasets describe
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud observability buckets datasets describe DATASET \
    --bucket=BUCKET \
    --location=LOCATION
```

### gcloud observability buckets datasets links create

Adapted (not in the official docs): in this help text, the `gcloud observability buckets datasets links create` example adds the arguments that the SYNOPSIS requires (`LINK --bucket=BUCKET --dataset=DATASET --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability buckets datasets links create - create links

SYNOPSIS
    gcloud observability buckets datasets links create
        (LINK : --bucket=BUCKET --dataset=DATASET --location=LOCATION)
        [--async] [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a link

EXAMPLES
    To create the link, run:

        $ gcloud observability buckets datasets links create LINK --bucket=BUCKET --dataset=DATASET --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Link resource - Identifier. Name of the link. The format is:

         projects/[PROJECT_ID]/locations/[LOCATION]/buckets/[BUCKET_ID]/datasets/[DATASET_ID]/links/[LINK_ID] The arguments in this group can be used to specify the attributes of this resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument link on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       LINK
          ID of the link or fully qualified identifier for the link.

          To set the link attribute:
          + provide the argument link on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --bucket=BUCKET
          The bucket id of the link resource.

          To set the bucket attribute:
          + provide the argument link on the command line with a fully
            specified name;
          + provide the argument --bucket on the command line.

       --dataset=DATASET
          The dataset id of the link resource.

          To set the dataset attribute:
          + provide the argument link on the command line with a fully
            specified name;
          + provide the argument --dataset on the command line.

       --location=LOCATION
          The location id of the link resource.

          To set the location attribute:
          + provide the argument link on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Description of the link.

     --display-name=DISPLAY_NAME
        A user friendly display name.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    This variant is also available:

        $ gcloud beta observability buckets datasets links create
```

### gcloud observability buckets datasets links delete

Adapted (not in the official docs): in this help text, the `gcloud observability buckets datasets links delete` example adds the arguments that the SYNOPSIS requires (`LINK --bucket=BUCKET --dataset=DATASET --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability buckets datasets links delete - delete links

SYNOPSIS
    gcloud observability buckets datasets links delete
        (LINK : --bucket=BUCKET --dataset=DATASET --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a link

EXAMPLES
    To delete the link, run:

        $ gcloud observability buckets datasets links delete LINK --bucket=BUCKET --dataset=DATASET --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Link resource - Name of the link to delete. The format is:

         projects/[PROJECT_ID]/locations/[LOCATION]/buckets/[BUCKET_ID]/datasets/[DATASET_ID]/links/[LINK_ID] The arguments in this group can be used to specify the attributes of this resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument link on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       LINK
          ID of the link or fully qualified identifier for the link.

          To set the link attribute:
          + provide the argument link on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --bucket=BUCKET
          The bucket id of the link resource.

          To set the bucket attribute:
          + provide the argument link on the command line with a fully
            specified name;
          + provide the argument --bucket on the command line.

       --dataset=DATASET
          The dataset id of the link resource.

          To set the dataset attribute:
          + provide the argument link on the command line with a fully
            specified name;
          + provide the argument --dataset on the command line.

       --location=LOCATION
          The location id of the link resource.

          To set the location attribute:
          + provide the argument link on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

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

API REFERENCE
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    This variant is also available:

        $ gcloud beta observability buckets datasets links delete
```

### gcloud observability buckets datasets links describe

Adapted (not in the official docs): in this help text, the `gcloud observability buckets datasets links describe` example adds the arguments that the SYNOPSIS requires (`LINK --bucket=BUCKET --dataset=DATASET --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability buckets datasets links describe - describe links

SYNOPSIS
    gcloud observability buckets datasets links describe
        (LINK : --bucket=BUCKET --dataset=DATASET --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a link

EXAMPLES
    To describe the link, run:

        $ gcloud observability buckets datasets links describe LINK --bucket=BUCKET --dataset=DATASET --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Link resource - Name of the link to retrieve. The format is:

         projects/[PROJECT_ID]/locations/[LOCATION]/buckets/[BUCKET_ID]/datasets/[DATASET_ID]/links/[LINK_ID] The arguments in this group can be used to specify the attributes of this resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument link on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       LINK
          ID of the link or fully qualified identifier for the link.

          To set the link attribute:
          + provide the argument link on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --bucket=BUCKET
          The bucket id of the link resource.

          To set the bucket attribute:
          + provide the argument link on the command line with a fully
            specified name;
          + provide the argument --bucket on the command line.

       --dataset=DATASET
          The dataset id of the link resource.

          To set the dataset attribute:
          + provide the argument link on the command line with a fully
            specified name;
          + provide the argument --dataset on the command line.

       --location=LOCATION
          The location id of the link resource.

          To set the location attribute:
          + provide the argument link on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    This variant is also available:

        $ gcloud beta observability buckets datasets links describe
```

### gcloud observability buckets datasets links list

Adapted (not in the official docs): in this help text, the `gcloud observability buckets datasets links list` example adds the arguments that the SYNOPSIS requires (`--dataset=DATASET --bucket=BUCKET --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability buckets datasets links list - list links

SYNOPSIS
    gcloud observability buckets datasets links list
        (--dataset=DATASET : --bucket=BUCKET --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List links

EXAMPLES
    To list all links, run:

        $ gcloud observability buckets datasets links list --dataset=DATASET --bucket=BUCKET --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     Dataset resource - The parent dataset that owns this collection of links.
     The format is:

         projects/[PROJECT_ID]/locations/[LOCATION]/buckets/[BUCKET_ID]/datasets/[DATASET_ID] The arguments in this group can be used to specify the attributes of this resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --dataset on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --dataset=DATASET
          ID of the dataset or fully qualified identifier for the dataset.

          To set the dataset attribute:
          + provide the argument --dataset on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --bucket=BUCKET
          The bucket id of the dataset resource.

          To set the bucket attribute:
          + provide the argument --dataset on the command line with a fully
            specified name;
          + provide the argument --bucket on the command line.

       --location=LOCATION
          The location id of the dataset resource.

          To set the location attribute:
          + provide the argument --dataset on the command line with a fully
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
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    This variant is also available:

        $ gcloud beta observability buckets datasets links list
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud observability buckets datasets links list \
    --dataset=DATASET \
    --bucket=BUCKET \
    --location=LOCATION
```

### gcloud observability buckets datasets links update

Adapted (not in the official docs): in this help text, the `gcloud observability buckets datasets links update` example adds the arguments that the SYNOPSIS requires and a field to change (`LINK --bucket=BUCKET --dataset=DATASET --location=LOCATION --description=DESCRIPTION`) and the target project (`--project=PROJECT_ID`), and its description is changed to match those arguments; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability buckets datasets links update - update links

SYNOPSIS
    gcloud observability buckets datasets links update
        (LINK : --bucket=BUCKET --dataset=DATASET --location=LOCATION)
        [--async] [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a link

EXAMPLES
    To update the description of the link, run:

        $ gcloud observability buckets datasets links update LINK --bucket=BUCKET --dataset=DATASET --location=LOCATION --description=DESCRIPTION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Link resource - Identifier. Name of the link. The format is:

         projects/[PROJECT_ID]/locations/[LOCATION]/buckets/[BUCKET_ID]/datasets/[DATASET_ID]/links/[LINK_ID] The arguments in this group can be used to specify the attributes of this resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument link on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       LINK
          ID of the link or fully qualified identifier for the link.

          To set the link attribute:
          + provide the argument link on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --bucket=BUCKET
          The bucket id of the link resource.

          To set the bucket attribute:
          + provide the argument link on the command line with a fully
            specified name;
          + provide the argument --bucket on the command line.

       --dataset=DATASET
          The dataset id of the link resource.

          To set the dataset attribute:
          + provide the argument link on the command line with a fully
            specified name;
          + provide the argument --dataset on the command line.

       --location=LOCATION
          The location id of the link resource.

          To set the location attribute:
          + provide the argument link on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Description of the link.

     --display-name=DISPLAY_NAME
        A user friendly display name.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    This variant is also available:

        $ gcloud beta observability buckets datasets links update
```

### gcloud observability buckets datasets list

Adapted (not in the official docs): in this help text, the `gcloud observability buckets datasets list` example adds the arguments that the SYNOPSIS requires (`--bucket=BUCKET --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability buckets datasets list - list datasets

SYNOPSIS
    gcloud observability buckets datasets list
        (--bucket=BUCKET : --location=LOCATION) [--show-deleted]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List datasets

EXAMPLES
    To list all datasets, run:

        $ gcloud observability buckets datasets list --bucket=BUCKET --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     Bucket resource - The parent bucket that owns this collection of datasets.
     The format is:

         projects/[PROJECT_ID]/locations/[LOCATION]/buckets/[BUCKET_ID] The arguments in this group can be used to specify the attributes of this resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --bucket on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --bucket=BUCKET
          ID of the bucket or fully qualified identifier for the bucket.

          To set the bucket attribute:
          + provide the argument --bucket on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location id of the bucket resource.

          To set the location attribute:
          + provide the argument --bucket on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --show-deleted
        If true, then the response will include deleted datasets.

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
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    This variant is also available:

        $ gcloud beta observability buckets datasets list
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud observability buckets datasets list \
    --bucket=BUCKET \
    --location=LOCATION
```

### gcloud observability buckets datasets views describe

Adapted (not in the official docs): in this help text, the `gcloud observability buckets datasets views describe` example adds the arguments that the SYNOPSIS requires (`VIEW --bucket=BUCKET --dataset=DATASET --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability buckets datasets views describe - describe views

SYNOPSIS
    gcloud observability buckets datasets views describe
        (VIEW : --bucket=BUCKET --dataset=DATASET --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a view

EXAMPLES
    To describe the view, run:

        $ gcloud observability buckets datasets views describe VIEW --bucket=BUCKET --dataset=DATASET --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     View resource - Name of the view to retrieve. The format is:

         projects/[PROJECT_ID]/locations/[LOCATION]/buckets/[BUCKET_ID]/datasets/[DATASET_ID]/views/[VIEW_ID] The arguments in this group can be used to specify the attributes of this resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument view on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       VIEW
          ID of the view or fully qualified identifier for the view.

          To set the view attribute:
          + provide the argument view on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --bucket=BUCKET
          The bucket id of the view resource.

          To set the bucket attribute:
          + provide the argument view on the command line with a fully
            specified name;
          + provide the argument --bucket on the command line.

       --dataset=DATASET
          The dataset id of the view resource.

          To set the dataset attribute:
          + provide the argument view on the command line with a fully
            specified name;
          + provide the argument --dataset on the command line.

       --location=LOCATION
          The location id of the view resource.

          To set the location attribute:
          + provide the argument view on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    This variant is also available:

        $ gcloud beta observability buckets datasets views describe
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud observability buckets datasets views describe VIEW \
    --bucket=BUCKET \
    --dataset=DATASET \
    --location=LOCATION
```

### gcloud observability buckets datasets views list

Adapted (not in the official docs): in this help text, the `gcloud observability buckets datasets views list` example adds the arguments that the SYNOPSIS requires (`--dataset=DATASET --bucket=BUCKET --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability buckets datasets views list - list views

SYNOPSIS
    gcloud observability buckets datasets views list
        (--dataset=DATASET : --bucket=BUCKET --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List views

EXAMPLES
    To list all views, run:

        $ gcloud observability buckets datasets views list --dataset=DATASET --bucket=BUCKET --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     Dataset resource - Dataset whose views are to be listed. The format is:

         projects/[PROJECT_ID]/locations/[LOCATION]/buckets/[BUCKET_ID]/datasets/[DATASET_ID] The arguments in this group can be used to specify the attributes of this resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --dataset on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --dataset=DATASET
          ID of the dataset or fully qualified identifier for the dataset.

          To set the dataset attribute:
          + provide the argument --dataset on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --bucket=BUCKET
          The bucket id of the dataset resource.

          To set the bucket attribute:
          + provide the argument --dataset on the command line with a fully
            specified name;
          + provide the argument --bucket on the command line.

       --location=LOCATION
          The location id of the dataset resource.

          To set the location attribute:
          + provide the argument --dataset on the command line with a fully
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
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    This variant is also available:

        $ gcloud beta observability buckets datasets views list
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud observability buckets datasets views list \
    --dataset=DATASET \
    --bucket=BUCKET \
    --location=LOCATION
```

### gcloud observability buckets describe

Adapted (not in the official docs): in this help text, the `gcloud observability buckets describe` example adds the arguments that the SYNOPSIS requires (`BUCKET --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability buckets describe - describe buckets

SYNOPSIS
    gcloud observability buckets describe (BUCKET : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a bucket

EXAMPLES
    To describe the bucket, run:

        $ gcloud observability buckets describe BUCKET --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Bucket resource - Name of the bucket to retrieve. The format is:

         projects/[PROJECT_ID]/locations/[LOCATION]/buckets/[BUCKET_ID] The arguments in this group can be used to specify the attributes of this resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument bucket on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BUCKET
          ID of the bucket or fully qualified identifier for the bucket.

          To set the bucket attribute:
          + provide the argument bucket on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the bucket resource.

          To set the location attribute:
          + provide the argument bucket on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    This variant is also available:

        $ gcloud beta observability buckets describe
```

### gcloud observability buckets list

Adapted (not in the official docs): in this help text, the `gcloud observability buckets list` example adds the arguments that the SYNOPSIS requires (`--location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability buckets list - list buckets

SYNOPSIS
    gcloud observability buckets list --location=LOCATION [--show-deleted]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List buckets

EXAMPLES
    To list all buckets, run:

        $ gcloud observability buckets list --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     Location resource - The parent, which owns this collection of buckets. The
     format is:

         projects/[PROJECT_ID]/locations/[LOCATION] This represents a Cloud resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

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

FLAGS
     --show-deleted
        If true, then the response will include deleted buckets.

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
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    This variant is also available:

        $ gcloud beta observability buckets list
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud observability buckets list \
    --location=LOCATION
```

### gcloud observability buckets update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BUCKET_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud observability buckets update - update a bucket

SYNOPSIS
    gcloud observability buckets update (BUCKET : --location=LOCATION)
        [--async] [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--clear-cmek-settings --cmek-settings-kms-key=CMEK_SETTINGS_KMS_KEY]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an Observability Bucket.

EXAMPLES
    To update a bucket, run:

        $ gcloud observability buckets update BUCKET_ID \
            --location=us-central1 --display-name="My Bucket" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Bucket resource - Identifier. Name of the bucket. The format is:

         projects/[PROJECT_ID]/locations/[LOCATION]/buckets/[BUCKET_ID] The arguments in this group can be used to specify the attributes of this resource. (NOTE) Some attributes are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument bucket on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       BUCKET
          ID of the bucket or fully qualified identifier for the bucket.

          To set the bucket attribute:
          + provide the argument bucket on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the bucket resource.

          To set the location attribute:
          + provide the argument bucket on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Description of the bucket.

     --display-name=DISPLAY_NAME
        User friendly display name.

     Settings for configuring CMEK for a bucket.

     --clear-cmek-settings
        Set bucket.cmekSettings back to default value.

     --cmek-settings-kms-key=CMEK_SETTINGS_KMS_KEY
        The resource name for the configured Cloud KMS key. The format is:

            projects/[PROJECT_ID]/locations/[LOCATION]/keyRings/[KEYRING]/cryptoKeys/[KEY]

        For example:

            projects/my-project/locations/us-central1/keyRings/my-ring/cryptoKeys/my-key

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the observability/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/stackdriver/docs/

NOTES
    This variant is also available:

        $ gcloud beta observability buckets update
```

### gcloud beta observability buckets create

```text
NAME
    gcloud beta observability buckets create - create a bucket

SYNOPSIS
    gcloud beta observability buckets create (BUCKET : --location=LOCATION)
        [--async] [--cmek-settings-kms-key=CMEK_SETTINGS_KMS_KEY]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta observability buckets datasets describe

```text
NAME
    gcloud beta observability buckets datasets describe - describe datasets

SYNOPSIS
    gcloud beta observability buckets datasets describe
        (DATASET : --bucket=BUCKET --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta observability buckets datasets links create

```text
NAME
    gcloud beta observability buckets datasets links create - create links

SYNOPSIS
    gcloud beta observability buckets datasets links create
        (LINK : --bucket=BUCKET --dataset=DATASET --location=LOCATION)
        [--async] [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta observability buckets datasets links delete

```text
NAME
    gcloud beta observability buckets datasets links delete - delete links

SYNOPSIS
    gcloud beta observability buckets datasets links delete
        (LINK : --bucket=BUCKET --dataset=DATASET --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta observability buckets datasets links describe

```text
NAME
    gcloud beta observability buckets datasets links describe - describe links

SYNOPSIS
    gcloud beta observability buckets datasets links describe
        (LINK : --bucket=BUCKET --dataset=DATASET --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta observability buckets datasets links list

```text
NAME
    gcloud beta observability buckets datasets links list - list links

SYNOPSIS
    gcloud beta observability buckets datasets links list
        (--dataset=DATASET : --bucket=BUCKET --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta observability buckets datasets links update

```text
NAME
    gcloud beta observability buckets datasets links update - update links

SYNOPSIS
    gcloud beta observability buckets datasets links update
        (LINK : --bucket=BUCKET --dataset=DATASET --location=LOCATION)
        [--async] [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta observability buckets datasets list

```text
NAME
    gcloud beta observability buckets datasets list - list datasets

SYNOPSIS
    gcloud beta observability buckets datasets list
        (--bucket=BUCKET : --location=LOCATION) [--show-deleted]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta observability buckets datasets views describe

```text
NAME
    gcloud beta observability buckets datasets views describe - describe views

SYNOPSIS
    gcloud beta observability buckets datasets views describe
        (VIEW : --bucket=BUCKET --dataset=DATASET --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta observability buckets datasets views list

```text
NAME
    gcloud beta observability buckets datasets views list - list views

SYNOPSIS
    gcloud beta observability buckets datasets views list
        (--dataset=DATASET : --bucket=BUCKET --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta observability buckets describe

```text
NAME
    gcloud beta observability buckets describe - describe buckets

SYNOPSIS
    gcloud beta observability buckets describe (BUCKET : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta observability buckets list

```text
NAME
    gcloud beta observability buckets list - list buckets

SYNOPSIS
    gcloud beta observability buckets list --location=LOCATION [--show-deleted]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta observability buckets update

```text
NAME
    gcloud beta observability buckets update - update a bucket

SYNOPSIS
    gcloud beta observability buckets update (BUCKET : --location=LOCATION)
        [--async] [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--clear-cmek-settings --cmek-settings-kms-key=CMEK_SETTINGS_KMS_KEY]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud observability buckets create` | `BUCKET` | POSITIONAL ARGUMENTS | ID of the bucket or fully qualified identifier for the bucket. |
| `gcloud observability buckets create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the bucket resource. |
| `gcloud observability buckets create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud observability buckets create` | `--cmek-settings-kms-key=CMEK_SETTINGS_KMS_KEY` | FLAGS | The resource name for the configured Cloud KMS key. |
| `gcloud observability buckets create` | `--description=DESCRIPTION` | FLAGS | Description of the bucket. |
| `gcloud observability buckets create` | `--display-name=DISPLAY_NAME` | FLAGS | User friendly display name. |
| `gcloud observability buckets datasets describe` | `DATASET` | POSITIONAL ARGUMENTS | ID of the dataset or fully qualified identifier for the dataset. |
| `gcloud observability buckets datasets describe` | `--bucket=BUCKET` | POSITIONAL ARGUMENTS | The bucket id of the dataset resource. |
| `gcloud observability buckets datasets describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the dataset resource. |
| `gcloud observability buckets datasets links create` | `LINK` | POSITIONAL ARGUMENTS | ID of the link or fully qualified identifier for the link. |
| `gcloud observability buckets datasets links create` | `--bucket=BUCKET` | POSITIONAL ARGUMENTS | The bucket id of the link resource. |
| `gcloud observability buckets datasets links create` | `--dataset=DATASET` | POSITIONAL ARGUMENTS | The dataset id of the link resource. |
| `gcloud observability buckets datasets links create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the link resource. |
| `gcloud observability buckets datasets links create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud observability buckets datasets links create` | `--description=DESCRIPTION` | FLAGS | Description of the link. |
| `gcloud observability buckets datasets links create` | `--display-name=DISPLAY_NAME` | FLAGS | A user friendly display name. |
| `gcloud observability buckets datasets links delete` | `LINK` | POSITIONAL ARGUMENTS | ID of the link or fully qualified identifier for the link. |
| `gcloud observability buckets datasets links delete` | `--bucket=BUCKET` | POSITIONAL ARGUMENTS | The bucket id of the link resource. |
| `gcloud observability buckets datasets links delete` | `--dataset=DATASET` | POSITIONAL ARGUMENTS | The dataset id of the link resource. |
| `gcloud observability buckets datasets links delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the link resource. |
| `gcloud observability buckets datasets links delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud observability buckets datasets links describe` | `LINK` | POSITIONAL ARGUMENTS | ID of the link or fully qualified identifier for the link. |
| `gcloud observability buckets datasets links describe` | `--bucket=BUCKET` | POSITIONAL ARGUMENTS | The bucket id of the link resource. |
| `gcloud observability buckets datasets links describe` | `--dataset=DATASET` | POSITIONAL ARGUMENTS | The dataset id of the link resource. |
| `gcloud observability buckets datasets links describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the link resource. |
| `gcloud observability buckets datasets links list` | `--dataset=DATASET` | REQUIRED FLAGS | ID of the dataset or fully qualified identifier for the dataset. |
| `gcloud observability buckets datasets links list` | `--bucket=BUCKET` | REQUIRED FLAGS | The bucket id of the dataset resource. |
| `gcloud observability buckets datasets links list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the dataset resource. |
| `gcloud observability buckets datasets links list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud observability buckets datasets links list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud observability buckets datasets links list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud observability buckets datasets links list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud observability buckets datasets links list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud observability buckets datasets links update` | `LINK` | POSITIONAL ARGUMENTS | ID of the link or fully qualified identifier for the link. |
| `gcloud observability buckets datasets links update` | `--bucket=BUCKET` | POSITIONAL ARGUMENTS | The bucket id of the link resource. |
| `gcloud observability buckets datasets links update` | `--dataset=DATASET` | POSITIONAL ARGUMENTS | The dataset id of the link resource. |
| `gcloud observability buckets datasets links update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the link resource. |
| `gcloud observability buckets datasets links update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud observability buckets datasets links update` | `--description=DESCRIPTION` | FLAGS | Description of the link. |
| `gcloud observability buckets datasets links update` | `--display-name=DISPLAY_NAME` | FLAGS | A user friendly display name. |
| `gcloud observability buckets datasets list` | `--bucket=BUCKET` | REQUIRED FLAGS | ID of the bucket or fully qualified identifier for the bucket. |
| `gcloud observability buckets datasets list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the bucket resource. |
| `gcloud observability buckets datasets list` | `--show-deleted` | FLAGS | If true, then the response will include deleted datasets. |
| `gcloud observability buckets datasets list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud observability buckets datasets list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud observability buckets datasets list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud observability buckets datasets list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud observability buckets datasets list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud observability buckets datasets views describe` | `VIEW` | POSITIONAL ARGUMENTS | ID of the view or fully qualified identifier for the view. |
| `gcloud observability buckets datasets views describe` | `--bucket=BUCKET` | POSITIONAL ARGUMENTS | The bucket id of the view resource. |
| `gcloud observability buckets datasets views describe` | `--dataset=DATASET` | POSITIONAL ARGUMENTS | The dataset id of the view resource. |
| `gcloud observability buckets datasets views describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the view resource. |
| `gcloud observability buckets datasets views list` | `--dataset=DATASET` | REQUIRED FLAGS | ID of the dataset or fully qualified identifier for the dataset. |
| `gcloud observability buckets datasets views list` | `--bucket=BUCKET` | REQUIRED FLAGS | The bucket id of the dataset resource. |
| `gcloud observability buckets datasets views list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the dataset resource. |
| `gcloud observability buckets datasets views list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud observability buckets datasets views list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud observability buckets datasets views list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud observability buckets datasets views list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud observability buckets datasets views list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud observability buckets describe` | `BUCKET` | POSITIONAL ARGUMENTS | ID of the bucket or fully qualified identifier for the bucket. |
| `gcloud observability buckets describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the bucket resource. |
| `gcloud observability buckets list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud observability buckets list` | `--show-deleted` | FLAGS | If true, then the response will include deleted buckets. |
| `gcloud observability buckets list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud observability buckets list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud observability buckets list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud observability buckets list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud observability buckets list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud observability buckets update` | `BUCKET` | POSITIONAL ARGUMENTS | ID of the bucket or fully qualified identifier for the bucket. |
| `gcloud observability buckets update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the bucket resource. |
| `gcloud observability buckets update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud observability buckets update` | `--description=DESCRIPTION` | FLAGS | Description of the bucket. |
| `gcloud observability buckets update` | `--display-name=DISPLAY_NAME` | FLAGS | User friendly display name. |
| `gcloud observability buckets update` | `--clear-cmek-settings` | FLAGS | Set bucket.cmekSettings back to default value. |
| `gcloud observability buckets update` | `--cmek-settings-kms-key=CMEK_SETTINGS_KMS_KEY` | FLAGS | The resource name for the configured Cloud KMS key. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BUCKET_ID`), also in their descriptions.
- Corrected from the official docs (examples that give only the command): the examples of `gcloud observability buckets datasets describe` (added: `DATASET --bucket=BUCKET --location=LOCATION`); `gcloud observability buckets datasets links create` (added: `LINK --bucket=BUCKET --dataset=DATASET --location=LOCATION`); `gcloud observability buckets datasets links delete` (added: `LINK --bucket=BUCKET --dataset=DATASET --location=LOCATION`); `gcloud observability buckets datasets links describe` (added: `LINK --bucket=BUCKET --dataset=DATASET --location=LOCATION`); `gcloud observability buckets datasets links list` (added: `--dataset=DATASET --bucket=BUCKET --location=LOCATION`); `gcloud observability buckets datasets links update` (added: `LINK --bucket=BUCKET --dataset=DATASET --location=LOCATION --description=DESCRIPTION`); `gcloud observability buckets datasets list` (added: `--bucket=BUCKET --location=LOCATION`); `gcloud observability buckets datasets views describe` (added: `VIEW --bucket=BUCKET --dataset=DATASET --location=LOCATION`); `gcloud observability buckets datasets views list` (added: `--dataset=DATASET --bucket=BUCKET --location=LOCATION`); `gcloud observability buckets describe` (added: `BUCKET --location=LOCATION`); `gcloud observability buckets list` (added: `--location=LOCATION`) in `gcloud help` give only the command, without the arguments that the SYNOPSIS requires; the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (update example): the `gcloud observability buckets datasets links update` example names no field to change; the example here adds `--description=DESCRIPTION`, the first update flag in the SYNOPSIS that takes a single value, and its description says which field it changes. Use the update flags on this page for other fields.
- Corrected from the official docs (example description): the description of the `gcloud observability buckets datasets links update` example in `gcloud help` ("To update the link, run:") does not match the arguments that the example now passes; this page writes "To update the description of the link, run:" (Adapted).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `create` example gives only the command, without the link, `--bucket`, `--dataset` and `--location` that the SYNOPSIS requires (`gcloud observability buckets datasets links create (LINK : --bucket=BUCKET --dataset=DATASET --location=LOCATION)`; gcloud 593.0.0: "Must be specified"); the runnable form adds the SYNOPSIS placeholders.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `delete` example gives only the command, without the link, `--bucket`, `--dataset` and `--location` that the SYNOPSIS requires (`gcloud observability buckets datasets links delete (LINK : --bucket=BUCKET --dataset=DATASET --location=LOCATION)`; gcloud 593.0.0: "Must be specified"); the runnable form adds the SYNOPSIS placeholders.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `describe` example gives only the command, without the bucket and `--location` that the SYNOPSIS requires (`gcloud observability buckets describe (BUCKET : --location=LOCATION)`; gcloud 593.0.0: "Must be specified"); the runnable form adds the SYNOPSIS placeholders.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `describe` example gives only the command, without the dataset, `--bucket` and `--location` that the SYNOPSIS requires (`gcloud observability buckets datasets describe (DATASET : --bucket=BUCKET --location=LOCATION)`; gcloud 593.0.0: "Must be specified"); the runnable form adds the SYNOPSIS placeholders.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `describe` example gives only the command, without the link, `--bucket`, `--dataset` and `--location` that the SYNOPSIS requires (`gcloud observability buckets datasets links describe (LINK : --bucket=BUCKET --dataset=DATASET --location=LOCATION)`; gcloud 593.0.0: "Must be specified"); the runnable form adds the SYNOPSIS placeholders.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `describe` example gives only the command, without the view, `--bucket`, `--dataset` and `--location` that the SYNOPSIS requires (`gcloud observability buckets datasets views describe (VIEW : --bucket=BUCKET --dataset=DATASET --location=LOCATION)`; gcloud 593.0.0: "Must be specified"); the runnable form adds the SYNOPSIS placeholders.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `list` example gives only the command, without the `--bucket` and `--location` that the SYNOPSIS requires (`gcloud observability buckets datasets list (--bucket=BUCKET : --location=LOCATION)`; gcloud 593.0.0: "Must be specified"); the runnable form adds the SYNOPSIS placeholders.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `list` example gives only the command, without the `--dataset`, `--bucket` and `--location` that the SYNOPSIS requires (`gcloud observability buckets datasets links list (--dataset=DATASET : --bucket=BUCKET --location=LOCATION)`; gcloud 593.0.0: "Must be specified"); the runnable form adds the SYNOPSIS placeholders.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `list` example gives only the command, without the `--dataset`, `--bucket` and `--location` that the SYNOPSIS requires (`gcloud observability buckets datasets views list (--dataset=DATASET : --bucket=BUCKET --location=LOCATION)`; gcloud 593.0.0: "Must be specified"); the runnable form adds the SYNOPSIS placeholders.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `list` example gives only the command, without the `--location` that the SYNOPSIS requires (`gcloud observability buckets list --location=LOCATION`; gcloud 593.0.0: "Must be specified"); the runnable form adds the SYNOPSIS placeholders.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `update` example gives only the command, without the link, `--bucket`, `--dataset` and `--location` that the SYNOPSIS requires (`gcloud observability buckets datasets links update (LINK : --bucket=BUCKET --dataset=DATASET --location=LOCATION)`; gcloud 593.0.0: "Must be specified"); the runnable form adds the SYNOPSIS placeholders, and `--description` for `update` (the update needs a change flag).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/observability/buckets (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
