---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/indexes
---

# gcloud ai indexes

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ai indexes create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; the `create` example passes the full resource name of a key to `--encryption-kms-key-name`, the form that the flag description gives, also in its description (Notes); the `stream-update` choice of `--index-update-method` names the `remove-datapoints` command instead of `delete-datapoints`, which does not exist, and both choices of `--index-update-method` have the spaces that the source string drops (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai indexes create - create a new Vertex AI index

SYNOPSIS
    gcloud ai indexes create --display-name=DISPLAY_NAME
        --metadata-file=METADATA_FILE [--description=DESCRIPTION]
        [--encryption-kms-key-name=ENCRYPTION_KMS_KEY_NAME]
        [--index-update-method=INDEX_UPDATE_METHOD] [--labels=[KEY=VALUE,...]]
        [--metadata-schema-uri=METADATA_SCHEMA_URI] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create an index under project PROJECT_ID in region us-central1, encrypted
    with KMS key projects/PROJECT_ID/locations/KMS_LOCATION/keyRings/KEYRING/cryptoKeys/KEY, run:

        $ gcloud ai indexes create --display-name=index --description=test \
            --metadata-file=path/to/your/metadata.json --project=PROJECT_ID \
            --region=us-central1 --encryption-kms-key-name=projects/PROJECT_ID/locations/KMS_LOCATION/keyRings/KEYRING/cryptoKeys/KEY

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        Display name of the index.

     --metadata-file=METADATA_FILE
        Path to a local JSON file that contains the additional metadata
        information about the index.

OPTIONAL FLAGS
     --description=DESCRIPTION
        Description of the index.

     --encryption-kms-key-name=ENCRYPTION_KMS_KEY_NAME
        The Cloud KMS resource identifier of the customer managed encryption
        key used to protect a resource. Has the form:
        projects/my-project/locations/my-region/keyRings/my-kr/cryptoKeys/my-key.

        The key needs to be in the same region as where the compute resource is
        created.

     --index-update-method=INDEX_UPDATE_METHOD
        The update method to use with this index. Choose stream-update or
        batch-update (case insensitive). If not set, batch update will be used
        by default. INDEX_UPDATE_METHOD must be one of:

         batch-update
            can update index with gcloud ai indexes update using datapoints
            files on Cloud Storage.
         stream-update
            can update datapoints with upsert-datapoints and remove-datapoints
            and will be applied nearly real-time.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --metadata-schema-uri=METADATA_SCHEMA_URI
        Points to a YAML file stored on Google Cloud Storage describing
        additional information about index.

     Region resource - Cloud region to create index. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property ai/region with a fully specified name;
      * choose one from the prompted list of available regions with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property ai/region;
        * choose one from the prompted list of available regions.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai indexes create

        $ gcloud beta ai indexes create
```

### gcloud ai indexes delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INDEX_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai indexes delete - delete an existing Vertex AI index

SYNOPSIS
    gcloud ai indexes delete (INDEX : --region=REGION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an index INDEX_ID of project PROJECT_ID in region us-central1, run:

        $ gcloud ai indexes delete INDEX_ID --project=PROJECT_ID --region=us-central1

POSITIONAL ARGUMENTS
     Index resource - Index to delete. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument index on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INDEX
          ID of the index or fully qualified identifier for the index.

          To set the name attribute:
          + provide the argument index on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the index.

          To set the region attribute:
          + provide the argument index on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai indexes delete

        $ gcloud beta ai indexes delete
```

### gcloud ai indexes describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INDEX_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai indexes describe - gets detailed index information about the
        given index id

SYNOPSIS
    gcloud ai indexes describe (INDEX : --region=REGION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Describe an index INDEX_ID of project PROJECT_ID in region us-central1, run:

        $ gcloud ai indexes describe INDEX_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Index resource - Index to describe. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument index on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INDEX
          ID of the index or fully qualified identifier for the index.

          To set the name attribute:
          + provide the argument index on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the index.

          To set the region attribute:
          + provide the argument index on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai indexes describe

        $ gcloud beta ai indexes describe
```

### gcloud ai indexes list

```text
NAME
    gcloud ai indexes list - lists the indexes of the given project and region

SYNOPSIS
    gcloud ai indexes list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Lists the indexes of project example in region us-central1, run:

        $ gcloud ai indexes list --project=example --region=us-central1

FLAGS
     Region resource - Cloud region to list indexes. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property ai/region with a fully specified name;
      * choose one from the prompted list of available regions with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property ai/region;
        * choose one from the prompted list of available regions.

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

        $ gcloud alpha ai indexes list

        $ gcloud beta ai indexes list
```

### gcloud ai indexes remove-datapoints

Adapted (not in the official docs): in this help text, the `remove-datapoints` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INDEX_ID`), also in its description; the `remove-datapoints` example names the datapoints to remove with placeholders (`DATAPOINT_ID_1,DATAPOINT_ID_2`), and its description names the index as `INDEX_ID`, as the command does (Notes); the `--datapoints-from-file` description says that the file lists the IDs of the datapoints to remove, as the command reads it (Notes); the `remove-datapoints` example names its file `datapoint-ids.json` (Notes); the rest of the help text is verbatim (see Notes).

Caution (not in the official docs): this example is for an index created with `--index-update-method=stream-update`; for the setting at creation, see `--index-update-method` of `gcloud ai indexes create` (see Notes).

```text
NAME
    gcloud ai indexes remove-datapoints - remove data points from the specified
        index

SYNOPSIS
    gcloud ai indexes remove-datapoints (INDEX : --region=REGION)
        (--datapoint-ids=[DATAPOINT_IDS,...]
          | --datapoints-from-file=DATAPOINTS_FROM_FILE) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To remove datapoints from an index 'INDEX_ID', run:

        $ gcloud ai indexes remove-datapoints INDEX_ID \
            --datapoint-ids=DATAPOINT_ID_1,DATAPOINT_ID_2 --project=PROJECT_ID \
            --region=us-central1

    Or put datapoint ids in a json file and run:

        $ gcloud ai indexes remove-datapoints INDEX_ID \
            --datapoints-from-file=datapoint-ids.json --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Index resource - Index to remove data points from. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument index on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INDEX
          ID of the index or fully qualified identifier for the index.

          To set the name attribute:
          + provide the argument index on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the index.

          To set the region attribute:
          + provide the argument index on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --datapoint-ids=[DATAPOINT_IDS,...]
          List of index datapoint ids to be removed from the index.

       --datapoints-from-file=DATAPOINTS_FROM_FILE
          Path to a local JSON file that lists the IDs of the data points to be
          removed from the index, as a JSON array of strings (for example,
          ["DATAPOINT_ID_1", "DATAPOINT_ID_2"]).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai indexes remove-datapoints

        $ gcloud beta ai indexes remove-datapoints
```

### gcloud ai indexes update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`INDEX_ID --region=REGION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder, also in its description; the `update` example passes the `INDEX` positional argument that the SYNOPSIS requires (as `INDEX_ID`), also in its description (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai indexes update - update an Vertex AI index

SYNOPSIS
    gcloud ai indexes update (INDEX : --region=REGION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--metadata-file=METADATA_FILE] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update index INDEX_ID under project PROJECT_ID in region us-central1, run:

        $ gcloud ai indexes update INDEX_ID --display-name=new-name \
            --metadata-file=path/to/your/metadata.json --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Index resource - Index to update. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument index on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INDEX
          ID of the index or fully qualified identifier for the index.

          To set the name attribute:
          + provide the argument index on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the index.

          To set the region attribute:
          + provide the argument index on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

FLAGS
     --description=DESCRIPTION
        Description of the index.

     --display-name=DISPLAY_NAME
        Display name of the index.

     --metadata-file=METADATA_FILE
        Path to a local JSON file that contains the additional metadata
        information about the index.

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

              $ gcloud ai indexes update INDEX_ID --region=REGION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud ai indexes update INDEX_ID --region=REGION --project=PROJECT_ID --clear-labels \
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

        $ gcloud alpha ai indexes update

        $ gcloud beta ai indexes update
```

### gcloud ai indexes upsert-datapoints

Adapted (not in the official docs): in this help text, the `upsert-datapoints` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INDEX_ID`), also in its description; the `INDEX` resource is described as the index that the data points are upserted into (Notes); the `upsert-datapoints` example names its file `datapoints.json` (Notes); the rest of the help text is verbatim (see Notes).

