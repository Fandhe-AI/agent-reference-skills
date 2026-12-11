---
source: https://docs.cloud.google.com/sdk/gcloud/reference/builds/triggers/create
---

# gcloud builds triggers create (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud builds triggers create manual

Adapted (not in the official docs): in this help text, the `manual` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONNECTION_ID`, `REPOSITORY_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds triggers create manual - create a build trigger with a manual
        trigger event

SYNOPSIS
    gcloud builds triggers create manual
        (--trigger-config=PATH | [(--build-config=PATH | --inline-config=PATH
          | [--dockerfile=DOCKERFILE : --dockerfile-dir=DOCKERFILE_DIR;
          default="/" --dockerfile-image=DOCKERFILE_IMAGE])
          : --description=DESCRIPTION --name=NAME --region=REGION
          --[no-]require-approval --service-account=SERVICE_ACCOUNT
          --substitutions=[KEY=VALUE,...] --branch=BRANCH
          | --tag=TAG --repository=REPOSITORY
          | [--repo=REPO --repo-type=REPO_TYPE
          : --github-enterprise-config=GITHUB_ENTERPRISE_CONFIG]])
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a build trigger with a manual trigger event.

EXAMPLES
    To create a manual trigger that builds off branch my-branch in a GitHub
    repository named my-repo:

        $ gcloud builds triggers create manual --name=my-manual-trigger \
            --build-config=cloudbuild.yaml \
            --repo=https://www.github.com/owner/repo --repo-type=GITHUB \
            --branch=my-branch \
            --project=PROJECT_ID

    To create a manual trigger that builds off branch my-branch in a 2nd-gen
    GitHub repository resource:

        $ gcloud builds triggers create manual --name=my-manual-trigger \
            --build-config=cloudbuild.yaml \
            --repository=projects/PROJECT_ID/locations/us-west1/connections/CONNECTION_ID/repositories/REPOSITORY_ID --branch=my-branch \
            --project=PROJECT_ID

REQUIRED FLAGS
     Exactly one of these must be specified:

       --trigger-config=PATH
          Path to Build Trigger config file (JSON or YAML format). For more
          details, see
          https://cloud.google.com/cloud-build/docs/api/reference/rest/v1/projects.triggers#BuildTrigger

       Or at least one of these can be specified:

         Flag based trigger configuration

         --description=DESCRIPTION
            Build trigger description.

         --name=NAME
            Build trigger name.

         --region=REGION
            The region of the Cloud Build Service to use. Must be set to a
            supported region name (e.g. us-central1). If unset, builds/region,
            which is the default region to use when working with Cloud Build
            resources, is used. If builds/region is unset, region is set to
            global. Note: Region must be specified in 2nd gen repo; global is
            not supported.

         --[no-]require-approval
            Require manual approval for triggered builds. Use
            --require-approval to enable and --no-require-approval to disable.

         --service-account=SERVICE_ACCOUNT
            The service account used for all user-controlled operations
            including UpdateBuildTrigger, RunBuildTrigger, CreateBuild, and
            CancelBuild. If no service account is set, then the standard Cloud
            Build service account ([PROJECT_NUM]@system.gserviceaccount.com) is
            used instead. Format:
            projects/{PROJECT_ID}/serviceAccounts/{ACCOUNT_ID_OR_EMAIL}.

         --substitutions=[KEY=VALUE,...]
            Parameters to be substituted in the build specification. For
            example:

                $ gcloud builds triggers create manual ... \
                    --substitutions _FAVORITE_COLOR=blue,_NUM_CANDIES=10

            This will result in a build where every occurrence of
            ${_FAVORITE_COLOR} in certain fields is replaced by "blue", and
            similarly for ${_NUM_CANDIES} and "10".

            Substitutions can be applied to user-defined variables (starting
            with an underscore) and to the following built-in variables:
            REPO_NAME, BRANCH_NAME, TAG_NAME, REVISION_ID, COMMIT_SHA,
            SHORT_SHA.

            For more details, see:
            https://cloud.google.com/build/docs/configuring-builds/substitute-variable-values

         Exactly one of these must be specified:

           --build-config=PATH
              Path to a YAML or JSON file containing the build configuration in
              the repository.

              For more details, see:
              https://cloud.google.com/cloud-build/docs/build-config

           --inline-config=PATH
              Local path to a YAML or JSON file containing a build
              configuration.

           Or at least one of these can be specified:

             Dockerfile build configuration flags

             --dockerfile=DOCKERFILE
                Path of Dockerfile to use for builds in the repository.

                If specified, a build config will be generated to run docker
                build using the specified file.

                The filename is relative to the Dockerfile directory.

                This flag argument must be specified if any of the other
                arguments in this group are specified.

             --dockerfile-dir=DOCKERFILE_DIR; default="/"
                Location of the directory containing the Dockerfile in the
                repository.

                The directory will also be used as the Docker build context.

             --dockerfile-image=DOCKERFILE_IMAGE
                Docker image name to build.

                If not specified,
                gcr.io/PROJECT/github.com/REPO_OWNER/REPO_NAME:$COMMIT_SHA will
                be used.

                Use a build configuration (cloudbuild.yaml) file for building
                multiple images in a single trigger.

         Flags for repository and branch information

         At most one of these can be specified:

           --branch=BRANCH
              Branch to build.

           --tag=TAG
              Tag to build.

         Flags for repository information

         At most one of these can be specified:

           --repository=REPOSITORY
              Repository resource (2nd gen) to use, in the format
              "projects/*/locations/*/connections/*/repositories/".

           Or at least one of these can be specified:

             1st-gen repository settings.

             --repo=REPO
                URI of the repository (1st gen). Currently only HTTP URIs for
                GitHub and Cloud Source Repositories are supported.

                This flag argument must be specified if any of the other
                arguments in this group are specified.

             --repo-type=REPO_TYPE
                Type of the repository (1st gen). Currently only GitHub and
                Cloud Source Repository types are supported.

                This flag argument must be specified if any of the other
                arguments in this group are specified.

             --github-enterprise-config=GITHUB_ENTERPRISE_CONFIG
                The resource name of the GitHub Enterprise config that should
                be applied to this source (1st gen). Format:
                projects/{project}/locations/{location}/githubEnterpriseConfigs/{id}
                or projects/{project}/githubEnterpriseConfigs/{id}

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds triggers create manual

        $ gcloud beta builds triggers create manual
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud builds triggers create manual \
    --name=my-manual-trigger \
    --build-config=cloudbuild.yaml \
    --repository=projects/PROJECT_ID/locations/us-west1/connections/CONNECTION_ID/repositories/REPOSITORY_ID \
    --branch=my-branch \
    --region=us-west1 \
    --project=PROJECT_ID
