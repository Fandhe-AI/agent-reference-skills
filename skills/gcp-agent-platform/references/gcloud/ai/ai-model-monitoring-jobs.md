---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/model-monitoring-jobs
---

# gcloud ai model-monitoring-jobs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ai model-monitoring-jobs create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATASET_ID`, `ENDPOINT_ID`), also in its description; the email addresses and domains on real email domains use the reserved `example.com` domain; the example in the `--notification-channels` description names the project and the existing resources with placeholders (`PROJECT_ID`, `CHANNEL_ID_1`, `CHANNEL_ID_2`); the YAML example in the `--monitoring-config-from-file` description names the existing deployed models with placeholders (`DEPLOYED_MODEL_ID_1`, `DEPLOYED_MODEL_ID_2`) (Notes); the example in the `--feature-attribution-thresholds` description writes the flag with its leading `--` (Notes); the `create` example names the Cloud Storage bucket with the placeholder `BUCKET_NAME` (Notes); the YAML example in the `--monitoring-config-from-file` description names the Cloud Storage bucket with the placeholder `BUCKET_NAME` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai model-monitoring-jobs create - create a new Vertex AI model
        monitoring job

SYNOPSIS
    gcloud ai model-monitoring-jobs create --display-name=DISPLAY_NAME
        --emails=[EMAILS,...] --endpoint=ENDPOINT
        --prediction-sampling-rate=PREDICTION_SAMPLING_RATE
        [--analysis-instance-schema=ANALYSIS_INSTANCE_SCHEMA]
        [--[no-]anomaly-cloud-logging] [--labels=[KEY=VALUE,...]]
        [--log-ttl=LOG_TTL]
        [--monitoring-frequency=MONITORING_FREQUENCY; default=24]
        [--notification-channels=[NOTIFICATION_CHANNELS,...]]
        [--predict-instance-schema=PREDICT_INSTANCE_SCHEMA] [--region=REGION]
        [--sample-predict-request=SAMPLE_PREDICT_REQUEST]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [--monitoring-config-from-file=MONITORING_CONFIG_FROM_FILE
          | --feature-attribution-thresholds=[KEY=VALUE,...]
          --feature-thresholds=[KEY=VALUE,...] --target-field=TARGET_FIELD
          --training-sampling-rate=TRAINING_SAMPLING_RATE;
          default=1.0 --bigquery-uri=BIGQUERY_URI | --dataset=DATASET
          | --data-format=DATA_FORMAT --gcs-uris=[GCS_URIS,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Vertex AI model monitoring job.

EXAMPLES
    To create a model deployment monitoring job under project PROJECT_ID in region
    us-central1 for endpoint ENDPOINT_ID, run:

        $ gcloud ai model-monitoring-jobs create --project=PROJECT_ID \
            --region=us-central1 --display-name=my_monitoring_job \
            --emails=a@example.com,b@example.com --endpoint=ENDPOINT_ID \
            --prediction-sampling-rate=0.2

    To create a model deployment monitoring job with drift detection for all
    the deployed models under the endpoint ENDPOINT_ID, run:

        $ gcloud ai model-monitoring-jobs create --project=PROJECT_ID \
            --region=us-central1 --display-name=my_monitoring_job \
            --emails=a@example.com,b@example.com --endpoint=ENDPOINT_ID \
            --prediction-sampling-rate=0.2 \
            --feature-thresholds=feat1=0.1,feat2=0.2,feat3=0.2,feat4=0.3

    To create a model deployment monitoring job with skew detection for all the
    deployed models under the endpoint ENDPOINT_ID, with training dataset from Google
    Cloud Storage, run:

        $ gcloud ai model-monitoring-jobs create --project=PROJECT_ID \
            --region=us-central1 --display-name=my_monitoring_job \
            --emails=a@example.com,b@example.com --endpoint=ENDPOINT_ID \
            --prediction-sampling-rate=0.2 \
            --feature-thresholds=feat1=0.1,feat2=0.2,feat3=0.2,feat4=0.3 \
            --target-field=price --data-format=csv \
            --gcs-uris=gs://BUCKET_NAME/dataset.csv

    To create a model deployment monitoring job with skew detection for all the
    deployed models under the endpoint ENDPOINT_ID, with training dataset from Vertex
    AI dataset DATASET_ID, run:

        $ gcloud ai model-monitoring-jobs create --project=PROJECT_ID \
            --region=us-central1 --display-name=my_monitoring_job \
            --emails=a@example.com,b@example.com --endpoint=ENDPOINT_ID \
            --prediction-sampling-rate=0.2 \
            --feature-thresholds=feat1=0.1,feat2=0.2,feat3=0.2,feat4=0.3 \
            --target-field=price --dataset=DATASET_ID

    To create a model deployment monitoring job with different drift detection
    or skew detection for different deployed models, run:

        $ gcloud ai model-monitoring-jobs create --project=PROJECT_ID \
            --region=us-central1 --display-name=my_monitoring_job \
            --emails=a@example.com,b@example.com --endpoint=ENDPOINT_ID \
            --prediction-sampling-rate=0.2 \
            --monitoring-config-from-file=your_objective_config.yaml

    After creating the monitoring job, be sure to send some predict requests.
    It will be used to generate some metadata for analysis purpose, like
    predict and analysis instance schema.

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        Display name of the model deployment monitoring job.

     --emails=[EMAILS,...]
        Comma-separated email address list. e.g.
        --emails=a@example.com,b@example.com

     --endpoint=ENDPOINT
        Id of the endpoint.

     --prediction-sampling-rate=PREDICTION_SAMPLING_RATE
        Prediction sampling rate.

OPTIONAL FLAGS
     --analysis-instance-schema=ANALYSIS_INSTANCE_SCHEMA
        YAML schema file uri(Google Cloud Storage) describing the format of a
        single instance that you want Tensorflow Data Validation (TFDV) to
        analyze.

     --[no-]anomaly-cloud-logging
        If true, anomaly will be sent to Cloud Logging. Use
        --anomaly-cloud-logging to enable and --no-anomaly-cloud-logging to
        disable.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --log-ttl=LOG_TTL
        TTL of BigQuery tables in user projects which stores logs(Day-based
        unit).

     --monitoring-frequency=MONITORING_FREQUENCY; default=24
        Monitoring frequency, unit is 1 hour.

     --notification-channels=[NOTIFICATION_CHANNELS,...]
        Comma-separated notification channel list. e.g.
        --notification-channels=projects/PROJECT_ID/notificationChannels/CHANNEL_ID_1,projects/PROJECT_ID/notificationChannels/CHANNEL_ID_2

     --predict-instance-schema=PREDICT_INSTANCE_SCHEMA
        YAML schema file uri(Google Cloud Storage) describing the format of a
        single instance, which are given to format this Endpoint's prediction.
        If not set, predict schema will be generated from collected predict
        requests.

     Region resource - Cloud region to create model deployment monitoring job.
     This represents a Cloud resource. (NOTE) Some attributes are not given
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

     --sample-predict-request=SAMPLE_PREDICT_REQUEST
        Path to a local file containing the body of a JSON object. Same format
        as [PredictRequest.instances][], this can be set as a replacement of
        predict-instance-schema. If not set, predict schema will be generated
        from collected predict requests.

        An example of a JSON request:

            {"x": [1, 2], "y": [3, 4]}

     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the model deployment monitoring job. The 'Vertex AI
     Service Agent' service account must hold permission 'Cloud KMS CryptoKey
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

     At most one of these can be specified:

       --monitoring-config-from-file=MONITORING_CONFIG_FROM_FILE
          Path to the model monitoring objective config file. This file should
          be a YAML document containing a
          ModelDeploymentMonitoringJob(https://cloud.google.com/vertex-ai/docs/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#ModelDeploymentMonitoringJob),
          but only the ModelDeploymentMonitoringObjectiveConfig needs to be
          configured.

          Note: Only one of --monitoring-config-from-file and other objective
          config set, like --feature-thresholds,
          --feature-attribution-thresholds needs to be set.

          Example(YAML):

              modelDeploymentMonitoringObjectiveConfigs:
              - deployedModelId: 'DEPLOYED_MODEL_ID_1'
                objectiveConfig:
                  trainingDataset:
                    dataFormat: csv
                    gcsSource:
                      uris:
                      - gs://BUCKET_NAME/training_data.csv
                    targetField: price
                  trainingPredictionSkewDetectionConfig:
                    skewThresholds:
                      feat1:
                        value: 0.9
                      feat2:
                        value: 0.8
              - deployedModelId: 'DEPLOYED_MODEL_ID_2'
                objectiveConfig:
                  predictionDriftDetectionConfig:
                    driftThresholds:
                      feat1:
                        value: 0.3
                      feat2:
                        value: 0.4

       Or at least one of these can be specified:

         --feature-attribution-thresholds=[KEY=VALUE,...]
            List of feature-attribution score threshold value pairs(Apply for
            all the deployed models under the endpoint, if you want to specify
            different thresholds for different deployed model, please use flag
            --monitoring-config-from-file or call API directly). If only
            feature name is set, the default threshold value would be 0.3.

            For example:
            --feature-attribution-thresholds=feat1=0.1,feat2,feat3=0.2

         --feature-thresholds=[KEY=VALUE,...]
            List of feature-threshold value pairs(Apply for all the deployed
            models under the endpoint, if you want to specify different
            thresholds for different deployed model, please use flag
            --monitoring-config-from-file or call API directly). If only
            feature name is set, the default threshold value would be 0.3.

            For example: --feature-thresholds=feat1=0.1,feat2,feat3=0.2

         --target-field=TARGET_FIELD
            Target field name the model is to predict. Must be provided if
            you'd like to do training-prediction skew detection.

         --training-sampling-rate=TRAINING_SAMPLING_RATE; default=1.0
            Training Dataset sampling rate.

         At most one of these can be specified:

           --bigquery-uri=BIGQUERY_URI
              BigQuery table of the unmanaged Dataset used to train this Model.
              For example: bq://projectId.bqDatasetId.bqTableId.

           --dataset=DATASET
              Id of Vertex AI Dataset used to train this Model.

           Or at least one of these can be specified:

             --data-format=DATA_FORMAT
                Data format of the dataset, must be provided if the input is
                from Google Cloud Storage. The possible formats are: tf-record,
                csv

             --gcs-uris=[GCS_URIS,...]
                Comma-separated Google Cloud Storage uris of the unmanaged
                Datasets used to train this Model.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai model-monitoring-jobs create

        $ gcloud beta ai model-monitoring-jobs create
```

### gcloud ai model-monitoring-jobs delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MONITORING_JOB_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai model-monitoring-jobs delete - delete an existing Vertex AI model
        deployment monitoring job

SYNOPSIS
    gcloud ai model-monitoring-jobs delete (MONITORING_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an existing Vertex AI model deployment monitoring job.

EXAMPLES
    To delete a model deployment monitoring job MONITORING_JOB_ID of project PROJECT_ID in
    region us-central1, run:

        $ gcloud ai model-monitoring-jobs delete MONITORING_JOB_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Monitoring job resource - The model deployment monitoring job to delete.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument monitoring_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MONITORING_JOB
          ID of the monitoring_job or fully qualified identifier for the
          monitoring_job.

          To set the name attribute:
          + provide the argument monitoring_job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the monitoring_job.

          To set the region attribute:
          + provide the argument monitoring_job on the command line with a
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

        $ gcloud alpha ai model-monitoring-jobs delete

        $ gcloud beta ai model-monitoring-jobs delete
```

### gcloud ai model-monitoring-jobs describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MONITORING_JOB_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai model-monitoring-jobs describe - get detailed model deployment
        monitoring job information about the given job id

SYNOPSIS
    gcloud ai model-monitoring-jobs describe (MONITORING_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get detailed model deployment monitoring job information about the given
    job id.

EXAMPLES
    Describe a model deployment monitoring job MONITORING_JOB_ID of project PROJECT_ID in region
    us-central1, run:

        $ gcloud ai model-monitoring-jobs describe MONITORING_JOB_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Monitoring job resource - The model deployment monitoring job to describe.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument monitoring_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MONITORING_JOB
          ID of the monitoring_job or fully qualified identifier for the
          monitoring_job.

          To set the name attribute:
          + provide the argument monitoring_job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the monitoring_job.

          To set the region attribute:
          + provide the argument monitoring_job on the command line with a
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

        $ gcloud alpha ai model-monitoring-jobs describe

        $ gcloud beta ai model-monitoring-jobs describe
```

### gcloud ai model-monitoring-jobs list

```text
NAME
    gcloud ai model-monitoring-jobs list - list the model deployment monitoring
        jobs of the given project and region

SYNOPSIS
    gcloud ai model-monitoring-jobs list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List the model deployment monitoring jobs of the given project and region.

EXAMPLES
    List the model deployment monitoring jobs of project example in region
    us-central1, run:

        $ gcloud ai model-monitoring-jobs list --project=example \
            --region=us-central1

FLAGS
     Region resource - Cloud region to list model deployment monitoring jobs.
     This represents a Cloud resource. (NOTE) Some attributes are not given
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

        $ gcloud alpha ai model-monitoring-jobs list

        $ gcloud beta ai model-monitoring-jobs list
```

### gcloud ai model-monitoring-jobs pause

Adapted (not in the official docs): in this help text, the `pause` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MONITORING_JOB_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai model-monitoring-jobs pause - pause a running Vertex AI model
        deployment monitoring job

SYNOPSIS
    gcloud ai model-monitoring-jobs pause (MONITORING_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Pause a running Vertex AI model deployment monitoring job.

EXAMPLES
    To pause a model deployment monitoring job MONITORING_JOB_ID of project PROJECT_ID in region
    us-central1, run:

        $ gcloud ai model-monitoring-jobs pause MONITORING_JOB_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Monitoring job resource - The model deployment monitoring job to pause.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument monitoring_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MONITORING_JOB
          ID of the monitoring_job or fully qualified identifier for the
          monitoring_job.

          To set the name attribute:
          + provide the argument monitoring_job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the monitoring_job.

          To set the region attribute:
          + provide the argument monitoring_job on the command line with a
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

        $ gcloud alpha ai model-monitoring-jobs pause

        $ gcloud beta ai model-monitoring-jobs pause
```

### gcloud ai model-monitoring-jobs resume

Adapted (not in the official docs): in this help text, the `resume` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MONITORING_JOB_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai model-monitoring-jobs resume - resume a paused Vertex AI model
        deployment monitoring job

SYNOPSIS
    gcloud ai model-monitoring-jobs resume (MONITORING_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Resume a paused Vertex AI model deployment monitoring job.

EXAMPLES
    To resume a model deployment monitoring job MONITORING_JOB_ID of project PROJECT_ID in
    region us-central1, run:

        $ gcloud ai model-monitoring-jobs resume MONITORING_JOB_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Monitoring job resource - The model deployment monitoring job to resume.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument monitoring_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MONITORING_JOB
          ID of the monitoring_job or fully qualified identifier for the
          monitoring_job.

          To set the name attribute:
          + provide the argument monitoring_job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the monitoring_job.

          To set the region attribute:
          + provide the argument monitoring_job on the command line with a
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

        $ gcloud alpha ai model-monitoring-jobs resume

        $ gcloud beta ai model-monitoring-jobs resume
```

### gcloud ai model-monitoring-jobs update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`MONITORING_JOB_ID --region=REGION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MONITORING_JOB_ID`), also in its description; the email addresses and domains on real email domains use the reserved `example.com` domain; the example in the `--notification-channels` description names the project and the existing resources with placeholders (`PROJECT_ID`, `CHANNEL_ID_1`, `CHANNEL_ID_2`); the YAML example in the `--monitoring-config-from-file` description names the existing deployed models with placeholders (`DEPLOYED_MODEL_ID_1`, `DEPLOYED_MODEL_ID_2`) (Notes); the example in the `--feature-attribution-thresholds` description writes the flag with its leading `--` (Notes); the YAML example in the `--monitoring-config-from-file` description names the Cloud Storage bucket with the placeholder `BUCKET_NAME` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai model-monitoring-jobs update - update an Vertex AI model
        deployment monitoring job

SYNOPSIS
    gcloud ai model-monitoring-jobs update (MONITORING_JOB : --region=REGION)
        [--analysis-instance-schema=ANALYSIS_INSTANCE_SCHEMA]
        [--[no-]anomaly-cloud-logging] [--display-name=DISPLAY_NAME]
        [--emails=[EMAILS,...]] [--log-ttl=LOG_TTL]
        [--monitoring-frequency=MONITORING_FREQUENCY]
        [--notification-channels=[NOTIFICATION_CHANNELS,...]]
        [--prediction-sampling-rate=PREDICTION_SAMPLING_RATE]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--monitoring-config-from-file=MONITORING_CONFIG_FROM_FILE
          | --feature-attribution-thresholds=[KEY=VALUE,...]
          --feature-thresholds=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an Vertex AI model deployment monitoring job.

EXAMPLES
    To update display name of model deployment monitoring job MONITORING_JOB_ID under project
    PROJECT_ID in region us-central1, run:

        $ gcloud ai model-monitoring-jobs update MONITORING_JOB_ID \
            --display-name=new-name --project=PROJECT_ID --region=us-central1

POSITIONAL ARGUMENTS
     Monitoring job resource - The model deployment monitoring job to update.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument monitoring_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MONITORING_JOB
          ID of the monitoring_job or fully qualified identifier for the
          monitoring_job.

          To set the name attribute:
          + provide the argument monitoring_job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the monitoring_job.

          To set the region attribute:
          + provide the argument monitoring_job on the command line with a
            fully specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

FLAGS
     --analysis-instance-schema=ANALYSIS_INSTANCE_SCHEMA
        YAML schema file uri(Google Cloud Storage) describing the format of a
        single instance that you want Tensorflow Data Validation (TFDV) to
        analyze.

     --[no-]anomaly-cloud-logging
        If true, anomaly will be sent to Cloud Logging. Use
        --anomaly-cloud-logging to enable and --no-anomaly-cloud-logging to
        disable.

     --display-name=DISPLAY_NAME
        Display name of the model deployment monitoring job.

     --emails=[EMAILS,...]
        Comma-separated email address list. e.g.
        --emails=a@example.com,b@example.com

     --log-ttl=LOG_TTL
        TTL of BigQuery tables in user projects which stores logs(Day-based
        unit).

     --monitoring-frequency=MONITORING_FREQUENCY
        Monitoring frequency, unit is 1 hour.

     --notification-channels=[NOTIFICATION_CHANNELS,...]
        Comma-separated notification channel list. e.g.
        --notification-channels=projects/PROJECT_ID/notificationChannels/CHANNEL_ID_1,projects/PROJECT_ID/notificationChannels/CHANNEL_ID_2

     --prediction-sampling-rate=PREDICTION_SAMPLING_RATE
        Prediction sampling rate.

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

              $ gcloud ai model-monitoring-jobs update MONITORING_JOB_ID --region=REGION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud ai model-monitoring-jobs update MONITORING_JOB_ID --region=REGION --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     At most one of these can be specified:

       --monitoring-config-from-file=MONITORING_CONFIG_FROM_FILE
          Path to the model monitoring objective config file. This file should
          be a YAML document containing a
          ModelDeploymentMonitoringJob(https://cloud.google.com/vertex-ai/docs/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#ModelDeploymentMonitoringJob),
          but only the ModelDeploymentMonitoringObjectiveConfig needs to be
          configured.

          Note: Only one of --monitoring-config-from-file and other objective
          config set, like --feature-thresholds,
          --feature-attribution-thresholds needs to be set.

          Example(YAML):

              modelDeploymentMonitoringObjectiveConfigs:
              - deployedModelId: 'DEPLOYED_MODEL_ID_1'
                objectiveConfig:
                  trainingDataset:
                    dataFormat: csv
                    gcsSource:
                      uris:
                      - gs://BUCKET_NAME/training_data.csv
                    targetField: price
                  trainingPredictionSkewDetectionConfig:
                    skewThresholds:
                      feat1:
                        value: 0.9
                      feat2:
                        value: 0.8
              - deployedModelId: 'DEPLOYED_MODEL_ID_2'
                objectiveConfig:
                  predictionDriftDetectionConfig:
                    driftThresholds:
                      feat1:
                        value: 0.3
                      feat2:
                        value: 0.4

       Or at least one of these can be specified:

         --feature-attribution-thresholds=[KEY=VALUE,...]
            List of feature-attribution score threshold value pairs(Apply for
            all the deployed models under the endpoint, if you want to specify
            different thresholds for different deployed model, please use flag
            --monitoring-config-from-file or call API directly). If only
            feature name is set, the default threshold value would be 0.3.

            For example:
            --feature-attribution-thresholds=feat1=0.1,feat2,feat3=0.2

         --feature-thresholds=[KEY=VALUE,...]
            List of feature-threshold value pairs(Apply for all the deployed
            models under the endpoint, if you want to specify different
            thresholds for different deployed model, please use flag
            --monitoring-config-from-file or call API directly). If only
            feature name is set, the default threshold value would be 0.3.

            For example: --feature-thresholds=feat1=0.1,feat2,feat3=0.2

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai model-monitoring-jobs update

        $ gcloud beta ai model-monitoring-jobs update
```

### gcloud beta ai model-monitoring-jobs create

```text
NAME
    gcloud beta ai model-monitoring-jobs create - create a new Vertex AI model
        monitoring job

SYNOPSIS
    gcloud beta ai model-monitoring-jobs create --display-name=DISPLAY_NAME
        --emails=[EMAILS,...] --endpoint=ENDPOINT
        --prediction-sampling-rate=PREDICTION_SAMPLING_RATE
        [--analysis-instance-schema=ANALYSIS_INSTANCE_SCHEMA]
        [--[no-]anomaly-cloud-logging] [--labels=[KEY=VALUE,...]]
        [--log-ttl=LOG_TTL]
        [--monitoring-frequency=MONITORING_FREQUENCY; default=24]
        [--notification-channels=[NOTIFICATION_CHANNELS,...]]
        [--predict-instance-schema=PREDICT_INSTANCE_SCHEMA] [--region=REGION]
        [--sample-predict-request=SAMPLE_PREDICT_REQUEST]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [--monitoring-config-from-file=MONITORING_CONFIG_FROM_FILE
          | --feature-attribution-thresholds=[KEY=VALUE,...]
          --feature-thresholds=[KEY=VALUE,...] --target-field=TARGET_FIELD
          --training-sampling-rate=TRAINING_SAMPLING_RATE;
          default=1.0 --bigquery-uri=BIGQUERY_URI | --dataset=DATASET
          | --data-format=DATA_FORMAT --gcs-uris=[GCS_URIS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai model-monitoring-jobs delete

```text
NAME
    gcloud beta ai model-monitoring-jobs delete - delete an existing Vertex AI
        model deployment monitoring job

SYNOPSIS
    gcloud beta ai model-monitoring-jobs delete
        (MONITORING_JOB : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai model-monitoring-jobs describe

```text
NAME
    gcloud beta ai model-monitoring-jobs describe - get detailed model
        deployment monitoring job information about the given job id

SYNOPSIS
    gcloud beta ai model-monitoring-jobs describe
        (MONITORING_JOB : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai model-monitoring-jobs list

```text
NAME
    gcloud beta ai model-monitoring-jobs list - list the model deployment
        monitoring jobs of the given project and region

SYNOPSIS
    gcloud beta ai model-monitoring-jobs list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai model-monitoring-jobs pause

```text
NAME
    gcloud beta ai model-monitoring-jobs pause - pause a running Vertex AI
        model deployment monitoring job

SYNOPSIS
    gcloud beta ai model-monitoring-jobs pause
        (MONITORING_JOB : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai model-monitoring-jobs resume

```text
NAME
    gcloud beta ai model-monitoring-jobs resume - resume a paused Vertex AI
        model deployment monitoring job

SYNOPSIS
    gcloud beta ai model-monitoring-jobs resume
        (MONITORING_JOB : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai model-monitoring-jobs update

```text
NAME
    gcloud beta ai model-monitoring-jobs update - update an Vertex AI model
        deployment monitoring job

SYNOPSIS
    gcloud beta ai model-monitoring-jobs update
        (MONITORING_JOB : --region=REGION)
        [--analysis-instance-schema=ANALYSIS_INSTANCE_SCHEMA]
        [--[no-]anomaly-cloud-logging] [--display-name=DISPLAY_NAME]
        [--emails=[EMAILS,...]] [--log-ttl=LOG_TTL]
        [--monitoring-frequency=MONITORING_FREQUENCY]
        [--notification-channels=[NOTIFICATION_CHANNELS,...]]
        [--prediction-sampling-rate=PREDICTION_SAMPLING_RATE]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--monitoring-config-from-file=MONITORING_CONFIG_FROM_FILE
          | --feature-attribution-thresholds=[KEY=VALUE,...]
          --feature-thresholds=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai model-monitoring-jobs create

```text
NAME
    gcloud alpha ai model-monitoring-jobs create - create a new Vertex AI model
        monitoring job

SYNOPSIS
    gcloud alpha ai model-monitoring-jobs create --display-name=DISPLAY_NAME
        --emails=[EMAILS,...] --endpoint=ENDPOINT
        --prediction-sampling-rate=PREDICTION_SAMPLING_RATE
        [--analysis-instance-schema=ANALYSIS_INSTANCE_SCHEMA]
        [--[no-]anomaly-cloud-logging] [--labels=[KEY=VALUE,...]]
        [--log-ttl=LOG_TTL]
        [--monitoring-frequency=MONITORING_FREQUENCY; default=24]
        [--notification-channels=[NOTIFICATION_CHANNELS,...]]
        [--predict-instance-schema=PREDICT_INSTANCE_SCHEMA] [--region=REGION]
        [--sample-predict-request=SAMPLE_PREDICT_REQUEST]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [--monitoring-config-from-file=MONITORING_CONFIG_FROM_FILE
          | --feature-attribution-thresholds=[KEY=VALUE,...]
          --feature-thresholds=[KEY=VALUE,...] --target-field=TARGET_FIELD
          --training-sampling-rate=TRAINING_SAMPLING_RATE;
          default=1.0 --bigquery-uri=BIGQUERY_URI | --dataset=DATASET
          | --data-format=DATA_FORMAT --gcs-uris=[GCS_URIS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai model-monitoring-jobs delete

```text
NAME
    gcloud alpha ai model-monitoring-jobs delete - delete an existing Vertex AI
        model deployment monitoring job

SYNOPSIS
    gcloud alpha ai model-monitoring-jobs delete
        (MONITORING_JOB : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai model-monitoring-jobs describe

```text
NAME
    gcloud alpha ai model-monitoring-jobs describe - get detailed model
        deployment monitoring job information about the given job id

SYNOPSIS
    gcloud alpha ai model-monitoring-jobs describe
        (MONITORING_JOB : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai model-monitoring-jobs list

```text
NAME
    gcloud alpha ai model-monitoring-jobs list - list the model deployment
        monitoring jobs of the given project and region

SYNOPSIS
    gcloud alpha ai model-monitoring-jobs list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai model-monitoring-jobs pause

```text
NAME
    gcloud alpha ai model-monitoring-jobs pause - pause a running Vertex AI
        model deployment monitoring job

SYNOPSIS
    gcloud alpha ai model-monitoring-jobs pause
        (MONITORING_JOB : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai model-monitoring-jobs resume

```text
NAME
    gcloud alpha ai model-monitoring-jobs resume - resume a paused Vertex AI
        model deployment monitoring job

SYNOPSIS
    gcloud alpha ai model-monitoring-jobs resume
        (MONITORING_JOB : --region=REGION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai model-monitoring-jobs update

```text
NAME
    gcloud alpha ai model-monitoring-jobs update - update an Vertex AI model
        deployment monitoring job

SYNOPSIS
    gcloud alpha ai model-monitoring-jobs update
        (MONITORING_JOB : --region=REGION)
        [--analysis-instance-schema=ANALYSIS_INSTANCE_SCHEMA]
        [--[no-]anomaly-cloud-logging] [--display-name=DISPLAY_NAME]
        [--emails=[EMAILS,...]] [--log-ttl=LOG_TTL]
        [--monitoring-frequency=MONITORING_FREQUENCY]
        [--notification-channels=[NOTIFICATION_CHANNELS,...]]
        [--prediction-sampling-rate=PREDICTION_SAMPLING_RATE]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--monitoring-config-from-file=MONITORING_CONFIG_FROM_FILE
          | --feature-attribution-thresholds=[KEY=VALUE,...]
          --feature-thresholds=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ai model-monitoring-jobs create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Display name of the model deployment monitoring job. |
| `gcloud ai model-monitoring-jobs create` | `--emails=[EMAILS,...]` | REQUIRED FLAGS | Comma-separated email address list. e.g. --emails=a@example.com,b@example.com |
| `gcloud ai model-monitoring-jobs create` | `--endpoint=ENDPOINT` | REQUIRED FLAGS | Id of the endpoint. |
| `gcloud ai model-monitoring-jobs create` | `--prediction-sampling-rate=PREDICTION_SAMPLING_RATE` | REQUIRED FLAGS | Prediction sampling rate. |
| `gcloud ai model-monitoring-jobs create` | `--analysis-instance-schema=ANALYSIS_INSTANCE_SCHEMA` | OPTIONAL FLAGS | YAML schema file uri(Google Cloud Storage) describing the format of a single instance that you want Tensorflow Data Validation (TFDV) to analyze. |
| `gcloud ai model-monitoring-jobs create` | `--[no-]anomaly-cloud-logging` | OPTIONAL FLAGS | If true, anomaly will be sent to Cloud Logging. |
| `gcloud ai model-monitoring-jobs create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud ai model-monitoring-jobs create` | `--log-ttl=LOG_TTL` | OPTIONAL FLAGS | TTL of BigQuery tables in user projects which stores logs(Day-based unit). |
| `gcloud ai model-monitoring-jobs create` | `--monitoring-frequency=MONITORING_FREQUENCY` | OPTIONAL FLAGS | Monitoring frequency, unit is 1 hour. Default: 24. |
| `gcloud ai model-monitoring-jobs create` | `--notification-channels=[NOTIFICATION_CHANNELS,...]` | OPTIONAL FLAGS | Comma-separated notification channel list. e.g. --notification-channels=projects/PROJECT\_ID/notificationChannels/CHANNEL\_ID\_1,projects/PROJECT\_ID/notificationChannels/CHANNEL\_ID\_2 |
| `gcloud ai model-monitoring-jobs create` | `--predict-instance-schema=PREDICT_INSTANCE_SCHEMA` | OPTIONAL FLAGS | YAML schema file uri(Google Cloud Storage) describing the format of a single instance, which are given to format this Endpoint's prediction. |
| `gcloud ai model-monitoring-jobs create` | `--region=REGION` | OPTIONAL FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai model-monitoring-jobs create` | `--sample-predict-request=SAMPLE_PREDICT_REQUEST` | OPTIONAL FLAGS | Path to a local file containing the body of a JSON object. |
| `gcloud ai model-monitoring-jobs create` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud ai model-monitoring-jobs create` | `--kms-keyring=KMS_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud ai model-monitoring-jobs create` | `--kms-location=KMS_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud ai model-monitoring-jobs create` | `--kms-project=KMS_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud ai model-monitoring-jobs create` | `--monitoring-config-from-file=MONITORING_CONFIG_FROM_FILE` | OPTIONAL FLAGS | Path to the model monitoring objective config file. |
| `gcloud ai model-monitoring-jobs create` | `--feature-attribution-thresholds=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of feature-attribution score threshold value pairs(Apply for all the deployed models under the endpoint, if you want to specify different thresholds for different deployed model, please use flag --monitoring-config-from-file or call API directly). |
| `gcloud ai model-monitoring-jobs create` | `--feature-thresholds=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of feature-threshold value pairs(Apply for all the deployed models under the endpoint, if you want to specify different thresholds for different deployed model, please use flag --monitoring-config-from-file or call API directly). |
| `gcloud ai model-monitoring-jobs create` | `--target-field=TARGET_FIELD` | OPTIONAL FLAGS | Target field name the model is to predict. |
| `gcloud ai model-monitoring-jobs create` | `--training-sampling-rate=TRAINING_SAMPLING_RATE` | OPTIONAL FLAGS | Training Dataset sampling rate. Default: 1.0. |
| `gcloud ai model-monitoring-jobs create` | `--bigquery-uri=BIGQUERY_URI` | OPTIONAL FLAGS | BigQuery table of the unmanaged Dataset used to train this Model. |
| `gcloud ai model-monitoring-jobs create` | `--dataset=DATASET` | OPTIONAL FLAGS | Id of Vertex AI Dataset used to train this Model. |
| `gcloud ai model-monitoring-jobs create` | `--data-format=DATA_FORMAT` | OPTIONAL FLAGS | Data format of the dataset, must be provided if the input is from Google Cloud Storage. |
| `gcloud ai model-monitoring-jobs create` | `--gcs-uris=[GCS_URIS,...]` | OPTIONAL FLAGS | Comma-separated Google Cloud Storage uris of the unmanaged Datasets used to train this Model. |
| `gcloud ai model-monitoring-jobs delete` | `MONITORING_JOB` | POSITIONAL ARGUMENTS | ID of the monitoring\_job or fully qualified identifier for the monitoring\_job. |
| `gcloud ai model-monitoring-jobs delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the monitoring\_job. |
| `gcloud ai model-monitoring-jobs describe` | `MONITORING_JOB` | POSITIONAL ARGUMENTS | ID of the monitoring\_job or fully qualified identifier for the monitoring\_job. |
| `gcloud ai model-monitoring-jobs describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the monitoring\_job. |
| `gcloud ai model-monitoring-jobs list` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai model-monitoring-jobs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud ai model-monitoring-jobs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud ai model-monitoring-jobs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud ai model-monitoring-jobs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud ai model-monitoring-jobs list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud ai model-monitoring-jobs pause` | `MONITORING_JOB` | POSITIONAL ARGUMENTS | ID of the monitoring\_job or fully qualified identifier for the monitoring\_job. |
| `gcloud ai model-monitoring-jobs pause` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the monitoring\_job. |
| `gcloud ai model-monitoring-jobs resume` | `MONITORING_JOB` | POSITIONAL ARGUMENTS | ID of the monitoring\_job or fully qualified identifier for the monitoring\_job. |
| `gcloud ai model-monitoring-jobs resume` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the monitoring\_job. |
| `gcloud ai model-monitoring-jobs update` | `MONITORING_JOB` | POSITIONAL ARGUMENTS | ID of the monitoring\_job or fully qualified identifier for the monitoring\_job. |
| `gcloud ai model-monitoring-jobs update` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the monitoring\_job. |
| `gcloud ai model-monitoring-jobs update` | `--analysis-instance-schema=ANALYSIS_INSTANCE_SCHEMA` | FLAGS | YAML schema file uri(Google Cloud Storage) describing the format of a single instance that you want Tensorflow Data Validation (TFDV) to analyze. |
| `gcloud ai model-monitoring-jobs update` | `--[no-]anomaly-cloud-logging` | FLAGS | If true, anomaly will be sent to Cloud Logging. |
| `gcloud ai model-monitoring-jobs update` | `--display-name=DISPLAY_NAME` | FLAGS | Display name of the model deployment monitoring job. |
| `gcloud ai model-monitoring-jobs update` | `--emails=[EMAILS,...]` | FLAGS | Comma-separated email address list. e.g. --emails=a@example.com,b@example.com |
| `gcloud ai model-monitoring-jobs update` | `--log-ttl=LOG_TTL` | FLAGS | TTL of BigQuery tables in user projects which stores logs(Day-based unit). |
| `gcloud ai model-monitoring-jobs update` | `--monitoring-frequency=MONITORING_FREQUENCY` | FLAGS | Monitoring frequency, unit is 1 hour. |
| `gcloud ai model-monitoring-jobs update` | `--notification-channels=[NOTIFICATION_CHANNELS,...]` | FLAGS | Comma-separated notification channel list. e.g. --notification-channels=projects/PROJECT\_ID/notificationChannels/CHANNEL\_ID\_1,projects/PROJECT\_ID/notificationChannels/CHANNEL\_ID\_2 |
| `gcloud ai model-monitoring-jobs update` | `--prediction-sampling-rate=PREDICTION_SAMPLING_RATE` | FLAGS | Prediction sampling rate. |
| `gcloud ai model-monitoring-jobs update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud ai model-monitoring-jobs update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud ai model-monitoring-jobs update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud ai model-monitoring-jobs update` | `--monitoring-config-from-file=MONITORING_CONFIG_FROM_FILE` | FLAGS | Path to the model monitoring objective config file. |
| `gcloud ai model-monitoring-jobs update` | `--feature-attribution-thresholds=[KEY=VALUE,...]` | FLAGS | List of feature-attribution score threshold value pairs(Apply for all the deployed models under the endpoint, if you want to specify different thresholds for different deployed model, please use flag --monitoring-config-from-file or call API directly). |
| `gcloud ai model-monitoring-jobs update` | `--feature-thresholds=[KEY=VALUE,...]` | FLAGS | List of feature-threshold value pairs(Apply for all the deployed models under the endpoint, if you want to specify different thresholds for different deployed model, please use flag --monitoring-config-from-file or call API directly). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `pause` / `resume` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`DATASET_ID`, `ENDPOINT_ID`, `MONITORING_JOB_ID`), also in their descriptions. The `deployedModelId` values in the YAML examples of the `--monitoring-config-from-file` descriptions (`create` and `update`; `5251549009234886656` and `2945706000021192704`) name existing deployed models, so they are written as `DEPLOYED_MODEL_ID_1` and `DEPLOYED_MODEL_ID_2` (two placeholders, because the example configures two different deployed models). The value is the `deployedModels[].id` in the output of `gcloud ai endpoints describe` (`GoogleCloudAiplatformV1Endpoint.deployedModels` and `GoogleCloudAiplatformV1DeployedModel.id` in the Discovery document of the Agent Platform API, `aiplatform` v1, retrieved 2026-11-14).
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud ai model-monitoring-jobs update` (added: `MONITORING_JOB_ID --region=REGION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs: the `--feature-attribution-thresholds` description of `gcloud ai model-monitoring-jobs create` and `update` gives the example `feature-attribution-thresholds=feat1=0.1,feat2,feat3=0.2` without the leading `--`, which gcloud reads as a positional argument (Google Cloud CLI 593.0.0: "unrecognized arguments: feature-attribution-thresholds=feat1=0.1,feat2,feat3=0.2 (did you mean '--feature-attribution-thresholds'?)"); this page writes `--feature-attribution-thresholds=feat1=0.1,feat2,feat3=0.2` there (Adapted).
- Corrected from the official docs: the `create` example (`--gcs-uris`) and the YAML examples of the `--monitoring-config-from-file` descriptions (`create` and `update`) name Cloud Storage buckets with fixed names (`gs://test-bucket/dataset.csv`, `gs://fake-bucket/training_data.csv`). Bucket names are global, so a copied command or file could read or write a same-named bucket that someone else owns; this page writes the placeholder `BUCKET_NAME` for the bucket and keeps the rest of the path (Adapted).
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `a@gmail.com`, `b@gmail.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `a@example.com` for `a@gmail.com`, `b@example.com` for `b@gmail.com`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the value examples in the `--notification-channels` flag descriptions name a fixed project (such as `fake-project`) and fixed numeric IDs in full resource names; this page writes the placeholders `PROJECT_ID`, `CHANNEL_ID_1`, `CHANNEL_ID_2` there (Adapted). Replace them with your values.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/model-monitoring-jobs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
