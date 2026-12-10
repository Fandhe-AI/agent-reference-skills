---
source: https://docs.cloud.google.com/sdk/gcloud/reference/infra-manager/deployments
---

# gcloud infra-manager deployments

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud infra-manager deployments apply

Adapted (not in the official docs): in this help text, the example writes the deployment name (`my-deployment` in `gcloud help`) with a placeholder (`DEPLOYMENT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud infra-manager deployments apply - create or update a deployment

SYNOPSIS
    gcloud infra-manager deployments apply (DEPLOYMENT : --location=LOCATION)
        [--annotations=[KEY=VALUE,...]]
        [--artifacts-gcs-bucket=ARTIFACTS_GCS_BUCKET] [--async]
        [--import-existing-resources] [--labels=[KEY=VALUE,...]]
        [--quota-validation=QUOTA_VALIDATION]
        [--service-account=SERVICE_ACCOUNT]
        [--tf-version-constraint=TF_VERSION_CONSTRAINT]
        [--worker-pool=WORKER_POOL]
        [--gcs-source=GCS_SOURCE | --git-source-directory=GIT_SOURCE_DIRECTORY
          --git-source-ref=GIT_SOURCE_REF --git-source-repo=GIT_SOURCE_REPO
          | --ignore-file=IGNORE_FILE
          --local-source=LOCAL_SOURCE --input-values=[KEY=VALUE,...]
          | --inputs-file=INPUTS_FILE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command updates a deployment when it already exists, otherwise the
    deployment will be created.

EXAMPLES
    Create a deployment named DEPLOYMENT_ID from a storage my-bucket:

        $ gcloud infra-manager deployments apply \
            projects/p1/locations/us-central1/deployments/DEPLOYMENT_ID \
            --gcs-source="gs://my-bucket" \
            --input-values="project=p1,region=us-central1"

    Create a deployment named DEPLOYMENT_ID from git repo
    "https://github.com/examples/repository.git", "staging/compute" folder,
    "mainline" branch:

        $ gcloud infra-manager deployments apply \
            projects/p1/locations/us-central1/deployments/DEPLOYMENT_ID \
            --git-source-repo="https://github.com/examples/repository.git" \
            --git-source-directory="staging/compute" \
            --git-source-ref="mainline"

    Update a deployment's labels:

        $ gcloud infra-manager deployments apply \
            projects/p1/locations/us-central1/deployments/DEPLOYMENT_ID \
            --git-source-repo="https://github.com/examples/repository.git" \
            --git-source-directory="staging/compute" \
            --git-source-ref="mainline" --labels="env=prod,team=finance"

POSITIONAL ARGUMENTS
     Deployment resource - the deployment to create or update. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument DEPLOYMENT on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DEPLOYMENT
          ID of the deployment or fully qualified identifier for the
          deployment.

          To set the deployment attribute:
          + provide the argument DEPLOYMENT on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Cloud location for the deployment.

          To set the location attribute:
          + provide the argument DEPLOYMENT on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property infra-manager/location.

FLAGS
     --annotations=[KEY=VALUE,...]
        Annotations to apply to the deployment. Existing values are
        overwritten. To retain the existing annotations on a deployment, do not
        specify this flag.

        Examples:

        Update annotations for an existing deployment:

            $ gcloud infra-manager deployments apply \
                projects/p1/locations/us-central1/deployments/my-deployment \
                --gcs-source="gs://my-bucket" \
                --annotations="env=prod,team=finance"

        Clear annotations for an existing deployment:

            $ gcloud infra-manager deployments apply \
                projects/p1/locations/us-central1/deployments/my-deployment \
                --gcs-source="gs://my-bucket" --annotations=""

        Add an annotation to an existing deployment:

            First, fetch the current annotations using the `describe` command, then follow the
            preceding example for updating annotations.

     --artifacts-gcs-bucket=ARTIFACTS_GCS_BUCKET
        user-defined location of Cloud Build logs, artifacts, and Terraform
        state files in Google Cloud Storage. Format: gs://{bucket}/{folder} A
        default bucket will be bootstrapped if the field is not set or empty

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --import-existing-resources
        By default, Infrastructure Manager will return a failure when Terraform
        encounters a 409 code (resource conflict error) during actuation. If
        this flag is set to true, Infrastructure Manager will instead attempt
        to automatically import the resource into the Terraform state (for
        supported resource types) and continue actuation.

     --labels=[KEY=VALUE,...]
        Labels to apply to the deployment. Existing values are overwritten. To
        retain the existing labels on a deployment, do not specify this flag.

        Examples:

        Update labels for an existing deployment:

            $ gcloud infra-manager deployments apply \
                projects/p1/locations/us-central1/deployments/my-deployment \
                --gcs-source="gs://my-bucket" --labels="env=prod,team=finance"

        Clear labels for an existing deployment:

            $ gcloud infra-manager deployments apply \
                projects/p1/locations/us-central1/deployments/my-deployment \
                --gcs-source="gs://my-bucket" --labels=""

        Add a label to an existing deployment:

            First, fetch the current labels using the `describe` command, then follow the
            preceding example for updating labels.

     --quota-validation=QUOTA_VALIDATION
        Input to control quota checks for resources in terraform configuration
        files. There are limited resources on which quota validation applies.
        Supported values are QUOTA_VALIDATION_UNSPECIFIED, ENABLED, ENFORCED

     --service-account=SERVICE_ACCOUNT
        User-specified Service Account (SA) to be used as credential to manage
        resources. Format:
        projects/{projectID}/serviceAccounts/{serviceAccount}

     --tf-version-constraint=TF_VERSION_CONSTRAINT
        User-specified Terraform version constraint, for example "=1.3.10".

     --worker-pool=WORKER_POOL
        User-specified Worker Pool resource in which the Cloud Build job will
        execute. Format:
        projects/{project}/locations/{location}/workerPools/{workerPoolId}

     At most one of these can be specified:

       --gcs-source=GCS_SOURCE
          URI of an object in Google Cloud Storage. e.g. gs://{bucket}/{object}

          Examples:

          Create a deployment from a storage my-bucket:

              $ gcloud infra-manager deployments apply \
                  projects/p1/location/us-central1/deployments/my-deployment \
                  --gcs-source="gs://my-bucket"

       Or at least one of these can be specified:

         --git-source-directory=GIT_SOURCE_DIRECTORY
            Subdirectory inside the repository. Example: 'staging/my-package'

            Use in conjunction with --git-source-repo and --git-source-ref

            Examples:

            Create a deployment from the
            "https://github.com/examples/repository.git" repo,
            "staging/compute" folder, "mainline" branch:

                $ gcloud infra-manager deployments apply \
                    projects/p1/location/us-central1/deployments/my-deployment \
                    --git-source-repo="https://github.com/examples/repository.git"
                  --git-source-directory="staging/compute" --git-source-ref="mainline"

         --git-source-ref=GIT_SOURCE_REF
            Subdirectory inside the repository. Example: 'staging/my-package'

            Use in conjunction with --git-source-repo and
            --git-source-directory

            Examples:

            Create a deployment from the
            "https://github.com/examples/repository.git" repo,
            "staging/compute" folder, "mainline" branch:

                $ gcloud infra-manager deployments apply \
                    projects/p1/location/us-central1/deployments/my-deployment \
                    --git-source-repo="https://github.com/examples/repository.git"
                  --git-source-directory="staging/compute" --git-source-ref="mainline"

         --git-source-repo=GIT_SOURCE_REPO
            Repository URL. Example:
            'https://github.com/examples/repository.git'

            Use in conjunction with --git-source-directory and --git-source_ref

            Examples:

            Create a deployment from the
            "https://github.com/examples/repository.git" repo,
            "staging/compute" folder, "mainline" branch:

                $ gcloud infra-manager deployments apply \
                    projects/p1/location/us-central1/deployments/my-deployment \
                    --git-source-repo="https://github.com/examples/repository.git"
                  --git-source-directory="staging/compute" --git-source-ref="mainline"

       Or at least one of these can be specified:

         --ignore-file=IGNORE_FILE
            Override the .gcloudignore file and use the specified file instead.
            See gcloud topic gcloudignore for more information.

         --local-source=LOCAL_SOURCE
            Local storage path where config files are stored. When using this
            option, Terraform config file references outside this storage path
            is not supported. e.g. ./path/to/blueprint

            Examples:

            Create a deployment from a local storage path ./path/to/blueprint:

                $ gcloud infra-manager deployments apply \
                    projects/p1/location/us-central1/deployments/my-deployment \
                    --local-source="./path/to/blueprint"

     At most one of these can be specified:

       --input-values=[KEY=VALUE,...]
          Input variable values for the Terraform blueprint. It only accepts
          (key, value) pairs where value is a scalar value.

          Examples:

          Pass input values on command line:

              $ gcloud infra-manager deployments apply \
                  projects/p1/location/us-central1/deployments/my-deployment \
                  --gcs-source="gs://my-bucket" \
                  --input-values=projects=p1,region=r

       --inputs-file=INPUTS_FILE
          A .tfvars file containing terraform variable values. --inputs-file
          flag is supported for python version 3.6 and above.

          Examples:

          Pass input values on the command line:

              $ gcloud infra-manager deployments apply \
                  projects/p1/location/us-central1/deployments/my-deployment \
                  --gcs-source="gs://my-bucket" \
                  --inputs-file=path-to-tfvar-file.tfvar

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

Adapted (not in the official docs): runnable form of the example(s) above: the commands are rewritten so that they run as described (see Notes) and the corrections listed in Notes are applied.

```bash
gcloud infra-manager deployments apply projects/p1/locations/us-central1/deployments/DEPLOYMENT_ID \
    --gcs-source="gs://my-bucket"

gcloud infra-manager deployments apply projects/p1/locations/us-central1/deployments/DEPLOYMENT_ID \
    --git-source-repo="https://github.com/examples/repository.git" \
    --git-source-directory="staging/compute" \
    --git-source-ref="mainline"

gcloud infra-manager deployments apply projects/p1/locations/us-central1/deployments/DEPLOYMENT_ID \
    --local-source="./path/to/blueprint"

gcloud infra-manager deployments apply projects/p1/locations/us-central1/deployments/DEPLOYMENT_ID \
    --gcs-source="gs://my-bucket" \
    --input-values=projects=p1,region=r

gcloud infra-manager deployments apply projects/p1/locations/us-central1/deployments/DEPLOYMENT_ID \
    --gcs-source="gs://my-bucket" \
    --inputs-file=path-to-tfvar-file.tfvar
```

### gcloud infra-manager deployments delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud infra-manager deployments delete - delete deployments

SYNOPSIS
    gcloud infra-manager deployments delete (DEPLOYMENT : --location=LOCATION)
        [--async] [--delete-policy=DELETE_POLICY] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a deployment

EXAMPLES
    To delete the deployment example-deployment at location us-central1, run:

        $ gcloud infra-manager deployments delete \
            projects/PROJECT_ID/locations/us-central1/deployments/example-deployment

POSITIONAL ARGUMENTS
     Deployment resource - deployments TBD The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument deployment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DEPLOYMENT
          ID of the deployment or fully qualified identifier for the
          deployment.

          To set the deployment attribute:
          + provide the argument deployment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          locations TBD

          To set the location attribute:
          + provide the argument deployment on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property infra-manager/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --delete-policy=DELETE_POLICY
        Policy on how resources actuated by the deployment should be deleted.
        The accepted values are DELETE, ABANDON. DELETE = Delete resources
        actuated by the deployment. ABANDON = Abandon resources and only delete
        deployment metadata. DELETE_POLICY must be one of: abandon, delete,
        delete-policy-unspecified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the config/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/infrastructure-manager/docs
```

### gcloud infra-manager deployments describe

```text
NAME
    gcloud infra-manager deployments describe - describe deployments

SYNOPSIS
    gcloud infra-manager deployments describe
        (DEPLOYMENT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a deployment

EXAMPLES
    To describe a deployment example-deployment in project p1 at location
    us-central1, run:

        $ gcloud infra-manager deployments describe \
            projects/p1/locations/us-central1/deployments/example-deployment

POSITIONAL ARGUMENTS
     Deployment resource - The deployment to describe The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument deployment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DEPLOYMENT
          ID of the deployment or fully qualified identifier for the
          deployment.

          To set the deployment attribute:
          + provide the argument deployment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          locations TBD

          To set the location attribute:
          + provide the argument deployment on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property infra-manager/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the config/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/infrastructure-manager/docs
```

### gcloud infra-manager deployments export-lock

Adapted (not in the official docs): in this help text, the example writes the deployment name (`my-deployment` in `gcloud help`) with a placeholder (`DEPLOYMENT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud infra-manager deployments export-lock - exports lock info of a
        deployment

SYNOPSIS
    gcloud infra-manager deployments export-lock
        (DEPLOYMENT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command exports lock info of a deployment.

EXAMPLES
    Export lock info for deployment
    projects/p1/locations/us-central1/deployments/DEPLOYMENT_ID:

        $ gcloud infra-manager deployments export-lock \
            projects/p1/locations/us-central1/deployments/DEPLOYMENT_ID

POSITIONAL ARGUMENTS
     Deployment resource - the deployment to be used as parent. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument DEPLOYMENT on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DEPLOYMENT
          ID of the deployment or fully qualified identifier for the
          deployment.

          To set the deployment attribute:
          + provide the argument DEPLOYMENT on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Cloud location for the deployment.

          To set the location attribute:
          + provide the argument DEPLOYMENT on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property infra-manager/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud infra-manager deployments export-statefile

Adapted (not in the official docs): in this help text, the example writes the deployment name (`my-deployment` in `gcloud help`) with a placeholder (`DEPLOYMENT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud infra-manager deployments export-statefile - export a terraform
        state file

SYNOPSIS
    gcloud infra-manager deployments export-statefile
        (DEPLOYMENT : --location=LOCATION) [--draft] [--file=FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command generates a signed url to download a terraform state file.

EXAMPLES
    Export state file for DEPLOYMENT_ID:

        $ gcloud infra-manager deployments export-statefile \
            projects/p1/locations/us-central1/deployments/DEPLOYMENT_ID

POSITIONAL ARGUMENTS
     Deployment resource - the deployment to be used as parent. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument DEPLOYMENT on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DEPLOYMENT
          ID of the deployment or fully qualified identifier for the
          deployment.

          To set the deployment attribute:
          + provide the argument DEPLOYMENT on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Cloud location for the deployment.

          To set the location attribute:
          + provide the argument DEPLOYMENT on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property infra-manager/location.

FLAGS
     --draft
        If this flag is set to true, the exported deployment state file will be
        the draft state

     --file=FILE
        File name for statefile. It is optional and it specifies the filename
        or complete path for the downloaded statefile. If only a file path is
        provided, the statefile will be downloaded as "statefile" within that
        directory. If a filename is included, the statefile will be downloaded
        with that name.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud infra-manager deployments import-statefile

Adapted (not in the official docs): in this help text, the example writes the deployment name (`my-deployment` in `gcloud help`) with a placeholder (`DEPLOYMENT_ID`) and the lock ID (`LOCK_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud infra-manager deployments import-statefile - import a terraform
        state file

SYNOPSIS
    gcloud infra-manager deployments import-statefile
        (DEPLOYMENT : --location=LOCATION) --lock-id=LOCK_ID [--file=FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command generates a signed url to upload a terraform state file.

EXAMPLES
    Import state file for DEPLOYMENT_ID with lock-id LOCK_ID:

        $ gcloud infra-manager deployments import-statefile \
            projects/p1/locations/us-central1/deployments/DEPLOYMENT_ID \
            --lock-id=LOCK_ID

POSITIONAL ARGUMENTS
     Deployment resource - the deployment to be used as parent. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument DEPLOYMENT on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DEPLOYMENT
          ID of the deployment or fully qualified identifier for the
          deployment.

          To set the deployment attribute:
          + provide the argument DEPLOYMENT on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Cloud location for the deployment.

          To set the location attribute:
          + provide the argument DEPLOYMENT on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property infra-manager/location.

REQUIRED FLAGS
     --lock-id=LOCK_ID
        Lock ID of the lock file to verify person importing owns lock.

OPTIONAL FLAGS
     --file=FILE
        File path for importing statefile into a deployment. It specifies the
        local file path of an existing Terraform statefile to directly upload
        for a deployment.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud infra-manager deployments list

```text
NAME
    gcloud infra-manager deployments list - list deployments

SYNOPSIS
    gcloud infra-manager deployments list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List deployments

EXAMPLES
    To list all deployments at location us-central1, run:

        $ gcloud infra-manager deployments list --location=us-central1

FLAGS
     Location resource - Location to list deployments This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property infra-manager/location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property infra-manager/location.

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
    This command uses the config/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/infrastructure-manager/docs
```

### gcloud infra-manager deployments lock

Adapted (not in the official docs): in this help text, the example writes the deployment name (`my-deployment` in `gcloud help`) with a placeholder (`DEPLOYMENT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud infra-manager deployments lock - locks the deployment

SYNOPSIS
    gcloud infra-manager deployments lock (DEPLOYMENT : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command locks the deployment and generates a lockId.

EXAMPLES
    Lock deployment DEPLOYMENT_ID under project p1 and location us-central1:

        $ gcloud infra-manager deployments lock \
            projects/p1/locations/us-central1/deployments/DEPLOYMENT_ID

POSITIONAL ARGUMENTS
     Deployment resource - the deployment to be used as parent. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument DEPLOYMENT on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DEPLOYMENT
          ID of the deployment or fully qualified identifier for the
          deployment.

          To set the deployment attribute:
          + provide the argument DEPLOYMENT on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Cloud location for the deployment.

          To set the location attribute:
          + provide the argument DEPLOYMENT on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property infra-manager/location.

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
```

### gcloud infra-manager deployments unlock

Adapted (not in the official docs): in this help text, the example writes the deployment name (`my-deployment` in `gcloud help`) with a placeholder (`DEPLOYMENT_ID`) and the lock ID (`LOCK_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud infra-manager deployments unlock - unlocks the deployment

SYNOPSIS
    gcloud infra-manager deployments unlock (DEPLOYMENT : --location=LOCATION)
        --lock-id=LOCK_ID [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command releases the lock on deployment.

EXAMPLES
    Unlock deployment DEPLOYMENT_ID under project p1 and location us-central1
    with lock-id LOCK_ID:

        $ gcloud infra-manager deployments unlock \
            projects/p1/locations/us-central1/deployments/DEPLOYMENT_ID \
            --lock-id=LOCK_ID

POSITIONAL ARGUMENTS
     Deployment resource - the deployment to be used as parent. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument DEPLOYMENT on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DEPLOYMENT
          ID of the deployment or fully qualified identifier for the
          deployment.

          To set the deployment attribute:
          + provide the argument DEPLOYMENT on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Cloud location for the deployment.

          To set the location attribute:
          + provide the argument DEPLOYMENT on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property infra-manager/location.

REQUIRED FLAGS
     --lock-id=LOCK_ID
        Lock ID of the lock file to verify person importing owns lock.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud infra-manager deployments apply` | `DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the deployment or fully qualified identifier for the deployment. |
| `gcloud infra-manager deployments apply` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the deployment. |
| `gcloud infra-manager deployments apply` | `--annotations=[KEY=VALUE,...]` | FLAGS | Annotations to apply to the deployment. |
| `gcloud infra-manager deployments apply` | `--artifacts-gcs-bucket=ARTIFACTS_GCS_BUCKET` | FLAGS | user-defined location of Cloud Build logs, artifacts, and Terraform state files in Google Cloud Storage. |
| `gcloud infra-manager deployments apply` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud infra-manager deployments apply` | `--import-existing-resources` | FLAGS | By default, Infrastructure Manager will return a failure when Terraform encounters a 409 code (resource conflict error) during actuation. |
| `gcloud infra-manager deployments apply` | `--labels=[KEY=VALUE,...]` | FLAGS | Labels to apply to the deployment. |
| `gcloud infra-manager deployments apply` | `--quota-validation=QUOTA_VALIDATION` | FLAGS | Input to control quota checks for resources in terraform configuration files. |
| `gcloud infra-manager deployments apply` | `--service-account=SERVICE_ACCOUNT` | FLAGS | User-specified Service Account (SA) to be used as credential to manage resources. |
| `gcloud infra-manager deployments apply` | `--tf-version-constraint=TF_VERSION_CONSTRAINT` | FLAGS | User-specified Terraform version constraint, for example "=1.3.10". |
| `gcloud infra-manager deployments apply` | `--worker-pool=WORKER_POOL` | FLAGS | User-specified Worker Pool resource in which the Cloud Build job will execute. |
| `gcloud infra-manager deployments apply` | `--gcs-source=GCS_SOURCE` | FLAGS | URI of an object in Google Cloud Storage. e.g. gs://{bucket}/{object} |
| `gcloud infra-manager deployments apply` | `--git-source-directory=GIT_SOURCE_DIRECTORY` | FLAGS | Subdirectory inside the repository. |
| `gcloud infra-manager deployments apply` | `--git-source-ref=GIT_SOURCE_REF` | FLAGS | Subdirectory inside the repository. |
| `gcloud infra-manager deployments apply` | `--git-source-repo=GIT_SOURCE_REPO` | FLAGS | Repository URL. |
| `gcloud infra-manager deployments apply` | `--ignore-file=IGNORE_FILE` | FLAGS | Override the .gcloudignore file and use the specified file instead. |
| `gcloud infra-manager deployments apply` | `--local-source=LOCAL_SOURCE` | FLAGS | Local storage path where config files are stored. |
| `gcloud infra-manager deployments apply` | `--input-values=[KEY=VALUE,...]` | FLAGS | Input variable values for the Terraform blueprint. |
| `gcloud infra-manager deployments apply` | `--inputs-file=INPUTS_FILE` | FLAGS | A .tfvars file containing terraform variable values. --inputs-file flag is supported for python version 3.6 and above. |
| `gcloud infra-manager deployments delete` | `DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the deployment or fully qualified identifier for the deployment. |
| `gcloud infra-manager deployments delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | locations TBD |
| `gcloud infra-manager deployments delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud infra-manager deployments delete` | `--delete-policy=DELETE_POLICY` | FLAGS | Policy on how resources actuated by the deployment should be deleted. |
| `gcloud infra-manager deployments describe` | `DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the deployment or fully qualified identifier for the deployment. |
| `gcloud infra-manager deployments describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | locations TBD |
| `gcloud infra-manager deployments export-lock` | `DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the deployment or fully qualified identifier for the deployment. |
| `gcloud infra-manager deployments export-lock` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the deployment. |
| `gcloud infra-manager deployments export-statefile` | `DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the deployment or fully qualified identifier for the deployment. |
| `gcloud infra-manager deployments export-statefile` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the deployment. |
| `gcloud infra-manager deployments export-statefile` | `--draft` | FLAGS | If this flag is set to true, the exported deployment state file will be the draft state |
| `gcloud infra-manager deployments export-statefile` | `--file=FILE` | FLAGS | File name for statefile. |
| `gcloud infra-manager deployments import-statefile` | `DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the deployment or fully qualified identifier for the deployment. |
| `gcloud infra-manager deployments import-statefile` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the deployment. |
| `gcloud infra-manager deployments import-statefile` | `--lock-id=LOCK_ID` | REQUIRED FLAGS | Lock ID of the lock file to verify person importing owns lock. |
| `gcloud infra-manager deployments import-statefile` | `--file=FILE` | OPTIONAL FLAGS | File path for importing statefile into a deployment. |
| `gcloud infra-manager deployments list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud infra-manager deployments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud infra-manager deployments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud infra-manager deployments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud infra-manager deployments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud infra-manager deployments list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud infra-manager deployments lock` | `DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the deployment or fully qualified identifier for the deployment. |
| `gcloud infra-manager deployments lock` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the deployment. |
| `gcloud infra-manager deployments lock` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud infra-manager deployments unlock` | `DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the deployment or fully qualified identifier for the deployment. |
| `gcloud infra-manager deployments unlock` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the deployment. |
| `gcloud infra-manager deployments unlock` | `--lock-id=LOCK_ID` | REQUIRED FLAGS | Lock ID of the lock file to verify person importing owns lock. |
| `gcloud infra-manager deployments unlock` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID` (the `delete` example names the project only inside the full resource names of its arguments, so `PROJECT_ID` replaces the project in each of those names, `projects/PROJECT_ID/...`, instead). Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DEPLOYMENT_ID`, `LOCK_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above is verbatim): the examples in the `--gcs-source`, `--git-source-directory`, `--git-source-ref`, `--git-source-repo`, `--local-source`, `--input-values` and `--inputs-file` descriptions write the resource name as `projects/p1/location/us-central1/deployments/my-deployment`; the collection is `locations` (as in the EXAMPLES section: `projects/p1/locations/us-central1/deployments/my-deployment`). The three git examples also have no `\` after `--git-source-repo=...`, so the shell ends the command there and runs `--git-source-directory=... --git-source-ref=...` as a separate command; the runnable forms use the corrected names and add the `\`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/infra-manager/deployments (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
