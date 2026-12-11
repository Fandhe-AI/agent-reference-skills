---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs
---

# gcloud ai custom-jobs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ai custom-jobs cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CUSTOM_JOB_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai custom-jobs cancel - cancel a running custom job

SYNOPSIS
    gcloud ai custom-jobs cancel (CUSTOM_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    If the job is already finished, the command will not perform any operation.

EXAMPLES
    To cancel a job CUSTOM_JOB_ID under project PROJECT_ID in region us-central1, run:

        $ gcloud ai custom-jobs cancel CUSTOM_JOB_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Custom job resource - The custom job to cancel. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument custom_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CUSTOM_JOB
          ID of the custom job or fully qualified identifier for the custom
          job.

          To set the name attribute:
          + provide the argument custom_job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the custom job.

          To set the region attribute:
          + provide the argument custom_job on the command line with a fully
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

        $ gcloud alpha ai custom-jobs cancel

        $ gcloud beta ai custom-jobs cancel
```

### gcloud ai custom-jobs create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the `--python-package-uris` description gives its example with the flag name `--python-package-uris`, not the singular form that gcloud 593.0.0 rejects (Notes); the YAML example in the `--config` description writes `workerPoolSpecs` as a list (`- machineSpec:`), as the API schema defines it (Notes); the example and the flag descriptions use the placeholder `IMAGE_URI` instead of the fixed test image `gcr.io/ucaip-test/ucaip-training-test`; specify an image that you have checked (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai custom-jobs create - create a new custom job

SYNOPSIS
    gcloud ai custom-jobs create --display-name=DISPLAY_NAME
        (--config=CONFIG --worker-pool-spec=[WORKER_POOL_SPEC,...])
        [--args=[ARG,...]] [--command=[COMMAND,...]]
        [--enable-dashboard-access] [--enable-web-access]
        [--labels=[KEY=VALUE,...]] [--network=NETWORK]
        [--persistent-resource-id=PERSISTENT_RESOURCE_ID]
        [--python-package-uris=[PYTHON_PACKAGE_URIS,...]] [--region=REGION]
        [--service-account=SERVICE_ACCOUNT]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command will attempt to run the custom job immediately upon creation.

EXAMPLES
    To create a job under project PROJECT_ID in region us-central1, run:

        $ gcloud ai custom-jobs create --region=us-central1 \
            --project=PROJECT_ID \
            --worker-pool-spec=replica-count=1,machine-type='n1-highmem-2',container-image-uri='IMAGE_URI' \
            --display-name=test

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        Display name of the custom job to create.

     Worker pool specification.

     At least one of these must be specified:

       --config=CONFIG
          Path to the job configuration file. This file should be a YAML
          document containing a `CustomJobSpec`
          (https://cloud.google.com/vertex-ai/docs/reference/rest/v1/CustomJobSpec).
          If an option is specified both in the configuration file **and** via
          command-line arguments, the command-line arguments override the
          configuration file. Note that keys with underscore are invalid.

          Example(YAML):

              workerPoolSpecs:
              - machineSpec:
                  machineType: n1-highmem-2
                replicaCount: 1
                containerSpec:
                  imageUri: IMAGE_URI
                  args:
                  - port=8500
                  command:
                  - start

       --worker-pool-spec=[WORKER_POOL_SPEC,...]
          Define the worker pool configuration used by the custom job. You can
          specify multiple worker pool specs in order to create a custom job
          with multiple worker pools.

          The spec can contain the following fields:

           machine-type
              (Required): The type of the machine. see
              https://cloud.google.com/vertex-ai/docs/training/configure-compute#machine-types
              for supported types. This is corresponding to the
              machineSpec.machineType field in WorkerPoolSpec API message.
           replica-count
              The number of worker replicas to use for this worker pool, by
              default the value is 1. This is corresponding to the replicaCount
              field in WorkerPoolSpec API message.
           accelerator-type
              The type of GPUs. see
              https://cloud.google.com/vertex-ai/docs/training/configure-compute#specifying_gpus
              for more requirements. This is corresponding to the
              machineSpec.acceleratorType field in WorkerPoolSpec API message.
           accelerator-count
              The number of GPUs for each VM in the worker pool to use, by
              default the value if 1. This is corresponding to the
              machineSpec.acceleratorCount field in WorkerPoolSpec API message.
           container-image-uri
              The URI of a container image to be directly run on each worker
              replica. This is corresponding to the containerSpec.imageUri
              field in WorkerPoolSpec API message.
           executor-image-uri
              The URI of a container image that will run the provided package.
           output-image-uri
              The URI of a custom container image to be built for autopackaged
              custom jobs.
           python-module
              The Python module name to run within the provided package.
           local-package-path
              The local path of a folder that contains training code.
           script
              The relative path under the local-package-path to a file to
              execute. It can be a Python file or an arbitrary bash script.
           requirements
              Python dependencies to be installed from PyPI, separated by ";".
              This is supposed to be used when some public packages are
              required by your training application but not in the base images.
              It has the same effect as editing a "requirements.txt" file under
              local-package-path.
           extra-packages
              Relative paths of local Python archives to be installed,
              separated by ";". This is supposed to be used when some custom
              packages are required by your training application but not in the
              base images. Every path should be relative to the
              local-package-path.
           extra-dirs
              Relative paths of the folders under local-package-path to be
              copied into the container, separated by ";". If not specified,
              only the parent directory that contains the main executable
              (script or python-module) will be copied.

          Note that some of these fields are used for different job creation
          methods and are categorized as mutually exclusive groups listed
          below. Exactly one of these groups of fields must be specified:

           container-image-uri
              Specify this field to use a custom container image for training.
              Together with the --command and --args flags, this field
              represents a `WorkerPoolSpec.ContainerSpec`
              (https://cloud.google.com/vertex-ai/docs/reference/rest/v1/CustomJobSpec?#containerspec)
              message. In this case, the --python-package-uris flag is
              disallowed.

              Example:
              --worker-pool-spec=replica-count=1,machine-type=n1-highmem-2,container-image-uri=IMAGE_URI

           executor-image-uri, python-module
              Specify these fields to train using a pre-built container and
              Python packages that are already in Cloud Storage. Together with
              the --python-package-uris and --args flags, these fields
              represent a `WorkerPoolSpec.PythonPackageSpec`
              (https://cloud.google.com/vertex-ai/docs/reference/rest/v1/CustomJobSpec#pythonpackagespec)
              message .

              Example:
              --worker-pool-spec=machine-type=e2-standard-4,executor-image-uri=us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-4:latest,python-module=trainer.task

           output-image-uri
              Specify this field to push the output custom container training
              image to a specific path in Container Registry or Artifact
              Registry for an autopackaged custom job.

              Example:
              --worker-pool-spec=machine-type=e2-standard-4,executor-image-uri=us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-4:latest,output-image-uri='eu.gcr.io/projectName/imageName',python-module=trainer.task

           local-package-path, executor-image-uri, output-image-uri, python-module|script
              Specify these fields, optionally with requirements,
              extra-packages, or extra-dirs, to train using a pre-built
              container and Python code from a local path. In this case, the
              --python-package-uris flag is disallowed.

              Example using python-module:
              --worker-pool-spec=machine-type=e2-standard-4,replica-count=1,executor-image-uri=us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-4:latest,python-module=trainer.task,local-package-path=/usr/page/application

              Example using script:
              --worker-pool-spec=machine-type=e2-standard-4,replica-count=1,executor-image-uri=us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-4:latest,script=my_run.sh,local-package-path=/usr/jeff/application

OPTIONAL FLAGS
     --args=[ARG,...]
        Comma-separated arguments passed to containers or python tasks.

     --command=[COMMAND,...]
        Command to be invoked when containers are started. It overrides the
        entrypoint instruction in Dockerfile when provided.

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

     --network=NETWORK
        Full name of the Google Compute Engine network to which the Job is
        peered with. Private services access must already have been configured.
        If unspecified, the Job is not peered with any network.

     --persistent-resource-id=PERSISTENT_RESOURCE_ID
        The name of the persistent resource from the same project and region on
        which to run this custom job.

        If this is specified, the job will be run on existing machines held by
        the PersistentResource instead of on-demand short-lived machines. The
        network and CMEK configs on the job should be consistent with those on
        the PersistentResource, otherwise, the job will be rejected.

     --python-package-uris=[PYTHON_PACKAGE_URIS,...]
        The common Python package URIs to be used for training with a pre-built
        container image. e.g. --python-package-uris=path1,path2 If you are using
        multiple worker pools and want to specify a different Python packag fo
        reach pool, use --config instead.

     Region resource - Cloud region to create a custom job. This represents a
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
        The email address of a service account to use when running the training
        appplication. You must have the iam.serviceAccounts.actAs permission
        for the specified service account.

     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the custom job. The 'Vertex AI Service Agent' service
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

        $ gcloud alpha ai custom-jobs create

        $ gcloud beta ai custom-jobs create
```

### gcloud ai custom-jobs describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CUSTOM_JOB_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai custom-jobs describe - get detailed information about the custom
        job by given id

SYNOPSIS
    gcloud ai custom-jobs describe (CUSTOM_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get a job CUSTOM_JOB_ID under project PROJECT_ID in region us-central1, run:

        $ gcloud ai custom-jobs describe CUSTOM_JOB_ID --project=PROJECT_ID \
            --region=us-central1

POSITIONAL ARGUMENTS
     Custom job resource - The custom job to describe. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument custom_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CUSTOM_JOB
          ID of the custom job or fully qualified identifier for the custom
          job.

          To set the name attribute:
          + provide the argument custom_job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the custom job.

          To set the region attribute:
          + provide the argument custom_job on the command line with a fully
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

        $ gcloud alpha ai custom-jobs describe

        $ gcloud beta ai custom-jobs describe
```

### gcloud ai custom-jobs list

```text
NAME
    gcloud ai custom-jobs list - lists the existing custom jobs

SYNOPSIS
    gcloud ai custom-jobs list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list the jobs of project example in region us-central1, run:

        $ gcloud ai custom-jobs list --project=example --region=us-central1

FLAGS
     Region resource - Cloud region to list custom jobs. This represents a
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

        $ gcloud alpha ai custom-jobs list

        $ gcloud beta ai custom-jobs list
```

### gcloud ai custom-jobs local-run

Adapted (not in the official docs): in this help text, the first `local-run` example single-quotes the `--requirements` value, which the shell would otherwise read as an output redirection (Notes); the DESCRIPTION names the 'local-package-path' flag instead of 'work-dir', which is not a flag of this command (Notes); the example in the `[-- ARGS ...]` description passes the required `--executor-image-uri` instead of `--base-image`, which gcloud 593.0.0 rejects (Notes); the `local-run` examples use the placeholder `IMAGE_URI` for the container image, as the `create` example does (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai custom-jobs local-run - run a custom training locally

SYNOPSIS
    gcloud ai custom-jobs local-run --executor-image-uri=IMAGE_URI
        [--extra-dirs=[EXTRA_DIR,...]] [--extra-packages=[PACKAGE,...]] [--gpu]
        [--local-package-path=LOCAL_PATH] [--output-image-uri=OUTPUT_IMAGE]
        [--requirements=[REQUIREMENTS,...]]
        [--service-account-key-file=ACCOUNT_KEY_FILE]
        [--python-module=PYTHON_MODULE | --script=SCRIPT]
        [GCLOUD_WIDE_FLAG ...] [-- ARGS ...]

DESCRIPTION
    Packages your training code into a Docker image and executes it locally.

    You should execute this command in the top folder which includes all the
    code and resources you want to pack and run, or specify the 'local-package-path' flag
    to point to it. Any other path you specified via flags should be a relative
    path to the local-package-path and under it; otherwise it will be unaccessible.

    Supposing your directories are like the following structures:

        /root
          - my_project
              - my_training
                  - task.py
                  - util.py
                  - setup.py
              - other_modules
                  - some_module.py
              - dataset
                  - small.dat
                  - large.dat
              - config
              - dep
                  - foo.tar.gz
              - bar.whl
              - requirements.txt
          - another_project
              - something

    If you set 'my_project' as the package, then you should execute the task.py
    by specifying "--script=my_training/task.py" or
    "--python-module=my_training.task", the 'requirements.txt' will be
    processed. And you will also be able to install extra packages by, e.g.
    specifying "--extra-packages=dep/foo.tar.gz,bar.whl" or include extra
    directories, e.g. specifying "--extra-dirs=dataset,config".

    If you set 'my_training' as the package, then you should execute the
    task.py by specifying "--script=task.py" or "--python-module=task", the
    'setup.py' will be processed. However, you won't be able to access any
    other files or directories that are not in 'my_training' folder.

    See more details in the HELP info of the corresponding flags.

EXAMPLES
    To execute an python module with required dependencies, run:

        $ gcloud ai custom-jobs local-run --python-module=my_training.task \
            --executor-image-uri=IMAGE_URI \
            --requirements='pandas,scipy>=1.3.0'

    To execute a python script using local GPU, run:

        $ gcloud ai custom-jobs local-run --script=my_training/task.py \
            --executor-image-uri=IMAGE_URI --gpu

    To execute an arbitrary script with custom arguments, run:

        $ gcloud ai custom-jobs local-run --script=my_run.sh \
            --executor-image-uri=IMAGE_URI -- --my-arg bar \
            --enable_foo

    To run an existing container training without building new image, run:

        $ gcloud ai custom-jobs local-run \
            --executor-image-uri=IMAGE_URI

POSITIONAL ARGUMENTS
     [-- ARGS ...]
        Additional user arguments to be forwarded to your application.

        The '--' argument must be specified between gcloud specific args on the
        left and ARGS on the right. Example:

            $ gcloud ai custom-jobs local-run --script=my_run.sh \
                --executor-image-uri=IMAGE_URI -- --my-arg bar --enable_foo

REQUIRED FLAGS
     --executor-image-uri=IMAGE_URI
        URI or ID of the container image in either the Container Registry or
        local that will run the application. See
        https://cloud.google.com/vertex-ai/docs/training/pre-built-containers
        for available pre-built container images provided by Vertex AI for
        training.

OPTIONAL FLAGS
     --extra-dirs=[EXTRA_DIR,...]
        Extra directories under the working directory to include, besides the
        one that contains the main executable.

        By default, only the parent directory of the main script or python
        module is copied to the container. For example, if the module is
        "training.task" or the script is "training/task.py", the whole
        "training" directory, including its sub-directories, will always be
        copied to the container. You may specify this flag to also copy other
        directories if necessary.

        Note: if no parent is specified in 'python_module' or 'scirpt', the
        whole working directory is copied, then you don't need to specify this
        flag.

     --extra-packages=[PACKAGE,...]
        Local paths to Python archives used as training dependencies in the
        image container. These can be absolute or relative paths. However, they
        have to be under the work_dir; Otherwise, this tool will not be able to
        access it.

        Example: 'dep1.tar.gz, ./downloads/dep2.whl'

     --gpu
        Enable to use GPU.

     --local-package-path=LOCAL_PATH
        local path of the directory where the python-module or script exists.
        If not specified, it use the directory where you run the this command.

        Only the contents of this directory will be accessible to the built
        container image.

     --output-image-uri=OUTPUT_IMAGE
        Uri of the custom container image to be built with the your application
        packed in.

     --requirements=[REQUIREMENTS,...]
        Python dependencies from PyPI to be used when running the application.
        If this is not specified, and there is no "setup.py" or
        "requirements.txt" in the working directory, your application will only
        have access to what exists in the base image with on other
        dependencies.

        Example: 'tensorflow-cpu, pandas==1.2.0, matplotlib>=3.0.2'

     --service-account-key-file=ACCOUNT_KEY_FILE
        The JSON file of a Google Cloud service account private key. When
        specified, the corresponding service account will be used to
        authenticate the local container to access Google Cloud services. Note
        that the key file won't be copied to the container, it will be mounted
        during running time.

     At most one of these can be specified:

       --python-module=PYTHON_MODULE
          Name of the python module to execute, in 'trainer.train' or 'train'
          format. Its path should be relative to the work_dir.

       --script=SCRIPT
          The relative path of the file to execute. Accepets a Python file or
          an arbitrary bash script. This path should be relative to the
          work_dir.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai custom-jobs local-run

        $ gcloud beta ai custom-jobs local-run
```

### gcloud ai custom-jobs stream-logs

```text
NAME
    gcloud ai custom-jobs stream-logs - show stream logs from a running custom
        job

SYNOPSIS
    gcloud ai custom-jobs stream-logs (CUSTOM_JOB : --region=REGION)
        [--allow-multiline-logs]
        [--polling-interval=POLLING_INTERVAL; default=60]
        [--task-name=TASK_NAME] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To stream logs of custom job 123 under project example in region
    us-central1, run:

        $ gcloud ai custom-jobs stream-logs 123 --project=example \
            --region=us-central1

POSITIONAL ARGUMENTS
     Custom job resource - The custom job to fetch stream log. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument custom_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CUSTOM_JOB
          ID of the custom job or fully qualified identifier for the custom
          job.

          To set the name attribute:
          + provide the argument custom_job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the custom job.

          To set the region attribute:
          + provide the argument custom_job on the command line with a fully
            specified name;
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

        $ gcloud alpha ai custom-jobs stream-logs

        $ gcloud beta ai custom-jobs stream-logs
```

### gcloud beta ai custom-jobs cancel

```text
NAME
    gcloud beta ai custom-jobs cancel - cancel a running custom job

SYNOPSIS
    gcloud beta ai custom-jobs cancel (CUSTOM_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai custom-jobs create

```text
NAME
    gcloud beta ai custom-jobs create - create a new custom job

SYNOPSIS
    gcloud beta ai custom-jobs create --display-name=DISPLAY_NAME
        (--config=CONFIG --worker-pool-spec=[WORKER_POOL_SPEC,...])
        [--args=[ARG,...]] [--command=[COMMAND,...]]
        [--enable-dashboard-access] [--enable-web-access]
        [--labels=[KEY=VALUE,...]] [--network=NETWORK]
        [--persistent-resource-id=PERSISTENT_RESOURCE_ID]
        [--python-package-uris=[PYTHON_PACKAGE_URIS,...]] [--region=REGION]
        [--service-account=SERVICE_ACCOUNT]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai custom-jobs describe

```text
NAME
    gcloud beta ai custom-jobs describe - get detailed information about the
        custom job by given id

SYNOPSIS
    gcloud beta ai custom-jobs describe (CUSTOM_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai custom-jobs list

```text
NAME
    gcloud beta ai custom-jobs list - lists the existing custom jobs

SYNOPSIS
    gcloud beta ai custom-jobs list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai custom-jobs local-run

```text
NAME
    gcloud beta ai custom-jobs local-run - run a custom training locally

SYNOPSIS
    gcloud beta ai custom-jobs local-run --executor-image-uri=IMAGE_URI
        [--extra-dirs=[EXTRA_DIR,...]] [--extra-packages=[PACKAGE,...]] [--gpu]
        [--local-package-path=LOCAL_PATH] [--output-image-uri=OUTPUT_IMAGE]
        [--requirements=[REQUIREMENTS,...]]
        [--service-account-key-file=ACCOUNT_KEY_FILE]
        [--python-module=PYTHON_MODULE | --script=SCRIPT]
        [GCLOUD_WIDE_FLAG ...] [-- ARGS ...]
```

### gcloud beta ai custom-jobs stream-logs

```text
NAME
    gcloud beta ai custom-jobs stream-logs - show stream logs from a running
        custom job

SYNOPSIS
    gcloud beta ai custom-jobs stream-logs (CUSTOM_JOB : --region=REGION)
        [--allow-multiline-logs]
        [--polling-interval=POLLING_INTERVAL; default=60]
        [--task-name=TASK_NAME] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai custom-jobs cancel

```text
NAME
    gcloud alpha ai custom-jobs cancel - cancel a running custom job

SYNOPSIS
    gcloud alpha ai custom-jobs cancel (CUSTOM_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai custom-jobs create

```text
NAME
    gcloud alpha ai custom-jobs create - create a new custom job

SYNOPSIS
    gcloud alpha ai custom-jobs create --display-name=DISPLAY_NAME
        (--config=CONFIG --worker-pool-spec=[WORKER_POOL_SPEC,...])
        [--args=[ARG,...]] [--command=[COMMAND,...]]
        [--enable-dashboard-access] [--enable-web-access]
        [--labels=[KEY=VALUE,...]] [--network=NETWORK]
        [--persistent-resource-id=PERSISTENT_RESOURCE_ID]
        [--python-package-uris=[PYTHON_PACKAGE_URIS,...]] [--region=REGION]
        [--service-account=SERVICE_ACCOUNT]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai custom-jobs describe

```text
NAME
    gcloud alpha ai custom-jobs describe - get detailed information about the
        custom job by given id

SYNOPSIS
    gcloud alpha ai custom-jobs describe (CUSTOM_JOB : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai custom-jobs list

```text
NAME
    gcloud alpha ai custom-jobs list - lists the existing custom jobs

SYNOPSIS
    gcloud alpha ai custom-jobs list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai custom-jobs local-run

```text
NAME
    gcloud alpha ai custom-jobs local-run - run a custom training locally

SYNOPSIS
    gcloud alpha ai custom-jobs local-run --executor-image-uri=IMAGE_URI
        [--extra-dirs=[EXTRA_DIR,...]] [--extra-packages=[PACKAGE,...]] [--gpu]
        [--local-package-path=LOCAL_PATH] [--output-image-uri=OUTPUT_IMAGE]
        [--requirements=[REQUIREMENTS,...]]
        [--service-account-key-file=ACCOUNT_KEY_FILE]
        [--python-module=PYTHON_MODULE | --script=SCRIPT]
        [GCLOUD_WIDE_FLAG ...] [-- ARGS ...]
```

### gcloud alpha ai custom-jobs stream-logs

```text
NAME
    gcloud alpha ai custom-jobs stream-logs - show stream logs from a running
        custom job

SYNOPSIS
    gcloud alpha ai custom-jobs stream-logs (CUSTOM_JOB : --region=REGION)
        [--allow-multiline-logs]
        [--polling-interval=POLLING_INTERVAL; default=60]
        [--task-name=TASK_NAME] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ai custom-jobs cancel` | `CUSTOM_JOB` | POSITIONAL ARGUMENTS | ID of the custom job or fully qualified identifier for the custom job. |
| `gcloud ai custom-jobs cancel` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the custom job. |
| `gcloud ai custom-jobs create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Display name of the custom job to create. |
| `gcloud ai custom-jobs create` | `--config=CONFIG` | REQUIRED FLAGS | Path to the job configuration file. |
| `gcloud ai custom-jobs create` | `--worker-pool-spec=[WORKER_POOL_SPEC,...]` | REQUIRED FLAGS | Define the worker pool configuration used by the custom job. |
| `gcloud ai custom-jobs create` | `--args=[ARG,...]` | OPTIONAL FLAGS | Comma-separated arguments passed to containers or python tasks. |
| `gcloud ai custom-jobs create` | `--command=[COMMAND,...]` | OPTIONAL FLAGS | Command to be invoked when containers are started. |
| `gcloud ai custom-jobs create` | `--enable-dashboard-access` | OPTIONAL FLAGS | Whether you want Vertex AI to enable dashboard built on the training containers. |
| `gcloud ai custom-jobs create` | `--enable-web-access` | OPTIONAL FLAGS | Whether you want Vertex AI to enable interactive shell access (https://cloud.google.com/vertex-ai/docs/training/monitor-debug-interactive-shell) to training containers. |
| `gcloud ai custom-jobs create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud ai custom-jobs create` | `--network=NETWORK` | OPTIONAL FLAGS | Full name of the Google Compute Engine network to which the Job is peered with. |
| `gcloud ai custom-jobs create` | `--persistent-resource-id=PERSISTENT_RESOURCE_ID` | OPTIONAL FLAGS | The name of the persistent resource from the same project and region on which to run this custom job. |
| `gcloud ai custom-jobs create` | `--python-package-uris=[PYTHON_PACKAGE_URIS,...]` | OPTIONAL FLAGS | The common Python package URIs to be used for training with a pre-built container image. e.g. --python-package-uris=path1,path2 If you are using multiple worker pools and want to specify a different Python packag fo reach pool, use --config instead. |
| `gcloud ai custom-jobs create` | `--region=REGION` | OPTIONAL FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai custom-jobs create` | `--service-account=SERVICE_ACCOUNT` | OPTIONAL FLAGS | The email address of a service account to use when running the training appplication. |
| `gcloud ai custom-jobs create` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud ai custom-jobs create` | `--kms-keyring=KMS_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud ai custom-jobs create` | `--kms-location=KMS_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud ai custom-jobs create` | `--kms-project=KMS_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud ai custom-jobs describe` | `CUSTOM_JOB` | POSITIONAL ARGUMENTS | ID of the custom job or fully qualified identifier for the custom job. |
| `gcloud ai custom-jobs describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the custom job. |
| `gcloud ai custom-jobs list` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud ai custom-jobs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud ai custom-jobs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud ai custom-jobs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud ai custom-jobs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud ai custom-jobs list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud ai custom-jobs local-run` | `[-- ARGS ...]` | POSITIONAL ARGUMENTS | Additional user arguments to be forwarded to your application. |
| `gcloud ai custom-jobs local-run` | `--executor-image-uri=IMAGE_URI` | REQUIRED FLAGS | URI or ID of the container image in either the Container Registry or local that will run the application. |
| `gcloud ai custom-jobs local-run` | `--extra-dirs=[EXTRA_DIR,...]` | OPTIONAL FLAGS | Extra directories under the working directory to include, besides the one that contains the main executable. |
| `gcloud ai custom-jobs local-run` | `--extra-packages=[PACKAGE,...]` | OPTIONAL FLAGS | Local paths to Python archives used as training dependencies in the image container. |
| `gcloud ai custom-jobs local-run` | `--gpu` | OPTIONAL FLAGS | Enable to use GPU. |
| `gcloud ai custom-jobs local-run` | `--local-package-path=LOCAL_PATH` | OPTIONAL FLAGS | local path of the directory where the python-module or script exists. |
| `gcloud ai custom-jobs local-run` | `--output-image-uri=OUTPUT_IMAGE` | OPTIONAL FLAGS | Uri of the custom container image to be built with the your application packed in. |
| `gcloud ai custom-jobs local-run` | `--requirements=[REQUIREMENTS,...]` | OPTIONAL FLAGS | Python dependencies from PyPI to be used when running the application. |
| `gcloud ai custom-jobs local-run` | `--service-account-key-file=ACCOUNT_KEY_FILE` | OPTIONAL FLAGS | The JSON file of a Google Cloud service account private key. |
| `gcloud ai custom-jobs local-run` | `--python-module=PYTHON_MODULE` | OPTIONAL FLAGS | Name of the python module to execute, in 'trainer.train' or 'train' format. |
| `gcloud ai custom-jobs local-run` | `--script=SCRIPT` | OPTIONAL FLAGS | The relative path of the file to execute. |
| `gcloud ai custom-jobs stream-logs` | `CUSTOM_JOB` | POSITIONAL ARGUMENTS | ID of the custom job or fully qualified identifier for the custom job. |
| `gcloud ai custom-jobs stream-logs` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the custom job. |
| `gcloud ai custom-jobs stream-logs` | `--allow-multiline-logs` | FLAGS | Output multiline log messages as single records. |
| `gcloud ai custom-jobs stream-logs` | `--polling-interval=POLLING_INTERVAL` | FLAGS | Number of seconds to wait between efforts to fetch the latest log messages. Default: 60. |
| `gcloud ai custom-jobs stream-logs` | `--task-name=TASK_NAME` | FLAGS | If set, display only the logs for this particular task. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` / `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`CUSTOM_JOB_ID`), also in their descriptions.
- Corrected from the official docs: the `--python-package-uris` description of `gcloud ai custom-jobs create` gives the example "--python-package-uri=path1,path2", but the flag is `--python-package-uris` (SYNOPSIS); gcloud 593.0.0 rejects the singular form ("unrecognized arguments: --python-package-uri=path1,path2 (did you mean '--python-package-uris'?)"). This page writes `--python-package-uris=path1,path2` there (Adapted).
- Corrected from the official docs: the YAML example in the `--config` description of `gcloud ai custom-jobs create` writes `workerPoolSpecs` as a single mapping, while the API schema defines it as a list (`CustomJobSpec.workerPoolSpecs`: `array<GoogleCloudAiplatformV1WorkerPoolSpec>` in the Discovery document of the Agent Platform API, `aiplatform` v1, retrieved 2026-11-14), so this page writes it as a list item (`- machineSpec:`) (Adapted). Google Cloud CLI 593.0.0 reads either form as the same one-element list: it loads `--config` with `api_encoding.PyValueToMessage`, and the bundled apitools (`protorpclite/protojson.py`) wraps a non-list value of a repeated field in a list.
- Corrected from the official docs: the `create` example and the `--config` and `--worker-pool-spec` descriptions of `gcloud ai custom-jobs create` use the container image `gcr.io/ucaip-test/ucaip-training-test`, a fixed test image named in the help text, not an image you have checked, and the `local-run` examples use `gcr.io/my/image` and `gcr.io/my/custom-training-image` (in `local-run`, the image that the local Docker pulls and runs); this page writes the placeholder `IMAGE_URI` (the metavar of `--executor-image-uri` on this page) in those examples and those descriptions (Adapted). Specify a container image that you have checked yourself, such as a pre-built training container from https://cloud.google.com/vertex-ai/docs/training/pre-built-containers (the list that the `--executor-image-uri` description points to) or your own image.
- Corrected from the official docs: the `local-run` example passes `--requirements=pandas,scipy>=1.3.0` unquoted; the shell reads `>=1.3.0` as an output redirection, so gcloud receives only `--requirements=pandas,scipy` and the output goes to a file named `=1.3.0`; this page single-quotes the value (`--requirements='pandas,scipy>=1.3.0'`) in the example (Adapted).
- Corrected from the official docs: the DESCRIPTION of `gcloud ai custom-jobs local-run` says "specify the 'work-dir' flag to point to it" and "a relative path to the work-dir", but the command has no `--work-dir` flag; the flag that sets the directory is `--local-package-path` (SYNOPSIS and OPTIONAL FLAGS: "local path of the directory where the python-module or script exists."). In Google Cloud CLI 593.0.0, `--work-dir` is only a suggestion alias of `--local-package-path` (gcloud 593.0.0: "unrecognized arguments: --work-dir=... (did you mean '--local-package-path'?)"), so this page writes 'local-package-path' in both places of that paragraph (Adapted). The flag descriptions below write the same directory as `work_dir` (left verbatim).
- Corrected from the official docs: the example in the `[-- ARGS ...]` description of `gcloud ai custom-jobs local-run` passes `--base-image=gcr.io/my/image`, which is not in the SYNOPSIS, and omits the required `--executor-image-uri`; gcloud 593.0.0 rejects it ("unrecognized arguments: --base-image=gcr.io/my/image (did you mean '--executor-image-uri'?)"; `--base-image` is only a suggestion alias of `--executor-image-uri`). This page writes `--executor-image-uri=IMAGE_URI` there (Adapted; for `IMAGE_URI`, see the image line above).
- Not in the official docs: in the directory tree of the `local-run` DESCRIPTION, `bar.whl` is directly under `my_project` (at the same level as `dep`), and only `foo.tar.gz` is inside `dep`; so the example "--extra-packages=dep/foo.tar.gz,bar.whl" for the 'my_project' package matches the tree (the tree and the example are verbatim).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