```

### gcloud builds triggers create pubsub

Adapted (not in the official docs): in this help text, the `pubsub` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONNECTION_ID`, `REPOSITORY_ID`, `TOPIC_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds triggers create pubsub - create a build trigger with a
        Pub/Sub trigger event

SYNOPSIS
    gcloud builds triggers create pubsub
        (--trigger-config=PATH | [--topic=TOPIC (--build-config=PATH
          | --inline-config=PATH | [--dockerfile=DOCKERFILE
          : --dockerfile-dir=DOCKERFILE_DIR;
          default="/" --dockerfile-image=DOCKERFILE_IMAGE])
          : --description=DESCRIPTION --name=NAME --region=REGION
          --[no-]require-approval --service-account=SERVICE_ACCOUNT
          --subscription-filter=SUBSCRIPTION_FILTER
          --substitutions=[KEY=VALUE,...] --branch=BRANCH
          | --tag=TAG --repository=REPOSITORY
          | [--repo=REPO --repo-type=REPO_TYPE
          : --github-enterprise-config=GITHUB_ENTERPRISE_CONFIG]])
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a build trigger with a Pub/Sub trigger event.

EXAMPLES
    To create a Pub/Sub trigger that listens to topic TOPIC_ID and builds off
    branch my-branch in a GitHub repository named my-repo:

        $ gcloud builds triggers create pubsub --name=my-pubsub-trigger \
            --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" \
            --topic=projects/PROJECT_ID/topics/TOPIC_ID \
            --repo=https://www.github.com/owner/repo --repo-type=GITHUB \
            --branch=my-branch \
            --project=PROJECT_ID

    To create a Pub/Sub trigger that listens to topic TOPIC_ID and builds off
    branch my-branch in a 2nd-gen GitHub repository resource:

        $ gcloud builds triggers create pubsub --name=my-pubsub-trigger \
            --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" \
            --repository=projects/PROJECT_ID/locations/us-west1/connections/CONNECTION_ID/repositories/REPOSITORY_ID --branch=my-branch \
            --project=PROJECT_ID

REQUIRED FLAGS
     Exactly one of these must be specified:

       --trigger-config=PATH
          Path to Build Trigger config file (JSON or YAML format). For more
          details, see
          https://cloud.google.com/cloud-build/docs/api/reference/rest/v1/projects.triggers#BuildTrigger

       Or at least one of these can be specified:

         Flag based trigger configuration

         --topic=TOPIC
            The topic to which this trigger should subscribe.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --description=DESCRIPTION
            Build trigger description.

         --name=NAME
            Build trigger name.

         --region=REGION
            The region of the Cloud Build Service to use. Must be set to a
            supported region name (e.g. us-central1). If unset, builds/region,
            which is the default region to use when working with Cloud Build
            resources, is used. If builds/region is unset, region is set to
            global. Note: Region must be specified in 2nd gen repo; global is
            not supported.

         --[no-]require-approval
            Require manual approval for triggered builds. Use
            --require-approval to enable and --no-require-approval to disable.

         --service-account=SERVICE_ACCOUNT
            The service account used for all user-controlled operations
            including UpdateBuildTrigger, RunBuildTrigger, CreateBuild, and
            CancelBuild. If no service account is set, then the standard Cloud
            Build service account ([PROJECT_NUM]@system.gserviceaccount.com) is
            used instead. Format:
            projects/{PROJECT_ID}/serviceAccounts/{ACCOUNT_ID_OR_EMAIL}.

         --subscription-filter=SUBSCRIPTION_FILTER
            CEL filter expression for the trigger. See
            https://cloud.google.com/build/docs/filter-build-events-using-cel
            for more details.

         --substitutions=[KEY=VALUE,...]
            Parameters to be substituted in the build specification. For
            example:

                $ gcloud builds triggers create pubsub ... \
                    --substitutions _FAVORITE_COLOR=blue,_NUM_CANDIES=10

            This will result in a build where every occurrence of
            ${_FAVORITE_COLOR} in certain fields is replaced by "blue", and
            similarly for ${_NUM_CANDIES} and "10".

            Substitutions can be applied to user-defined variables (starting
            with an underscore) and to the following built-in variables:
            REPO_NAME, BRANCH_NAME, TAG_NAME, REVISION_ID, COMMIT_SHA,
            SHORT_SHA.

            For more details, see:
            https://cloud.google.com/build/docs/configuring-builds/substitute-variable-values

         Exactly one of these must be specified:

           --build-config=PATH
              Path to a YAML or JSON file containing the build configuration in
              the repository.

              For more details, see:
              https://cloud.google.com/cloud-build/docs/build-config

           --inline-config=PATH
              Local path to a YAML or JSON file containing a build
              configuration.

           Or at least one of these can be specified:

             Dockerfile build configuration flags

             --dockerfile=DOCKERFILE
                Path of Dockerfile to use for builds in the repository.

                If specified, a build config will be generated to run docker
                build using the specified file.

                The filename is relative to the Dockerfile directory.

                This flag argument must be specified if any of the other
                arguments in this group are specified.

             --dockerfile-dir=DOCKERFILE_DIR; default="/"
                Location of the directory containing the Dockerfile in the
                repository.

                The directory will also be used as the Docker build context.

             --dockerfile-image=DOCKERFILE_IMAGE
                Docker image name to build.

                If not specified,
                gcr.io/PROJECT/github.com/REPO_OWNER/REPO_NAME:$COMMIT_SHA will
                be used.

                Use a build configuration (cloudbuild.yaml) file for building
                multiple images in a single trigger.

         Flags for repository and branch information

         At most one of these can be specified:

           --branch=BRANCH
              Branch to build.

           --tag=TAG
              Tag to build.

         Flags for repository information

         At most one of these can be specified:

           --repository=REPOSITORY
              Repository resource (2nd gen) to use, in the format
              "projects/*/locations/*/connections/*/repositories/".

           Or at least one of these can be specified:

             1st-gen repository settings.

             --repo=REPO
                URI of the repository (1st gen). Currently only HTTP URIs for
                GitHub and Cloud Source Repositories are supported.

                This flag argument must be specified if any of the other
                arguments in this group are specified.

             --repo-type=REPO_TYPE
                Type of the repository (1st gen). Currently only GitHub and
                Cloud Source Repository types are supported.

                This flag argument must be specified if any of the other
                arguments in this group are specified.

             --github-enterprise-config=GITHUB_ENTERPRISE_CONFIG
                The resource name of the GitHub Enterprise config that should
                be applied to this source (1st gen). Format:
                projects/{project}/locations/{location}/githubEnterpriseConfigs/{id}
                or projects/{project}/githubEnterpriseConfigs/{id}

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds triggers create pubsub

        $ gcloud beta builds triggers create pubsub
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud builds triggers create pubsub \
    --build-config=cloudbuild.yaml \
    --name=my-pubsub-trigger \
    --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" \
    --topic=projects/PROJECT_ID/topics/TOPIC_ID \
    --repo=https://www.github.com/owner/repo \
    --repo-type=GITHUB \
    --branch=my-branch \
    --project=PROJECT_ID

gcloud builds triggers create pubsub \
    --topic=projects/PROJECT_ID/topics/TOPIC_ID \
    --build-config=cloudbuild.yaml \
    --name=my-pubsub-trigger \
    --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" \
    --repository=projects/PROJECT_ID/locations/us-west1/connections/CONNECTION_ID/repositories/REPOSITORY_ID \
    --branch=my-branch \
    --region=us-west1 \
    --project=PROJECT_ID
```

