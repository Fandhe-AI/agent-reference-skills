---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/batches/submit
---

# gcloud dataproc batches submit

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataproc batches submit pyspark

Adapted (not in the official docs): in this help text, the `pyspark` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc batches submit pyspark - submit a PySpark batch job

SYNOPSIS
    gcloud dataproc batches submit pyspark MAIN_PYTHON_FILE
        [--archives=[ARCHIVE,...]] [--async] [--batch=BATCH]
        [--container-image=CONTAINER_IMAGE] [--deps-bucket=DEPS_BUCKET]
        [--files=[FILE,...]] [--history-server-cluster=HISTORY_SERVER_CLUSTER]
        [--jars=[JAR,...]] [--kms-key=KMS_KEY] [--labels=[KEY=VALUE,...]]
        [--metastore-service=METASTORE_SERVICE]
        [--properties=[PROPERTY=VALUE,...]] [--py-files=[PY,...]]
        [--region=REGION] [--request-id=REQUEST_ID]
        [--resource-manager-tag=KEY=VALUE] [--service-account=SERVICE_ACCOUNT]
        [--staging-bucket=STAGING_BUCKET] [--tags=[TAGS,...]] [--ttl=TTL]
        [--user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE]
        [--version=VERSION] [--network=NETWORK | --subnet=SUBNET]
        [GCLOUD_WIDE_FLAG ...] [-- JOB_ARG ...]

DESCRIPTION
    Submit a PySpark batch job.

EXAMPLES
    To submit a PySpark batch job called "my-batch" that runs "my-pyspark.py",
    run:

        $ gcloud dataproc batches submit pyspark my-pyspark.py \
            --batch=my-batch --deps-bucket=gs://my-bucket \
            --region=us-central1 --py-files='path/to/my/python/script.py' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     MAIN_PYTHON_FILE
        URI of the main Python file to use as the Spark driver. Must be a .py
        file.

     [-- JOB_ARG ...]
        Arguments to pass to the driver.

        The '--' argument must be specified between gcloud specific args on the
        left and JOB_ARG on the right.

