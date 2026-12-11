---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/hp-tuning-jobs
---

# gcloud ai hp-tuning-jobs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ai hp-tuning-jobs cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`HP_TUNING_JOB_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai hp-tuning-jobs cancel - cancel a running hyperparameter tuning
        job

SYNOPSIS
    gcloud ai hp-tuning-jobs cancel (HPTUNING_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    If the job is already finished, the command will not perform any operation.

EXAMPLES
    To cancel a job HP_TUNING_JOB_ID under project PROJECT_ID in region us-central1, run:

        $ gcloud ai hp-tuning-jobs cancel HP_TUNING_JOB_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Hyperparameter tuning job resource - The hyperparameter tuning job to
     cancel. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument hptuning_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       HPTUNING_JOB
          ID of the hyperparameter tuning job or fully qualified identifier for
          the hyperparameter tuning job.

          To set the name attribute:
          + provide the argument hptuning_job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the hyperparameter tuning job.

          To set the region attribute:
          + provide the argument hptuning_job on the command line with a
            fully specified name;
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

        $ gcloud alpha ai hp-tuning-jobs cancel

        $ gcloud beta ai hp-tuning-jobs cancel
```

### gcloud ai hp-tuning-jobs create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; the YAML example in the `--config` description uses the placeholder `IMAGE_URI` instead of the fixed test image `gcr.io/ucaip-test/ucaip-training-test`; specify an image that you have checked (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai hp-tuning-jobs create - create a hyperparameter tuning job

SYNOPSIS
    gcloud ai hp-tuning-jobs create --config=CONFIG --display-name=DISPLAY_NAME
        [--algorithm=ALGORITHM] [--enable-dashboard-access]
        [--enable-web-access] [--labels=[KEY=VALUE,...]]
        [--max-trial-count=MAX_TRIAL_COUNT] [--network=NETWORK]
        [--parallel-trial-count=PARALLEL_TRIAL_COUNT] [--region=REGION]
        [--service-account=SERVICE_ACCOUNT]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a hyperparameter tuning job.

EXAMPLES
    To create a job named test under project PROJECT_ID in region us-central1,
    run:

        $ gcloud ai hp-tuning-jobs create --region=us-central1 \
            --project=PROJECT_ID --config=config.yaml --display-name=test

REQUIRED FLAGS
     --config=CONFIG
        Path to the job configuration file. This file should be a YAML document
        containing a HyperparameterTuningSpec. If an option is specified both
        in the configuration file **and** via command line arguments, the
        command line arguments override the configuration file.

        Example(YAML):

            displayName: TestHpTuningJob
            maxTrialCount: 1
            parallelTrialCount: 1
            studySpec:
              metrics:
              - metricId: x
                goal: MINIMIZE
              parameters:
              - parameterId: z
                integerValueSpec:
                  minValue: 1
                  maxValue: 100
              algorithm: RANDOM_SEARCH
            trialJobSpec:
              workerPoolSpecs:
              - machineSpec:
                  machineType: n1-standard-4
                replicaCount: 1
                containerSpec:
                  imageUri: IMAGE_URI

     --display-name=DISPLAY_NAME
        Display name of the hyperparameter tuning job to create.

OPTIONAL FLAGS
     --algorithm=ALGORITHM
        Search algorithm specified for the given study. ALGORITHM must be one
        of: algorithm-unspecified, grid-search, random-search.

     --enable-dashboard-access
        Whether you want Vertex AI to enable dashboard built on the training
        containers. If set to true, you can access the dashboard at the URIs
        given by CustomJob.web_access_uris or Trial.web_access_uris (within
        HyperparameterTuningJob.trials).

     --enable-web-access
        Whether you want Vertex AI to enable interactive shell access
        (https://cloud.google.com/vertex-ai/docs/training/monitor-debug-interactive-shell)
        to training containers. If set to true, you can access interactive
        shells at the URIs given by CustomJob.web_access_uris or
        Trial.web_access_uris (within HyperparameterTuningJob.trials).

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --max-trial-count=MAX_TRIAL_COUNT
        Desired total number of trials. The default value is 1.

     --network=NETWORK
        Full name of the Google Compute Engine network to which the Job is
        peered with. Private services access must already have been configured.
        If unspecified, the Job is not peered with any network.

     --parallel-trial-count=PARALLEL_TRIAL_COUNT
        Desired number of Trials to run in parallel. The default value is 1.

     Region resource - Cloud region to create a hyperparameter tuning job. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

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
        The email address of a service account to use when running the training
        appplication. You must have the iam.serviceAccounts.actAs permission
        for the specified service account.

     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the hyperparameter tuning job. The 'Vertex AI Service
     Agent' service account must hold permission 'Cloud KMS CryptoKey
     Encrypter/Decrypter'. The arguments in this group can be used to specify
     the attributes of this resource.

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

        $ gcloud alpha ai hp-tuning-jobs create

        $ gcloud beta ai hp-tuning-jobs create
```

### gcloud ai hp-tuning-jobs describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`HP_TUNING_JOB_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai hp-tuning-jobs describe - get detail information about the
        hyperparameter tuning job by given id

SYNOPSIS
    gcloud ai hp-tuning-jobs describe (HPTUNING_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get a job HP_TUNING_JOB_ID under project PROJECT_ID in region us-central1, run:

        $ gcloud ai hp-tuning-jobs describe HP_TUNING_JOB_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Hyperparameter tuning job resource - The hyperparameter tuning job to
     describe. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument hptuning_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       HPTUNING_JOB
          ID of the hyperparameter tuning job or fully qualified identifier for
          the hyperparameter tuning job.

          To set the name attribute:
          + provide the argument hptuning_job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the hyperparameter tuning job.

          To set the region attribute:
          + provide the argument hptuning_job on the command line with a
            fully specified name;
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

        $ gcloud alpha ai hp-tuning-jobs describe

        $ gcloud beta ai hp-tuning-jobs describe
```

### gcloud ai hp-tuning-jobs list

```text
NAME
    gcloud ai hp-tuning-jobs list - list existing hyperparameter tuning jobs

SYNOPSIS
    gcloud ai hp-tuning-jobs list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List existing hyperparameter tuning jobs.

EXAMPLES
    To list the jobs of project example in region us-central1, run:

        $ gcloud ai hp-tuning-jobs list --project=example \
            --region=us-central1

FLAGS
     Region resource - Cloud region to list hyperparameter tuning jobs. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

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

        $ gcloud alpha ai hp-tuning-jobs list

        $ gcloud beta ai hp-tuning-jobs list
```

### gcloud ai hp-tuning-jobs stream-logs

Adapted (not in the official docs): in this help text, the `stream-logs` example passes the job once and adds `--region=REGION`, which the SYNOPSIS requires, and the project (`--project=PROJECT_ID`) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai hp-tuning-jobs stream-logs - stream logs from a running Vertex AI
        hyperparameter tuning job

SYNOPSIS
    gcloud ai hp-tuning-jobs stream-logs (HPTUNING_JOB : --region=REGION)
        [--allow-multiline-logs]
        [--polling-interval=POLLING_INTERVAL; default=60]
        [--task-name=TASK_NAME] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To stream logs of a hyperparameter tuning job, run:

        $ gcloud ai hp-tuning-jobs stream-logs HP_TUNING_JOB --region=REGION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Hyperparameter tuning job resource - The hyperparameter tuning job to
     fetch stream log. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument hptuning_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       HPTUNING_JOB
          ID of the hyperparameter tuning job or fully qualified identifier for
          the hyperparameter tuning job.

          To set the name attribute:
          + provide the argument hptuning_job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the hyperparameter tuning job.

          To set the region attribute:
          + provide the argument hptuning_job on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

FLAGS
     --allow-multiline-logs
        Output multiline log messages as single records.

     --polling-interval=POLLING_INTERVAL; default=60
        Number of seconds to wait between efforts to fetch the latest log
        messages.

     --task-name=TASK_NAME
        If set, display only the logs for this particular task.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai hp-tuning-jobs stream-logs

        $ gcloud beta ai hp-tuning-jobs stream-logs
```

### gcloud beta ai hp-tuning-jobs cancel

```text
NAME
    gcloud beta ai hp-tuning-jobs cancel - cancel a running hyperparameter
        tuning job

SYNOPSIS
    gcloud beta ai hp-tuning-jobs cancel (HPTUNING_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai hp-tuning-jobs create

```text
NAME
    gcloud beta ai hp-tuning-jobs create - create a hyperparameter tuning job

SYNOPSIS
    gcloud beta ai hp-tuning-jobs create --config=CONFIG
        --display-name=DISPLAY_NAME [--algorithm=ALGORITHM]
        [--enable-dashboard-access] [--enable-web-access]
        [--labels=[KEY=VALUE,...]] [--max-trial-count=MAX_TRIAL_COUNT]
        [--network=NETWORK] [--parallel-trial-count=PARALLEL_TRIAL_COUNT]
        [--region=REGION] [--service-account=SERVICE_ACCOUNT]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai hp-tuning-jobs describe

```text
NAME
    gcloud beta ai hp-tuning-jobs describe - get detail information about the
        hyperparameter tuning job by given id

SYNOPSIS
    gcloud beta ai hp-tuning-jobs describe (HPTUNING_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai hp-tuning-jobs list

```text
NAME
    gcloud beta ai hp-tuning-jobs list - list existing hyperparameter tuning
        jobs

SYNOPSIS
    gcloud beta ai hp-tuning-jobs list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai hp-tuning-jobs stream-logs

```text
NAME
    gcloud beta ai hp-tuning-jobs stream-logs - stream logs from a running
        Vertex AI hyperparameter tuning job

SYNOPSIS
    gcloud beta ai hp-tuning-jobs stream-logs (HPTUNING_JOB : --region=REGION)
        [--allow-multiline-logs]
        [--polling-interval=POLLING_INTERVAL; default=60]
        [--task-name=TASK_NAME] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai hp-tuning-jobs cancel

```text
NAME
    gcloud alpha ai hp-tuning-jobs cancel - cancel a running hyperparameter
        tuning job

SYNOPSIS
    gcloud alpha ai hp-tuning-jobs cancel (HPTUNING_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai hp-tuning-jobs create

```text
NAME
    gcloud alpha ai hp-tuning-jobs create - create a hyperparameter tuning job

SYNOPSIS
    gcloud alpha ai hp-tuning-jobs create --config=CONFIG
        --display-name=DISPLAY_NAME [--algorithm=ALGORITHM]
        [--enable-dashboard-access] [--enable-web-access]
        [--labels=[KEY=VALUE,...]] [--max-trial-count=MAX_TRIAL_COUNT]
        [--network=NETWORK] [--parallel-trial-count=PARALLEL_TRIAL_COUNT]
        [--region=REGION] [--service-account=SERVICE_ACCOUNT]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai hp-tuning-jobs describe

```text
NAME
    gcloud alpha ai hp-tuning-jobs describe - get detail information about the
        hyperparameter tuning job by given id

SYNOPSIS
    gcloud alpha ai hp-tuning-jobs describe (HPTUNING_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai hp-tuning-jobs list

```text
NAME
    gcloud alpha ai hp-tuning-jobs list - list existing hyperparameter tuning
        jobs

SYNOPSIS
    gcloud alpha ai hp-tuning-jobs list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai hp-tuning-jobs stream-logs

```text
NAME
    gcloud alpha ai hp-tuning-jobs stream-logs - stream logs from a running
        Vertex AI hyperparameter tuning job

SYNOPSIS
    gcloud alpha ai hp-tuning-jobs stream-logs (HPTUNING_JOB : --region=REGION)
        [--allow-multiline-logs]
        [--polling-interval=POLLING_INTERVAL; default=60]
        [--task-name=TASK_NAME] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ai hp-tuning-jobs cancel` | `HPTUNING_JOB` | POSITIONAL ARGUMENTS | ID of the hyperparameter tuning job or fully qualified identifier for the hyperparameter tuning job. |
| `gcloud ai hp-tuning-jobs cancel` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the hyperparameter tuning job. |
| `gcloud ai hp-tuning-jobs create` | `--config=CONFIG` | REQUIRED FLAGS | Path to the job configuration file. |
| `gcloud ai hp-tuning-jobs create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Display name of the hyperparameter tuning job to create. |
| `gcloud ai hp-tuning-jobs create` | `--algorithm=ALGORITHM` | OPTIONAL FLAGS | Search algorithm specified for the given study. |
| `gcloud ai hp-tuning-jobs create` | `--enable-dashboard-access` | OPTIONAL FLAGS | Whether you want Vertex AI to enable dashboard built on the training containers. |
| `gcloud ai hp-tuning-jobs create` | `--enable-web-access` | OPTIONAL FLAGS | Whether you want Vertex AI to enable interactive shell access (https://cloud.google.com/vertex-ai/docs/training/monitor-debug-interactive-shell) to training containers. |
| `gcloud ai hp-tuning-jobs create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud ai hp-tuning-jobs create` | `--max-trial-count=MAX_TRIAL_COUNT` | OPTIONAL FLAGS | Desired total number of trials. |
| `gcloud ai hp-tuning-jobs create` | `--network=NETWORK` | OPTIONAL FLAGS | Full name of the Google Compute Engine network to which the Job is peered with. |
| `gcloud ai hp-tuning-jobs create` | `--parallel-trial-count=PARALLEL_TRIAL_COUNT` | OPTIONAL FLAGS | Desired number of Trials to run in parallel. |
| `gcloud ai hp-tuning-jobs create` | `--region=REGION` | OPTIONAL FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai hp-tuning-jobs create` | `--service-account=SERVICE_ACCOUNT` | OPTIONAL FLAGS | The email address of a service account to use when running the training appplication. |
| `gcloud ai hp-tuning-jobs create` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud ai hp-tuning-jobs create` | `--kms-keyring=KMS_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud ai hp-tuning-jobs create` | `--kms-location=KMS_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud ai hp-tuning-jobs create` | `--kms-project=KMS_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud ai hp-tuning-jobs describe` | `HPTUNING_JOB` | POSITIONAL ARGUMENTS | ID of the hyperparameter tuning job or fully qualified identifier for the hyperparameter tuning job. |
| `gcloud ai hp-tuning-jobs describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the hyperparameter tuning job. |
| `gcloud ai hp-tuning-jobs list` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai hp-tuning-jobs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud ai hp-tuning-jobs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud ai hp-tuning-jobs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud ai hp-tuning-jobs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud ai hp-tuning-jobs list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud ai hp-tuning-jobs stream-logs` | `HPTUNING_JOB` | POSITIONAL ARGUMENTS | ID of the hyperparameter tuning job or fully qualified identifier for the hyperparameter tuning job. |
| `gcloud ai hp-tuning-jobs stream-logs` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the hyperparameter tuning job. |
| `gcloud ai hp-tuning-jobs stream-logs` | `--allow-multiline-logs` | FLAGS | Output multiline log messages as single records. |
| `gcloud ai hp-tuning-jobs stream-logs` | `--polling-interval=POLLING_INTERVAL` | FLAGS | Number of seconds to wait between efforts to fetch the latest log messages. Default: 60. |
| `gcloud ai hp-tuning-jobs stream-logs` | `--task-name=TASK_NAME` | FLAGS | If set, display only the logs for this particular task. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` / `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`HP_TUNING_JOB_ID`), also in their descriptions.
- Corrected from the official docs: the YAML example in the `--config` description of `gcloud ai hp-tuning-jobs create` uses the container image `gcr.io/ucaip-test/ucaip-training-test` in `trialJobSpec.workerPoolSpecs[].containerSpec.imageUri`, a fixed test image named in the help text, not an image you have checked; this page writes the placeholder `IMAGE_URI` there (Adapted). Specify an image that you have checked and that runs the training code to tune: code that takes the hyperparameters of each trial and reports the metric to optimize. A pre-built training container from https://cloud.google.com/vertex-ai/docs/training/pre-built-containers provides only the framework and does not include such code.
- Corrected from the official docs: the `stream-logs` example repeats the command name (`stream-logs stream-logs HP_TUNING_JOB`), so `stream-logs` is taken as the job and `HP_TUNING_JOB` as an extra argument (gcloud 593.0.0: "unrecognized arguments: HP_TUNING_JOB"), and it gives no `--region`, which the SYNOPSIS requires (`gcloud ai hp-tuning-jobs stream-logs (HPTUNING_JOB : --region=REGION)`; without it or the `ai/region` property, gcloud 593.0.0 fails with "Error parsing [hptuning_job]"). This page writes `gcloud ai hp-tuning-jobs stream-logs HP_TUNING_JOB --region=REGION --project=PROJECT_ID` (Adapted; the project is also required: without `--project` or the `core/project` property, gcloud 593.0.0 fails with "Failed to find attribute [project]"); replace `HP_TUNING_JOB` with the job ID, `REGION` with its region and `PROJECT_ID` with its project.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/hp-tuning-jobs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