### gcloud builds triggers create webhook

Adapted (not in the official docs): in this help text, the `webhook` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONNECTION_ID`, `REPOSITORY_ID`, `SECRET_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds triggers create webhook - create a build trigger with a
        Webhook trigger event

SYNOPSIS
    gcloud builds triggers create webhook
        (--trigger-config=PATH | [--secret=SECRET (--build-config=PATH
          | --inline-config=PATH | [--dockerfile=DOCKERFILE
          : --dockerfile-dir=DOCKERFILE_DIR;
          default="/" --dockerfile-image=DOCKERFILE_IMAGE])
          : --description=DESCRIPTION --name=NAME --region=REGION
          --[no-]require-approval --service-account=SERVICE_ACCOUNT
          --subscription-filter=SUBSCRIPTION_FILTER
          --substitutions=[KEY=VALUE,...] --branch=BRANCH
          | --tag=TAG --repository=REPOSITORY
          | [--repo=REPO --repo-type=REPO_TYPE
          : --github-enterprise-config=GITHUB_ENTERPRISE_CONFIG]])
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a build trigger with a Webhook trigger event.

EXAMPLES
    To create a Webhook trigger that requires secret
    projects/PROJECT_ID/secrets/SECRET_ID/versions/2 and builds off branch
    my-branch in a GitHub repository named my-repo:

        $ gcloud builds triggers create webhook --name=my-webhook-trigger \
            --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" \
            --secret=projects/PROJECT_ID/secrets/SECRET_ID/versions/2 \
            --repo=https://www.github.com/owner/repo --repo-type=GITHUB \
            --branch=my-branch \
            --project=PROJECT_ID

    To create a Webhook trigger that requires secret
    projects/PROJECT_ID/secrets/SECRET_ID/versions/2 and builds off branch
    my-branch in a 2nd-gen GitHub repository:

        $ gcloud builds triggers create webhook --name=my-webhook-trigger \
            --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" \
            --secret=projects/PROJECT_ID/secrets/SECRET_ID/versions/2 \
            --branch=my-branch \
            --repository=projects/PROJECT_ID/locations/us-west1/connections/CONNECTION_ID/repositories/REPOSITORY_ID \
            --project=PROJECT_ID

REQUIRED FLAGS
     Exactly one of these must be specified:

       --trigger-config=PATH
          Path to Build Trigger config file (JSON or YAML format). For more
          details, see
          https://cloud.google.com/cloud-build/docs/api/reference/rest/v1/projects.triggers#BuildTrigger

       Or at least one of these can be specified:

         Flag based trigger configuration

         --secret=SECRET
            The full path of the secret version required to validate webhook
            requests against this trigger. For example,
            projects/my-project/secrets/my-secret/versions/1.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --description=DESCRIPTION
            Build trigger description.

         --name=NAME
            Build trigger name.

         --region=REGION
            The region of the Cloud Build Service to use. Must be set to a
            supported region name (e.g. us-central1). If unset, builds/region,
            which is the default region to use when working with Cloud Build
            resources, is used. If builds/region is unset, region is set to
            global. Note: Region must be specified in 2nd gen repo; global is
            not supported.

         --[no-]require-approval
            Require manual approval for triggered builds. Use
            --require-approval to enable and --no-require-approval to disable.

         --service-account=SERVICE_ACCOUNT
            The service account used for all user-controlled operations
            including UpdateBuildTrigger, RunBuildTrigger, CreateBuild, and
            CancelBuild. If no service account is set, then the standard Cloud
            Build service account ([PROJECT_NUM]@system.gserviceaccount.com) is
            used instead. Format:
            projects/{PROJECT_ID}/serviceAccounts/{ACCOUNT_ID_OR_EMAIL}.

         --subscription-filter=SUBSCRIPTION_FILTER
            CEL filter expression for the trigger. See
            https://cloud.google.com/build/docs/filter-build-events-using-cel
            for more details.

         --substitutions=[KEY=VALUE,...]
            Parameters to be substituted in the build specification. For
            example:

                $ gcloud builds triggers create webhook ... \
                    --substitutions _FAVORITE_COLOR=blue,_NUM_CANDIES=10

            This will result in a build where every occurrence of
            ${_FAVORITE_COLOR} in certain fields is replaced by "blue", and
            similarly for ${_NUM_CANDIES} and "10".

            Substitutions can be applied to user-defined variables (starting
            with an underscore) and to the following built-in variables:
            REPO_NAME, BRANCH_NAME, TAG_NAME, REVISION_ID, COMMIT_SHA,
            SHORT_SHA.

            For more details, see:
            https://cloud.google.com/build/docs/configuring-builds/substitute-variable-values

         Exactly one of these must be specified:

           --build-config=PATH
              Path to a YAML or JSON file containing the build configuration in
              the repository.

              For more details, see:
              https://cloud.google.com/cloud-build/docs/build-config

           --inline-config=PATH
              Local path to a YAML or JSON file containing a build
              configuration.

           Or at least one of these can be specified:

             Dockerfile build configuration flags

             --dockerfile=DOCKERFILE
                Path of Dockerfile to use for builds in the repository.

                If specified, a build config will be generated to run docker
                build using the specified file.

                The filename is relative to the Dockerfile directory.

                This flag argument must be specified if any of the other
                arguments in this group are specified.

             --dockerfile-dir=DOCKERFILE_DIR; default="/"
                Location of the directory containing the Dockerfile in the
                repository.

                The directory will also be used as the Docker build context.

             --dockerfile-image=DOCKERFILE_IMAGE
                Docker image name to build.

                If not specified,
                gcr.io/PROJECT/github.com/REPO_OWNER/REPO_NAME:$COMMIT_SHA will
                be used.

                Use a build configuration (cloudbuild.yaml) file for building
                multiple images in a single trigger.

         Flags for repository and branch information

         At most one of these can be specified:

           --branch=BRANCH
              Branch to build.

           --tag=TAG
              Tag to build.

         Flags for repository information

         At most one of these can be specified:

           --repository=REPOSITORY
              Repository resource (2nd gen) to use, in the format
              "projects/*/locations/*/connections/*/repositories/".

           Or at least one of these can be specified:

             1st-gen repository settings.

             --repo=REPO
                URI of the repository (1st gen). Currently only HTTP URIs for
                GitHub and Cloud Source Repositories are supported.

                This flag argument must be specified if any of the other
                arguments in this group are specified.

             --repo-type=REPO_TYPE
                Type of the repository (1st gen). Currently only GitHub and
                Cloud Source Repository types are supported.

                This flag argument must be specified if any of the other
                arguments in this group are specified.

             --github-enterprise-config=GITHUB_ENTERPRISE_CONFIG
                The resource name of the GitHub Enterprise config that should
                be applied to this source (1st gen). Format:
                projects/{project}/locations/{location}/githubEnterpriseConfigs/{id}
                or projects/{project}/githubEnterpriseConfigs/{id}

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds triggers create webhook

        $ gcloud beta builds triggers create webhook
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud builds triggers create webhook \
    --build-config=cloudbuild.yaml \
    --name=my-webhook-trigger \
    --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" \
    --secret=projects/PROJECT_ID/secrets/SECRET_ID/versions/2 \
    --repo=https://www.github.com/owner/repo \
    --repo-type=GITHUB \
    --branch=my-branch \
    --project=PROJECT_ID