Caution (not in the official docs): this example is for an index created with `--index-update-method=stream-update`; for the setting at creation, see `--index-update-method` of `gcloud ai indexes create` (see Notes).

```text
NAME
    gcloud ai indexes upsert-datapoints - upsert data points into the specified
        index

SYNOPSIS
    gcloud ai indexes upsert-datapoints (INDEX : --region=REGION)
        --datapoints-from-file=DATAPOINTS_FROM_FILE
        [--update-mask=[UPDATE_MASK_PATH,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To upsert datapoints into an index 'INDEX_ID', run:

        $ gcloud ai indexes upsert-datapoints INDEX_ID \
            --datapoints-from-file=datapoints.json --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Index resource - Index to upsert data points into. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument index on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INDEX
          ID of the index or fully qualified identifier for the index.

          To set the name attribute:
          + provide the argument index on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the index.

          To set the region attribute:
          + provide the argument index on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

REQUIRED FLAGS
     --datapoints-from-file=DATAPOINTS_FROM_FILE
        Path to a local JSON file that contains the data points that need to be
        added to the index.

OPTIONAL FLAGS
     --update-mask=[UPDATE_MASK_PATH,...]
        Update mask is used to specify the fields to be overwritten in the
        datapoints by the update. The fields specified in the update_mask are
        relative to each IndexDatapoint inside datapoints, not the full
        request.

        Updatable fields:
        * Use --update-mask=all_restricts to update both restricts and
          numeric_restricts.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai indexes upsert-datapoints

        $ gcloud beta ai indexes upsert-datapoints
```

