---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/tuning-jobs
---

# gcloud ai tuning-jobs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ai tuning-jobs cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TUNING_JOB_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai tuning-jobs cancel - cancel a running tuning job

SYNOPSIS
    gcloud ai tuning-jobs cancel (TUNING_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    If the job is already finished, the command will not perform any operation.

EXAMPLES
    To cancel a job TUNING_JOB_ID under project PROJECT_ID in region us-central1, run:

        $ gcloud ai tuning-jobs cancel TUNING_JOB_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Tuning job resource - The tuning job to cancel. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument tuning_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TUNING_JOB
          ID of the tuning job or fully qualified identifier for the tuning
          job.

          To set the name attribute:
          + provide the argument tuning_job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the tuning job.

          To set the region attribute:
          + provide the argument tuning_job on the command line with a fully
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

        $ gcloud alpha ai tuning-jobs cancel

        $ gcloud beta ai tuning-jobs cancel
```

### gcloud ai tuning-jobs create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the `create` examples name the Cloud Storage bucket with the placeholder `BUCKET_NAME` (Notes); the `--source-model` and `--learning-rate-multiplier` descriptions mark `--custom-base-model` and `--learning-rate` as beta / alpha only, with the commands that take them (Notes); the descriptions of the `create` examples say that `gemini-1.0-pro-002` is a historical example that cannot be used for new jobs (Notes); the rest of the help text is verbatim (see Notes).

Caution (not in the official docs): the base model in these examples, `gemini-1.0-pro-002`, cannot be used for new jobs. For supervised fine-tuning of the Gemini models that `references/tuning/supervised-tuning.md` of this skill covers (Gemini 3.5 Flash, Gemini 3.5 Flash-Lite and Gemini 3.1 Flash-Lite), that page gives the supported endpoint for model tuning as "`us` and `eu` multi-region endpoints only", and `tuning-jobs create` of gcloud 593.0.0 rejects `--region=us` and `--region=eu`, so tune those models with the Gen AI SDK or the REST API (`references/tuning/use.md` of this skill; see Notes). The region limit is from that Gemini page; for other base models, such as the open model in the `--source-model` description, see their own tuning guides.

```text
NAME
    gcloud ai tuning-jobs create - create a supervised fine-tuning job

SYNOPSIS
    gcloud ai tuning-jobs create --source-model=SOURCE_MODEL
        --training-dataset-uri=TRAINING_DATASET_URI
        [--adapter-size=ADAPTER_SIZE] [--description=DESCRIPTION]
        [--epoch-count=EPOCH_COUNT] [--export-last-checkpoint-only]
        [--labels=[KEY=VALUE,...]]
        [--learning-rate-multiplier=LEARNING_RATE_MULTIPLIER] [--region=REGION]
        [--service-account=SERVICE_ACCOUNT]
        [--tuned-model-display-name=TUNED_MODEL_DISPLAY_NAME]
        [--validation-dataset-uri=VALIDATION_DATASET_URI]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command creates a new supervised fine-tuning (SFT) tuning job in
    Vertex AI. The job tunes a base foundation model using the provided
    training dataset to produce a customized tuned model.

EXAMPLES
    To create a tuning job that fine-tunes gemini-1.0-pro-002 in region
    us-central1 (a historical example: gemini-1.0-pro-002 cannot be used for
    new jobs; for current Gemini models use the Gen AI SDK or the REST API,
    see the Caution before this help text and in Notes;
    references/tuning/use.md of this skill), run:

        $ gcloud ai tuning-jobs create --region=us-central1 \
            --source-model=gemini-1.0-pro-002 \
            --training-dataset-uri=gs://BUCKET_NAME/training.jsonl \
            --tuned-model-display-name=my-tuned-model \
            --project=PROJECT_ID

    To create a tuning job with labels and hyperparameters (a historical
    example: gemini-1.0-pro-002 cannot be used for new jobs; for current Gemini
    models use the Gen AI SDK or the REST API, see the Caution before this
    help text and in Notes; references/tuning/use.md of this skill):

        $ gcloud ai tuning-jobs create --region=us-central1 \
            --source-model=gemini-1.0-pro-002 \
            --training-dataset-uri=gs://BUCKET_NAME/training.jsonl \
            --validation-dataset-uri=gs://BUCKET_NAME/validation.jsonl \
            --epoch-count=3 --learning-rate-multiplier=1.0 \
            --labels=env=prod,team=ml \
            --project=PROJECT_ID

REQUIRED FLAGS
     --source-model=SOURCE_MODEL
        The base model to tune, e.g. ``gemini-1.0-pro-002`` or
        ``meta/llama3_1@llama-3.1-8b``. To start tuning from a custom
        checkpoint or a previously tuned open model, also pass
        ``--custom-base-model`` (beta / alpha only: gcloud beta ai tuning-jobs
        create or gcloud alpha ai tuning-jobs create; GA rejects it as an
        unrecognized argument).

     --training-dataset-uri=TRAINING_DATASET_URI
        Cloud Storage URI of the training dataset. The dataset must be
        formatted as a JSONL file.

OPTIONAL FLAGS
     --adapter-size=ADAPTER_SIZE
        Adapter size for parameter-efficient fine-tuning. This is only
        applicable when using a PEFT-compatible model. ADAPTER_SIZE must be one
        of: 1, 2, 4, 8, 16, 32.

     --description=DESCRIPTION
        Description of the tuning job.

     --epoch-count=EPOCH_COUNT
        Number of training epochs. If not set, a default value will be
        calculated based on the training dataset size.

     --export-last-checkpoint-only
        If set, disable intermediate checkpoints for the tuning job and only
        export the last checkpoint. Default is to enable intermediate
        checkpoints.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --learning-rate-multiplier=LEARNING_RATE_MULTIPLIER
        Multiplier for adjusting the default learning rate. Only applicable to
        Gemini models. Mutually exclusive with --learning-rate (beta / alpha
        only: gcloud beta ai tuning-jobs create or gcloud alpha ai tuning-jobs
        create; GA rejects it as an unrecognized argument). If neither flag is
        set, a default value will be calculated based on the training dataset
        size.

     Region resource - Cloud region to create a tuning job. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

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

     --service-account=SERVICE_ACCOUNT
        The service account that the tuning job runs as. If not specified, the
        Vertex AI Custom Code Service Agent is used.

     --tuned-model-display-name=TUNED_MODEL_DISPLAY_NAME
        Display name of the tuned model.

     --validation-dataset-uri=VALIDATION_DATASET_URI
        Cloud Storage URI of the optional validation dataset. The dataset must
        be formatted as a JSONL file.

     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the tuning job. The 'Vertex AI Service Agent' service
     account must hold permission 'Cloud KMS CryptoKey Encrypter/Decrypter'.
     The arguments in this group can be used to specify the attributes of this
     resource.

     --kms-key=KMS_KEY
        ID of the key or fully qualified identifier for the key.

        To set the kms-key attribute:
        * provide the argument --kms-key on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --kms-keyring=KMS_KEYRING
        The KMS keyring of the key.

        To set the kms-keyring attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-keyring on the command line.

     --kms-location=KMS_LOCATION
        The Google Cloud location for the key.

        To set the kms-location attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-location on the command line.

     --kms-project=KMS_PROJECT
        The Google Cloud project for the key.

        To set the kms-project attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-project on the command line;
        * set the property core/project.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai tuning-jobs create

        $ gcloud beta ai tuning-jobs create
```

### gcloud ai tuning-jobs describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TUNING_JOB_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai tuning-jobs describe - get detail information about the tuning
        job by given id

SYNOPSIS
    gcloud ai tuning-jobs describe (TUNING_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get a job TUNING_JOB_ID under project PROJECT_ID in region us-central1, run:

        $ gcloud ai tuning-jobs describe TUNING_JOB_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Tuning job resource - The tuning job to describe. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument tuning_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TUNING_JOB
          ID of the tuning job or fully qualified identifier for the tuning
          job.

          To set the name attribute:
          + provide the argument tuning_job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the tuning job.

          To set the region attribute:
          + provide the argument tuning_job on the command line with a fully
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

        $ gcloud alpha ai tuning-jobs describe

        $ gcloud beta ai tuning-jobs describe
```

### gcloud ai tuning-jobs list

```text
NAME
    gcloud ai tuning-jobs list - list existing tuning jobs

SYNOPSIS
    gcloud ai tuning-jobs list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List existing tuning jobs.

EXAMPLES
    To list the tuning jobs of project example in region us-central1, run:

        $ gcloud ai tuning-jobs list --project=example --region=us-central1

FLAGS
     Region resource - Cloud region to list tuning jobs. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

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

        $ gcloud alpha ai tuning-jobs list

        $ gcloud beta ai tuning-jobs list
```

### gcloud beta ai tuning-jobs cancel

```text
NAME
    gcloud beta ai tuning-jobs cancel - cancel a running tuning job

SYNOPSIS
    gcloud beta ai tuning-jobs cancel (TUNING_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai tuning-jobs create

```text
NAME
    gcloud beta ai tuning-jobs create - create a supervised fine-tuning job

SYNOPSIS
    gcloud beta ai tuning-jobs create --source-model=SOURCE_MODEL
        --training-dataset-uri=TRAINING_DATASET_URI
        [--adapter-size=ADAPTER_SIZE] [--batch-size=BATCH_SIZE]
        [--custom-base-model=CUSTOM_BASE_MODEL] [--description=DESCRIPTION]
        [--epoch-count=EPOCH_COUNT] [--export-last-checkpoint-only]
        [--labels=[KEY=VALUE,...]] [--output-uri=OUTPUT_URI] [--region=REGION]
        [--service-account=SERVICE_ACCOUNT]
        [--tuned-model-display-name=TUNED_MODEL_DISPLAY_NAME]
        [--tuning-mode=TUNING_MODE]
        [--validation-dataset-uri=VALIDATION_DATASET_URI]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [--learning-rate=LEARNING_RATE
          | --learning-rate-multiplier=LEARNING_RATE_MULTIPLIER]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai tuning-jobs describe

```text
NAME
    gcloud beta ai tuning-jobs describe - get detail information about the
        tuning job by given id

SYNOPSIS
    gcloud beta ai tuning-jobs describe (TUNING_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai tuning-jobs list

```text
NAME
    gcloud beta ai tuning-jobs list - list existing tuning jobs

SYNOPSIS
    gcloud beta ai tuning-jobs list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai tuning-jobs cancel

```text
NAME
    gcloud alpha ai tuning-jobs cancel - cancel a running tuning job

SYNOPSIS
    gcloud alpha ai tuning-jobs cancel (TUNING_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai tuning-jobs create

```text
NAME
    gcloud alpha ai tuning-jobs create - create a supervised fine-tuning job

SYNOPSIS
    gcloud alpha ai tuning-jobs create --source-model=SOURCE_MODEL
        --training-dataset-uri=TRAINING_DATASET_URI
        [--adapter-size=ADAPTER_SIZE] [--batch-size=BATCH_SIZE]
        [--custom-base-model=CUSTOM_BASE_MODEL] [--description=DESCRIPTION]
        [--epoch-count=EPOCH_COUNT] [--export-last-checkpoint-only]
        [--labels=[KEY=VALUE,...]] [--output-uri=OUTPUT_URI] [--region=REGION]
        [--service-account=SERVICE_ACCOUNT]
        [--tuned-model-display-name=TUNED_MODEL_DISPLAY_NAME]
        [--tuning-mode=TUNING_MODE]
        [--validation-dataset-uri=VALIDATION_DATASET_URI]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [--learning-rate=LEARNING_RATE
          | --learning-rate-multiplier=LEARNING_RATE_MULTIPLIER]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai tuning-jobs describe

```text
NAME
    gcloud alpha ai tuning-jobs describe - get detail information about the
        tuning job by given id

SYNOPSIS
    gcloud alpha ai tuning-jobs describe (TUNING_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai tuning-jobs list

```text
NAME
    gcloud alpha ai tuning-jobs list - list existing tuning jobs

SYNOPSIS
    gcloud alpha ai tuning-jobs list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ai tuning-jobs cancel` | `TUNING_JOB` | POSITIONAL ARGUMENTS | ID of the tuning job or fully qualified identifier for the tuning job. |
| `gcloud ai tuning-jobs cancel` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the tuning job. |
| `gcloud ai tuning-jobs create` | `--source-model=SOURCE_MODEL` | REQUIRED FLAGS | The base model to tune, e.g. \`\`gemini-1.0-pro-002\`\` or \`\`meta/llama3\_1@llama-3.1-8b\`\`. (Caution in Notes: the model in the help examples, gemini-1.0-pro-002, cannot be used for new jobs.) |
| `gcloud ai tuning-jobs create` | `--training-dataset-uri=TRAINING_DATASET_URI` | REQUIRED FLAGS | Cloud Storage URI of the training dataset. |
| `gcloud ai tuning-jobs create` | `--adapter-size=ADAPTER_SIZE` | OPTIONAL FLAGS | Adapter size for parameter-efficient fine-tuning. |
| `gcloud ai tuning-jobs create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the tuning job. |
| `gcloud ai tuning-jobs create` | `--epoch-count=EPOCH_COUNT` | OPTIONAL FLAGS | Number of training epochs. |
| `gcloud ai tuning-jobs create` | `--export-last-checkpoint-only` | OPTIONAL FLAGS | If set, disable intermediate checkpoints for the tuning job and only export the last checkpoint. |
| `gcloud ai tuning-jobs create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud ai tuning-jobs create` | `--learning-rate-multiplier=LEARNING_RATE_MULTIPLIER` | OPTIONAL FLAGS | Multiplier for adjusting the default learning rate. |
| `gcloud ai tuning-jobs create` | `--region=REGION` | OPTIONAL FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai tuning-jobs create` | `--service-account=SERVICE_ACCOUNT` | OPTIONAL FLAGS | The service account that the tuning job runs as. |
| `gcloud ai tuning-jobs create` | `--tuned-model-display-name=TUNED_MODEL_DISPLAY_NAME` | OPTIONAL FLAGS | Display name of the tuned model. |
| `gcloud ai tuning-jobs create` | `--validation-dataset-uri=VALIDATION_DATASET_URI` | OPTIONAL FLAGS | Cloud Storage URI of the optional validation dataset. |
| `gcloud ai tuning-jobs create` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud ai tuning-jobs create` | `--kms-keyring=KMS_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud ai tuning-jobs create` | `--kms-location=KMS_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud ai tuning-jobs create` | `--kms-project=KMS_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud ai tuning-jobs describe` | `TUNING_JOB` | POSITIONAL ARGUMENTS | ID of the tuning job or fully qualified identifier for the tuning job. |
| `gcloud ai tuning-jobs describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the tuning job. |
| `gcloud ai tuning-jobs list` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai tuning-jobs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud ai tuning-jobs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud ai tuning-jobs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud ai tuning-jobs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud ai tuning-jobs list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` / `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`TUNING_JOB_ID`), also in their descriptions.
- Corrected from the official docs: the `create` examples (`--training-dataset-uri` and `--validation-dataset-uri`) name Cloud Storage buckets with fixed names (`gs://my-bucket/training.jsonl`, `gs://my-bucket/validation.jsonl`). Bucket names are global, so a copied command or file could read or write a same-named bucket that someone else owns; this page writes the placeholder `BUCKET_NAME` for the bucket and keeps the rest of the path (Adapted).
- Corrected from the official docs: the GA `gcloud ai tuning-jobs create` help mentions `--custom-base-model` (the `--source-model` description: "also pass ``--custom-base-model``.") and `--learning-rate` (the `--learning-rate-multiplier` description: "Mutually exclusive with --learning-rate."), but the GA command has neither flag (Google Cloud CLI 593.0.0: "unrecognized arguments: --custom-base-model=..." and "--learning-rate=..."; the beta and alpha commands accept both). `surface/ai/tuning_jobs/create.py` says "Open-model-only flags (`--learning-rate`, `--custom-base-model`, `--output-uri`, `--tuning-mode`, `--batch-size`) are restricted to v1beta1 in the proto, so they are only exposed in BETA/ALPHA tracks." This page adds "(beta / alpha only: gcloud beta ai tuning-jobs create or gcloud alpha ai tuning-jobs create; GA rejects it as an unrecognized argument)" after each of the two flags there (Adapted).
- Caution (the model in the `create` examples, left as the help gives it): the help gives `gemini-1.0-pro-002` as the base model, which is not among the models that the supervised tuning page lists as supported (`references/tuning/supervised-tuning.md` of this skill; `gemini-2.5-flash` and the other Gemini 2.5 models are listed there with the retirement date October 20, 2026). Current models on the model versions page are `gemini-3.5-flash` (May 19, 2027 or later), `gemini-3.5-flash-lite` (July 21, 2027 or later) and `gemini-3.1-flash-lite` (May 7, 2027 or later) (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-11-21), and for supervised fine-tuning of Gemini 3.5 Flash, Gemini 3.5 Flash-Lite and Gemini 3.1 Flash-Lite the supervised tuning page gives the supported endpoint for model tuning as "`us` and `eu` multi-region endpoints only". `gcloud ai tuning-jobs create` of Google Cloud CLI 593.0.0 checks the region with `ValidateRegion` against `SUPPORTED_TRAINING_REGIONS`, which has neither `us` nor `eu` ("Invalid value for [region]" for `--region=us` and `--region=eu`), so tune those Gemini models with the Gen AI SDK or the REST API (`references/tuning/use.md` of this skill). The region limit is what that page says for those Gemini models; this page does not state it for other base models, such as `meta/llama3_1@llama-3.1-8b` in the `--source-model` description (see their own tuning guides). The descriptions of the two `create` examples say so in a short phrase; the commands are left as the help gives them (Adapted).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/tuning-jobs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