gcloud builds triggers create webhook \
    --build-config=cloudbuild.yaml \
    --name=my-webhook-trigger \
    --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" \
    --secret=projects/PROJECT_ID/secrets/SECRET_ID/versions/2 \
    --branch=my-branch \
    --repository=projects/PROJECT_ID/locations/us-west1/connections/CONNECTION_ID/repositories/REPOSITORY_ID \
    --region=us-west1 \
    --project=PROJECT_ID
```

### gcloud beta builds triggers create bitbucket-cloud

```text
NAME
    gcloud beta builds triggers create bitbucket-cloud - create a build trigger
        for a 2nd-gen Bitbucket Cloud repository

SYNOPSIS
    gcloud beta builds triggers create bitbucket-cloud
        (--trigger-config=PATH | [(--branch-pattern=REGEX | --tag-pattern=REGEX
          | [--pull-request-pattern=REGEX : --comment-control=COMMENT_CONTROL;
          default="COMMENTS_ENABLED"]) (--build-config=PATH
          | --inline-config=PATH
          | [--dockerfile=DOCKERFILE --dockerfile-image=DOCKERFILE_IMAGE
          : --dockerfile-dir=DOCKERFILE_DIR; default="/"])
          : --description=DESCRIPTION --ignored-files=[GLOB,...]
          --included-files=[GLOB,...] --name=NAME --region=REGION
          --repository=REPOSITORY --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --substitutions=[KEY=VALUE,...]])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta builds triggers create bitbucket-data-center

```text
NAME
    gcloud beta builds triggers create bitbucket-data-center - create a build
        trigger for a 2nd-gen Bitbucket Data Center repository

SYNOPSIS
    gcloud beta builds triggers create bitbucket-data-center
        (--trigger-config=PATH | [(--branch-pattern=REGEX | --tag-pattern=REGEX
          | [--pull-request-pattern=REGEX : --comment-control=COMMENT_CONTROL;
          default="COMMENTS_ENABLED"]) (--build-config=PATH
          | --inline-config=PATH
          | [--dockerfile=DOCKERFILE --dockerfile-image=DOCKERFILE_IMAGE
          : --dockerfile-dir=DOCKERFILE_DIR; default="/"])
          : --description=DESCRIPTION --ignored-files=[GLOB,...]
          --included-files=[GLOB,...] --name=NAME --region=REGION
          --repository=REPOSITORY --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --substitutions=[KEY=VALUE,...]])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta builds triggers create bitbucketserver

```text
NAME
    gcloud beta builds triggers create bitbucketserver - create a build trigger
        for a Bitbucket Server repository

SYNOPSIS
    gcloud beta builds triggers create bitbucketserver
        (--trigger-config=PATH
          | [--bitbucket-server-config-resource=BITBUCKET_SERVER_CONFIG_RESOURCE --project-key=PROJECT_KEY --repo-slug=REPO_SLUG (--branch-pattern=REGEX | --tag-pattern=REGEX | [--pull-request-pattern=REGEX : --comment-control=COMMENT_CONTROL; default="COMMENTS_ENABLED"]) (--build-config=PATH | --inline-config=PATH | [--dockerfile=DOCKERFILE : --dockerfile-dir=DOCKERFILE_DIR; default="/" --dockerfile-image=DOCKERFILE_IMAGE]) : --description=DESCRIPTION --ignored-files=[GLOB,
          ...] --included-files=[GLOB,...] --name=NAME --region=REGION
          --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --substitutions=[KEY=VALUE,...]])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta builds triggers create cloud-source-repositories

```text
NAME
    gcloud beta builds triggers create cloud-source-repositories - create a
        build trigger from a Cloud Source Repository

SYNOPSIS
    gcloud beta builds triggers create cloud-source-repositories
        (--trigger-config=PATH | [--repo=REPO (--branch-pattern=REGEX
          | --tag-pattern=REGEX) (--build-config=PATH | --inline-config=PATH
          | [--dockerfile=DOCKERFILE : --dockerfile-dir=DOCKERFILE_DIR;
          default="/" --dockerfile-image=DOCKERFILE_IMAGE])
          : --description=DESCRIPTION --ignored-files=[GLOB,...]
          --included-files=[GLOB,...] --name=NAME --region=REGION
          --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --substitutions=[KEY=VALUE,...]])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta builds triggers create developer-connect

Adapted (not in the official docs): in this help text, the `developer-connect` examples name the target project with the `PROJECT_ID` placeholder, and the pull request example uses `--git-repository-link` (the help text has `--repository`, which this command does not have; see Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta builds triggers create developer-connect - create a build
        trigger for a Developer Connect repository

SYNOPSIS
    gcloud beta builds triggers create developer-connect
        (--trigger-config=PATH | [(--branch-pattern=REGEX | --tag-pattern=REGEX
          | [--pull-request-pattern=REGEX : --comment-control=COMMENT_CONTROL;
          default="COMMENTS_ENABLED"]) (--build-config=PATH
          | --inline-config=PATH
          | [--dockerfile=DOCKERFILE --dockerfile-image=DOCKERFILE_IMAGE
          : --dockerfile-dir=DOCKERFILE_DIR; default="/"])
          : --description=DESCRIPTION --git-repository-link=GIT_REPOSITORY_LINK
          --ignored-files=[GLOB,...] --included-files=[GLOB,...] --name=NAME
          --region=REGION --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --substitutions=[KEY=VALUE,...]])
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a push trigger with a DC repository for all branches:

        $ gcloud beta builds triggers create developer-connect \
            --name="my-trigger" \
            --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" \
            --git-repository-link="projects/PROJECT_ID/locations/us-central1/connections/myconn/gitRepositoryLinks/mylink" --branch-pattern=".*" \
            --build-config="cloudbuild.yaml" --region=us-central1 \
            --project=PROJECT_ID

    To create a pull request trigger with a DC repository for main:

        $ gcloud beta builds triggers create developer-connect \
            --name="my-trigger" \
            --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" \
            --git-repository-link="projects/PROJECT_ID/locations/us-central1/connections/myconn/gitRepositoryLinks/mylink" --build-config="cloudbuild.yaml" \
            --pull-request-pattern="^main$" --region=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta builds triggers create github

```text
NAME
    gcloud beta builds triggers create github - create a build trigger for a
        GitHub repository

