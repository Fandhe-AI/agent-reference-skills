---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai-platform/jobs/submit
---

# gcloud ai-platform jobs submit

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ai-platform jobs submit prediction

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud ai-platform jobs submit prediction - start an AI Platform batch
        prediction job

SYNOPSIS
    gcloud ai-platform jobs submit prediction JOB --data-format=DATA_FORMAT
        --input-paths=INPUT_PATH,[INPUT_PATH,...] --output-path=OUTPUT_PATH
        --region=REGION (--model=MODEL | --model-dir=MODEL_DIR)
        [--batch-size=BATCH_SIZE] [--labels=[KEY=VALUE,...]]
        [--max-worker-count=MAX_WORKER_COUNT]
        [--runtime-version=RUNTIME_VERSION] [--signature-name=SIGNATURE_NAME]
        [--version=VERSION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Start an AI Platform batch prediction job.

POSITIONAL ARGUMENTS
     JOB
        Name of the batch prediction job.

REQUIRED FLAGS
     --data-format=DATA_FORMAT
        Data format of the input files. DATA_FORMAT must be one of:

         text
            Text and JSON files; for text files, see
            https://www.tensorflow.org/guide/datasets#consuming_text_data, for
            JSON files, see
            https://cloud.google.com/ai-platform/prediction/docs/overview#batch_prediction_input_data
         tf-record
            TFRecord files; see
            https://www.tensorflow.org/guide/datasets#consuming_tfrecord_data
         tf-record-gzip
            GZIP-compressed TFRecord files.

     --input-paths=INPUT_PATH,[INPUT_PATH,...]
        Cloud Storage paths to the instances to run prediction on.

        Wildcards (*) accepted at the end of a path. More than one path can be
        specified if multiple file patterns are needed. For example,

            gs://my-bucket/instances*,gs://my-bucket/other-instances1

        will match any objects whose names start with instances in my-bucket as
        well as the other-instances1 bucket, while

            gs://my-bucket/instance-dir/*

        will match any objects in the instance-dir "directory" (since
        directories aren't a first-class Cloud Storage concept) of my-bucket.

     --output-path=OUTPUT_PATH
        Cloud Storage path to which to save the output. Example:
        gs://my-bucket/output.

     --region=REGION
        The Compute Engine region to run the job in.

     Exactly one of these must be specified:

       --model=MODEL
          Name of the model to use for prediction.

       --model-dir=MODEL_DIR
          Cloud Storage location where the model files are located.

OPTIONAL FLAGS
     --batch-size=BATCH_SIZE
        The number of records per batch. The service will buffer batch_size
        number of records in memory before invoking TensorFlow. Defaults to 64
        if not specified.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --max-worker-count=MAX_WORKER_COUNT
        The maximum number of workers to be used for parallel processing.
        Defaults to 10 if not specified.

     --runtime-version=RUNTIME_VERSION
        AI Platform runtime version for this job. Must be specified unless
        --master-image-uri is specified instead. It is defined in documentation
        along with the list of supported versions:
        https://cloud.google.com/ai-platform/prediction/docs/runtime-version-list

     --signature-name=SIGNATURE_NAME
        Name of the signature defined in the SavedModel to use for this job.
        Defaults to DEFAULT_SERVING_SIGNATURE_DEF_KEY in
        https://www.tensorflow.org/api_docs/python/tf/compat/v1/saved_model/signature_constants,
        which is "serving_default". Only applies to TensorFlow models.

     --version=VERSION
        Model version to be used.

        This flag may only be given if --model is specified. If unspecified,
        the default version of the model will be used. To list versions for a
        model, run

            $ gcloud ai-platform versions list

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai-platform jobs submit prediction

        $ gcloud beta ai-platform jobs submit prediction
```

### gcloud ai-platform jobs submit training

Adapted (not in the official docs): in this help text, the examples in the DESCRIPTION name the Cloud Storage bucket with the placeholder `BUCKET_NAME` (Notes); the JSON and YAML examples in the `--config` description name the Cloud Storage bucket with the placeholder `BUCKET_NAME` (Notes); the rest of the help text is verbatim (see Notes).

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud ai-platform jobs submit training - submit an AI Platform training
        job

SYNOPSIS
    gcloud ai-platform jobs submit training JOB [--config=CONFIG]
        [--enable-web-access] [--job-dir=JOB_DIR] [--labels=[KEY=VALUE,...]]
        [--master-accelerator=[count=COUNT],[type=TYPE]]
        [--master-image-uri=MASTER_IMAGE_URI]
        [--master-machine-type=MASTER_MACHINE_TYPE] [--module-name=MODULE_NAME]
        [--package-path=PACKAGE_PATH] [--packages=[PACKAGE,...]]
        [--parameter-server-accelerator=[count=COUNT],[type=TYPE]]
        [--parameter-server-image-uri=PARAMETER_SERVER_IMAGE_URI]
        [--python-version=PYTHON_VERSION] [--region=REGION]
        [--runtime-version=RUNTIME_VERSION] [--scale-tier=SCALE_TIER]
        [--service-account=SERVICE_ACCOUNT] [--staging-bucket=STAGING_BUCKET]
        [--use-chief-in-tf-config=USE_CHIEF_IN_TF_CONFIG]
        [--worker-accelerator=[count=COUNT],[type=TYPE]]
        [--worker-image-uri=WORKER_IMAGE_URI] [--async | --stream-logs]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [--parameter-server-count=PARAMETER_SERVER_COUNT
          --parameter-server-machine-type=PARAMETER_SERVER_MACHINE_TYPE]
        [--worker-count=WORKER_COUNT --worker-machine-type=WORKER_MACHINE_TYPE]
        [GCLOUD_WIDE_FLAG ...] [-- USER_ARGS ...]

DESCRIPTION
    Submit an AI Platform training job.

    This creates temporary files and executes Python code staged by a user on
    Cloud Storage. Model code can either be specified with a path, e.g.:

        $ gcloud ai-platform jobs submit training my_job \
                --module-name trainer.task \
                --staging-bucket gs://BUCKET_NAME \
                --package-path /my/code/path/trainer \
                --packages additional-dep1.tar.gz,dep2.whl

    Or by specifying an already built package:

        $ gcloud ai-platform jobs submit training my_job \
                --module-name trainer.task \
                --staging-bucket gs://BUCKET_NAME \
                --packages trainer-0.0.1.tar.gz,additional-dep1.tar.gz,dep2.whl

    If --package-path=/my/code/path/trainer is specified and there is a
    setup.py file at /my/code/path/setup.py, the setup file will be invoked
    with sdist and the generated tar files will be uploaded to Cloud Storage.
    Otherwise, a temporary setup.py file will be generated for the build.

    By default, this command runs asynchronously; it exits once the job is
    successfully submitted.

    To follow the progress of your job, pass the --stream-logs flag (note that
    even with the --stream-logs flag, the job will continue to run after this
    command exits and must be cancelled with gcloud ai-platform jobs cancel
    JOB_ID).

    For more information, see:
    https://cloud.google.com/ai-platform/training/docs/overview

POSITIONAL ARGUMENTS
     JOB
        Name of the job.

     [-- USER_ARGS ...]
        Additional user arguments to be forwarded to user code

        The '--' argument must be specified between gcloud specific args on the
        left and USER_ARGS on the right.

FLAGS
     --config=CONFIG
        Path to the job configuration file. This file should be a YAML document
        (JSON also accepted) containing a Job resource as defined in the API
        (all fields are optional):
        https://cloud.google.com/ml/reference/rest/v1/projects.jobs

        EXAMPLES:

        JSON:

            {
              "jobId": "my_job",
              "labels": {
                "type": "prod",
                "owner": "alice"
              },
              "trainingInput": {
                "scaleTier": "BASIC",
                "packageUris": [
                  "gs://BUCKET_NAME/package/path"
                ],
                "region": "us-east1"
              }
            }

        YAML:

            jobId: my_job
            labels:
              type: prod
              owner: alice
            trainingInput:
              scaleTier: BASIC
              packageUris:
              - gs://BUCKET_NAME/package/path
              region: us-east1

        If an option is specified both in the configuration file **and** via
        command line arguments, the command line arguments override the
        configuration file.

     --enable-web-access
        Whether you want AI Platform Training to enable [interactive shell
        access]
        (https://cloud.google.com/ai-platform/training/docs/monitor-debug-interactive-shell)
        to training containers. If set to true, you can access interactive
        shells at the URIs given by TrainingOutput.web_access_uris or
        HyperparameterOutput.web_access_uris (within TrainingOutput.trials).

     --job-dir=JOB_DIR
        Cloud Storage path in which to store training outputs and other data
        needed for training.

        This path will be passed to your TensorFlow program as the --job-dir
        command-line arg. The benefit of specifying this field is that AI
        Platform will validate the path for use in training. However, note that
        your training program will need to parse the provided --job-dir
        argument.

        If packages must be uploaded and --staging-bucket is not provided, this
        path will be used instead.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --master-accelerator=[count=COUNT],[type=TYPE]
        Hardware accelerator config for the master worker. Must specify both
        the accelerator type (TYPE) for each server and the number of
        accelerators to attach to each server (COUNT).

         type
            Type of the accelerator. Choices are
            nvidia-tesla-a100,nvidia-tesla-k80,nvidia-tesla-p100,nvidia-tesla-p4,nvidia-tesla-t4,nvidia-tesla-v100,tpu-v2,tpu-v2-pod,tpu-v3,tpu-v3-pod,tpu-v4-pod

         count
            Number of accelerators to attach to each machine running the job.
            Must be greater than 0.

     --master-image-uri=MASTER_IMAGE_URI
        Docker image to run on each master worker. This image must be in
        Container Registry. Only one of --master-image-uri and
        --runtime-version must be specified.

     --master-machine-type=MASTER_MACHINE_TYPE
        Specifies the type of virtual machine to use for training job's master
        worker.

        You must set this value when --scale-tier is set to CUSTOM.

     --module-name=MODULE_NAME
        Name of the module to run.

     --package-path=PACKAGE_PATH
        Path to a Python package to build. This should point to a local
        directory containing the Python source for the job. It will be built
        using setuptools (which must be installed) using its parent directory
        as context. If the parent directory contains a setup.py file, the build
        will use that; otherwise, it will use a simple built-in one.

     --packages=[PACKAGE,...]
        Path to Python archives used for training. These can be local paths
        (absolute or relative), in which case they will be uploaded to the
        Cloud Storage bucket given by --staging-bucket, or Cloud Storage URLs
        ('gs://bucket-name/path/to/package.tar.gz').

     --parameter-server-accelerator=[count=COUNT],[type=TYPE]
        Hardware accelerator config for the parameter servers. Must specify
        both the accelerator type (TYPE) for each server and the number of
        accelerators to attach to each server (COUNT).

         type
            Type of the accelerator. Choices are
            nvidia-tesla-a100,nvidia-tesla-k80,nvidia-tesla-p100,nvidia-tesla-p4,nvidia-tesla-t4,nvidia-tesla-v100,tpu-v2,tpu-v2-pod,tpu-v3,tpu-v3-pod,tpu-v4-pod

         count
            Number of accelerators to attach to each machine running the job.
            Must be greater than 0.

     --parameter-server-image-uri=PARAMETER_SERVER_IMAGE_URI
        Docker image to run on each parameter server. This image must be in
        Container Registry. If not specified, the value of --master-image-uri
        is used.

     --python-version=PYTHON_VERSION
        Version of Python used during training. Choices are 3.7, 3.5, and 2.7.
        However, this value must be compatible with the chosen runtime version
        for the job.

        Must be used with a compatible runtime version:

        * 3.7 is compatible with runtime versions 1.15 and later.
        * 3.5 is compatible with runtime versions 1.4 through 1.14.
        * 2.7 is compatible with runtime versions 1.15 and earlier.

     --region=REGION
        Region of the machine learning training job to submit. If not
        specified, you might be prompted to select a region (interactive mode
        only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

     --runtime-version=RUNTIME_VERSION
        AI Platform runtime version for this job. Must be specified unless
        --master-image-uri is specified instead. It is defined in documentation
        along with the list of supported versions:
        https://cloud.google.com/ai-platform/prediction/docs/runtime-version-list

     --scale-tier=SCALE_TIER
        Specify the machine types, the number of replicas for workers, and
        parameter servers. SCALE_TIER must be one of:

         basic
            Single worker instance. This tier is suitable for learning how to
            use AI Platform, and for experimenting with new models using small
            datasets.
         basic-gpu
            Single worker instance with a GPU.
         basic-tpu
            Single worker instance with a Cloud TPU.
         custom
            CUSTOM tier is not a set tier, but rather enables you to use your
            own cluster specification. When you use this tier, set values to
            configure your processing cluster according to these guidelines
            (using the --config flag):

            + You must set TrainingInput.masterType to specify the type of
              machine to use for your master node. This is the only required
              setting.
            + You may set TrainingInput.workerCount to specify the number of
              workers to use. If you specify one or more workers, you must also
              set TrainingInput.workerType to specify the type of machine to
              use for your worker nodes.
            + You may set TrainingInput.parameterServerCount to specify the
              number of parameter servers to use. If you specify one or more
              parameter servers, you must also set
              TrainingInput.parameterServerType to specify the type of machine
              to use for your parameter servers. Note that all of your workers
              must use the same machine type, which can be different from your
              parameter server type and master type. Your parameter servers
              must likewise use the same machine type, which can be different
              from your worker type and master type.
         premium-1
            Large number of workers with many parameter servers.
         standard-1
            Many workers and a few parameter servers.

     --service-account=SERVICE_ACCOUNT
        The email address of a service account to use when running the training
        appplication. You must have the iam.serviceAccounts.actAs permission
        for the specified service account. In addition, the AI Platform
        Training Google-managed service account must have the
        roles/iam.serviceAccountAdmin role for the specified service account.
        Learn more about configuring a service account.
        (https://cloud.google.com/ai-platform/training/docs/custom-service-account)
        If not specified, the AI Platform Training Google-managed service
        account is used by default.

     --staging-bucket=STAGING_BUCKET
        Bucket in which to stage training archives.

        Required only if a file upload is necessary (that is, other flags
        include local paths) and no other flags implicitly specify an upload
        path.

     --use-chief-in-tf-config=USE_CHIEF_IN_TF_CONFIG
        Use "chief" role in the cluster instead of "master". This is required
        for TensorFlow 2.0 and newer versions. Unlike "master" node, "chief"
        node does not run evaluation.

     --worker-accelerator=[count=COUNT],[type=TYPE]
        Hardware accelerator config for the worker nodes. Must specify both the
        accelerator type (TYPE) for each server and the number of accelerators
        to attach to each server (COUNT).

         type
            Type of the accelerator. Choices are
            nvidia-tesla-a100,nvidia-tesla-k80,nvidia-tesla-p100,nvidia-tesla-p4,nvidia-tesla-t4,nvidia-tesla-v100,tpu-v2,tpu-v2-pod,tpu-v3,tpu-v3-pod,tpu-v4-pod

         count
            Number of accelerators to attach to each machine running the job.
            Must be greater than 0.

     --worker-image-uri=WORKER_IMAGE_URI
        Docker image to run on each worker node. This image must be in
        Container Registry. If not specified, the value of --master-image-uri
        is used.

     At most one of these can be specified:

       --async
          (DEPRECATED) Display information about the operation in progress
          without waiting for the operation to complete. Enabled by default and
          can be omitted; use --stream-logs to run synchronously.

       --stream-logs
          Block until job completion and stream the logs while the job runs.

          Note that even if command execution is halted, the job will still run
          until cancelled with

              $ gcloud ai-platform jobs cancel JOB_ID

     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the job. The 'AI Platform Service Agent' service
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

     Configure parameter server machine type settings.

     --parameter-server-count=PARAMETER_SERVER_COUNT
        Number of parameter servers to use for the training job.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --parameter-server-machine-type=PARAMETER_SERVER_MACHINE_TYPE
        Type of virtual machine to use for training job's parameter servers.
        This flag must be specified if any of the other arguments in this group
        are specified machine to use for training job's parameter servers.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     Configure worker node machine type settings.

     --worker-count=WORKER_COUNT
        Number of worker nodes to use for the training job.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --worker-machine-type=WORKER_MACHINE_TYPE
        Type of virtual machine to use for training job's worker nodes.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai-platform jobs submit training

        $ gcloud beta ai-platform jobs submit training
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; syntax reference only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (Caution above and Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```bash
gcloud ai-platform jobs submit training JOB_ID
```

### gcloud beta ai-platform jobs submit prediction

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform jobs submit prediction - start an AI Platform batch
        prediction job

SYNOPSIS
    gcloud beta ai-platform jobs submit prediction JOB
        --data-format=DATA_FORMAT --input-paths=INPUT_PATH,[INPUT_PATH,...]
        --output-path=OUTPUT_PATH --region=REGION
        (--model=MODEL | --model-dir=MODEL_DIR) [--batch-size=BATCH_SIZE]
        [--labels=[KEY=VALUE,...]] [--max-worker-count=MAX_WORKER_COUNT]
        [--runtime-version=RUNTIME_VERSION] [--signature-name=SIGNATURE_NAME]
        [--version=VERSION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai-platform jobs submit training

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform jobs submit training - submit an AI Platform
        training job

SYNOPSIS
    gcloud beta ai-platform jobs submit training JOB [--config=CONFIG]
        [--enable-web-access] [--job-dir=JOB_DIR] [--labels=[KEY=VALUE,...]]
        [--master-accelerator=[count=COUNT],[type=TYPE]]
        [--master-image-uri=MASTER_IMAGE_URI]
        [--master-machine-type=MASTER_MACHINE_TYPE] [--module-name=MODULE_NAME]
        [--network=NETWORK] [--package-path=PACKAGE_PATH]
        [--packages=[PACKAGE,...]]
        [--parameter-server-accelerator=[count=COUNT],[type=TYPE]]
        [--parameter-server-image-uri=PARAMETER_SERVER_IMAGE_URI]
        [--python-version=PYTHON_VERSION] [--region=REGION]
        [--runtime-version=RUNTIME_VERSION] [--scale-tier=SCALE_TIER]
        [--service-account=SERVICE_ACCOUNT] [--staging-bucket=STAGING_BUCKET]
        [--tpu-tf-version=TPU_TF_VERSION]
        [--use-chief-in-tf-config=USE_CHIEF_IN_TF_CONFIG]
        [--worker-accelerator=[count=COUNT],[type=TYPE]]
        [--worker-image-uri=WORKER_IMAGE_URI] [--async | --stream-logs]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [--parameter-server-count=PARAMETER_SERVER_COUNT
          --parameter-server-machine-type=PARAMETER_SERVER_MACHINE_TYPE]
        [--worker-count=WORKER_COUNT --worker-machine-type=WORKER_MACHINE_TYPE]
        [GCLOUD_WIDE_FLAG ...] [-- USER_ARGS ...]
```

### gcloud alpha ai-platform jobs submit prediction

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform jobs submit prediction - start an AI Platform
        batch prediction job

SYNOPSIS
    gcloud alpha ai-platform jobs submit prediction JOB
        --data-format=DATA_FORMAT --input-paths=INPUT_PATH,[INPUT_PATH,...]
        --output-path=OUTPUT_PATH --region=REGION
        (--model=MODEL | --model-dir=MODEL_DIR) [--batch-size=BATCH_SIZE]
        [--labels=[KEY=VALUE,...]] [--max-worker-count=MAX_WORKER_COUNT]
        [--runtime-version=RUNTIME_VERSION] [--signature-name=SIGNATURE_NAME]
        [--version=VERSION]
        [--accelerator-count=ACCELERATOR_COUNT
          --accelerator-type=ACCELERATOR_TYPE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai-platform jobs submit training

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform jobs submit training - submit an AI Platform
        training job

SYNOPSIS
    gcloud alpha ai-platform jobs submit training JOB [--config=CONFIG]
        [--enable-web-access] [--job-dir=JOB_DIR] [--labels=[KEY=VALUE,...]]
        [--master-accelerator=[count=COUNT],[type=TYPE]]
        [--master-image-uri=MASTER_IMAGE_URI]
        [--master-machine-type=MASTER_MACHINE_TYPE] [--module-name=MODULE_NAME]
        [--network=NETWORK] [--package-path=PACKAGE_PATH]
        [--packages=[PACKAGE,...]]
        [--parameter-server-accelerator=[count=COUNT],[type=TYPE]]
        [--parameter-server-image-uri=PARAMETER_SERVER_IMAGE_URI]
        [--python-version=PYTHON_VERSION] [--region=REGION]
        [--runtime-version=RUNTIME_VERSION] [--scale-tier=SCALE_TIER]
        [--service-account=SERVICE_ACCOUNT] [--staging-bucket=STAGING_BUCKET]
        [--tpu-tf-version=TPU_TF_VERSION]
        [--use-chief-in-tf-config=USE_CHIEF_IN_TF_CONFIG]
        [--worker-accelerator=[count=COUNT],[type=TYPE]]
        [--worker-image-uri=WORKER_IMAGE_URI] [--async | --stream-logs]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [--parameter-server-count=PARAMETER_SERVER_COUNT
          --parameter-server-machine-type=PARAMETER_SERVER_MACHINE_TYPE]
        [--worker-count=WORKER_COUNT --worker-machine-type=WORKER_MACHINE_TYPE]
        [GCLOUD_WIDE_FLAG ...] [-- USER_ARGS ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ai-platform jobs submit prediction` | `JOB` | POSITIONAL ARGUMENTS | Name of the batch prediction job. |
| `gcloud ai-platform jobs submit prediction` | `--data-format=DATA_FORMAT` | REQUIRED FLAGS | Data format of the input files. |
| `gcloud ai-platform jobs submit prediction` | `--input-paths=INPUT_PATH,[INPUT_PATH,...]` | REQUIRED FLAGS | Cloud Storage paths to the instances to run prediction on. |
| `gcloud ai-platform jobs submit prediction` | `--output-path=OUTPUT_PATH` | REQUIRED FLAGS | Cloud Storage path to which to save the output. |
| `gcloud ai-platform jobs submit prediction` | `--region=REGION` | REQUIRED FLAGS | The Compute Engine region to run the job in. |
| `gcloud ai-platform jobs submit prediction` | `--model=MODEL` | REQUIRED FLAGS | Name of the model to use for prediction. |
| `gcloud ai-platform jobs submit prediction` | `--model-dir=MODEL_DIR` | REQUIRED FLAGS | Cloud Storage location where the model files are located. |
| `gcloud ai-platform jobs submit prediction` | `--batch-size=BATCH_SIZE` | OPTIONAL FLAGS | The number of records per batch. |
| `gcloud ai-platform jobs submit prediction` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud ai-platform jobs submit prediction` | `--max-worker-count=MAX_WORKER_COUNT` | OPTIONAL FLAGS | The maximum number of workers to be used for parallel processing. |
| `gcloud ai-platform jobs submit prediction` | `--runtime-version=RUNTIME_VERSION` | OPTIONAL FLAGS | AI Platform runtime version for this job. |
| `gcloud ai-platform jobs submit prediction` | `--signature-name=SIGNATURE_NAME` | OPTIONAL FLAGS | Name of the signature defined in the SavedModel to use for this job. |
| `gcloud ai-platform jobs submit prediction` | `--version=VERSION` | OPTIONAL FLAGS | Model version to be used. |
| `gcloud ai-platform jobs submit training` | `JOB` | POSITIONAL ARGUMENTS | Name of the job. |
| `gcloud ai-platform jobs submit training` | `[-- USER_ARGS ...]` | POSITIONAL ARGUMENTS | Additional user arguments to be forwarded to user code |
| `gcloud ai-platform jobs submit training` | `--config=CONFIG` | FLAGS | Path to the job configuration file. |
| `gcloud ai-platform jobs submit training` | `--enable-web-access` | FLAGS | Whether you want AI Platform Training to enable \[interactive shell access\] (https://cloud.google.com/ai-platform/training/docs/monitor-debug-interactive-shell) to training containers. |
| `gcloud ai-platform jobs submit training` | `--job-dir=JOB_DIR` | FLAGS | Cloud Storage path in which to store training outputs and other data needed for training. |
| `gcloud ai-platform jobs submit training` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud ai-platform jobs submit training` | `--master-accelerator=[count=COUNT],[type=TYPE]` | FLAGS | Hardware accelerator config for the master worker. |
| `gcloud ai-platform jobs submit training` | `--master-image-uri=MASTER_IMAGE_URI` | FLAGS | Docker image to run on each master worker. |
| `gcloud ai-platform jobs submit training` | `--master-machine-type=MASTER_MACHINE_TYPE` | FLAGS | Specifies the type of virtual machine to use for training job's master worker. |
| `gcloud ai-platform jobs submit training` | `--module-name=MODULE_NAME` | FLAGS | Name of the module to run. |
| `gcloud ai-platform jobs submit training` | `--package-path=PACKAGE_PATH` | FLAGS | Path to a Python package to build. |
| `gcloud ai-platform jobs submit training` | `--packages=[PACKAGE,...]` | FLAGS | Path to Python archives used for training. |
| `gcloud ai-platform jobs submit training` | `--parameter-server-accelerator=[count=COUNT],[type=TYPE]` | FLAGS | Hardware accelerator config for the parameter servers. |
| `gcloud ai-platform jobs submit training` | `--parameter-server-image-uri=PARAMETER_SERVER_IMAGE_URI` | FLAGS | Docker image to run on each parameter server. |
| `gcloud ai-platform jobs submit training` | `--python-version=PYTHON_VERSION` | FLAGS | Version of Python used during training. |
| `gcloud ai-platform jobs submit training` | `--region=REGION` | FLAGS | Region of the machine learning training job to submit. |
| `gcloud ai-platform jobs submit training` | `--runtime-version=RUNTIME_VERSION` | FLAGS | AI Platform runtime version for this job. |
| `gcloud ai-platform jobs submit training` | `--scale-tier=SCALE_TIER` | FLAGS | Specify the machine types, the number of replicas for workers, and parameter servers. |
| `gcloud ai-platform jobs submit training` | `--service-account=SERVICE_ACCOUNT` | FLAGS | The email address of a service account to use when running the training appplication. |
| `gcloud ai-platform jobs submit training` | `--staging-bucket=STAGING_BUCKET` | FLAGS | Bucket in which to stage training archives. |
| `gcloud ai-platform jobs submit training` | `--use-chief-in-tf-config=USE_CHIEF_IN_TF_CONFIG` | FLAGS | Use "chief" role in the cluster instead of "master". |
| `gcloud ai-platform jobs submit training` | `--worker-accelerator=[count=COUNT],[type=TYPE]` | FLAGS | Hardware accelerator config for the worker nodes. |
| `gcloud ai-platform jobs submit training` | `--worker-image-uri=WORKER_IMAGE_URI` | FLAGS | Docker image to run on each worker node. |
| `gcloud ai-platform jobs submit training` | `--async` | FLAGS | (DEPRECATED) Display information about the operation in progress without waiting for the operation to complete. |
| `gcloud ai-platform jobs submit training` | `--stream-logs` | FLAGS | Block until job completion and stream the logs while the job runs. |
| `gcloud ai-platform jobs submit training` | `--kms-key=KMS_KEY` | FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud ai-platform jobs submit training` | `--kms-keyring=KMS_KEYRING` | FLAGS | The KMS keyring of the key. |
| `gcloud ai-platform jobs submit training` | `--kms-location=KMS_LOCATION` | FLAGS | The Google Cloud location for the key. |
| `gcloud ai-platform jobs submit training` | `--kms-project=KMS_PROJECT` | FLAGS | The Google Cloud project for the key. |
| `gcloud ai-platform jobs submit training` | `--parameter-server-count=PARAMETER_SERVER_COUNT` | FLAGS | Number of parameter servers to use for the training job. |
| `gcloud ai-platform jobs submit training` | `--parameter-server-machine-type=PARAMETER_SERVER_MACHINE_TYPE` | FLAGS | Type of virtual machine to use for training job's parameter servers. |
| `gcloud ai-platform jobs submit training` | `--worker-count=WORKER_COUNT` | FLAGS | Number of worker nodes to use for the training job. |
| `gcloud ai-platform jobs submit training` | `--worker-machine-type=WORKER_MACHINE_TYPE` | FLAGS | Type of virtual machine to use for training job's worker nodes. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud ai-platform jobs submit training` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. These examples, like the help text, are a reference for the command syntax only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (see the Caution lines and the About line); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).
- Corrected from the official docs: the two examples in the DESCRIPTION of `gcloud ai-platform jobs submit training` (`--staging-bucket`) and the JSON and YAML examples of its `--config` description (`packageUris`) name Cloud Storage buckets with fixed names (`gs://my-bucket`, `gs://my/package/path`). Bucket names are global, so a copied command or file could read or write a same-named bucket that someone else owns; this page writes the placeholder `BUCKET_NAME` for the bucket and keeps the rest of the path (Adapted). `--staging-bucket` checks the bucket name when the command is parsed (Google Cloud CLI 593.0.0 rejects `gs://BUCKET_NAME` with "Invalid bucket name [BUCKET_NAME]: Bucket names must contain only lowercase letters, numbers, dashes (-), underscores (_), and dots (.)."), so replace `BUCKET_NAME` with the name of your bucket before running the examples.
- Corrected from the official docs (the help text above is verbatim): the `--runtime-version` description says "Must be specified unless --master-image-uri is specified instead.", the text that `RUNTIME_VERSION` in `command_lib/ml_engine/flags.py` of Google Cloud CLI 593.0.0 shares among commands. Of the commands on this page, only `gcloud ai-platform jobs submit training` has `--master-image-uri`; `gcloud ai-platform jobs submit prediction` has no such flag in any release track (593.0.0: "unrecognized arguments: --master-image-uri=...").
- Caution (the help text above is verbatim): the `--master-image-uri`, `--parameter-server-image-uri` and `--worker-image-uri` descriptions of `gcloud ai-platform jobs submit training` say "This image must be in Container Registry.". Container Registry has been shut down: "Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable. `gcr.io` URLs hosted on Artifact Registry, including Google-owned images with `gcr.io` URLs, are not affected by the shutdown. Artifact Registry is the recommended service for container image storage and management and provides the same container management features plus more." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr, retrieved 2026-11-19; also in `artifact-registry-docker-gcr-transition/transition-from-gcr.md` of the gcp-devops skill). Use an image stored in Artifact Registry; a `gcr.io` URL keeps working only when that `gcr.io` repository is hosted on Artifact Registry.
- About `gcloud ai-platform`: its commands manage resources of AI Platform Training & Prediction (`ml.googleapis.com`; `api_lib/ml_engine` of Google Cloud CLI 593.0.0 calls `apis.GetClientInstance('ml', 'v1')`, and the group docstring in `surface/ai_platform/__init__.py` is "Manage AI Platform jobs and models."). The service has been shut down: the VPC Service Controls page of supported products (https://docs.cloud.google.com/vpc-service-controls/docs/supported-products, retrieved 2026-11-27) says for AI Platform Prediction "This legacy version of AI Platform Prediction is deprecated and will no longer be available on Google Cloud after January 31, 2025. All models, associated metadata, and deployments will be deleted after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform to get new machine learning features that are unavailable in AI Platform." and for AI Platform Training "This legacy version of AI Platform Training is deprecated and will no longer be available on Google Cloud after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform Managed Training to get new machine learning features that are unavailable in AI Platform." The examples on this page are a reference for the command syntax of Google Cloud CLI 593.0.0, which still has the `ai-platform` group; they cannot be run against the service after January 31, 2025. For resources of Agent Platform (Vertex AI, `aiplatform.googleapis.com`), use the `gcloud ai` commands such as `custom-jobs`, `models` and `endpoints` (the `gcloud/ai/` category of this skill). The AI Platform documentation (for example https://docs.cloud.google.com/ai-platform/training/docs/overview) redirected to https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning when checked on 2026-11-27 (HTTP 301).
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud ai-platform jobs submit training --async`: "(DEPRECATED) Display information about the operation in progress without waiting for the operation to complete. Enabled by default and can be omitted; use --stream-logs to run synchronously.".
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai-platform/jobs/submit (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