### gcloud beta ai indexes create

```text
NAME
    gcloud beta ai indexes create - create a new Vertex AI index

SYNOPSIS
    gcloud beta ai indexes create --display-name=DISPLAY_NAME
        --metadata-file=METADATA_FILE [--description=DESCRIPTION]
        [--encryption-kms-key-name=ENCRYPTION_KMS_KEY_NAME]
        [--index-update-method=INDEX_UPDATE_METHOD] [--labels=[KEY=VALUE,...]]
        [--metadata-schema-uri=METADATA_SCHEMA_URI] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai indexes delete

```text
NAME
    gcloud beta ai indexes delete - delete an existing Vertex AI index

SYNOPSIS
    gcloud beta ai indexes delete (INDEX : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai indexes describe

```text
NAME
    gcloud beta ai indexes describe - gets detailed index information about the
        given index id

SYNOPSIS
    gcloud beta ai indexes describe (INDEX : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai indexes list

```text
NAME
    gcloud beta ai indexes list - lists the indexes of the given project and
        region

SYNOPSIS
    gcloud beta ai indexes list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai indexes remove-datapoints

```text
NAME
    gcloud beta ai indexes remove-datapoints - remove data points from the
        specified index

SYNOPSIS
    gcloud beta ai indexes remove-datapoints (INDEX : --region=REGION)
        (--datapoint-ids=[DATAPOINT_IDS,...]
          | --datapoints-from-file=DATAPOINTS_FROM_FILE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai indexes update

```text
NAME
    gcloud beta ai indexes update - update an Vertex AI index

SYNOPSIS
    gcloud beta ai indexes update (INDEX : --region=REGION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--metadata-file=METADATA_FILE] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai indexes upsert-datapoints

```text
NAME
    gcloud beta ai indexes upsert-datapoints - upsert data points into the
        specified index

SYNOPSIS
    gcloud beta ai indexes upsert-datapoints (INDEX : --region=REGION)
        --datapoints-from-file=DATAPOINTS_FROM_FILE
        [--update-mask=[UPDATE_MASK_PATH,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai indexes create

```text
NAME
    gcloud alpha ai indexes create - create a new Vertex AI index

SYNOPSIS
    gcloud alpha ai indexes create --display-name=DISPLAY_NAME
        --metadata-file=METADATA_FILE [--description=DESCRIPTION]
        [--encryption-kms-key-name=ENCRYPTION_KMS_KEY_NAME]
        [--index-update-method=INDEX_UPDATE_METHOD] [--labels=[KEY=VALUE,...]]
        [--metadata-schema-uri=METADATA_SCHEMA_URI] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai indexes delete

```text
NAME
    gcloud alpha ai indexes delete - delete an existing Vertex AI index

SYNOPSIS
    gcloud alpha ai indexes delete (INDEX : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai indexes describe

```text
NAME
    gcloud alpha ai indexes describe - gets detailed index information about
        the given index id

SYNOPSIS
    gcloud alpha ai indexes describe (INDEX : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai indexes list

```text
NAME
    gcloud alpha ai indexes list - lists the indexes of the given project and
        region

SYNOPSIS
    gcloud alpha ai indexes list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai indexes remove-datapoints

```text
NAME
    gcloud alpha ai indexes remove-datapoints - remove data points from the
        specified index

SYNOPSIS
    gcloud alpha ai indexes remove-datapoints (INDEX : --region=REGION)
        (--datapoint-ids=[DATAPOINT_IDS,...]
          | --datapoints-from-file=DATAPOINTS_FROM_FILE) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai indexes update

```text
NAME
    gcloud alpha ai indexes update - update an Vertex AI index

SYNOPSIS
    gcloud alpha ai indexes update (INDEX : --region=REGION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--metadata-file=METADATA_FILE] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai indexes upsert-datapoints

```text
NAME
    gcloud alpha ai indexes upsert-datapoints - upsert data points into the
        specified index

SYNOPSIS
    gcloud alpha ai indexes upsert-datapoints (INDEX : --region=REGION)
        --datapoints-from-file=DATAPOINTS_FROM_FILE
        [--update-mask=[UPDATE_MASK_PATH,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ai indexes create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Display name of the index. |
| `gcloud ai indexes create` | `--metadata-file=METADATA_FILE` | REQUIRED FLAGS | Path to a local JSON file that contains the additional metadata information about the index. |
| `gcloud ai indexes create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the index. |
| `gcloud ai indexes create` | `--encryption-kms-key-name=ENCRYPTION_KMS_KEY_NAME` | OPTIONAL FLAGS | The Cloud KMS resource identifier of the customer managed encryption key used to protect a resource. |
| `gcloud ai indexes create` | `--index-update-method=INDEX_UPDATE_METHOD` | OPTIONAL FLAGS | The update method to use with this index. |
| `gcloud ai indexes create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud ai indexes create` | `--metadata-schema-uri=METADATA_SCHEMA_URI` | OPTIONAL FLAGS | Points to a YAML file stored on Google Cloud Storage describing additional information about index. |
| `gcloud ai indexes create` | `--region=REGION` | OPTIONAL FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai indexes delete` | `INDEX` | POSITIONAL ARGUMENTS | ID of the index or fully qualified identifier for the index. |
| `gcloud ai indexes delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the index. |
| `gcloud ai indexes describe` | `INDEX` | POSITIONAL ARGUMENTS | ID of the index or fully qualified identifier for the index. |
| `gcloud ai indexes describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the index. |
| `gcloud ai indexes list` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai indexes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud ai indexes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud ai indexes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud ai indexes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud ai indexes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud ai indexes remove-datapoints` | `INDEX` | POSITIONAL ARGUMENTS | ID of the index or fully qualified identifier for the index. |
| `gcloud ai indexes remove-datapoints` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the index. |
| `gcloud ai indexes remove-datapoints` | `--datapoint-ids=[DATAPOINT_IDS,...]` | REQUIRED FLAGS | List of index datapoint ids to be removed from the index. |
| `gcloud ai indexes remove-datapoints` | `--datapoints-from-file=DATAPOINTS_FROM_FILE` | REQUIRED FLAGS | Path to a local JSON file that lists the IDs of the data points to be removed from the index, as a JSON array of strings (for example, \["DATAPOINT\_ID\_1", "DATAPOINT\_ID\_2"\]). |
| `gcloud ai indexes update` | `INDEX` | POSITIONAL ARGUMENTS | ID of the index or fully qualified identifier for the index. |
| `gcloud ai indexes update` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the index. |
| `gcloud ai indexes update` | `--description=DESCRIPTION` | FLAGS | Description of the index. |
| `gcloud ai indexes update` | `--display-name=DISPLAY_NAME` | FLAGS | Display name of the index. |
| `gcloud ai indexes update` | `--metadata-file=METADATA_FILE` | FLAGS | Path to a local JSON file that contains the additional metadata information about the index. |
| `gcloud ai indexes update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud ai indexes update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud ai indexes update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud ai indexes upsert-datapoints` | `INDEX` | POSITIONAL ARGUMENTS | ID of the index or fully qualified identifier for the index. |
| `gcloud ai indexes upsert-datapoints` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the index. |
| `gcloud ai indexes upsert-datapoints` | `--datapoints-from-file=DATAPOINTS_FROM_FILE` | REQUIRED FLAGS | Path to a local JSON file that contains the data points that need to be added to the index. |
| `gcloud ai indexes upsert-datapoints` | `--update-mask=[UPDATE_MASK_PATH,...]` | OPTIONAL FLAGS | Update mask is used to specify the fields to be overwritten in the datapoints by the update. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `remove-datapoints` / `update` / `upsert-datapoints` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`INDEX_ID`), also in their descriptions.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud ai indexes update` (added: `INDEX_ID --region=REGION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs: the `create` example passes `--encryption-kms-key-name=kms-key-name`, while the `--encryption-kms-key-name` description on this page says the key "Has the form: projects/my-project/locations/my-region/keyRings/my-kr/cryptoKeys/my-key." and "needs to be in the same region as where the compute resource is created"; this page writes `--encryption-kms-key-name=projects/PROJECT_ID/locations/KMS_LOCATION/keyRings/KEYRING/cryptoKeys/KEY` in the example, and the same in its description (Adapted). Replace it with the resource name of your key in the region of the index.
- Corrected from the official docs: the `--index-update-method` choices of `gcloud ai indexes create` say ``can update index with gcloud ai indexes update usingdatapoints files on Cloud Storage.`` (`batch-update`) and ``can update datapoints with upsert-datapoints and`delete-datapoints and will be applied nearly real-time.`` (`stream-update`). `GetIndexUpdateMethod` in `command_lib/ai/flags.py` of Google Cloud CLI 593.0.0 joins its strings without a space (``'... using' 'datapoints files ...'`` and ``'... and' '`delete-datapoints` ...'``), which leaves "usingdatapoints" and the unmatched backquote; and `gcloud ai indexes` has no `delete-datapoints` command (593.0.0: "Invalid choice: 'delete-datapoints'."), while `remove-datapoints` removes datapoints (the only `*-datapoints` commands in `surface/ai/indexes/` are `upsert_datapoints` and `remove_datapoints`). This page writes "using datapoints files" and "with upsert-datapoints and remove-datapoints" there (Adapted).
- Corrected from the official docs: the `remove-datapoints` example removes datapoints with fixed IDs (`--datapoint-ids=example1,example2`) from "an index '123'"; as for other examples that change existing resources, this page names them with placeholders (`--datapoint-ids=DATAPOINT_ID_1,DATAPOINT_ID_2`, and "an index 'INDEX_ID'" in the descriptions of the `remove-datapoints` and `upsert-datapoints` examples) (Adapted).
- Corrected from the official docs: for `gcloud ai indexes remove-datapoints`, the `--datapoints-from-file` description says "Path to a local JSON file that contains the data points that need to be added to the index.", the text it shares with `upsert-datapoints` (`GetDatapointsFilePathArg` in `command_lib/ai/flags.py` of Google Cloud CLI 593.0.0). The command reads the file as the IDs of the datapoints to remove: `RemoveDatapoints` in `api_lib/ai/indexes/client.py` loads it with `yaml.load_path` and passes the result as `datapointIds` of `RemoveDatapointsRequest`, a list of strings that the Discovery document of the Agent Platform API (`aiplatform` v1, retrieved 2026-11-14) describes as "A list of datapoint ids to be deleted." This page writes the description (in the help text and in the `## Options / Props` table) as a JSON file that lists those IDs as an array of strings, with the example `["DATAPOINT_ID_1", "DATAPOINT_ID_2"]` (Adapted).
- Corrected from the official docs: the `remove-datapoints` and `upsert-datapoints` examples both pass `--datapoints-from-file=example.json`, although the two files hold different contents (the IDs of the datapoints to remove, and the datapoints to upsert); this page names them `datapoint-ids.json` and `datapoints.json` (Adapted).
- Corrected from the official docs: the `update` example ("To update index 123 under project example in region us-central1") omits the `INDEX` positional argument, which the SYNOPSIS requires (`(INDEX : --region=REGION)`; gcloud 593.0.0: "argument --region: INDEX must be specified."). This page writes `gcloud ai indexes update INDEX_ID ...` in the example, and "index INDEX_ID under project PROJECT_ID" in its description (Adapted).
- Corrected from the official docs: the `INDEX` resource of `gcloud ai indexes upsert-datapoints` is described as "Index to upsert data points from." (`flags.AddIndexResourceArg(parser, 'to upsert data points from')` in `surface/ai/indexes/upsert_datapoints.py` of Google Cloud CLI 593.0.0), but `INDEX` is the index that the data points are upserted into (the NAME line: "upsert data points into the specified index"); they come from the file that `--datapoints-from-file` names. This page writes "Index to upsert data points into." (Adapted). The `remove-datapoints` text ("Index to remove data points from.") is correct and left as it is.
- Caution (`remove-datapoints` and `upsert-datapoints`): the `create` example omits `--index-update-method`, whose description says "If not set, batch update will be used by default."; the choices say that `batch-update` "can update index with gcloud ai indexes update using datapoints files on Cloud Storage." and `stream-update` "can update datapoints with upsert-datapoints and remove-datapoints and will be applied nearly real-time." (as corrected on this page). The `remove-datapoints` and `upsert-datapoints` examples are for an index created with `--index-update-method=stream-update`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/indexes (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