SYNOPSIS
    gcloud beta builds triggers create github
        (--trigger-config=PATH | [(--branch-pattern=REGEX | --tag-pattern=REGEX
          | [--pull-request-pattern=REGEX : --comment-control=COMMENT_CONTROL;
          default="COMMENTS_ENABLED"]) (--build-config=PATH
          | --inline-config=PATH | [--dockerfile=DOCKERFILE
          : --dockerfile-dir=DOCKERFILE_DIR; default="/"
          --dockerfile-image=DOCKERFILE_IMAGE]) (--repository=REPOSITORY
          | [--repo-name=REPO_NAME --repo-owner=REPO_OWNER
          : --enterprise-config=ENTERPRISE_CONFIG]) : --description=DESCRIPTION
          --ignored-files=[GLOB,...] --include-logs-with-status
          --included-files=[GLOB,...] --name=NAME --region=REGION
          --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --substitutions=[KEY=VALUE,...]])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta builds triggers create gitlab

```text
NAME
    gcloud beta builds triggers create gitlab - create a build trigger for a
        2nd-gen GitLab repository

SYNOPSIS
    gcloud beta builds triggers create gitlab
        (--trigger-config=PATH | [(--branch-pattern=REGEX | --tag-pattern=REGEX
          | [--pull-request-pattern=REGEX : --comment-control=COMMENT_CONTROL;
          default="COMMENTS_ENABLED"]) (--build-config=PATH
          | --inline-config=PATH
          | [--dockerfile=DOCKERFILE --dockerfile-image=DOCKERFILE_IMAGE
          : --dockerfile-dir=DOCKERFILE_DIR; default="/"])
          : --description=DESCRIPTION --ignored-files=[GLOB,...]
          --included-files=[GLOB,...] --name=NAME --region=REGION
          --repository=REPOSITORY --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --substitutions=[KEY=VALUE,...]])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta builds triggers create manual

```text
NAME
    gcloud beta builds triggers create manual - create a build trigger with a
        manual trigger event

SYNOPSIS
    gcloud beta builds triggers create manual
        (--trigger-config=PATH | [(--build-config=PATH | --inline-config=PATH
          | [--dockerfile=DOCKERFILE : --dockerfile-dir=DOCKERFILE_DIR;
          default="/" --dockerfile-image=DOCKERFILE_IMAGE])
          : --description=DESCRIPTION --name=NAME --region=REGION
          --[no-]require-approval --service-account=SERVICE_ACCOUNT
          --substitutions=[KEY=VALUE,...] --branch=BRANCH
          | --tag=TAG --repository=REPOSITORY
          | [--repo=REPO --repo-type=REPO_TYPE
          : --github-enterprise-config=GITHUB_ENTERPRISE_CONFIG]])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta builds triggers create pubsub

```text
NAME
    gcloud beta builds triggers create pubsub - create a build trigger with a
        Pub/Sub trigger event

SYNOPSIS
    gcloud beta builds triggers create pubsub
        (--trigger-config=PATH | [--topic=TOPIC (--build-config=PATH
          | --inline-config=PATH | [--dockerfile=DOCKERFILE
          : --dockerfile-dir=DOCKERFILE_DIR;
          default="/" --dockerfile-image=DOCKERFILE_IMAGE])
          : --description=DESCRIPTION --name=NAME --region=REGION
          --[no-]require-approval --service-account=SERVICE_ACCOUNT
          --subscription-filter=SUBSCRIPTION_FILTER
          --substitutions=[KEY=VALUE,...] --branch=BRANCH
          | --tag=TAG --repository=REPOSITORY
          | [--repo=REPO --repo-type=REPO_TYPE
          : --github-enterprise-config=GITHUB_ENTERPRISE_CONFIG]])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta builds triggers create webhook

```text
NAME
    gcloud beta builds triggers create webhook - create a build trigger with a
        Webhook trigger event

SYNOPSIS
    gcloud beta builds triggers create webhook
        (--trigger-config=PATH | [--secret=SECRET (--build-config=PATH
          | --inline-config=PATH | [--dockerfile=DOCKERFILE
          : --dockerfile-dir=DOCKERFILE_DIR;
          default="/" --dockerfile-image=DOCKERFILE_IMAGE])
          : --description=DESCRIPTION --name=NAME --region=REGION
          --[no-]require-approval --service-account=SERVICE_ACCOUNT
          --subscription-filter=SUBSCRIPTION_FILTER
          --substitutions=[KEY=VALUE,...] --branch=BRANCH
          | --tag=TAG --repository=REPOSITORY
          | [--repo=REPO --repo-type=REPO_TYPE
          : --github-enterprise-config=GITHUB_ENTERPRISE_CONFIG]])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds triggers create bitbucket-cloud

```text
NAME
    gcloud alpha builds triggers create bitbucket-cloud - create a build
        trigger for a 2nd-gen Bitbucket Cloud repository

SYNOPSIS
    gcloud alpha builds triggers create bitbucket-cloud
        (--trigger-config=PATH | [(--branch-pattern=REGEX | --tag-pattern=REGEX
          | [--pull-request-pattern=REGEX : --comment-control=COMMENT_CONTROL;
          default="COMMENTS_ENABLED"]) (--build-config=PATH
          | --inline-config=PATH
          | [--dockerfile=DOCKERFILE --dockerfile-image=DOCKERFILE_IMAGE
          : --dockerfile-dir=DOCKERFILE_DIR; default="/"])
          : --description=DESCRIPTION --ignored-files=[GLOB,...]
          --included-files=[GLOB,...] --name=NAME --region=REGION
          --repository=REPOSITORY --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --substitutions=[KEY=VALUE,...]])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds triggers create bitbucket-data-center

```text
NAME
    gcloud alpha builds triggers create bitbucket-data-center - create a build
        trigger for a 2nd-gen Bitbucket Data Center repository

SYNOPSIS
    gcloud alpha builds triggers create bitbucket-data-center
        (--trigger-config=PATH | [(--branch-pattern=REGEX | --tag-pattern=REGEX
          | [--pull-request-pattern=REGEX : --comment-control=COMMENT_CONTROL;
          default="COMMENTS_ENABLED"]) (--build-config=PATH
          | --inline-config=PATH
          | [--dockerfile=DOCKERFILE --dockerfile-image=DOCKERFILE_IMAGE
          : --dockerfile-dir=DOCKERFILE_DIR; default="/"])
          : --description=DESCRIPTION --ignored-files=[GLOB,...]
          --included-files=[GLOB,...] --name=NAME --region=REGION
          --repository=REPOSITORY --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --substitutions=[KEY=VALUE,...]])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds triggers create bitbucketserver

