---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataflow/flex-template
---

# gcloud dataflow flex-template

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataflow flex-template build

Adapted (not in the official docs): in this help text, the `build` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataflow flex-template build - builds a flex template file from the
        specified parameters

SYNOPSIS
    gcloud dataflow flex-template build TEMPLATE_FILE_GCS_PATH
        --sdk-language=SDK_LANGUAGE
        (--image=IMAGE | [--env=[ENV,...]
          --flex-template-base-image=FLEX_TEMPLATE_BASE_IMAGE
          --image-gcr-path=IMAGE_GCR_PATH (--go-binary-path=GO_BINARY_PATH
          | --jar=[JAR,...] | --py-path=[PY_PATH,...])
          : --cloud-build-worker-pool=CLOUD_BUILD_WORKER_POOL]
          | [--yaml-pipeline-path=YAML_PIPELINE_PATH
          : --yaml-image=YAML_IMAGE])
        [--additional-experiments=[ADDITIONAL_EXPERIMENTS,...]]
        [--additional-user-labels=[ADDITIONAL_USER_LABELS,...]]
        [--cloud-build-service-account=CLOUD_BUILD_SERVICE_ACCOUNT]
        [--dataflow-kms-key=DATAFLOW_KMS_KEY] [--disable-public-ips]
        [--enable-streaming-engine] [--gcs-log-dir=GCS_LOG_DIR]
        [--image-repository-cert-path=IMAGE_REPOSITORY_CERT_PATH]
        [--image-repository-password-secret-id=IMAGE_REPOSITORY_PASSWORD_SECRET_ID]
        [--image-repository-username-secret-id=IMAGE_REPOSITORY_USERNAME_SECRET_ID]
        [--max-workers=MAX_WORKERS] [--metadata-file=PATH_TO_FILE]
        [--network=NETWORK] [--num-workers=NUM_WORKERS] [--print-only]
        [--service-account-email=SERVICE_ACCOUNT_EMAIL]
        [--staging-location=STAGING_LOCATION] [--subnetwork=SUBNETWORK]
        [--temp-location=TEMP_LOCATION]
        [--worker-machine-type=WORKER_MACHINE_TYPE]
        [--worker-region=WORKER_REGION | --worker-zone=WORKER_ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Builds a flex template file from the specified parameters.

EXAMPLES
    To build and store a flex template JSON file, run:

        $ gcloud dataflow flex-template build gs://template-file-gcs-path \
            --image=gcr://image-path \
            --metadata-file=/local/path/to/metadata.json --sdk-language=JAVA \
            --project=PROJECT_ID

    If using prebuilt template image from private registry, run:

        $ gcloud dataflow flex-template build gs://template-file-gcs-path \
            --image=private.registry.com:3000/image-path \
            --image-repository-username-secret-id="projects/PROJECT_ID/secrets/username-secret" \
            --image-repository-password-secret-id="projects/PROJECT_ID/secrets/password-secret/versions/latest" \
            --metadata-file=metadata.json --sdk-language=JAVA \
            --project=PROJECT_ID

    To build the template image and flex template JSON file, run:

        $ gcloud dataflow flex-template build gs://template-file-gcs-path \
            --image-gcr-path=gcr://path-to-store-image \
            --jar=path/to/pipeline.jar --jar=path/to/dependency.jar \
            --env=FLEX_TEMPLATE_JAVA_MAIN_CLASS=classpath \
            --flex-template-base-image=JAVA11 \
            --metadata-file=/local/path/to/metadata.json --sdk-language=JAVA \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     TEMPLATE_FILE_GCS_PATH
        The Google Cloud Storage location of the flex template file.Overrides
        if file already exists.

REQUIRED FLAGS
     --sdk-language=SDK_LANGUAGE
        SDK language of the flex template job. SDK_LANGUAGE must be one of:
        JAVA, PYTHON, GO, YAML.

     Exactly one of these must be specified:

       --image=IMAGE
          Path to the any image registry location of the prebuilt flex template
          image.

       Or at least one of these can be specified:

         --env=[ENV,...]
            Environment variables to create for the Dockerfile. You can pass
            them as a comma separated list or repeat individually with --env
            flag. Ex: --env="A=B,C=D" or --env A=B, --env C=D.When you
            reference files/dir in env variables, please specify relative path
            to the paths passed via --py-path.Ex: if you pass.
            --py-path="path/pipleline/" then set
            FLEX_TEMPLATE_PYTHON_PY_FILE="pipeline/pipeline.py" You can find
            the list of supported environment variables in this link.
            https://cloud.google.com/dataflow/docs/guides/templates/configuring-flex-templates#setting_required_dockerfile_environment_variables.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --flex-template-base-image=FLEX_TEMPLATE_BASE_IMAGE
            Flex template base image to be used while building the container
            image. Allowed choices are allowed labels (JAVA11/17/21/25,
            PYTHON3, GO), supported distroless images
            (JAVA11/17/21/25_DISTROLESS, GO_DISTROLESS), or full gcr.io path of
            the specific version of the base image. For labels, we use the
            latest base image version to build the container. You can also
            provide a specific version from this link
            https://gcr.io/dataflow-templates-base/

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --image-gcr-path=IMAGE_GCR_PATH
            The Google Container Registry or Google Artifact Registry location
            to store the flex template image to be built.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --cloud-build-worker-pool=CLOUD_BUILD_WORKER_POOL
            Private Cloud Build worker pool to run the template image build in,
            in the format
            projects/{project}/locations/{region}/workerPools/{workerPool}. The
            build is submitted to the worker pool's region and runs on the
            worker release configured on the pool. If the pool does not set
            one, Cloud Build's default legacy release is used, which cannot
            pull some Flex Template base images; set it with gcloud builds
            worker-pools update POOL --region=REGION --worker-release=stable.
            See
            https://cloud.google.com/build/docs/private-pools/private-pools-overview
            for more information.

         Exactly one of these must be specified:

           --go-binary-path=GO_BINARY_PATH
              Local path to your compiled dataflow pipeline Go binary. The
              binary should be compiled to run on the target worker
              architecture (usually linux-amd64). See
              https://beam.apache.org/documentation/sdks/go-cross-compilation/
              for more information.

           --jar=[JAR,...]
              Local path to your dataflow pipeline jar file and all their
              dependent jar files required for the flex template classpath. You
              can pass them as a comma separated list or repeat individually
              with --jar flag. Ex: --jar="code.jar,dep.jar" or --jar code.jar,
              --jar dep.jar.

           --py-path=[PY_PATH,...]
              Local path to your dataflow pipeline python files and all their
              dependent files required for the flex template classpath. You can
              pass them as a comma separated list or repeat individually with
              --py-path flag. Ex: --py-path="path/pipleline/,path/dependency/"
              or --py-path path/pipleline/, --py-path path/dependency/.

       Or at least one of these can be specified:

         --yaml-pipeline-path=YAML_PIPELINE_PATH
            Local path to your YAML pipeline file. Use a full or relative path
            to a local file containing the value of yaml_pipeline_path.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --yaml-image=YAML_IMAGE
            Path to the any image registry location of the prebuilt yaml
            template image.

OPTIONAL FLAGS
     --additional-experiments=[ADDITIONAL_EXPERIMENTS,...]
        Default experiments to pass to the job.

     --additional-user-labels=[ADDITIONAL_USER_LABELS,...]
        Default user labels to pass to the job. Example:
        --additional-user-labels='{"key1":"value1"}'

     --cloud-build-service-account=CLOUD_BUILD_SERVICE_ACCOUNT
        Service account to run the Cloud Build in the format
        projects/{project}/serviceAccounts/{service_account}. Ensure that the
        account you are using to run 'gcloud dataflow flex-template build' has
        'ServiceAccountUser' role on the specified Cloud Build service account
        you provide with the --cloud-build-service-account flag. The specified
        service account must have required permissions to build the image. If
        the specified service account is in a project that is different from
        the project where you are starting builds, see
        https://cloud.google.com/build/docs/securing-builds/configure-user-specified-service-accounts#cross-project_set_up
        to grant the necessary access.

     --dataflow-kms-key=DATAFLOW_KMS_KEY
        Default Cloud KMS key to protect the job resources.

     --disable-public-ips
        Cloud Dataflow workers must not use public IP addresses. Overrides the
        default dataflow/disable_public_ips property value for this command
        invocation.

     --enable-streaming-engine
        Enable Streaming Engine for the streaming job by default. Overrides the
        default dataflow/enable_streaming_engine property value for this
        command invocation.

     --gcs-log-dir=GCS_LOG_DIR
        Google Cloud Storage directory to save build logs.(Must be a URL
        beginning with 'gs://'.)

     --image-repository-cert-path=IMAGE_REPOSITORY_CERT_PATH
        The full URL to self-signed certificate of private registry in Cloud
        Storage. For example, gs://mybucket/mycerts/selfsigned.crt. The
        certificate provided in Cloud Storage must be DER-encoded and may be
        supplied in binary or printable (Base64) encoding. If the certificate
        is provided in Base64 encoding, it must be bounded at the beginning by
        -----BEGIN CERTIFICATE-----, and must be bounded at the end by -----END
        CERTIFICATE-----. If this parameter is provided, the docker daemon in
        the template launcher will be instructed to trust that certificate.

     --image-repository-password-secret-id=IMAGE_REPOSITORY_PASSWORD_SECRET_ID
        Secret Manager secret id for the password to authenticate to private
        registry. Should be in the format
        projects/{project}/secrets/{secret}/versions/{secret_version} or
        projects/{project}/secrets/{secret}. If the version is not provided
        latest version will be used.

     --image-repository-username-secret-id=IMAGE_REPOSITORY_USERNAME_SECRET_ID
        Secret Manager secret id for the username to authenticate to private
        registry. Should be in the format
        projects/{project}/secrets/{secret}/versions/{secret_version} or
        projects/{project}/secrets/{secret}. If the version is not provided
        latest version will be used.

     --max-workers=MAX_WORKERS
        Default maximum number of workers to run.

     --metadata-file=PATH_TO_FILE
        Local path to the metadata json file for the flex template. Use a full
        or relative path to a local file containing the value of metadata_file.

     --network=NETWORK
        Default Compute Engine network for launching instances to run your
        pipeline.

     --num-workers=NUM_WORKERS
        Initial number of workers to use by default.

     --print-only
        Prints the container spec to stdout. Does not save in Google Cloud
        Storage. Overrides the default dataflow/print_only property value for
        this command invocation.

     --service-account-email=SERVICE_ACCOUNT_EMAIL
        Default service account to run the workers as.

     --staging-location=STAGING_LOCATION
        Default Google Cloud Storage location to stage local files.(Must be a
        URL beginning with 'gs://'.)

     --subnetwork=SUBNETWORK
        Default Compute Engine subnetwork for launching instances to run your
        pipeline.

     --temp-location=TEMP_LOCATION
        Default Google Cloud Storage location to stage temporary files. If not
        set, defaults to the value for --staging-location.(Must be a URL
        beginning with 'gs://'.)

     --worker-machine-type=WORKER_MACHINE_TYPE
        Default type of machine to use for workers. Defaults to
        server-specified.

     At most one of these can be specified:

       --worker-region=WORKER_REGION
          Default region to run the workers in.

       --worker-zone=WORKER_ZONE
          Default zone to run the workers in.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta dataflow flex-template build
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud dataflow flex-template build gs://template-file-gcs-path \
    --image=us-central1-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE:TAG \
    --metadata-file=/local/path/to/metadata.json \
    --sdk-language=JAVA \
    --project=PROJECT_ID

gcloud dataflow flex-template build gs://template-file-gcs-path \
    --image=private.registry.com:3000/image-path \
    --image-repository-username-secret-id="projects/PROJECT_ID/secrets/username-secret" \
    --image-repository-password-secret-id="projects/PROJECT_ID/secrets/password-secret/versions/latest" \
    --metadata-file=metadata.json \
    --sdk-language=JAVA \
    --project=PROJECT_ID

gcloud dataflow flex-template build gs://template-file-gcs-path \
    --image-gcr-path=us-central1-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE \
    --jar=path/to/pipeline.jar \
    --jar=path/to/dependency.jar \
    --env=FLEX_TEMPLATE_JAVA_MAIN_CLASS=classpath \
    --flex-template-base-image=JAVA11 \
    --metadata-file=/local/path/to/metadata.json \
    --sdk-language=JAVA \
    --project=PROJECT_ID
```

### gcloud dataflow flex-template run

Adapted (not in the official docs): in this help text, the `run` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`JOB_NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataflow flex-template run - runs a job from the specified path

SYNOPSIS
    gcloud dataflow flex-template run JOB_NAME
        --template-file-gcs-location=TEMPLATE_FILE_GCS_LOCATION
        [--additional-experiments=[ADDITIONAL_EXPERIMENTS,...]]
        [--additional-pipeline-options=[ADDITIONAL_PIPELINE_OPTIONS,...]]
        [--additional-user-labels=[ADDITIONAL_USER_LABELS,...]]
        [--dataflow-kms-key=DATAFLOW_KMS_KEY] [--disable-public-ips]
        [--enable-streaming-engine] [--[no-]enable-turnkey-alerts]
        [--flexrs-goal=FLEXRS_GOAL]
        [--launcher-machine-type=LAUNCHER_MACHINE_TYPE]
        [--launcher-vm-timeout-secs=LAUNCHER_VM_TIMEOUT_SECS]
        [--max-workers=MAX_WORKERS] [--network=NETWORK]
        [--num-workers=NUM_WORKERS] [--parameters=[PARAMETERS,...]]
        [--region=REGION_ID] [--service-account-email=SERVICE_ACCOUNT_EMAIL]
        [--staging-location=STAGING_LOCATION] [--subnetwork=SUBNETWORK]
        [--temp-location=TEMP_LOCATION]
        [--worker-machine-type=WORKER_MACHINE_TYPE]
        [[--[no-]update
          : --transform-name-mappings=[TRANSFORM_NAME_MAPPINGS,...]]]
        [--worker-region=WORKER_REGION | --worker-zone=WORKER_ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Runs a job from the specified flex template gcs path.

EXAMPLES
    To run a job from the flex template, run:

        $ gcloud dataflow flex-template run JOB_NAME_ID \
            --template-file-gcs-location=gs://flex-template-path \
            --region=europe-west1 \
            --parameters=input="gs://input",output="gs://output-path" \
            --max-workers=5 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     JOB_NAME
        Unique name to assign to the job.

REQUIRED FLAGS
     --template-file-gcs-location=TEMPLATE_FILE_GCS_LOCATION
        Google Cloud Storage location of the flex template to run. (Must be a
        URL beginning with 'gs://'.)

OPTIONAL FLAGS
     --additional-experiments=[ADDITIONAL_EXPERIMENTS,...]
        Additional experiments to pass to the job. Example:
        --additional-experiments=experiment1,experiment2=value2

     --additional-pipeline-options=[ADDITIONAL_PIPELINE_OPTIONS,...]
        Additional pipeline options to pass to the job. Example:
        --additional-pipeline-options=option1=value1,option2=value2

     --additional-user-labels=[ADDITIONAL_USER_LABELS,...]
        Additional user labels to pass to the job. Example:
        --additional-user-labels='key1=value1,key2=value2'

     --dataflow-kms-key=DATAFLOW_KMS_KEY
        Cloud KMS key to protect the job resources.

     --disable-public-ips
        Cloud Dataflow workers must not use public IP addresses. Overrides the
        default dataflow/disable_public_ips property value for this command
        invocation.

     --enable-streaming-engine
        Enabling Streaming Engine for the streaming job. Overrides the default
        dataflow/enable_streaming_engine property value for this command
        invocation.

     --[no-]enable-turnkey-alerts
        Enable Turnkey Alerts for this job. Disabled by default. Use
        --enable-turnkey-alerts to enable and --no-enable-turnkey-alerts to
        disable.

     --flexrs-goal=FLEXRS_GOAL
        FlexRS goal for the flex template job. FLEXRS_GOAL must be one of:
        COST_OPTIMIZED, SPEED_OPTIMIZED.

     --launcher-machine-type=LAUNCHER_MACHINE_TYPE
        The machine type to use for launching the job. If not set, Dataflow
        will select a default machine type.

     --launcher-vm-timeout-secs=LAUNCHER_VM_TIMEOUT_SECS
        The timeout in seconds for the launcher VM. If not set, Dataflow uses a
        default timeout.

     --max-workers=MAX_WORKERS
        Maximum number of workers to run.

     --network=NETWORK
        Compute Engine network for launching instances to run your pipeline.

     --num-workers=NUM_WORKERS
        Initial number of workers to use.

     --parameters=[PARAMETERS,...]
        Parameters to pass to the job. For information about specifying an
        alternative delimiter, see gcloud topic escaping.

     --region=REGION_ID
        Region ID of the job's regional endpoint. Defaults to 'us-central1'.

     --service-account-email=SERVICE_ACCOUNT_EMAIL
        Service account to run the workers as.

     --staging-location=STAGING_LOCATION
        Default Google Cloud Storage location to stage local files.(Must be a
        URL beginning with 'gs://'.)

     --subnetwork=SUBNETWORK
        Compute Engine subnetwork for launching instances to run your pipeline.

     --temp-location=TEMP_LOCATION
        Default Google Cloud Storage location to stage temporary files. If not
        set, defaults to the value for --staging-location.(Must be a URL
        beginning with 'gs://'.)

     --worker-machine-type=WORKER_MACHINE_TYPE
        Type of machine to use for workers. Defaults to server-specified.

     --[no-]update
        Set this to true for streaming update jobs. Use --update to enable and
        --no-update to disable.

     --transform-name-mappings=[TRANSFORM_NAME_MAPPINGS,...]
        Transform name mappings for the streaming update job.

     At most one of these can be specified:

       --worker-region=WORKER_REGION
          Region to run the workers in.

       --worker-zone=WORKER_ZONE
          Zone to run the workers in.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta dataflow flex-template run
```

### gcloud beta dataflow flex-template build

```text
NAME
    gcloud beta dataflow flex-template build - builds a flex template file from
        the specified parameters

SYNOPSIS
    gcloud beta dataflow flex-template build TEMPLATE_FILE_GCS_PATH
        --sdk-language=SDK_LANGUAGE
        (--image=IMAGE | [--env=[ENV,...]
          --flex-template-base-image=FLEX_TEMPLATE_BASE_IMAGE
          --image-gcr-path=IMAGE_GCR_PATH (--go-binary-path=GO_BINARY_PATH
          | --jar=[JAR,...] | --py-path=[PY_PATH,...])
          : --cloud-build-worker-pool=CLOUD_BUILD_WORKER_POOL]
          | [--yaml-pipeline-path=YAML_PIPELINE_PATH
          : --yaml-image=YAML_IMAGE])
        [--additional-experiments=[ADDITIONAL_EXPERIMENTS,...]]
        [--additional-user-labels=[ADDITIONAL_USER_LABELS,...]]
        [--cloud-build-service-account=CLOUD_BUILD_SERVICE_ACCOUNT]
        [--dataflow-kms-key=DATAFLOW_KMS_KEY] [--disable-public-ips]
        [--enable-streaming-engine] [--gcs-log-dir=GCS_LOG_DIR]
        [--image-repository-cert-path=IMAGE_REPOSITORY_CERT_PATH]
        [--image-repository-password-secret-id=IMAGE_REPOSITORY_PASSWORD_SECRET_ID]
        [--image-repository-username-secret-id=IMAGE_REPOSITORY_USERNAME_SECRET_ID]
        [--max-workers=MAX_WORKERS] [--metadata-file=PATH_TO_FILE]
        [--network=NETWORK] [--num-workers=NUM_WORKERS] [--print-only]
        [--service-account-email=SERVICE_ACCOUNT_EMAIL]
        [--staging-location=STAGING_LOCATION] [--subnetwork=SUBNETWORK]
        [--temp-location=TEMP_LOCATION]
        [--worker-machine-type=WORKER_MACHINE_TYPE]
        [--worker-region=WORKER_REGION | --worker-zone=WORKER_ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataflow flex-template run

```text
NAME
    gcloud beta dataflow flex-template run - runs a job from the specified path

SYNOPSIS
    gcloud beta dataflow flex-template run JOB_NAME
        --template-file-gcs-location=TEMPLATE_FILE_GCS_LOCATION
        [--additional-experiments=[ADDITIONAL_EXPERIMENTS,...]]
        [--additional-pipeline-options=[ADDITIONAL_PIPELINE_OPTIONS,...]]
        [--additional-user-labels=[ADDITIONAL_USER_LABELS,...]]
        [--dataflow-kms-key=DATAFLOW_KMS_KEY] [--disable-public-ips]
        [--enable-streaming-engine] [--[no-]enable-turnkey-alerts]
        [--flexrs-goal=FLEXRS_GOAL]
        [--launcher-machine-type=LAUNCHER_MACHINE_TYPE]
        [--launcher-vm-timeout-secs=LAUNCHER_VM_TIMEOUT_SECS]
        [--max-workers=MAX_WORKERS] [--network=NETWORK]
        [--num-workers=NUM_WORKERS] [--parameters=[PARAMETERS,...]]
        [--region=REGION_ID] [--service-account-email=SERVICE_ACCOUNT_EMAIL]
        [--staging-location=STAGING_LOCATION] [--subnetwork=SUBNETWORK]
        [--temp-location=TEMP_LOCATION]
        [--worker-machine-type=WORKER_MACHINE_TYPE]
        [[--[no-]update
          : --transform-name-mappings=[TRANSFORM_NAME_MAPPINGS,...]]]
        [--worker-region=WORKER_REGION | --worker-zone=WORKER_ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataflow flex-template build` | `TEMPLATE_FILE_GCS_PATH` | POSITIONAL ARGUMENTS | The Google Cloud Storage location of the flex template file.Overrides if file already exists. |
| `gcloud dataflow flex-template build` | `--sdk-language=SDK_LANGUAGE` | REQUIRED FLAGS | SDK language of the flex template job. |
| `gcloud dataflow flex-template build` | `--image=IMAGE` | REQUIRED FLAGS | Path to the any image registry location of the prebuilt flex template image. |
| `gcloud dataflow flex-template build` | `--env=[ENV,...]` | REQUIRED FLAGS | Environment variables to create for the Dockerfile. |
| `gcloud dataflow flex-template build` | `--flex-template-base-image=FLEX_TEMPLATE_BASE_IMAGE` | REQUIRED FLAGS | Flex template base image to be used while building the container image. |
| `gcloud dataflow flex-template build` | `--image-gcr-path=IMAGE_GCR_PATH` | REQUIRED FLAGS | The Google Container Registry or Google Artifact Registry location to store the flex template image to be built. |
| `gcloud dataflow flex-template build` | `--cloud-build-worker-pool=CLOUD_BUILD_WORKER_POOL` | REQUIRED FLAGS | Private Cloud Build worker pool to run the template image build in, in the format projects/{project}/locations/{region}/workerPools/{workerPool}. |
| `gcloud dataflow flex-template build` | `--go-binary-path=GO_BINARY_PATH` | REQUIRED FLAGS | Local path to your compiled dataflow pipeline Go binary. |
| `gcloud dataflow flex-template build` | `--jar=[JAR,...]` | REQUIRED FLAGS | Local path to your dataflow pipeline jar file and all their dependent jar files required for the flex template classpath. |
| `gcloud dataflow flex-template build` | `--py-path=[PY_PATH,...]` | REQUIRED FLAGS | Local path to your dataflow pipeline python files and all their dependent files required for the flex template classpath. |
| `gcloud dataflow flex-template build` | `--yaml-pipeline-path=YAML_PIPELINE_PATH` | REQUIRED FLAGS | Local path to your YAML pipeline file. |
| `gcloud dataflow flex-template build` | `--yaml-image=YAML_IMAGE` | REQUIRED FLAGS | Path to the any image registry location of the prebuilt yaml template image. |
| `gcloud dataflow flex-template build` | `--additional-experiments=[ADDITIONAL_EXPERIMENTS,...]` | OPTIONAL FLAGS | Default experiments to pass to the job. |
| `gcloud dataflow flex-template build` | `--additional-user-labels=[ADDITIONAL_USER_LABELS,...]` | OPTIONAL FLAGS | Default user labels to pass to the job. |
| `gcloud dataflow flex-template build` | `--cloud-build-service-account=CLOUD_BUILD_SERVICE_ACCOUNT` | OPTIONAL FLAGS | Service account to run the Cloud Build in the format projects/{project}/serviceAccounts/{service\_account}. |
| `gcloud dataflow flex-template build` | `--dataflow-kms-key=DATAFLOW_KMS_KEY` | OPTIONAL FLAGS | Default Cloud KMS key to protect the job resources. |
| `gcloud dataflow flex-template build` | `--disable-public-ips` | OPTIONAL FLAGS | Cloud Dataflow workers must not use public IP addresses. |
| `gcloud dataflow flex-template build` | `--enable-streaming-engine` | OPTIONAL FLAGS | Enable Streaming Engine for the streaming job by default. |
| `gcloud dataflow flex-template build` | `--gcs-log-dir=GCS_LOG_DIR` | OPTIONAL FLAGS | Google Cloud Storage directory to save build logs.(Must be a URL beginning with 'gs://'.) |
| `gcloud dataflow flex-template build` | `--image-repository-cert-path=IMAGE_REPOSITORY_CERT_PATH` | OPTIONAL FLAGS | The full URL to self-signed certificate of private registry in Cloud Storage. |
| `gcloud dataflow flex-template build` | `--image-repository-password-secret-id=IMAGE_REPOSITORY_PASSWORD_SECRET_ID` | OPTIONAL FLAGS | Secret Manager secret id for the password to authenticate to private registry. |
| `gcloud dataflow flex-template build` | `--image-repository-username-secret-id=IMAGE_REPOSITORY_USERNAME_SECRET_ID` | OPTIONAL FLAGS | Secret Manager secret id for the username to authenticate to private registry. |
| `gcloud dataflow flex-template build` | `--max-workers=MAX_WORKERS` | OPTIONAL FLAGS | Default maximum number of workers to run. |
| `gcloud dataflow flex-template build` | `--metadata-file=PATH_TO_FILE` | OPTIONAL FLAGS | Local path to the metadata json file for the flex template. |
| `gcloud dataflow flex-template build` | `--network=NETWORK` | OPTIONAL FLAGS | Default Compute Engine network for launching instances to run your pipeline. |
| `gcloud dataflow flex-template build` | `--num-workers=NUM_WORKERS` | OPTIONAL FLAGS | Initial number of workers to use by default. |
| `gcloud dataflow flex-template build` | `--print-only` | OPTIONAL FLAGS | Prints the container spec to stdout. |
| `gcloud dataflow flex-template build` | `--service-account-email=SERVICE_ACCOUNT_EMAIL` | OPTIONAL FLAGS | Default service account to run the workers as. |
| `gcloud dataflow flex-template build` | `--staging-location=STAGING_LOCATION` | OPTIONAL FLAGS | Default Google Cloud Storage location to stage local files.(Must be a URL beginning with 'gs://'.) |
| `gcloud dataflow flex-template build` | `--subnetwork=SUBNETWORK` | OPTIONAL FLAGS | Default Compute Engine subnetwork for launching instances to run your pipeline. |
| `gcloud dataflow flex-template build` | `--temp-location=TEMP_LOCATION` | OPTIONAL FLAGS | Default Google Cloud Storage location to stage temporary files. |
| `gcloud dataflow flex-template build` | `--worker-machine-type=WORKER_MACHINE_TYPE` | OPTIONAL FLAGS | Default type of machine to use for workers. |
| `gcloud dataflow flex-template build` | `--worker-region=WORKER_REGION` | OPTIONAL FLAGS | Default region to run the workers in. |
| `gcloud dataflow flex-template build` | `--worker-zone=WORKER_ZONE` | OPTIONAL FLAGS | Default zone to run the workers in. |
| `gcloud dataflow flex-template run` | `JOB_NAME` | POSITIONAL ARGUMENTS | Unique name to assign to the job. |
| `gcloud dataflow flex-template run` | `--template-file-gcs-location=TEMPLATE_FILE_GCS_LOCATION` | REQUIRED FLAGS | Google Cloud Storage location of the flex template to run. |
| `gcloud dataflow flex-template run` | `--additional-experiments=[ADDITIONAL_EXPERIMENTS,...]` | OPTIONAL FLAGS | Additional experiments to pass to the job. |
| `gcloud dataflow flex-template run` | `--additional-pipeline-options=[ADDITIONAL_PIPELINE_OPTIONS,...]` | OPTIONAL FLAGS | Additional pipeline options to pass to the job. |
| `gcloud dataflow flex-template run` | `--additional-user-labels=[ADDITIONAL_USER_LABELS,...]` | OPTIONAL FLAGS | Additional user labels to pass to the job. |
| `gcloud dataflow flex-template run` | `--dataflow-kms-key=DATAFLOW_KMS_KEY` | OPTIONAL FLAGS | Cloud KMS key to protect the job resources. |
| `gcloud dataflow flex-template run` | `--disable-public-ips` | OPTIONAL FLAGS | Cloud Dataflow workers must not use public IP addresses. |
| `gcloud dataflow flex-template run` | `--enable-streaming-engine` | OPTIONAL FLAGS | Enabling Streaming Engine for the streaming job. |
| `gcloud dataflow flex-template run` | `--[no-]enable-turnkey-alerts` | OPTIONAL FLAGS | Enable Turnkey Alerts for this job. |
| `gcloud dataflow flex-template run` | `--flexrs-goal=FLEXRS_GOAL` | OPTIONAL FLAGS | FlexRS goal for the flex template job. |
| `gcloud dataflow flex-template run` | `--launcher-machine-type=LAUNCHER_MACHINE_TYPE` | OPTIONAL FLAGS | The machine type to use for launching the job. |
| `gcloud dataflow flex-template run` | `--launcher-vm-timeout-secs=LAUNCHER_VM_TIMEOUT_SECS` | OPTIONAL FLAGS | The timeout in seconds for the launcher VM. |
| `gcloud dataflow flex-template run` | `--max-workers=MAX_WORKERS` | OPTIONAL FLAGS | Maximum number of workers to run. |
| `gcloud dataflow flex-template run` | `--network=NETWORK` | OPTIONAL FLAGS | Compute Engine network for launching instances to run your pipeline. |
| `gcloud dataflow flex-template run` | `--num-workers=NUM_WORKERS` | OPTIONAL FLAGS | Initial number of workers to use. |
| `gcloud dataflow flex-template run` | `--parameters=[PARAMETERS,...]` | OPTIONAL FLAGS | Parameters to pass to the job. |
| `gcloud dataflow flex-template run` | `--region=REGION_ID` | OPTIONAL FLAGS | Region ID of the job's regional endpoint. |
| `gcloud dataflow flex-template run` | `--service-account-email=SERVICE_ACCOUNT_EMAIL` | OPTIONAL FLAGS | Service account to run the workers as. |
| `gcloud dataflow flex-template run` | `--staging-location=STAGING_LOCATION` | OPTIONAL FLAGS | Default Google Cloud Storage location to stage local files.(Must be a URL beginning with 'gs://'.) |
| `gcloud dataflow flex-template run` | `--subnetwork=SUBNETWORK` | OPTIONAL FLAGS | Compute Engine subnetwork for launching instances to run your pipeline. |
| `gcloud dataflow flex-template run` | `--temp-location=TEMP_LOCATION` | OPTIONAL FLAGS | Default Google Cloud Storage location to stage temporary files. |
| `gcloud dataflow flex-template run` | `--worker-machine-type=WORKER_MACHINE_TYPE` | OPTIONAL FLAGS | Type of machine to use for workers. |
| `gcloud dataflow flex-template run` | `--[no-]update` | OPTIONAL FLAGS | Set this to true for streaming update jobs. |
| `gcloud dataflow flex-template run` | `--transform-name-mappings=[TRANSFORM_NAME_MAPPINGS,...]` | OPTIONAL FLAGS | Transform name mappings for the streaming update job. |
| `gcloud dataflow flex-template run` | `--worker-region=WORKER_REGION` | OPTIONAL FLAGS | Region to run the workers in. |
| `gcloud dataflow flex-template run` | `--worker-zone=WORKER_ZONE` | OPTIONAL FLAGS | Zone to run the workers in. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `build` / `run` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`JOB_NAME_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above is verbatim): the example passes `--image-gcr-path=gcr://path-to-store-image`; gcloud 593.0.0 rejects it ("Must begin with '[multi-region.]gcr.io/' or '[region.]-docker.pkg.dev/'"), and Container Registry (`gcr.io`) was shut down on March 18, 2025 (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr), so the runnable form uses an Artifact Registry path (`us-central1-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE`).
- Corrected from the official docs (runnable form only; the help text above is verbatim): the example passes `--image=gcr://image-path`, which is not an image path (an image path has no `gcr://` scheme), and Container Registry was shut down on March 18, 2025; the runnable form uses an Artifact Registry image path (`us-central1-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE:TAG`). The `--metadata-file` in these examples is a local file, which must exist when the command runs.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataflow/flex-template (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