FLAGS
     --archives=[ARCHIVE,...]
        Archives to be extracted into the working directory. Supported file
        types: .jar, .tar, .tar.gz, .tgz, and .zip.

     --async
        Return immediately without waiting for the operation in progress to
        complete.

     --batch=BATCH
        The ID of the batch job to submit. The ID must contain only lowercase
        letters (a-z), numbers (0-9) and hyphens (-). The length of the name
        must be between 4 and 63 characters. If this argument is not provided,
        a random generated UUID will be used.

     --container-image=CONTAINER_IMAGE
        Optional custom container image to use for the batch/session runtime
        environment. If not specified, a default container image will be used.
        The value should follow the container image naming format:
        {registry}/{repository}/{name}:{tag}, for example,
        gcr.io/my-project/my-image:1.2.3

     --deps-bucket=DEPS_BUCKET
        A Cloud Storage bucket to upload workload dependencies.

     --files=[FILE,...]
        Files to be placed in the working directory.

     --history-server-cluster=HISTORY_SERVER_CLUSTER
        Spark History Server configuration for the batch/session job. Resource
        name of an existing Dataproc cluster to act as a Spark History Server
        for the workload in the format:
        "projects/{project_id}/regions/{region}/clusters/{cluster_name}".

     --jars=[JAR,...]
        Comma-separated list of jar files to be provided to the classpaths.

     --kms-key=KMS_KEY
        Cloud KMS key to use for encryption.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --metastore-service=METASTORE_SERVICE
        Name of a Dataproc Metastore service to be used as an external
        metastore in the format:
        "projects/{project-id}/locations/{region}/services/{service-name}".

     --properties=[PROPERTY=VALUE,...]
        Specifies configuration properties for the workload. See Dataproc
        Serverless for Spark documentation
        (https://cloud.google.com/dataproc-serverless/docs/concepts/properties)
        for the list of supported properties.

     --py-files=[PY,...]
        Comma-separated list of Python scripts to be passed to the PySpark
        framework. Supported file types: .py, .egg and .zip.

     Region resource - Dataproc region to use. Each Dataproc region constitutes
     an independent resource namespace constrained to deploying instances into
     Compute Engine zones inside the region. This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property dataproc/region with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property dataproc/region.

     --request-id=REQUEST_ID
        A unique ID that identifies the request. If the service receives two
        batch create requests with the same request_id, the second request is
        ignored and the operation that corresponds to the first batch created
        and stored in the backend is returned. Recommendation: Always set this
        value to a UUID. The value must contain only letters (a-z, A-Z),
        numbers (0-9), underscores (), and hyphens (-). The maximum length is
        40 characters.

     --resource-manager-tag=KEY=VALUE
        Resource Manager Tags to be associated with the compute resources
        created for the workload. Only one key-value pair can be specified per
        flag. Repeat the flag to specify multiple tags.

     --service-account=SERVICE_ACCOUNT
        The IAM service account to be used for a batch/session job.

     --staging-bucket=STAGING_BUCKET
        The Cloud Storage bucket to use to store job dependencies, config
        files, and job driver console output. If not specified, the default
        [staging bucket]
        (https://cloud.google.com/dataproc-serverless/docs/concepts/buckets) is
        used.

     --tags=[TAGS,...]
        Network tags for traffic control.

     --ttl=TTL
        The duration after the workload will be unconditionally terminated, for
        example, '20m' or '1h'. Run gcloud topic datetimes
        (https://cloud.google.com/sdk/gcloud/reference/topic/datetimes) for
        information on duration formats.

     --user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE
        Whether to use END_USER_CREDENTIALS or SERVICE_ACCOUNT to run the
        workload.

     --version=VERSION
        Optional runtime version. If not specified, a default version will be
        used.

     At most one of these can be specified:

       --network=NETWORK
          Network URI to connect network to.

       --subnet=SUBNET
          Subnetwork URI to connect network to. Subnet must have Private Google
          Access enabled.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta dataproc batches submit pyspark
```

### gcloud dataproc batches submit pyspark-notebook

Adapted (not in the official docs): in this help text, the `pyspark-notebook` example names the target project with the `PROJECT_ID` placeholder; the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc batches submit pyspark-notebook - submit a PySpark notebook
        batch job

SYNOPSIS
    gcloud dataproc batches submit pyspark-notebook NOTEBOOK_FILE
        [--archives=[ARCHIVE,...]] [--async] [--batch=BATCH]
        [--container-image=CONTAINER_IMAGE] [--deps-bucket=DEPS_BUCKET]
        [--files=[FILE,...]] [--history-server-cluster=HISTORY_SERVER_CLUSTER]
        [--jars=[JAR,...]] [--kms-key=KMS_KEY] [--labels=[KEY=VALUE,...]]
        [--metastore-service=METASTORE_SERVICE] [--param=[PARAM=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--py-files=[PY,...]]
        [--region=REGION] [--request-id=REQUEST_ID]
        [--resource-manager-tag=KEY=VALUE] [--service-account=SERVICE_ACCOUNT]
        [--staging-bucket=STAGING_BUCKET] [--tags=[TAGS,...]] [--ttl=TTL]
        [--user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE]
        [--version=VERSION] [--network=NETWORK | --subnet=SUBNET]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Submit a PySpark notebook batch job.

EXAMPLES
    To submit a PySpark notebook batch job called "my-batch" that runs
    "my-pyspark-notebook.ipynb", run:

        $ gcloud dataproc batches submit pyspark-notebook \
            my-pyspark-notebook.ipynb --batch=my-batch \
            --deps-bucket=gs://my-bucket --region=us-central1 \
            --param=input-path=gs://my-bucket/input --param=city=London \
            --param=country=UK \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NOTEBOOK_FILE
        The HCFS URI of the notebook file to execute.

FLAGS
     --archives=[ARCHIVE,...]
        Archives to be extracted into the working directory. Supported file
        types: .jar, .tar, .tar.gz, .tgz, and .zip.

     --async
        Return immediately without waiting for the operation in progress to
        complete.

     --batch=BATCH
        The ID of the batch job to submit. The ID must contain only lowercase
        letters (a-z), numbers (0-9) and hyphens (-). The length of the name
        must be between 4 and 63 characters. If this argument is not provided,
        a random generated UUID will be used.

     --container-image=CONTAINER_IMAGE
        Optional custom container image to use for the batch/session runtime
        environment. If not specified, a default container image will be used.
        The value should follow the container image naming format:
        {registry}/{repository}/{name}:{tag}, for example,
        gcr.io/my-project/my-image:1.2.3

     --deps-bucket=DEPS_BUCKET
        A Cloud Storage bucket to upload workload dependencies.

     --files=[FILE,...]
        Files to be placed in the working directory.

     --history-server-cluster=HISTORY_SERVER_CLUSTER
        Spark History Server configuration for the batch/session job. Resource
        name of an existing Dataproc cluster to act as a Spark History Server
        for the workload in the format:
        "projects/{project_id}/regions/{region}/clusters/{cluster_name}".

     --jars=[JAR,...]
        Comma-separated list of jar files to be provided to the classpaths.

     --kms-key=KMS_KEY
        Cloud KMS key to use for encryption.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --metastore-service=METASTORE_SERVICE
        Name of a Dataproc Metastore service to be used as an external
        metastore in the format:
        "projects/{project-id}/locations/{region}/services/{service-name}".

     --param=[PARAM=VALUE,...]
        Parameters to pass to the notebook for parameterization (papermill).
        This flag can be repeated.

     --properties=[PROPERTY=VALUE,...]
        Specifies configuration properties for the workload. See Dataproc
        Serverless for Spark documentation
        (https://cloud.google.com/dataproc-serverless/docs/concepts/properties)
        for the list of supported properties.

     --py-files=[PY,...]
        Comma-separated list of Python scripts to be passed to the PySpark
        framework. Supported file types: .py, .egg and .zip.

     Region resource - Dataproc region to use. Each Dataproc region constitutes
     an independent resource namespace constrained to deploying instances into
     Compute Engine zones inside the region. This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property dataproc/region with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property dataproc/region.

     --request-id=REQUEST_ID
        A unique ID that identifies the request. If the service receives two
        batch create requests with the same request_id, the second request is
        ignored and the operation that corresponds to the first batch created
        and stored in the backend is returned. Recommendation: Always set this
        value to a UUID. The value must contain only letters (a-z, A-Z),
        numbers (0-9), underscores (), and hyphens (-). The maximum length is
        40 characters.

     --resource-manager-tag=KEY=VALUE
        Resource Manager Tags to be associated with the compute resources
        created for the workload. Only one key-value pair can be specified per
        flag. Repeat the flag to specify multiple tags.

     --service-account=SERVICE_ACCOUNT
        The IAM service account to be used for a batch/session job.

     --staging-bucket=STAGING_BUCKET
        The Cloud Storage bucket to use to store job dependencies, config
        files, and job driver console output. If not specified, the default
        [staging bucket]
        (https://cloud.google.com/dataproc-serverless/docs/concepts/buckets) is
        used.

     --tags=[TAGS,...]
        Network tags for traffic control.

     --ttl=TTL
        The duration after the workload will be unconditionally terminated, for
        example, '20m' or '1h'. Run gcloud topic datetimes
        (https://cloud.google.com/sdk/gcloud/reference/topic/datetimes) for
        information on duration formats.

     --user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE
        Whether to use END_USER_CREDENTIALS or SERVICE_ACCOUNT to run the
        workload.

     --version=VERSION
        Optional runtime version. If not specified, a default version will be
        used.

     At most one of these can be specified:

       --network=NETWORK
          Network URI to connect network to.

       --subnet=SUBNET
          Subnetwork URI to connect network to. Subnet must have Private Google
          Access enabled.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta dataproc batches submit pyspark-notebook
```

### gcloud dataproc batches submit spark

Adapted (not in the official docs): in this help text, the `spark` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc batches submit spark - submit a Spark batch job

SYNOPSIS
    gcloud dataproc batches submit spark (--class=MAIN_CLASS | --jar=MAIN_JAR)
        [--archives=[ARCHIVE,...]] [--async] [--batch=BATCH]
        [--container-image=CONTAINER_IMAGE] [--deps-bucket=DEPS_BUCKET]
        [--files=[FILE,...]] [--history-server-cluster=HISTORY_SERVER_CLUSTER]
        [--jars=[JAR,...]] [--kms-key=KMS_KEY] [--labels=[KEY=VALUE,...]]
        [--metastore-service=METASTORE_SERVICE]
        [--properties=[PROPERTY=VALUE,...]] [--region=REGION]
        [--request-id=REQUEST_ID] [--resource-manager-tag=KEY=VALUE]
        [--service-account=SERVICE_ACCOUNT] [--staging-bucket=STAGING_BUCKET]
        [--tags=[TAGS,...]] [--ttl=TTL]
        [--user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE]
        [--version=VERSION] [--network=NETWORK | --subnet=SUBNET]
        [GCLOUD_WIDE_FLAG ...] [-- JOB_ARG ...]

DESCRIPTION
    Submit a Spark batch job.

EXAMPLES
    To submit a Spark job, run:

        $ gcloud dataproc batches submit spark --region=us-central1 \
            --jar=my_jar.jar --deps-bucket=gs://my-bucket --project=PROJECT_ID -- ARG1 ARG2

    To submit a Spark job that runs a specific class of a jar, run:

        $ gcloud dataproc batches submit spark --region=us-central1 \
            --class=org.my.main.Class --jars=my_jar1.jar,my_jar2.jar \
            --deps-bucket=gs://my-bucket --project=PROJECT_ID -- ARG1 ARG2

    To submit a Spark job that runs a jar installed on the cluster, run:

        $ gcloud dataproc batches submit spark --region=us-central1 \
            --class=org.apache.spark.examples.SparkPi \
            --deps-bucket=gs://my-bucket \
            --jars=file:///usr/lib/spark/examples/jars/spark-examples.jar \
            --project=PROJECT_ID -- 15

POSITIONAL ARGUMENTS
     [-- JOB_ARG ...]
        Arguments to pass to the driver.

        The '--' argument must be specified between gcloud specific args on the
        left and JOB_ARG on the right.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --class=MAIN_CLASS
          Class contains the main method of the job. The jar file that contains
          the class must be in the classpath or specified in jar_files.

       --jar=MAIN_JAR
          URI of the main jar file.

OPTIONAL FLAGS
     --archives=[ARCHIVE,...]
        Archives to be extracted into the working directory. Supported file
        types: .jar, .tar, .tar.gz, .tgz, and .zip.

     --async
        Return immediately without waiting for the operation in progress to
        complete.

     --batch=BATCH
        The ID of the batch job to submit. The ID must contain only lowercase
        letters (a-z), numbers (0-9) and hyphens (-). The length of the name
        must be between 4 and 63 characters. If this argument is not provided,
        a random generated UUID will be used.

     --container-image=CONTAINER_IMAGE
        Optional custom container image to use for the batch/session runtime
        environment. If not specified, a default container image will be used.
        The value should follow the container image naming format:
        {registry}/{repository}/{name}:{tag}, for example,
        gcr.io/my-project/my-image:1.2.3

     --deps-bucket=DEPS_BUCKET
        A Cloud Storage bucket to upload workload dependencies.

     --files=[FILE,...]
        Files to be placed in the working directory.

     --history-server-cluster=HISTORY_SERVER_CLUSTER
        Spark History Server configuration for the batch/session job. Resource
        name of an existing Dataproc cluster to act as a Spark History Server
        for the workload in the format:
        "projects/{project_id}/regions/{region}/clusters/{cluster_name}".

     --jars=[JAR,...]
        Comma-separated list of jar files to be provided to the classpaths.

     --kms-key=KMS_KEY
        Cloud KMS key to use for encryption.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --metastore-service=METASTORE_SERVICE
        Name of a Dataproc Metastore service to be used as an external
        metastore in the format:
        "projects/{project-id}/locations/{region}/services/{service-name}".

     --properties=[PROPERTY=VALUE,...]
        Specifies configuration properties for the workload. See Dataproc
        Serverless for Spark documentation
        (https://cloud.google.com/dataproc-serverless/docs/concepts/properties)
        for the list of supported properties.

     Region resource - Dataproc region to use. Each Dataproc region constitutes
     an independent resource namespace constrained to deploying instances into
     Compute Engine zones inside the region. This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property dataproc/region with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property dataproc/region.

     --request-id=REQUEST_ID
        A unique ID that identifies the request. If the service receives two
        batch create requests with the same request_id, the second request is
        ignored and the operation that corresponds to the first batch created
        and stored in the backend is returned. Recommendation: Always set this
        value to a UUID. The value must contain only letters (a-z, A-Z),
        numbers (0-9), underscores (), and hyphens (-). The maximum length is
        40 characters.

     --resource-manager-tag=KEY=VALUE
        Resource Manager Tags to be associated with the compute resources
        created for the workload. Only one key-value pair can be specified per
        flag. Repeat the flag to specify multiple tags.

     --service-account=SERVICE_ACCOUNT
        The IAM service account to be used for a batch/session job.

     --staging-bucket=STAGING_BUCKET
        The Cloud Storage bucket to use to store job dependencies, config
        files, and job driver console output. If not specified, the default
        [staging bucket]
        (https://cloud.google.com/dataproc-serverless/docs/concepts/buckets) is
        used.

     --tags=[TAGS,...]
        Network tags for traffic control.

     --ttl=TTL
        The duration after the workload will be unconditionally terminated, for
        example, '20m' or '1h'. Run gcloud topic datetimes
        (https://cloud.google.com/sdk/gcloud/reference/topic/datetimes) for
        information on duration formats.

     --user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE
        Whether to use END_USER_CREDENTIALS or SERVICE_ACCOUNT to run the
        workload.

     --version=VERSION
        Optional runtime version. If not specified, a default version will be
        used.

     At most one of these can be specified:

       --network=NETWORK
          Network URI to connect network to.

       --subnet=SUBNET
          Subnetwork URI to connect network to. Subnet must have Private Google
          Access enabled.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta dataproc batches submit spark
```

### gcloud dataproc batches submit spark-r

Adapted (not in the official docs): in this help text, the `spark-r` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc batches submit spark-r - submit a Spark R batch job

SYNOPSIS
    gcloud dataproc batches submit spark-r MAIN_R_FILE
        [--archives=[ARCHIVE,...]] [--async] [--batch=BATCH]
        [--container-image=CONTAINER_IMAGE] [--deps-bucket=DEPS_BUCKET]
        [--files=[FILE,...]] [--history-server-cluster=HISTORY_SERVER_CLUSTER]
        [--kms-key=KMS_KEY] [--labels=[KEY=VALUE,...]]
        [--metastore-service=METASTORE_SERVICE]
        [--properties=[PROPERTY=VALUE,...]] [--region=REGION]
        [--request-id=REQUEST_ID] [--resource-manager-tag=KEY=VALUE]
        [--service-account=SERVICE_ACCOUNT] [--staging-bucket=STAGING_BUCKET]
        [--tags=[TAGS,...]] [--ttl=TTL]
        [--user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE]
        [--version=VERSION] [--network=NETWORK | --subnet=SUBNET]
        [GCLOUD_WIDE_FLAG ...] [-- JOB_ARG ...]

DESCRIPTION
    Submit a Spark R batch job.

EXAMPLES
    To submit a Spark R batch job running "my-main-r.r" script and upload it to
    "gs://my-bucket", run:

        $ gcloud dataproc batches submit spark-r my-main-r.r \
            --deps-bucket=gs://my-bucket --region='us-central1' --project=PROJECT_ID -- ARG1 ARG2

POSITIONAL ARGUMENTS
     MAIN_R_FILE
        URI of the main R file to use as the driver. Must be a ``.R'' or ``.r''
        file.

     [-- JOB_ARG ...]
        Arguments to pass to the driver.

        The '--' argument must be specified between gcloud specific args on the
        left and JOB_ARG on the right.

FLAGS
     --archives=[ARCHIVE,...]
        Archives to be extracted into the working directory. Supported file
        types: .jar, .tar, .tar.gz, .tgz, and .zip.

     --async
        Return immediately without waiting for the operation in progress to
        complete.

     --batch=BATCH
        The ID of the batch job to submit. The ID must contain only lowercase
        letters (a-z), numbers (0-9) and hyphens (-). The length of the name
        must be between 4 and 63 characters. If this argument is not provided,
        a random generated UUID will be used.

     --container-image=CONTAINER_IMAGE
        Optional custom container image to use for the batch/session runtime
        environment. If not specified, a default container image will be used.
        The value should follow the container image naming format:
        {registry}/{repository}/{name}:{tag}, for example,
        gcr.io/my-project/my-image:1.2.3

     --deps-bucket=DEPS_BUCKET
        A Cloud Storage bucket to upload workload dependencies.

     --files=[FILE,...]
        Files to be placed in the working directory.

     --history-server-cluster=HISTORY_SERVER_CLUSTER
        Spark History Server configuration for the batch/session job. Resource
        name of an existing Dataproc cluster to act as a Spark History Server
        for the workload in the format:
        "projects/{project_id}/regions/{region}/clusters/{cluster_name}".

     --kms-key=KMS_KEY
        Cloud KMS key to use for encryption.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --metastore-service=METASTORE_SERVICE
        Name of a Dataproc Metastore service to be used as an external
        metastore in the format:
        "projects/{project-id}/locations/{region}/services/{service-name}".

     --properties=[PROPERTY=VALUE,...]
        Specifies configuration properties for the workload. See Dataproc
        Serverless for Spark documentation
        (https://cloud.google.com/dataproc-serverless/docs/concepts/properties)
        for the list of supported properties.

     Region resource - Dataproc region to use. Each Dataproc region constitutes
     an independent resource namespace constrained to deploying instances into
     Compute Engine zones inside the region. This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property dataproc/region with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property dataproc/region.

     --request-id=REQUEST_ID
        A unique ID that identifies the request. If the service receives two
        batch create requests with the same request_id, the second request is
        ignored and the operation that corresponds to the first batch created
        and stored in the backend is returned. Recommendation: Always set this
        value to a UUID. The value must contain only letters (a-z, A-Z),
        numbers (0-9), underscores (), and hyphens (-). The maximum length is
        40 characters.

     --resource-manager-tag=KEY=VALUE
        Resource Manager Tags to be associated with the compute resources
        created for the workload. Only one key-value pair can be specified per
        flag. Repeat the flag to specify multiple tags.

     --service-account=SERVICE_ACCOUNT
        The IAM service account to be used for a batch/session job.

     --staging-bucket=STAGING_BUCKET
        The Cloud Storage bucket to use to store job dependencies, config
        files, and job driver console output. If not specified, the default
        [staging bucket]
        (https://cloud.google.com/dataproc-serverless/docs/concepts/buckets) is
        used.

     --tags=[TAGS,...]
        Network tags for traffic control.

     --ttl=TTL
        The duration after the workload will be unconditionally terminated, for
        example, '20m' or '1h'. Run gcloud topic datetimes
        (https://cloud.google.com/sdk/gcloud/reference/topic/datetimes) for
        information on duration formats.

     --user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE
        Whether to use END_USER_CREDENTIALS or SERVICE_ACCOUNT to run the
        workload.

     --version=VERSION
        Optional runtime version. If not specified, a default version will be
        used.

     At most one of these can be specified:

       --network=NETWORK
          Network URI to connect network to.

       --subnet=SUBNET
          Subnetwork URI to connect network to. Subnet must have Private Google
          Access enabled.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta dataproc batches submit spark-r
```

### gcloud dataproc batches submit spark-sql

Adapted (not in the official docs): in this help text, the `spark-sql` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc batches submit spark-sql - submit a Spark SQL batch job

SYNOPSIS
    gcloud dataproc batches submit spark-sql SQL_SCRIPT [--async]
        [--batch=BATCH] [--container-image=CONTAINER_IMAGE]
        [--deps-bucket=DEPS_BUCKET]
        [--history-server-cluster=HISTORY_SERVER_CLUSTER] [--jars=[JAR,...]]
        [--kms-key=KMS_KEY] [--labels=[KEY=VALUE,...]]
        [--metastore-service=METASTORE_SERVICE]
        [--properties=[PROPERTY=VALUE,...]] [--region=REGION]
        [--request-id=REQUEST_ID] [--resource-manager-tag=KEY=VALUE]
        [--service-account=SERVICE_ACCOUNT] [--staging-bucket=STAGING_BUCKET]
        [--tags=[TAGS,...]] [--ttl=TTL]
        [--user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE]
        [--vars=[NAME=VALUE,...]] [--version=VERSION]
        [--network=NETWORK | --subnet=SUBNET] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Submit a Spark SQL batch job.

EXAMPLES
    To submit a Spark SQL job running "my-sql-script.sql" and upload it to
    "gs://my-bucket", run:

        $ gcloud dataproc batches submit spark-sql my-sql-script.sql \
            --deps-bucket=gs://my-bucket --region=us-central1 \
            --vars="NAME=VALUE,NAME2=VALUE2" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SQL_SCRIPT
        URI of the script that contains Spark SQL queries to execute.

FLAGS
     --async
        Return immediately without waiting for the operation in progress to
        complete.

     --batch=BATCH
        The ID of the batch job to submit. The ID must contain only lowercase
        letters (a-z), numbers (0-9) and hyphens (-). The length of the name
        must be between 4 and 63 characters. If this argument is not provided,
        a random generated UUID will be used.

     --container-image=CONTAINER_IMAGE
        Optional custom container image to use for the batch/session runtime
        environment. If not specified, a default container image will be used.
        The value should follow the container image naming format:
        {registry}/{repository}/{name}:{tag}, for example,
        gcr.io/my-project/my-image:1.2.3

     --deps-bucket=DEPS_BUCKET
        A Cloud Storage bucket to upload workload dependencies.

     --history-server-cluster=HISTORY_SERVER_CLUSTER
        Spark History Server configuration for the batch/session job. Resource
        name of an existing Dataproc cluster to act as a Spark History Server
        for the workload in the format:
        "projects/{project_id}/regions/{region}/clusters/{cluster_name}".

     --jars=[JAR,...]
        Comma-separated list of jar files to be provided to the classpaths.

     --kms-key=KMS_KEY
        Cloud KMS key to use for encryption.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --metastore-service=METASTORE_SERVICE
        Name of a Dataproc Metastore service to be used as an external
        metastore in the format:
        "projects/{project-id}/locations/{region}/services/{service-name}".

     --properties=[PROPERTY=VALUE,...]
        Specifies configuration properties for the workload. See Dataproc
        Serverless for Spark documentation
        (https://cloud.google.com/dataproc-serverless/docs/concepts/properties)
        for the list of supported properties.

     Region resource - Dataproc region to use. Each Dataproc region constitutes
     an independent resource namespace constrained to deploying instances into
     Compute Engine zones inside the region. This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property dataproc/region with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property dataproc/region.

     --request-id=REQUEST_ID
        A unique ID that identifies the request. If the service receives two
        batch create requests with the same request_id, the second request is
        ignored and the operation that corresponds to the first batch created
        and stored in the backend is returned. Recommendation: Always set this
        value to a UUID. The value must contain only letters (a-z, A-Z),
        numbers (0-9), underscores (), and hyphens (-). The maximum length is
        40 characters.

     --resource-manager-tag=KEY=VALUE
        Resource Manager Tags to be associated with the compute resources
        created for the workload. Only one key-value pair can be specified per
        flag. Repeat the flag to specify multiple tags.

     --service-account=SERVICE_ACCOUNT
        The IAM service account to be used for a batch/session job.

     --staging-bucket=STAGING_BUCKET
        The Cloud Storage bucket to use to store job dependencies, config
        files, and job driver console output. If not specified, the default
        [staging bucket]
        (https://cloud.google.com/dataproc-serverless/docs/concepts/buckets) is
        used.

     --tags=[TAGS,...]
        Network tags for traffic control.

     --ttl=TTL
        The duration after the workload will be unconditionally terminated, for
        example, '20m' or '1h'. Run gcloud topic datetimes
        (https://cloud.google.com/sdk/gcloud/reference/topic/datetimes) for
        information on duration formats.

     --user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE
        Whether to use END_USER_CREDENTIALS or SERVICE_ACCOUNT to run the
        workload.

     --vars=[NAME=VALUE,...]
        Mapping of query variable names to values (equivalent to the Spark SQL
        command: SET name="value";).

     --version=VERSION
        Optional runtime version. If not specified, a default version will be
        used.

     At most one of these can be specified:

       --network=NETWORK
          Network URI to connect network to.

       --subnet=SUBNET
          Subnetwork URI to connect network to. Subnet must have Private Google
          Access enabled.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta dataproc batches submit spark-sql
```

### gcloud beta dataproc batches submit pyspark

```text
NAME
    gcloud beta dataproc batches submit pyspark - submit a PySpark batch job

SYNOPSIS
    gcloud beta dataproc batches submit pyspark MAIN_PYTHON_FILE
        [--archives=[ARCHIVE,...]] [--async] [--batch=BATCH]
        [--container-image=CONTAINER_IMAGE] [--deps-bucket=DEPS_BUCKET]
        [--files=[FILE,...]] [--history-server-cluster=HISTORY_SERVER_CLUSTER]
        [--jars=[JAR,...]] [--kms-key=KMS_KEY] [--labels=[KEY=VALUE,...]]
        [--metastore-service=METASTORE_SERVICE]
        [--properties=[PROPERTY=VALUE,...]] [--py-files=[PY,...]]
        [--region=REGION] [--request-id=REQUEST_ID]
        [--resource-manager-tag=KEY=VALUE] [--service-account=SERVICE_ACCOUNT]
        [--staging-bucket=STAGING_BUCKET] [--tags=[TAGS,...]] [--ttl=TTL]
        [--user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE]
        [--version=VERSION] [--network=NETWORK | --subnet=SUBNET]
        [GCLOUD_WIDE_FLAG ...] [-- JOB_ARG ...]
```

### gcloud beta dataproc batches submit pyspark-notebook

```text
NAME
    gcloud beta dataproc batches submit pyspark-notebook - submit a PySpark
        notebook batch job

SYNOPSIS
    gcloud beta dataproc batches submit pyspark-notebook NOTEBOOK_FILE
        [--archives=[ARCHIVE,...]] [--async] [--batch=BATCH]
        [--container-image=CONTAINER_IMAGE] [--deps-bucket=DEPS_BUCKET]
        [--files=[FILE,...]] [--history-server-cluster=HISTORY_SERVER_CLUSTER]
        [--jars=[JAR,...]] [--kms-key=KMS_KEY] [--labels=[KEY=VALUE,...]]
        [--metastore-service=METASTORE_SERVICE] [--param=[PARAM=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--py-files=[PY,...]]
        [--region=REGION] [--request-id=REQUEST_ID]
        [--resource-manager-tag=KEY=VALUE] [--service-account=SERVICE_ACCOUNT]
        [--staging-bucket=STAGING_BUCKET] [--tags=[TAGS,...]] [--ttl=TTL]
        [--user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE]
        [--version=VERSION] [--network=NETWORK | --subnet=SUBNET]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataproc batches submit spark

```text
NAME
    gcloud beta dataproc batches submit spark - submit a Spark batch job

SYNOPSIS
    gcloud beta dataproc batches submit spark
        (--class=MAIN_CLASS | --jar=MAIN_JAR) [--archives=[ARCHIVE,...]]
        [--async] [--batch=BATCH] [--container-image=CONTAINER_IMAGE]
        [--deps-bucket=DEPS_BUCKET] [--files=[FILE,...]]
        [--history-server-cluster=HISTORY_SERVER_CLUSTER] [--jars=[JAR,...]]
        [--kms-key=KMS_KEY] [--labels=[KEY=VALUE,...]]
        [--metastore-service=METASTORE_SERVICE]
        [--properties=[PROPERTY=VALUE,...]] [--region=REGION]
        [--request-id=REQUEST_ID] [--resource-manager-tag=KEY=VALUE]
        [--service-account=SERVICE_ACCOUNT] [--staging-bucket=STAGING_BUCKET]
        [--tags=[TAGS,...]] [--ttl=TTL]
        [--user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE]
        [--version=VERSION] [--network=NETWORK | --subnet=SUBNET]
        [GCLOUD_WIDE_FLAG ...] [-- JOB_ARG ...]
```

### gcloud beta dataproc batches submit spark-r

```text
NAME
    gcloud beta dataproc batches submit spark-r - submit a Spark R batch job

SYNOPSIS
    gcloud beta dataproc batches submit spark-r MAIN_R_FILE
        [--archives=[ARCHIVE,...]] [--async] [--batch=BATCH]
        [--container-image=CONTAINER_IMAGE] [--deps-bucket=DEPS_BUCKET]
        [--files=[FILE,...]] [--history-server-cluster=HISTORY_SERVER_CLUSTER]
        [--kms-key=KMS_KEY] [--labels=[KEY=VALUE,...]]
        [--metastore-service=METASTORE_SERVICE]
        [--properties=[PROPERTY=VALUE,...]] [--region=REGION]
        [--request-id=REQUEST_ID] [--resource-manager-tag=KEY=VALUE]
        [--service-account=SERVICE_ACCOUNT] [--staging-bucket=STAGING_BUCKET]
        [--tags=[TAGS,...]] [--ttl=TTL]
        [--user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE]
        [--version=VERSION] [--network=NETWORK | --subnet=SUBNET]
        [GCLOUD_WIDE_FLAG ...] [-- JOB_ARG ...]
```

### gcloud beta dataproc batches submit spark-sql

```text
NAME
    gcloud beta dataproc batches submit spark-sql - submit a Spark SQL batch
        job

SYNOPSIS
    gcloud beta dataproc batches submit spark-sql SQL_SCRIPT [--async]
        [--batch=BATCH] [--container-image=CONTAINER_IMAGE]
        [--deps-bucket=DEPS_BUCKET]
        [--history-server-cluster=HISTORY_SERVER_CLUSTER] [--jars=[JAR,...]]
        [--kms-key=KMS_KEY] [--labels=[KEY=VALUE,...]]
        [--metastore-service=METASTORE_SERVICE]
        [--properties=[PROPERTY=VALUE,...]] [--region=REGION]
        [--request-id=REQUEST_ID] [--resource-manager-tag=KEY=VALUE]
        [--service-account=SERVICE_ACCOUNT] [--staging-bucket=STAGING_BUCKET]
        [--tags=[TAGS,...]] [--ttl=TTL]
        [--user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE]
        [--vars=[NAME=VALUE,...]] [--version=VERSION]
        [--network=NETWORK | --subnet=SUBNET] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataproc batches submit pyspark` | `MAIN_PYTHON_FILE` | POSITIONAL ARGUMENTS | URI of the main Python file to use as the Spark driver. |
| `gcloud dataproc batches submit pyspark` | `[-- JOB_ARG ...]` | POSITIONAL ARGUMENTS | Arguments to pass to the driver. |
| `gcloud dataproc batches submit pyspark` | `--archives=[ARCHIVE,...]` | FLAGS | Archives to be extracted into the working directory. |
| `gcloud dataproc batches submit pyspark` | `--async` | FLAGS | Return immediately without waiting for the operation in progress to complete. |
| `gcloud dataproc batches submit pyspark` | `--batch=BATCH` | FLAGS | The ID of the batch job to submit. |
| `gcloud dataproc batches submit pyspark` | `--container-image=CONTAINER_IMAGE` | FLAGS | Optional custom container image to use for the batch/session runtime environment. |
| `gcloud dataproc batches submit pyspark` | `--deps-bucket=DEPS_BUCKET` | FLAGS | A Cloud Storage bucket to upload workload dependencies. |
| `gcloud dataproc batches submit pyspark` | `--files=[FILE,...]` | FLAGS | Files to be placed in the working directory. |
| `gcloud dataproc batches submit pyspark` | `--history-server-cluster=HISTORY_SERVER_CLUSTER` | FLAGS | Spark History Server configuration for the batch/session job. |
| `gcloud dataproc batches submit pyspark` | `--jars=[JAR,...]` | FLAGS | Comma-separated list of jar files to be provided to the classpaths. |
| `gcloud dataproc batches submit pyspark` | `--kms-key=KMS_KEY` | FLAGS | Cloud KMS key to use for encryption. |
| `gcloud dataproc batches submit pyspark` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc batches submit pyspark` | `--metastore-service=METASTORE_SERVICE` | FLAGS | Name of a Dataproc Metastore service to be used as an external metastore in the format: "projects/{project-id}/locations/{region}/services/{service-name}". |
| `gcloud dataproc batches submit pyspark` | `--properties=[PROPERTY=VALUE,...]` | FLAGS | Specifies configuration properties for the workload. |
| `gcloud dataproc batches submit pyspark` | `--py-files=[PY,...]` | FLAGS | Comma-separated list of Python scripts to be passed to the PySpark framework. |
| `gcloud dataproc batches submit pyspark` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud dataproc batches submit pyspark` | `--request-id=REQUEST_ID` | FLAGS | A unique ID that identifies the request. |
| `gcloud dataproc batches submit pyspark` | `--resource-manager-tag=KEY=VALUE` | FLAGS | Resource Manager Tags to be associated with the compute resources created for the workload. |
| `gcloud dataproc batches submit pyspark` | `--service-account=SERVICE_ACCOUNT` | FLAGS | The IAM service account to be used for a batch/session job. |
| `gcloud dataproc batches submit pyspark` | `--staging-bucket=STAGING_BUCKET` | FLAGS | The Cloud Storage bucket to use to store job dependencies, config files, and job driver console output. |
| `gcloud dataproc batches submit pyspark` | `--tags=[TAGS,...]` | FLAGS | Network tags for traffic control. |
| `gcloud dataproc batches submit pyspark` | `--ttl=TTL` | FLAGS | The duration after the workload will be unconditionally terminated, for example, '20m' or '1h'. |
| `gcloud dataproc batches submit pyspark` | `--user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE` | FLAGS | Whether to use END\_USER\_CREDENTIALS or SERVICE\_ACCOUNT to run the workload. |
| `gcloud dataproc batches submit pyspark` | `--version=VERSION` | FLAGS | Optional runtime version. |
| `gcloud dataproc batches submit pyspark` | `--network=NETWORK` | FLAGS | Network URI to connect network to. |
| `gcloud dataproc batches submit pyspark` | `--subnet=SUBNET` | FLAGS | Subnetwork URI to connect network to. |
| `gcloud dataproc batches submit pyspark-notebook` | `NOTEBOOK_FILE` | POSITIONAL ARGUMENTS | The HCFS URI of the notebook file to execute. |
| `gcloud dataproc batches submit pyspark-notebook` | `--archives=[ARCHIVE,...]` | FLAGS | Archives to be extracted into the working directory. |
| `gcloud dataproc batches submit pyspark-notebook` | `--async` | FLAGS | Return immediately without waiting for the operation in progress to complete. |
| `gcloud dataproc batches submit pyspark-notebook` | `--batch=BATCH` | FLAGS | The ID of the batch job to submit. |
| `gcloud dataproc batches submit pyspark-notebook` | `--container-image=CONTAINER_IMAGE` | FLAGS | Optional custom container image to use for the batch/session runtime environment. |
| `gcloud dataproc batches submit pyspark-notebook` | `--deps-bucket=DEPS_BUCKET` | FLAGS | A Cloud Storage bucket to upload workload dependencies. |
| `gcloud dataproc batches submit pyspark-notebook` | `--files=[FILE,...]` | FLAGS | Files to be placed in the working directory. |
| `gcloud dataproc batches submit pyspark-notebook` | `--history-server-cluster=HISTORY_SERVER_CLUSTER` | FLAGS | Spark History Server configuration for the batch/session job. |
| `gcloud dataproc batches submit pyspark-notebook` | `--jars=[JAR,...]` | FLAGS | Comma-separated list of jar files to be provided to the classpaths. |
| `gcloud dataproc batches submit pyspark-notebook` | `--kms-key=KMS_KEY` | FLAGS | Cloud KMS key to use for encryption. |
| `gcloud dataproc batches submit pyspark-notebook` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc batches submit pyspark-notebook` | `--metastore-service=METASTORE_SERVICE` | FLAGS | Name of a Dataproc Metastore service to be used as an external metastore in the format: "projects/{project-id}/locations/{region}/services/{service-name}". |
| `gcloud dataproc batches submit pyspark-notebook` | `--param=[PARAM=VALUE,...]` | FLAGS | Parameters to pass to the notebook for parameterization (papermill). |
| `gcloud dataproc batches submit pyspark-notebook` | `--properties=[PROPERTY=VALUE,...]` | FLAGS | Specifies configuration properties for the workload. |
| `gcloud dataproc batches submit pyspark-notebook` | `--py-files=[PY,...]` | FLAGS | Comma-separated list of Python scripts to be passed to the PySpark framework. |
| `gcloud dataproc batches submit pyspark-notebook` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud dataproc batches submit pyspark-notebook` | `--request-id=REQUEST_ID` | FLAGS | A unique ID that identifies the request. |
| `gcloud dataproc batches submit pyspark-notebook` | `--resource-manager-tag=KEY=VALUE` | FLAGS | Resource Manager Tags to be associated with the compute resources created for the workload. |
| `gcloud dataproc batches submit pyspark-notebook` | `--service-account=SERVICE_ACCOUNT` | FLAGS | The IAM service account to be used for a batch/session job. |
| `gcloud dataproc batches submit pyspark-notebook` | `--staging-bucket=STAGING_BUCKET` | FLAGS | The Cloud Storage bucket to use to store job dependencies, config files, and job driver console output. |
| `gcloud dataproc batches submit pyspark-notebook` | `--tags=[TAGS,...]` | FLAGS | Network tags for traffic control. |
| `gcloud dataproc batches submit pyspark-notebook` | `--ttl=TTL` | FLAGS | The duration after the workload will be unconditionally terminated, for example, '20m' or '1h'. |
| `gcloud dataproc batches submit pyspark-notebook` | `--user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE` | FLAGS | Whether to use END\_USER\_CREDENTIALS or SERVICE\_ACCOUNT to run the workload. |
| `gcloud dataproc batches submit pyspark-notebook` | `--version=VERSION` | FLAGS | Optional runtime version. |
| `gcloud dataproc batches submit pyspark-notebook` | `--network=NETWORK` | FLAGS | Network URI to connect network to. |
| `gcloud dataproc batches submit pyspark-notebook` | `--subnet=SUBNET` | FLAGS | Subnetwork URI to connect network to. |
| `gcloud dataproc batches submit spark` | `[-- JOB_ARG ...]` | POSITIONAL ARGUMENTS | Arguments to pass to the driver. |
| `gcloud dataproc batches submit spark` | `--class=MAIN_CLASS` | REQUIRED FLAGS | Class contains the main method of the job. |
| `gcloud dataproc batches submit spark` | `--jar=MAIN_JAR` | REQUIRED FLAGS | URI of the main jar file. |
| `gcloud dataproc batches submit spark` | `--archives=[ARCHIVE,...]` | OPTIONAL FLAGS | Archives to be extracted into the working directory. |
| `gcloud dataproc batches submit spark` | `--async` | OPTIONAL FLAGS | Return immediately without waiting for the operation in progress to complete. |
| `gcloud dataproc batches submit spark` | `--batch=BATCH` | OPTIONAL FLAGS | The ID of the batch job to submit. |
| `gcloud dataproc batches submit spark` | `--container-image=CONTAINER_IMAGE` | OPTIONAL FLAGS | Optional custom container image to use for the batch/session runtime environment. |
| `gcloud dataproc batches submit spark` | `--deps-bucket=DEPS_BUCKET` | OPTIONAL FLAGS | A Cloud Storage bucket to upload workload dependencies. |
| `gcloud dataproc batches submit spark` | `--files=[FILE,...]` | OPTIONAL FLAGS | Files to be placed in the working directory. |
| `gcloud dataproc batches submit spark` | `--history-server-cluster=HISTORY_SERVER_CLUSTER` | OPTIONAL FLAGS | Spark History Server configuration for the batch/session job. |
| `gcloud dataproc batches submit spark` | `--jars=[JAR,...]` | OPTIONAL FLAGS | Comma-separated list of jar files to be provided to the classpaths. |
| `gcloud dataproc batches submit spark` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | Cloud KMS key to use for encryption. |
| `gcloud dataproc batches submit spark` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc batches submit spark` | `--metastore-service=METASTORE_SERVICE` | OPTIONAL FLAGS | Name of a Dataproc Metastore service to be used as an external metastore in the format: "projects/{project-id}/locations/{region}/services/{service-name}". |
| `gcloud dataproc batches submit spark` | `--properties=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | Specifies configuration properties for the workload. |
| `gcloud dataproc batches submit spark` | `--region=REGION` | OPTIONAL FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud dataproc batches submit spark` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | A unique ID that identifies the request. |
| `gcloud dataproc batches submit spark` | `--resource-manager-tag=KEY=VALUE` | OPTIONAL FLAGS | Resource Manager Tags to be associated with the compute resources created for the workload. |
| `gcloud dataproc batches submit spark` | `--service-account=SERVICE_ACCOUNT` | OPTIONAL FLAGS | The IAM service account to be used for a batch/session job. |
| `gcloud dataproc batches submit spark` | `--staging-bucket=STAGING_BUCKET` | OPTIONAL FLAGS | The Cloud Storage bucket to use to store job dependencies, config files, and job driver console output. |
| `gcloud dataproc batches submit spark` | `--tags=[TAGS,...]` | OPTIONAL FLAGS | Network tags for traffic control. |
| `gcloud dataproc batches submit spark` | `--ttl=TTL` | OPTIONAL FLAGS | The duration after the workload will be unconditionally terminated, for example, '20m' or '1h'. |
| `gcloud dataproc batches submit spark` | `--user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE` | OPTIONAL FLAGS | Whether to use END\_USER\_CREDENTIALS or SERVICE\_ACCOUNT to run the workload. |
| `gcloud dataproc batches submit spark` | `--version=VERSION` | OPTIONAL FLAGS | Optional runtime version. |
| `gcloud dataproc batches submit spark` | `--network=NETWORK` | OPTIONAL FLAGS | Network URI to connect network to. |
| `gcloud dataproc batches submit spark` | `--subnet=SUBNET` | OPTIONAL FLAGS | Subnetwork URI to connect network to. |
| `gcloud dataproc batches submit spark-r` | `MAIN_R_FILE` | POSITIONAL ARGUMENTS | URI of the main R file to use as the driver. |
| `gcloud dataproc batches submit spark-r` | `[-- JOB_ARG ...]` | POSITIONAL ARGUMENTS | Arguments to pass to the driver. |
| `gcloud dataproc batches submit spark-r` | `--archives=[ARCHIVE,...]` | FLAGS | Archives to be extracted into the working directory. |
| `gcloud dataproc batches submit spark-r` | `--async` | FLAGS | Return immediately without waiting for the operation in progress to complete. |
| `gcloud dataproc batches submit spark-r` | `--batch=BATCH` | FLAGS | The ID of the batch job to submit. |
| `gcloud dataproc batches submit spark-r` | `--container-image=CONTAINER_IMAGE` | FLAGS | Optional custom container image to use for the batch/session runtime environment. |
| `gcloud dataproc batches submit spark-r` | `--deps-bucket=DEPS_BUCKET` | FLAGS | A Cloud Storage bucket to upload workload dependencies. |
| `gcloud dataproc batches submit spark-r` | `--files=[FILE,...]` | FLAGS | Files to be placed in the working directory. |
| `gcloud dataproc batches submit spark-r` | `--history-server-cluster=HISTORY_SERVER_CLUSTER` | FLAGS | Spark History Server configuration for the batch/session job. |
| `gcloud dataproc batches submit spark-r` | `--kms-key=KMS_KEY` | FLAGS | Cloud KMS key to use for encryption. |
| `gcloud dataproc batches submit spark-r` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc batches submit spark-r` | `--metastore-service=METASTORE_SERVICE` | FLAGS | Name of a Dataproc Metastore service to be used as an external metastore in the format: "projects/{project-id}/locations/{region}/services/{service-name}". |
| `gcloud dataproc batches submit spark-r` | `--properties=[PROPERTY=VALUE,...]` | FLAGS | Specifies configuration properties for the workload. |
| `gcloud dataproc batches submit spark-r` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud dataproc batches submit spark-r` | `--request-id=REQUEST_ID` | FLAGS | A unique ID that identifies the request. |
| `gcloud dataproc batches submit spark-r` | `--resource-manager-tag=KEY=VALUE` | FLAGS | Resource Manager Tags to be associated with the compute resources created for the workload. |
| `gcloud dataproc batches submit spark-r` | `--service-account=SERVICE_ACCOUNT` | FLAGS | The IAM service account to be used for a batch/session job. |
| `gcloud dataproc batches submit spark-r` | `--staging-bucket=STAGING_BUCKET` | FLAGS | The Cloud Storage bucket to use to store job dependencies, config files, and job driver console output. |
| `gcloud dataproc batches submit spark-r` | `--tags=[TAGS,...]` | FLAGS | Network tags for traffic control. |
| `gcloud dataproc batches submit spark-r` | `--ttl=TTL` | FLAGS | The duration after the workload will be unconditionally terminated, for example, '20m' or '1h'. |
| `gcloud dataproc batches submit spark-r` | `--user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE` | FLAGS | Whether to use END\_USER\_CREDENTIALS or SERVICE\_ACCOUNT to run the workload. |
| `gcloud dataproc batches submit spark-r` | `--version=VERSION` | FLAGS | Optional runtime version. |
| `gcloud dataproc batches submit spark-r` | `--network=NETWORK` | FLAGS | Network URI to connect network to. |
| `gcloud dataproc batches submit spark-r` | `--subnet=SUBNET` | FLAGS | Subnetwork URI to connect network to. |
| `gcloud dataproc batches submit spark-sql` | `SQL_SCRIPT` | POSITIONAL ARGUMENTS | URI of the script that contains Spark SQL queries to execute. |
| `gcloud dataproc batches submit spark-sql` | `--async` | FLAGS | Return immediately without waiting for the operation in progress to complete. |
| `gcloud dataproc batches submit spark-sql` | `--batch=BATCH` | FLAGS | The ID of the batch job to submit. |
| `gcloud dataproc batches submit spark-sql` | `--container-image=CONTAINER_IMAGE` | FLAGS | Optional custom container image to use for the batch/session runtime environment. |
| `gcloud dataproc batches submit spark-sql` | `--deps-bucket=DEPS_BUCKET` | FLAGS | A Cloud Storage bucket to upload workload dependencies. |
| `gcloud dataproc batches submit spark-sql` | `--history-server-cluster=HISTORY_SERVER_CLUSTER` | FLAGS | Spark History Server configuration for the batch/session job. |
| `gcloud dataproc batches submit spark-sql` | `--jars=[JAR,...]` | FLAGS | Comma-separated list of jar files to be provided to the classpaths. |
| `gcloud dataproc batches submit spark-sql` | `--kms-key=KMS_KEY` | FLAGS | Cloud KMS key to use for encryption. |
| `gcloud dataproc batches submit spark-sql` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataproc batches submit spark-sql` | `--metastore-service=METASTORE_SERVICE` | FLAGS | Name of a Dataproc Metastore service to be used as an external metastore in the format: "projects/{project-id}/locations/{region}/services/{service-name}". |
| `gcloud dataproc batches submit spark-sql` | `--properties=[PROPERTY=VALUE,...]` | FLAGS | Specifies configuration properties for the workload. |
| `gcloud dataproc batches submit spark-sql` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud dataproc batches submit spark-sql` | `--request-id=REQUEST_ID` | FLAGS | A unique ID that identifies the request. |
| `gcloud dataproc batches submit spark-sql` | `--resource-manager-tag=KEY=VALUE` | FLAGS | Resource Manager Tags to be associated with the compute resources created for the workload. |
| `gcloud dataproc batches submit spark-sql` | `--service-account=SERVICE_ACCOUNT` | FLAGS | The IAM service account to be used for a batch/session job. |
| `gcloud dataproc batches submit spark-sql` | `--staging-bucket=STAGING_BUCKET` | FLAGS | The Cloud Storage bucket to use to store job dependencies, config files, and job driver console output. |
| `gcloud dataproc batches submit spark-sql` | `--tags=[TAGS,...]` | FLAGS | Network tags for traffic control. |
| `gcloud dataproc batches submit spark-sql` | `--ttl=TTL` | FLAGS | The duration after the workload will be unconditionally terminated, for example, '20m' or '1h'. |
| `gcloud dataproc batches submit spark-sql` | `--user-workload-authentication-type=USER_WORKLOAD_AUTHENTICATION_TYPE` | FLAGS | Whether to use END\_USER\_CREDENTIALS or SERVICE\_ACCOUNT to run the workload. |
| `gcloud dataproc batches submit spark-sql` | `--vars=[NAME=VALUE,...]` | FLAGS | Mapping of query variable names to values (equivalent to the Spark SQL command: SET name="value";). |
| `gcloud dataproc batches submit spark-sql` | `--version=VERSION` | FLAGS | Optional runtime version. |
| `gcloud dataproc batches submit spark-sql` | `--network=NETWORK` | FLAGS | Network URI to connect network to. |
| `gcloud dataproc batches submit spark-sql` | `--subnet=SUBNET` | FLAGS | Subnetwork URI to connect network to. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `pyspark` / `pyspark-notebook` / `spark` / `spark-r` / `spark-sql` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: the help puts the `gcloud dataproc batches submit pyspark-notebook` example on the same line as the sentence before it ("... run:        $ gcloud dataproc batches submit pyspark-notebook ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/batches/submit (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