```text
NAME
    gcloud alpha builds triggers create bitbucketserver - create a build
        trigger for a Bitbucket Server repository

SYNOPSIS
    gcloud alpha builds triggers create bitbucketserver
        (--trigger-config=PATH
          | [--bitbucket-server-config-resource=BITBUCKET_SERVER_CONFIG_RESOURCE --project-key=PROJECT_KEY --repo-slug=REPO_SLUG (--branch-pattern=REGEX | --tag-pattern=REGEX | [--pull-request-pattern=REGEX : --comment-control=COMMENT_CONTROL; default="COMMENTS_ENABLED"]) (--build-config=PATH | --inline-config=PATH | [--dockerfile=DOCKERFILE : --dockerfile-dir=DOCKERFILE_DIR; default="/" --dockerfile-image=DOCKERFILE_IMAGE]) : --description=DESCRIPTION --ignored-files=[GLOB,
          ...] --included-files=[GLOB,...] --name=NAME --region=REGION
          --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --substitutions=[KEY=VALUE,...]])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds triggers create cloud-source-repositories

```text
NAME
    gcloud alpha builds triggers create cloud-source-repositories - create a
        build trigger from a Cloud Source Repository

SYNOPSIS
    gcloud alpha builds triggers create cloud-source-repositories
        (--trigger-config=PATH | [--repo=REPO (--branch-pattern=REGEX
          | --tag-pattern=REGEX) (--build-config=PATH | --inline-config=PATH
          | [--dockerfile=DOCKERFILE : --dockerfile-dir=DOCKERFILE_DIR;
          default="/" --dockerfile-image=DOCKERFILE_IMAGE])
          : --description=DESCRIPTION --ignored-files=[GLOB,...]
          --included-files=[GLOB,...] --name=NAME --region=REGION
          --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --substitutions=[KEY=VALUE,...]])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds triggers create developer-connect

```text
NAME
    gcloud alpha builds triggers create developer-connect - create a build
        trigger for a Developer Connect repository

SYNOPSIS
    gcloud alpha builds triggers create developer-connect
        (--trigger-config=PATH | [(--branch-pattern=REGEX | --tag-pattern=REGEX
          | [--pull-request-pattern=REGEX : --comment-control=COMMENT_CONTROL;
          default="COMMENTS_ENABLED"]) (--build-config=PATH
          | --inline-config=PATH
          | [--dockerfile=DOCKERFILE --dockerfile-image=DOCKERFILE_IMAGE
          : --dockerfile-dir=DOCKERFILE_DIR; default="/"])
          : --description=DESCRIPTION --git-repository-link=GIT_REPOSITORY_LINK
          --ignored-files=[GLOB,...] --included-files=[GLOB,...] --name=NAME
          --region=REGION --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --substitutions=[KEY=VALUE,...]])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds triggers create github

```text
NAME
    gcloud alpha builds triggers create github - create a build trigger for a
        GitHub repository

SYNOPSIS
    gcloud alpha builds triggers create github
        (--trigger-config=PATH | [(--branch-pattern=REGEX | --tag-pattern=REGEX
          | [--pull-request-pattern=REGEX : --comment-control=COMMENT_CONTROL;
          default="COMMENTS_ENABLED"]) (--build-config=PATH
          | --inline-config=PATH | [--dockerfile=DOCKERFILE
          : --dockerfile-dir=DOCKERFILE_DIR; default="/"
          --dockerfile-image=DOCKERFILE_IMAGE]) (--repository=REPOSITORY
          | [--repo-name=REPO_NAME --repo-owner=REPO_OWNER
          : --enterprise-config=ENTERPRISE_CONFIG]) : --description=DESCRIPTION
          --ignored-files=[GLOB,...] --include-logs-with-status
          --included-files=[GLOB,...] --name=NAME --region=REGION
          --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --substitutions=[KEY=VALUE,...]])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds triggers create gitlab

```text
NAME
    gcloud alpha builds triggers create gitlab - create a build trigger for a
        2nd-gen GitLab repository

SYNOPSIS
    gcloud alpha builds triggers create gitlab
        (--trigger-config=PATH | [(--branch-pattern=REGEX | --tag-pattern=REGEX
          | [--pull-request-pattern=REGEX : --comment-control=COMMENT_CONTROL;
          default="COMMENTS_ENABLED"]) (--build-config=PATH
          | --inline-config=PATH
          | [--dockerfile=DOCKERFILE --dockerfile-image=DOCKERFILE_IMAGE
          : --dockerfile-dir=DOCKERFILE_DIR; default="/"])
          : --description=DESCRIPTION --ignored-files=[GLOB,...]
          --included-files=[GLOB,...] --name=NAME --region=REGION
          --repository=REPOSITORY --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --substitutions=[KEY=VALUE,...]])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds triggers create manual

```text
NAME
    gcloud alpha builds triggers create manual - create a build trigger with a
        manual trigger event

SYNOPSIS
    gcloud alpha builds triggers create manual
        (--trigger-config=PATH | [(--build-config=PATH | --inline-config=PATH
          | [--dockerfile=DOCKERFILE : --dockerfile-dir=DOCKERFILE_DIR;
          default="/" --dockerfile-image=DOCKERFILE_IMAGE])
          : --description=DESCRIPTION --name=NAME --region=REGION
          --[no-]require-approval --service-account=SERVICE_ACCOUNT
          --substitutions=[KEY=VALUE,...] --branch=BRANCH
          | --tag=TAG --repository=REPOSITORY
          | [--repo=REPO --repo-type=REPO_TYPE
          : --github-enterprise-config=GITHUB_ENTERPRISE_CONFIG]])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds triggers create pubsub

```text
NAME
    gcloud alpha builds triggers create pubsub - create a build trigger with a
        Pub/Sub trigger event

SYNOPSIS
    gcloud alpha builds triggers create pubsub
        (--trigger-config=PATH | [--topic=TOPIC (--build-config=PATH
          | --inline-config=PATH | [--dockerfile=DOCKERFILE
          : --dockerfile-dir=DOCKERFILE_DIR;
          default="/" --dockerfile-image=DOCKERFILE_IMAGE])
          : --description=DESCRIPTION --name=NAME --region=REGION
          --[no-]require-approval --service-account=SERVICE_ACCOUNT
          --subscription-filter=SUBSCRIPTION_FILTER
          --substitutions=[KEY=VALUE,...] --branch=BRANCH
          | --tag=TAG --repository=REPOSITORY
          | [--repo=REPO --repo-type=REPO_TYPE
          : --github-enterprise-config=GITHUB_ENTERPRISE_CONFIG]])
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds triggers create webhook

```text
NAME
    gcloud alpha builds triggers create webhook - create a build trigger with a
        Webhook trigger event

SYNOPSIS
    gcloud alpha builds triggers create webhook
        (--trigger-config=PATH | [--secret=SECRET (--build-config=PATH
          | --inline-config=PATH | [--dockerfile=DOCKERFILE
          : --dockerfile-dir=DOCKERFILE_DIR;
          default="/" --dockerfile-image=DOCKERFILE_IMAGE])
          : --description=DESCRIPTION --name=NAME --region=REGION
          --[no-]require-approval --service-account=SERVICE_ACCOUNT
          --subscription-filter=SUBSCRIPTION_FILTER
          --substitutions=[KEY=VALUE,...] --branch=BRANCH
          | --tag=TAG --repository=REPOSITORY
          | [--repo=REPO --repo-type=REPO_TYPE
          : --github-enterprise-config=GITHUB_ENTERPRISE_CONFIG]])
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud builds triggers create manual` | `--trigger-config=PATH` | REQUIRED FLAGS | Path to Build Trigger config file (JSON or YAML format). |
| `gcloud builds triggers create manual` | `--description=DESCRIPTION` | REQUIRED FLAGS | Build trigger description. |
| `gcloud builds triggers create manual` | `--name=NAME` | REQUIRED FLAGS | Build trigger name. |
| `gcloud builds triggers create manual` | `--region=REGION` | REQUIRED FLAGS | The region of the Cloud Build Service to use. |
| `gcloud builds triggers create manual` | `--[no-]require-approval` | REQUIRED FLAGS | Require manual approval for triggered builds. |
| `gcloud builds triggers create manual` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The service account used for all user-controlled operations including UpdateBuildTrigger, RunBuildTrigger, CreateBuild, and CancelBuild. |
| `gcloud builds triggers create manual` | `--substitutions=[KEY=VALUE,...]` | REQUIRED FLAGS | Parameters to be substituted in the build specification. |
| `gcloud builds triggers create manual` | `--build-config=PATH` | REQUIRED FLAGS | Path to a YAML or JSON file containing the build configuration in the repository. |
| `gcloud builds triggers create manual` | `--inline-config=PATH` | REQUIRED FLAGS | Local path to a YAML or JSON file containing a build configuration. |
| `gcloud builds triggers create manual` | `--dockerfile=DOCKERFILE` | REQUIRED FLAGS | Path of Dockerfile to use for builds in the repository. |
| `gcloud builds triggers create manual` | `--dockerfile-dir=DOCKERFILE_DIR` | REQUIRED FLAGS | Location of the directory containing the Dockerfile in the repository. Default: "/". |
| `gcloud builds triggers create manual` | `--dockerfile-image=DOCKERFILE_IMAGE` | REQUIRED FLAGS | Docker image name to build. |
| `gcloud builds triggers create manual` | `--branch=BRANCH` | REQUIRED FLAGS | Branch to build. |
| `gcloud builds triggers create manual` | `--tag=TAG` | REQUIRED FLAGS | Tag to build. |
| `gcloud builds triggers create manual` | `--repository=REPOSITORY` | REQUIRED FLAGS | Repository resource (2nd gen) to use, in the format "projects/\*/locations/\*/connections/\*/repositories/". |
| `gcloud builds triggers create manual` | `--repo=REPO` | REQUIRED FLAGS | URI of the repository (1st gen). |
| `gcloud builds triggers create manual` | `--repo-type=REPO_TYPE` | REQUIRED FLAGS | Type of the repository (1st gen). |
| `gcloud builds triggers create manual` | `--github-enterprise-config=GITHUB_ENTERPRISE_CONFIG` | REQUIRED FLAGS | The resource name of the GitHub Enterprise config that should be applied to this source (1st gen). |
| `gcloud builds triggers create pubsub` | `--trigger-config=PATH` | REQUIRED FLAGS | Path to Build Trigger config file (JSON or YAML format). |
| `gcloud builds triggers create pubsub` | `--topic=TOPIC` | REQUIRED FLAGS | The topic to which this trigger should subscribe. |
| `gcloud builds triggers create pubsub` | `--description=DESCRIPTION` | REQUIRED FLAGS | Build trigger description. |
| `gcloud builds triggers create pubsub` | `--name=NAME` | REQUIRED FLAGS | Build trigger name. |
| `gcloud builds triggers create pubsub` | `--region=REGION` | REQUIRED FLAGS | The region of the Cloud Build Service to use. |
| `gcloud builds triggers create pubsub` | `--[no-]require-approval` | REQUIRED FLAGS | Require manual approval for triggered builds. |
| `gcloud builds triggers create pubsub` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The service account used for all user-controlled operations including UpdateBuildTrigger, RunBuildTrigger, CreateBuild, and CancelBuild. |
| `gcloud builds triggers create pubsub` | `--subscription-filter=SUBSCRIPTION_FILTER` | REQUIRED FLAGS | CEL filter expression for the trigger. |
| `gcloud builds triggers create pubsub` | `--substitutions=[KEY=VALUE,...]` | REQUIRED FLAGS | Parameters to be substituted in the build specification. |
| `gcloud builds triggers create pubsub` | `--build-config=PATH` | REQUIRED FLAGS | Path to a YAML or JSON file containing the build configuration in the repository. |
| `gcloud builds triggers create pubsub` | `--inline-config=PATH` | REQUIRED FLAGS | Local path to a YAML or JSON file containing a build configuration. |
| `gcloud builds triggers create pubsub` | `--dockerfile=DOCKERFILE` | REQUIRED FLAGS | Path of Dockerfile to use for builds in the repository. |
| `gcloud builds triggers create pubsub` | `--dockerfile-dir=DOCKERFILE_DIR` | REQUIRED FLAGS | Location of the directory containing the Dockerfile in the repository. Default: "/". |
| `gcloud builds triggers create pubsub` | `--dockerfile-image=DOCKERFILE_IMAGE` | REQUIRED FLAGS | Docker image name to build. |
| `gcloud builds triggers create pubsub` | `--branch=BRANCH` | REQUIRED FLAGS | Branch to build. |
| `gcloud builds triggers create pubsub` | `--tag=TAG` | REQUIRED FLAGS | Tag to build. |
| `gcloud builds triggers create pubsub` | `--repository=REPOSITORY` | REQUIRED FLAGS | Repository resource (2nd gen) to use, in the format "projects/\*/locations/\*/connections/\*/repositories/". |
| `gcloud builds triggers create pubsub` | `--repo=REPO` | REQUIRED FLAGS | URI of the repository (1st gen). |
| `gcloud builds triggers create pubsub` | `--repo-type=REPO_TYPE` | REQUIRED FLAGS | Type of the repository (1st gen). |
| `gcloud builds triggers create pubsub` | `--github-enterprise-config=GITHUB_ENTERPRISE_CONFIG` | REQUIRED FLAGS | The resource name of the GitHub Enterprise config that should be applied to this source (1st gen). |
| `gcloud builds triggers create webhook` | `--trigger-config=PATH` | REQUIRED FLAGS | Path to Build Trigger config file (JSON or YAML format). |
| `gcloud builds triggers create webhook` | `--secret=SECRET` | REQUIRED FLAGS | The full path of the secret version required to validate webhook requests against this trigger. |
| `gcloud builds triggers create webhook` | `--description=DESCRIPTION` | REQUIRED FLAGS | Build trigger description. |
| `gcloud builds triggers create webhook` | `--name=NAME` | REQUIRED FLAGS | Build trigger name. |
| `gcloud builds triggers create webhook` | `--region=REGION` | REQUIRED FLAGS | The region of the Cloud Build Service to use. |
| `gcloud builds triggers create webhook` | `--[no-]require-approval` | REQUIRED FLAGS | Require manual approval for triggered builds. |
| `gcloud builds triggers create webhook` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The service account used for all user-controlled operations including UpdateBuildTrigger, RunBuildTrigger, CreateBuild, and CancelBuild. |
| `gcloud builds triggers create webhook` | `--subscription-filter=SUBSCRIPTION_FILTER` | REQUIRED FLAGS | CEL filter expression for the trigger. |
| `gcloud builds triggers create webhook` | `--substitutions=[KEY=VALUE,...]` | REQUIRED FLAGS | Parameters to be substituted in the build specification. |
| `gcloud builds triggers create webhook` | `--build-config=PATH` | REQUIRED FLAGS | Path to a YAML or JSON file containing the build configuration in the repository. |
| `gcloud builds triggers create webhook` | `--inline-config=PATH` | REQUIRED FLAGS | Local path to a YAML or JSON file containing a build configuration. |
| `gcloud builds triggers create webhook` | `--dockerfile=DOCKERFILE` | REQUIRED FLAGS | Path of Dockerfile to use for builds in the repository. |
| `gcloud builds triggers create webhook` | `--dockerfile-dir=DOCKERFILE_DIR` | REQUIRED FLAGS | Location of the directory containing the Dockerfile in the repository. Default: "/". |
| `gcloud builds triggers create webhook` | `--dockerfile-image=DOCKERFILE_IMAGE` | REQUIRED FLAGS | Docker image name to build. |
| `gcloud builds triggers create webhook` | `--branch=BRANCH` | REQUIRED FLAGS | Branch to build. |
| `gcloud builds triggers create webhook` | `--tag=TAG` | REQUIRED FLAGS | Tag to build. |
| `gcloud builds triggers create webhook` | `--repository=REPOSITORY` | REQUIRED FLAGS | Repository resource (2nd gen) to use, in the format "projects/\*/locations/\*/connections/\*/repositories/". |
| `gcloud builds triggers create webhook` | `--repo=REPO` | REQUIRED FLAGS | URI of the repository (1st gen). |
| `gcloud builds triggers create webhook` | `--repo-type=REPO_TYPE` | REQUIRED FLAGS | Type of the repository (1st gen). |
| `gcloud builds triggers create webhook` | `--github-enterprise-config=GITHUB_ENTERPRISE_CONFIG` | REQUIRED FLAGS | The resource name of the GitHub Enterprise config that should be applied to this source (1st gen). |
| `gcloud beta builds triggers create developer-connect` | `--trigger-config=PATH` | REQUIRED FLAGS | Path to Build Trigger config file (JSON or YAML format). |
| `gcloud beta builds triggers create developer-connect` | `--description=DESCRIPTION` | REQUIRED FLAGS | Build trigger description. |
| `gcloud beta builds triggers create developer-connect` | `--git-repository-link=GIT_REPOSITORY_LINK` | REQUIRED FLAGS | Developer Connect resource to use, in the format "projects/\*/locations/\*/connections/\*/gitRepositoryLinks/". |
| `gcloud beta builds triggers create developer-connect` | `--ignored-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud beta builds triggers create developer-connect` | `--included-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud beta builds triggers create developer-connect` | `--name=NAME` | REQUIRED FLAGS | Build trigger name. |
| `gcloud beta builds triggers create developer-connect` | `--region=REGION` | REQUIRED FLAGS | The region of the Cloud Build Service to use. |
| `gcloud beta builds triggers create developer-connect` | `--[no-]require-approval` | REQUIRED FLAGS | Require manual approval for triggered builds. |
| `gcloud beta builds triggers create developer-connect` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The service account used for all user-controlled operations including UpdateBuildTrigger, RunBuildTrigger, CreateBuild, and CancelBuild. |
| `gcloud beta builds triggers create developer-connect` | `--substitutions=[KEY=VALUE,...]` | REQUIRED FLAGS | Parameters to be substituted in the build specification. |
| `gcloud beta builds triggers create developer-connect` | `--branch-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git branches to match. |
| `gcloud beta builds triggers create developer-connect` | `--tag-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git tags to match. |
| `gcloud beta builds triggers create developer-connect` | `--pull-request-pattern=REGEX` | REQUIRED FLAGS | Regular expression specifying which base git branch to match for pull request events. |
| `gcloud beta builds triggers create developer-connect` | `--comment-control=COMMENT_CONTROL` | REQUIRED FLAGS | Require a repository collaborator or owner to comment '/gcbrun' on a pull request before running the build. Default: "COMMENTS\_ENABLED". |
| `gcloud beta builds triggers create developer-connect` | `--build-config=PATH` | REQUIRED FLAGS | Path to a YAML or JSON file containing the build configuration in the repository. |
| `gcloud beta builds triggers create developer-connect` | `--inline-config=PATH` | REQUIRED FLAGS | Local path to a YAML or JSON file containing a build configuration. |
| `gcloud beta builds triggers create developer-connect` | `--dockerfile=DOCKERFILE` | REQUIRED FLAGS | Path of Dockerfile to use for builds in the repository. |
| `gcloud beta builds triggers create developer-connect` | `--dockerfile-image=DOCKERFILE_IMAGE` | REQUIRED FLAGS | Docker image name to build. |
| `gcloud beta builds triggers create developer-connect` | `--dockerfile-dir=DOCKERFILE_DIR` | REQUIRED FLAGS | Location of the directory containing the Dockerfile in the repository. Default: "/". |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `developer-connect` / `manual` / `pubsub` / `webhook` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CONNECTION_ID`, `REPOSITORY_ID`, `SECRET_ID`, `TOPIC_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the 2nd gen repository examples name a repository in `us-west1` but omit `--region`; without it (and without the `builds/region` property) the trigger is created in, or looked up in, `global`, and the `--region` description of `triggers create` says that a region must be specified for 2nd gen repositories ("global is not supported"); the runnable form adds `--region=us-west1`, the location in the repository name.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the examples omit the build configuration, which the SYNOPSIS requires (one of `--build-config`, `--inline-config` or `--dockerfile`; gcloud 593.0.0: "(--build-config | --inline-config | [--dockerfile ...]) must be specified"); the runnable form adds `--build-config=cloudbuild.yaml`, the value used by the other `builds triggers create` examples.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the second Pub/Sub example ("listens to topic my-topic") omits `--topic`, which the SYNOPSIS requires (gcloud 593.0.0: "--topic must be specified"); the runnable form adds `--topic=projects/PROJECT_ID/topics/TOPIC_ID`, the topic of the first example on this page.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Corrected from the official docs: the second `developer-connect` example (pull request trigger) in `gcloud help` passes `--repository`, but the SYNOPSIS and `## Options / Props` of this command have only `--git-repository-link` (gcloud 593.0.0); the example here uses `--git-repository-link`, as the first example does.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/builds/triggers/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
