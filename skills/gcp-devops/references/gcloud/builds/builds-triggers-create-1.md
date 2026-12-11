---
source: https://docs.cloud.google.com/sdk/gcloud/reference/builds/triggers/create
---

# gcloud builds triggers create (part 1/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud builds triggers create bitbucket-cloud

Adapted (not in the official docs): in this help text, the `bitbucket-cloud` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds triggers create bitbucket-cloud - create a build trigger for
        a 2nd-gen Bitbucket Cloud repository

SYNOPSIS
    gcloud builds triggers create bitbucket-cloud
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

DESCRIPTION
    Create a build trigger for a 2nd-gen Bitbucket Cloud repository.

EXAMPLES
    To create a push trigger with a 2nd-gen repository for all branches:

        $ gcloud builds triggers create bitbucket-cloud \
            --name="my-trigger" \
            --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" \
            --repository="projects/PROJECT_ID/locations/us-central1/connections/myconn/repositories/myrepo" --branch-pattern=".*" \
            --build-config="cloudbuild.yaml" --region=us-central1 \
            --project=PROJECT_ID

    To create a pull request trigger with a 2nd-gen repository for main:

        $ gcloud builds triggers create bitbucket-cloud \
            --name="my-trigger" \
            --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" \
            --repository="projects/PROJECT_ID/locations/us-central1/connections/myconn/repositories/myrepo" --build-config="cloudbuild.yaml" \
            --pull-request-pattern="^main$" --region=us-central1 \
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

         --ignored-files=[GLOB,...]
            Glob filter. Changes only affecting ignored files won't trigger
            builds.

         --included-files=[GLOB,...]
            Glob filter. Changes affecting at least one included file will
            trigger builds.

         --name=NAME
            Build trigger name.

         --region=REGION
            The region of the Cloud Build Service to use. Must be set to a
            supported region name (e.g. us-central1). If unset, builds/region,
            which is the default region to use when working with Cloud Build
            resources, is used. If builds/region is unset, region is set to
            global. Note: Region must be specified in 2nd gen repo; global is
            not supported.

         --repository=REPOSITORY
            Repository resource (2nd gen) to use, in the format
            "projects/*/locations/*/connections/*/repositories/".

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

                $ gcloud builds triggers create bitbucket-cloud ... \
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

           --branch-pattern=REGEX
              A regular expression specifying which git branches to match.

              This pattern is used as a regular expression search for any
              incoming pushes. For example, --branch-pattern=foo will match
              "foo", "foobar", and "barfoo". Events on a branch that does not
              match will be ignored.

              The syntax of the regular expressions accepted is the syntax
              accepted by RE2 and described at
              https://github.com/google/re2/wiki/Syntax.

           --tag-pattern=REGEX
              A regular expression specifying which git tags to match.

              This pattern is used as a regular expression search for any
              incoming pushes. For example, --tag-pattern=foo will match "foo",
              "foobar", and "barfoo". Events on a tag that does not match will
              be ignored.

              The syntax of the regular expressions accepted is the syntax
              accepted by RE2 and described at
              https://github.com/google/re2/wiki/Syntax.

           Or at least one of these can be specified:

             Pull Request settings

             --pull-request-pattern=REGEX
                Regular expression specifying which base git branch to match
                for pull request events.

                This pattern is used as a regex search for the base branch (the
                branch you are trying to merge into) for pull request updates.
                For example, --pull-request-pattern=foo will match "foo",
                "foobar", and "barfoo".

                The syntax of the regular expressions accepted is the syntax
                accepted by RE2 and described at
                https://github.com/google/re2/wiki/Syntax.

                This flag argument must be specified if any of the other
                arguments in this group are specified.

             --comment-control=COMMENT_CONTROL; default="COMMENTS_ENABLED"
                Require a repository collaborator or owner to comment '/gcbrun'
                on a pull request before running the build. COMMENT_CONTROL
                must be one of:

                 COMMENTS_DISABLED
                    Do not require comments on Pull Requests before builds are
                    triggered.
                 COMMENTS_ENABLED
                    Enforce that repository owners or collaborators must
                    comment on Pull Requests before builds are triggered.
                 COMMENTS_ENABLED_FOR_EXTERNAL_CONTRIBUTORS_ONLY
                    Enforce that repository owners or collaborators must
                    comment on external contributors' Pull Requests before
                    builds are triggered.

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

             --dockerfile-image=DOCKERFILE_IMAGE
                Docker image name to build.

                This flag argument must be specified if any of the other
                arguments in this group are specified.

             --dockerfile-dir=DOCKERFILE_DIR; default="/"
                Location of the directory containing the Dockerfile in the
                repository.

                The directory will also be used as the Docker build context.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds triggers create bitbucket-cloud

        $ gcloud beta builds triggers create bitbucket-cloud
```

### gcloud builds triggers create bitbucket-data-center

Adapted (not in the official docs): in this help text, the `bitbucket-data-center` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds triggers create bitbucket-data-center - create a build
        trigger for a 2nd-gen Bitbucket Data Center repository

SYNOPSIS
    gcloud builds triggers create bitbucket-data-center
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

DESCRIPTION
    Create a build trigger for a 2nd-gen Bitbucket Data Center repository.

EXAMPLES
    To create a push trigger with a 2nd-gen repository for all branches:

        $ gcloud builds triggers create bitbucket-data-center \
            --name="my-trigger" \
            --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" \
            --repository="projects/PROJECT_ID/locations/us-central1/connections/myconn/repositories/myrepo" --branch-pattern=".*" \
            --build-config="cloudbuild.yaml" --region=us-central1 \
            --project=PROJECT_ID

    To create a pull request trigger with a 2nd-gen repository for main:

        $ gcloud builds triggers create bitbucket-data-center \
            --name="my-trigger" \
            --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" \
            --repository="projects/PROJECT_ID/locations/us-central1/connections/myconn/repositories/myrepo" --build-config="cloudbuild.yaml" \
            --pull-request-pattern="^main$" --region=us-central1 \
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

         --ignored-files=[GLOB,...]
            Glob filter. Changes only affecting ignored files won't trigger
            builds.

         --included-files=[GLOB,...]
            Glob filter. Changes affecting at least one included file will
            trigger builds.

         --name=NAME
            Build trigger name.

         --region=REGION
            The region of the Cloud Build Service to use. Must be set to a
            supported region name (e.g. us-central1). If unset, builds/region,
            which is the default region to use when working with Cloud Build
            resources, is used. If builds/region is unset, region is set to
            global. Note: Region must be specified in 2nd gen repo; global is
            not supported.

         --repository=REPOSITORY
            Repository resource (2nd gen) to use, in the format
            "projects/*/locations/*/connections/*/repositories/".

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

                $ gcloud builds triggers create bitbucket-data-center ... \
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

           --branch-pattern=REGEX
              A regular expression specifying which git branches to match.

              This pattern is used as a regular expression search for any
              incoming pushes. For example, --branch-pattern=foo will match
              "foo", "foobar", and "barfoo". Events on a branch that does not
              match will be ignored.

              The syntax of the regular expressions accepted is the syntax
              accepted by RE2 and described at
              https://github.com/google/re2/wiki/Syntax.

           --tag-pattern=REGEX
              A regular expression specifying which git tags to match.

              This pattern is used as a regular expression search for any
              incoming pushes. For example, --tag-pattern=foo will match "foo",
              "foobar", and "barfoo". Events on a tag that does not match will
              be ignored.

              The syntax of the regular expressions accepted is the syntax
              accepted by RE2 and described at
              https://github.com/google/re2/wiki/Syntax.

           Or at least one of these can be specified:

             Pull Request settings

             --pull-request-pattern=REGEX
                Regular expression specifying which base git branch to match
                for pull request events.

                This pattern is used as a regex search for the base branch (the
                branch you are trying to merge into) for pull request updates.
                For example, --pull-request-pattern=foo will match "foo",
                "foobar", and "barfoo".

                The syntax of the regular expressions accepted is the syntax
                accepted by RE2 and described at
                https://github.com/google/re2/wiki/Syntax.

                This flag argument must be specified if any of the other
                arguments in this group are specified.

             --comment-control=COMMENT_CONTROL; default="COMMENTS_ENABLED"
                Require a repository collaborator or owner to comment '/gcbrun'
                on a pull request before running the build. COMMENT_CONTROL
                must be one of:

                 COMMENTS_DISABLED
                    Do not require comments on Pull Requests before builds are
                    triggered.
                 COMMENTS_ENABLED
                    Enforce that repository owners or collaborators must
                    comment on Pull Requests before builds are triggered.
                 COMMENTS_ENABLED_FOR_EXTERNAL_CONTRIBUTORS_ONLY
                    Enforce that repository owners or collaborators must
                    comment on external contributors' Pull Requests before
                    builds are triggered.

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

             --dockerfile-image=DOCKERFILE_IMAGE
                Docker image name to build.

                This flag argument must be specified if any of the other
                arguments in this group are specified.

             --dockerfile-dir=DOCKERFILE_DIR; default="/"
                Location of the directory containing the Dockerfile in the
                repository.

                The directory will also be used as the Docker build context.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds triggers create bitbucket-data-center

        $ gcloud beta builds triggers create bitbucket-data-center
```

### gcloud builds triggers create bitbucketserver

Adapted (not in the official docs): in this help text, the `bitbucketserver` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BITBUCKET_SERVER_CONFIG_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds triggers create bitbucketserver - create a build trigger for
        a Bitbucket Server repository

SYNOPSIS
    gcloud builds triggers create bitbucketserver
        (--trigger-config=PATH
          | [--bitbucket-server-config-resource=BITBUCKET_SERVER_CONFIG_RESOURCE --project-key=PROJECT_KEY --repo-slug=REPO_SLUG (--branch-pattern=REGEX | --tag-pattern=REGEX | [--pull-request-pattern=REGEX : --comment-control=COMMENT_CONTROL; default="COMMENTS_ENABLED"]) (--build-config=PATH | --inline-config=PATH | [--dockerfile=DOCKERFILE : --dockerfile-dir=DOCKERFILE_DIR; default="/" --dockerfile-image=DOCKERFILE_IMAGE]) : --description=DESCRIPTION --ignored-files=[GLOB,
          ...] --included-files=[GLOB,...] --name=NAME --region=REGION
          --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --substitutions=[KEY=VALUE,...]])
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a build trigger for a Bitbucket Server repository.

EXAMPLES
    To create a push trigger for all branches:

        $ gcloud builds triggers create bitbucketserver \
            --name="my-trigger" \
            --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" \
            --project-key="GoogleCloudPlatform" \
            --repo-slug="cloud-builders" \
            --bitbucket-server-config-resource="projects/PROJECT_ID/locations/global/bitbucketServerConfigs/BITBUCKET_SERVER_CONFIG_ID" --branch-pattern=".*" \
            --build-config="cloudbuild.yaml" \
            --project=PROJECT_ID

    To create a pull request trigger for main:

        $ gcloud builds triggers create bitbucketserver \
            --name="my-trigger" \
            --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" \
            --project-key="GoogleCloudPlatform" \
            --repo-slug="cloud-builders" \
            --bitbucket-server-config-resource="projects/PROJECT_ID/locations/global/bitbucketServerConfigs/BITBUCKET_SERVER_CONFIG_ID" --pull-request-pattern="^main$" \
            --build-config="cloudbuild.yaml" \
            --project=PROJECT_ID

REQUIRED FLAGS
     Exactly one of these must be specified:

       --trigger-config=PATH
          Path to Build Trigger config file (JSON or YAML format). For more
          details, see
          https://cloud.google.com/cloud-build/docs/api/reference/rest/v1/projects.triggers#BuildTrigger

       Or at least one of these can be specified:

         Flag based trigger configuration

         --bitbucket-server-config-resource=BITBUCKET_SERVER_CONFIG_RESOURCE
            Bitbucket Server config resource name.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --project-key=PROJECT_KEY
            Bitbucket Server project key.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --repo-slug=REPO_SLUG
            Bitbucket Server repository slug.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --description=DESCRIPTION
            Build trigger description.

         --ignored-files=[GLOB,...]
            Glob filter. Changes only affecting ignored files won't trigger
            builds.

         --included-files=[GLOB,...]
            Glob filter. Changes affecting at least one included file will
            trigger builds.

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

                $ gcloud builds triggers create bitbucketserver ... \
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

           --branch-pattern=REGEX
              A regular expression specifying which git branches to match.

              This pattern is used as a regular expression search for any
              incoming pushes. For example, --branch-pattern=foo will match
              "foo", "foobar", and "barfoo". Events on a branch that does not
              match will be ignored.

              The syntax of the regular expressions accepted is the syntax
              accepted by RE2 and described at
              https://github.com/google/re2/wiki/Syntax.

           --tag-pattern=REGEX
              A regular expression specifying which git tags to match.

              This pattern is used as a regular expression search for any
              incoming pushes. For example, --tag-pattern=foo will match "foo",
              "foobar", and "barfoo". Events on a tag that does not match will
              be ignored.

              The syntax of the regular expressions accepted is the syntax
              accepted by RE2 and described at
              https://github.com/google/re2/wiki/Syntax.

           Or at least one of these can be specified:

             Pull Request settings

             --pull-request-pattern=REGEX
                Regular expression specifying which base git branch to match
                for pull request events.

                This pattern is used as a regex search for the base branch (the
                branch you are trying to merge into) for pull request updates.
                For example, --pull-request-pattern=foo will match "foo",
                "foobar", and "barfoo".

                The syntax of the regular expressions accepted is the syntax
                accepted by RE2 and described at
                https://github.com/google/re2/wiki/Syntax.

                This flag argument must be specified if any of the other
                arguments in this group are specified.

             --comment-control=COMMENT_CONTROL; default="COMMENTS_ENABLED"
                Require a repository collaborator or owner to comment '/gcbrun'
                on a pull request before running the build. COMMENT_CONTROL
                must be one of:

                 COMMENTS_DISABLED
                    Do not require comments on Pull Requests before builds are
                    triggered.
                 COMMENTS_ENABLED
                    Enforce that repository owners or collaborators must
                    comment on Pull Requests before builds are triggered.
                 COMMENTS_ENABLED_FOR_EXTERNAL_CONTRIBUTORS_ONLY
                    Enforce that repository owners or collaborators must
                    comment on external contributors' Pull Requests before
                    builds are triggered.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds triggers create bitbucketserver

        $ gcloud beta builds triggers create bitbucketserver
```

### gcloud builds triggers create cloud-source-repositories

Adapted (not in the official docs): in this help text, the `cloud-source-repositories` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds triggers create cloud-source-repositories - create a build
        trigger from a Cloud Source Repository

SYNOPSIS
    gcloud builds triggers create cloud-source-repositories
        (--trigger-config=PATH | [--repo=REPO (--branch-pattern=REGEX
          | --tag-pattern=REGEX) (--build-config=PATH | --inline-config=PATH
          | [--dockerfile=DOCKERFILE : --dockerfile-dir=DOCKERFILE_DIR;
          default="/" --dockerfile-image=DOCKERFILE_IMAGE])
          : --description=DESCRIPTION --ignored-files=[GLOB,...]
          --included-files=[GLOB,...] --name=NAME --region=REGION
          --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --substitutions=[KEY=VALUE,...]])
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a build trigger from a Cloud Source Repository.

EXAMPLES
    To create a push trigger for all branches:

        $ gcloud builds triggers create cloud-source-repositories \
            --name="my-trigger" \
            --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" --repo="my-repo" \
            --branch-pattern=".*" --build-config="cloudbuild.yaml" \
            --project=PROJECT_ID

REQUIRED FLAGS
     Exactly one of these must be specified:

       --trigger-config=PATH
          Path to Build Trigger config file (JSON or YAML format). For more
          details, see
          https://cloud.google.com/cloud-build/docs/api/reference/rest/v1/projects.triggers#BuildTrigger

       Or at least one of these can be specified:

         Flag based trigger configuration

         Repo resource - Cloud Source Repository. This represents a Cloud
         resource. (NOTE) Some attributes are not given arguments in this group
         but can be set in other ways.

         To set the project attribute:
          - provide the argument --repo on the command line with a fully
            specified name;
          - set the property core/project.

         This must be specified.

           --repo=REPO
              ID of the repo or fully qualified identifier for the repo.

              To set the repo attribute:
              o provide the argument --repo on the command line.

         --description=DESCRIPTION
            Build trigger description.

         --ignored-files=[GLOB,...]
            Glob filter. Changes only affecting ignored files won't trigger
            builds.

         --included-files=[GLOB,...]
            Glob filter. Changes affecting at least one included file will
            trigger builds.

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

                $ gcloud builds triggers create cloud-source-repositories ... \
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

           --branch-pattern=REGEX
              A regular expression specifying which git branches to match.

              This pattern is used as a regular expression search for any
              incoming pushes. For example, --branch-pattern=foo will match
              "foo", "foobar", and "barfoo". Events on a branch that does not
              match will be ignored.

              The syntax of the regular expressions accepted is the syntax
              accepted by RE2 and described at
              https://github.com/google/re2/wiki/Syntax.

           --tag-pattern=REGEX
              A regular expression specifying which git tags to match.

              This pattern is used as a regular expression search for any
              incoming pushes. For example, --tag-pattern=foo will match "foo",
              "foobar", and "barfoo". Events on a tag that does not match will
              be ignored.

              The syntax of the regular expressions accepted is the syntax
              accepted by RE2 and described at
              https://github.com/google/re2/wiki/Syntax.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds triggers create cloud-source-repositories

        $ gcloud beta builds triggers create cloud-source-repositories
```

### gcloud builds triggers create github

Adapted (not in the official docs): in this help text, the `github` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONNECTION_ID`, `REPOSITORY_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds triggers create github - create a build trigger for a GitHub
        repository

SYNOPSIS
    gcloud builds triggers create github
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

DESCRIPTION
    Create a build trigger for a GitHub repository.

EXAMPLES
    To create a push trigger with a 1st-gen repository for all branches:

        $ gcloud builds triggers create github --name="my-trigger" \
            --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" \
            --repo-owner="GoogleCloudPlatform" \
            --repo-name="cloud-builders" --branch-pattern=".*" \
            --build-config="cloudbuild.yaml" \
            --project=PROJECT_ID

    To create a pull request trigger with a 1st-gen repository for master:

        $ gcloud builds triggers create github --name="my-trigger" \
            --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" \
            --repo-owner="GoogleCloudPlatform" \
            --repo-name="cloud-builders" --pull-request-pattern="^master$" \
            --build-config="cloudbuild.yaml" \
            --project=PROJECT_ID

    To create a pull request trigger with a 2nd gen repository for master:

        $ gcloud builds triggers create github --name="my-trigger" \
            --repository=projects/PROJECT_ID/locations/us-central1/connections/CONNECTION_ID/repositories/REPOSITORY_ID \
            --pull-request-pattern="^master$" \
            --build-config="cloudbuild.yaml" --region=us-central1 \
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

         --ignored-files=[GLOB,...]
            Glob filter. Changes only affecting ignored files won't trigger
            builds.

         --include-logs-with-status
            Build logs will be sent back to GitHub as part of the checkrun
            result.

         --included-files=[GLOB,...]
            Glob filter. Changes affecting at least one included file will
            trigger builds.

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

                $ gcloud builds triggers create github ... \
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

           --branch-pattern=REGEX
              A regular expression specifying which git branches to match.

              This pattern is used as a regular expression search for any
              incoming pushes. For example, --branch-pattern=foo will match
              "foo", "foobar", and "barfoo". Events on a branch that does not
              match will be ignored.

              The syntax of the regular expressions accepted is the syntax
              accepted by RE2 and described at
              https://github.com/google/re2/wiki/Syntax.

           --tag-pattern=REGEX
              A regular expression specifying which git tags to match.

              This pattern is used as a regular expression search for any
              incoming pushes. For example, --tag-pattern=foo will match "foo",
              "foobar", and "barfoo". Events on a tag that does not match will
              be ignored.

              The syntax of the regular expressions accepted is the syntax
              accepted by RE2 and described at
              https://github.com/google/re2/wiki/Syntax.

           Or at least one of these can be specified:

             Pull Request settings

             --pull-request-pattern=REGEX
                A regular expression specifying which base git branch to match
                for pull request events.

                This pattern is used as a regex search for the base branch (the
                branch you are trying to merge into) for pull request updates.
                For example, --pull-request-pattern=foo will match "foo",
                "foobar", and "barfoo".

                The syntax of the regular expressions accepted is the syntax
                accepted by RE2 and described at
                https://github.com/google/re2/wiki/Syntax.

                This flag argument must be specified if any of the other
                arguments in this group are specified.

             --comment-control=COMMENT_CONTROL; default="COMMENTS_ENABLED"
                Require a repository collaborator or owner to comment '/gcbrun'
                on a pull request before running the build. COMMENT_CONTROL
                must be one of:

                 COMMENTS_DISABLED
                    Do not require comments on Pull Requests before builds are
                    triggered.
                 COMMENTS_ENABLED
                    Enforce that repository owners or collaborators must
                    comment on Pull Requests before builds are triggered.
                 COMMENTS_ENABLED_FOR_EXTERNAL_CONTRIBUTORS_ONLY
                    Enforce that repository owners or collaborators must
                    comment on external contributors' Pull Requests before
                    builds are triggered.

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

         Exactly one of these must be specified:

           --repository=REPOSITORY
              Repository resource (2nd gen) to use, in the format
              "projects/*/locations/*/connections/*/repositories/".

           Or at least one of these can be specified:

             1st-gen repository settings.

             --repo-name=REPO_NAME
                Name of the GitHub Repository (1st gen).

                This flag argument must be specified if any of the other
                arguments in this group are specified.

             --repo-owner=REPO_OWNER
                Owner of the GitHub Repository (1st gen).

                This flag argument must be specified if any of the other
                arguments in this group are specified.

             --enterprise-config=ENTERPRISE_CONFIG
                Resource name of the GitHub Enterprise config that should be
                applied to this installation.

                For example:
                "projects/{$project_id}/locations/{$location_id}/githubEnterpriseConfigs/{$config_id}

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds triggers create github

        $ gcloud beta builds triggers create github
```

### gcloud builds triggers create gitlab

Adapted (not in the official docs): in this help text, the `gitlab` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds triggers create gitlab - create a build trigger for a 2nd-gen
        GitLab repository

SYNOPSIS
    gcloud builds triggers create gitlab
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

DESCRIPTION
    Create a build trigger for a 2nd-gen GitLab repository.

EXAMPLES
    To create a push trigger with a 2nd-gen repository for all branches:

        $ gcloud builds triggers create gitlab --name="my-trigger" \
            --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" \
            --repository="projects/PROJECT_ID/locations/us-central1/connections/myconn/repositories/myrepo" --branch-pattern=".*" \
            --build-config="cloudbuild.yaml" --region=us-central1 \
            --project=PROJECT_ID

    To create a pull request trigger with a 2nd-gen repository for main:

        $ gcloud builds triggers create gitlab --name="my-trigger" \
            --service-account="projects/PROJECT_ID/serviceAccounts/my-byosa@PROJECT_ID.iam.gserviceaccount.com" \
            --repository="projects/PROJECT_ID/locations/us-central1/connections/myconn/repositories/myrepo" --build-config="cloudbuild.yaml" \
            --pull-request-pattern="^main$" --region=us-central1 \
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

         --ignored-files=[GLOB,...]
            Glob filter. Changes only affecting ignored files won't trigger
            builds.

         --included-files=[GLOB,...]
            Glob filter. Changes affecting at least one included file will
            trigger builds.

         --name=NAME
            Build trigger name.

         --region=REGION
            The region of the Cloud Build Service to use. Must be set to a
            supported region name (e.g. us-central1). If unset, builds/region,
            which is the default region to use when working with Cloud Build
            resources, is used. If builds/region is unset, region is set to
            global. Note: Region must be specified in 2nd gen repo; global is
            not supported.

         --repository=REPOSITORY
            Repository resource (2nd gen) to use, in the format
            "projects/*/locations/*/connections/*/repositories/".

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

                $ gcloud builds triggers create gitlab ... \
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

           --branch-pattern=REGEX
              A regular expression specifying which git branches to match.

              This pattern is used as a regular expression search for any
              incoming pushes. For example, --branch-pattern=foo will match
              "foo", "foobar", and "barfoo". Events on a branch that does not
              match will be ignored.

              The syntax of the regular expressions accepted is the syntax
              accepted by RE2 and described at
              https://github.com/google/re2/wiki/Syntax.

           --tag-pattern=REGEX
              A regular expression specifying which git tags to match.

              This pattern is used as a regular expression search for any
              incoming pushes. For example, --tag-pattern=foo will match "foo",
              "foobar", and "barfoo". Events on a tag that does not match will
              be ignored.

              The syntax of the regular expressions accepted is the syntax
              accepted by RE2 and described at
              https://github.com/google/re2/wiki/Syntax.

           Or at least one of these can be specified:

             Pull Request settings

             --pull-request-pattern=REGEX
                Regular expression specifying which base git branch to match
                for pull request events.

                This pattern is used as a regex search for the base branch (the
                branch you are trying to merge into) for pull request updates.
                For example, --pull-request-pattern=foo will match "foo",
                "foobar", and "barfoo".

                The syntax of the regular expressions accepted is the syntax
                accepted by RE2 and described at
                https://github.com/google/re2/wiki/Syntax.

                This flag argument must be specified if any of the other
                arguments in this group are specified.

             --comment-control=COMMENT_CONTROL; default="COMMENTS_ENABLED"
                Require a repository collaborator or owner to comment '/gcbrun'
                on a pull request before running the build. COMMENT_CONTROL
                must be one of:

                 COMMENTS_DISABLED
                    Do not require comments on Pull Requests before builds are
                    triggered.
                 COMMENTS_ENABLED
                    Enforce that repository owners or collaborators must
                    comment on Pull Requests before builds are triggered.
                 COMMENTS_ENABLED_FOR_EXTERNAL_CONTRIBUTORS_ONLY
                    Enforce that repository owners or collaborators must
                    comment on external contributors' Pull Requests before
                    builds are triggered.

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

             --dockerfile-image=DOCKERFILE_IMAGE
                Docker image name to build.

                This flag argument must be specified if any of the other
                arguments in this group are specified.

             --dockerfile-dir=DOCKERFILE_DIR; default="/"
                Location of the directory containing the Dockerfile in the
                repository.

                The directory will also be used as the Docker build context.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds triggers create gitlab

        $ gcloud beta builds triggers create gitlab
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud builds triggers create bitbucket-cloud` | `--trigger-config=PATH` | REQUIRED FLAGS | Path to Build Trigger config file (JSON or YAML format). |
| `gcloud builds triggers create bitbucket-cloud` | `--description=DESCRIPTION` | REQUIRED FLAGS | Build trigger description. |
| `gcloud builds triggers create bitbucket-cloud` | `--ignored-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers create bitbucket-cloud` | `--included-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers create bitbucket-cloud` | `--name=NAME` | REQUIRED FLAGS | Build trigger name. |
| `gcloud builds triggers create bitbucket-cloud` | `--region=REGION` | REQUIRED FLAGS | The region of the Cloud Build Service to use. |
| `gcloud builds triggers create bitbucket-cloud` | `--repository=REPOSITORY` | REQUIRED FLAGS | Repository resource (2nd gen) to use, in the format "projects/\*/locations/\*/connections/\*/repositories/". |
| `gcloud builds triggers create bitbucket-cloud` | `--[no-]require-approval` | REQUIRED FLAGS | Require manual approval for triggered builds. |
| `gcloud builds triggers create bitbucket-cloud` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The service account used for all user-controlled operations including UpdateBuildTrigger, RunBuildTrigger, CreateBuild, and CancelBuild. |
| `gcloud builds triggers create bitbucket-cloud` | `--substitutions=[KEY=VALUE,...]` | REQUIRED FLAGS | Parameters to be substituted in the build specification. |
| `gcloud builds triggers create bitbucket-cloud` | `--branch-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git branches to match. |
| `gcloud builds triggers create bitbucket-cloud` | `--tag-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git tags to match. |
| `gcloud builds triggers create bitbucket-cloud` | `--pull-request-pattern=REGEX` | REQUIRED FLAGS | Regular expression specifying which base git branch to match for pull request events. |
| `gcloud builds triggers create bitbucket-cloud` | `--comment-control=COMMENT_CONTROL` | REQUIRED FLAGS | Require a repository collaborator or owner to comment '/gcbrun' on a pull request before running the build. Default: "COMMENTS\_ENABLED". |
| `gcloud builds triggers create bitbucket-cloud` | `--build-config=PATH` | REQUIRED FLAGS | Path to a YAML or JSON file containing the build configuration in the repository. |
| `gcloud builds triggers create bitbucket-cloud` | `--inline-config=PATH` | REQUIRED FLAGS | Local path to a YAML or JSON file containing a build configuration. |
| `gcloud builds triggers create bitbucket-cloud` | `--dockerfile=DOCKERFILE` | REQUIRED FLAGS | Path of Dockerfile to use for builds in the repository. |
| `gcloud builds triggers create bitbucket-cloud` | `--dockerfile-image=DOCKERFILE_IMAGE` | REQUIRED FLAGS | Docker image name to build. |
| `gcloud builds triggers create bitbucket-cloud` | `--dockerfile-dir=DOCKERFILE_DIR` | REQUIRED FLAGS | Location of the directory containing the Dockerfile in the repository. Default: "/". |
| `gcloud builds triggers create bitbucket-data-center` | `--trigger-config=PATH` | REQUIRED FLAGS | Path to Build Trigger config file (JSON or YAML format). |
| `gcloud builds triggers create bitbucket-data-center` | `--description=DESCRIPTION` | REQUIRED FLAGS | Build trigger description. |
| `gcloud builds triggers create bitbucket-data-center` | `--ignored-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers create bitbucket-data-center` | `--included-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers create bitbucket-data-center` | `--name=NAME` | REQUIRED FLAGS | Build trigger name. |
| `gcloud builds triggers create bitbucket-data-center` | `--region=REGION` | REQUIRED FLAGS | The region of the Cloud Build Service to use. |
| `gcloud builds triggers create bitbucket-data-center` | `--repository=REPOSITORY` | REQUIRED FLAGS | Repository resource (2nd gen) to use, in the format "projects/\*/locations/\*/connections/\*/repositories/". |
| `gcloud builds triggers create bitbucket-data-center` | `--[no-]require-approval` | REQUIRED FLAGS | Require manual approval for triggered builds. |
| `gcloud builds triggers create bitbucket-data-center` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The service account used for all user-controlled operations including UpdateBuildTrigger, RunBuildTrigger, CreateBuild, and CancelBuild. |
| `gcloud builds triggers create bitbucket-data-center` | `--substitutions=[KEY=VALUE,...]` | REQUIRED FLAGS | Parameters to be substituted in the build specification. |
| `gcloud builds triggers create bitbucket-data-center` | `--branch-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git branches to match. |
| `gcloud builds triggers create bitbucket-data-center` | `--tag-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git tags to match. |
| `gcloud builds triggers create bitbucket-data-center` | `--pull-request-pattern=REGEX` | REQUIRED FLAGS | Regular expression specifying which base git branch to match for pull request events. |
| `gcloud builds triggers create bitbucket-data-center` | `--comment-control=COMMENT_CONTROL` | REQUIRED FLAGS | Require a repository collaborator or owner to comment '/gcbrun' on a pull request before running the build. Default: "COMMENTS\_ENABLED". |
| `gcloud builds triggers create bitbucket-data-center` | `--build-config=PATH` | REQUIRED FLAGS | Path to a YAML or JSON file containing the build configuration in the repository. |
| `gcloud builds triggers create bitbucket-data-center` | `--inline-config=PATH` | REQUIRED FLAGS | Local path to a YAML or JSON file containing a build configuration. |
| `gcloud builds triggers create bitbucket-data-center` | `--dockerfile=DOCKERFILE` | REQUIRED FLAGS | Path of Dockerfile to use for builds in the repository. |
| `gcloud builds triggers create bitbucket-data-center` | `--dockerfile-image=DOCKERFILE_IMAGE` | REQUIRED FLAGS | Docker image name to build. |
| `gcloud builds triggers create bitbucket-data-center` | `--dockerfile-dir=DOCKERFILE_DIR` | REQUIRED FLAGS | Location of the directory containing the Dockerfile in the repository. Default: "/". |
| `gcloud builds triggers create bitbucketserver` | `--trigger-config=PATH` | REQUIRED FLAGS | Path to Build Trigger config file (JSON or YAML format). |
| `gcloud builds triggers create bitbucketserver` | `--bitbucket-server-config-resource=BITBUCKET_SERVER_CONFIG_RESOURCE` | REQUIRED FLAGS | Bitbucket Server config resource name. |
| `gcloud builds triggers create bitbucketserver` | `--project-key=PROJECT_KEY` | REQUIRED FLAGS | Bitbucket Server project key. |
| `gcloud builds triggers create bitbucketserver` | `--repo-slug=REPO_SLUG` | REQUIRED FLAGS | Bitbucket Server repository slug. |
| `gcloud builds triggers create bitbucketserver` | `--description=DESCRIPTION` | REQUIRED FLAGS | Build trigger description. |
| `gcloud builds triggers create bitbucketserver` | `--ignored-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers create bitbucketserver` | `--included-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers create bitbucketserver` | `--name=NAME` | REQUIRED FLAGS | Build trigger name. |
| `gcloud builds triggers create bitbucketserver` | `--region=REGION` | REQUIRED FLAGS | The region of the Cloud Build Service to use. |
| `gcloud builds triggers create bitbucketserver` | `--[no-]require-approval` | REQUIRED FLAGS | Require manual approval for triggered builds. |
| `gcloud builds triggers create bitbucketserver` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The service account used for all user-controlled operations including UpdateBuildTrigger, RunBuildTrigger, CreateBuild, and CancelBuild. |
| `gcloud builds triggers create bitbucketserver` | `--substitutions=[KEY=VALUE,...]` | REQUIRED FLAGS | Parameters to be substituted in the build specification. |
| `gcloud builds triggers create bitbucketserver` | `--branch-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git branches to match. |
| `gcloud builds triggers create bitbucketserver` | `--tag-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git tags to match. |
| `gcloud builds triggers create bitbucketserver` | `--pull-request-pattern=REGEX` | REQUIRED FLAGS | Regular expression specifying which base git branch to match for pull request events. |
| `gcloud builds triggers create bitbucketserver` | `--comment-control=COMMENT_CONTROL` | REQUIRED FLAGS | Require a repository collaborator or owner to comment '/gcbrun' on a pull request before running the build. Default: "COMMENTS\_ENABLED". |
| `gcloud builds triggers create bitbucketserver` | `--build-config=PATH` | REQUIRED FLAGS | Path to a YAML or JSON file containing the build configuration in the repository. |
| `gcloud builds triggers create bitbucketserver` | `--inline-config=PATH` | REQUIRED FLAGS | Local path to a YAML or JSON file containing a build configuration. |
| `gcloud builds triggers create bitbucketserver` | `--dockerfile=DOCKERFILE` | REQUIRED FLAGS | Path of Dockerfile to use for builds in the repository. |
| `gcloud builds triggers create bitbucketserver` | `--dockerfile-dir=DOCKERFILE_DIR` | REQUIRED FLAGS | Location of the directory containing the Dockerfile in the repository. Default: "/". |
| `gcloud builds triggers create bitbucketserver` | `--dockerfile-image=DOCKERFILE_IMAGE` | REQUIRED FLAGS | Docker image name to build. |
| `gcloud builds triggers create cloud-source-repositories` | `--trigger-config=PATH` | REQUIRED FLAGS | Path to Build Trigger config file (JSON or YAML format). |
| `gcloud builds triggers create cloud-source-repositories` | `--repo=REPO` | REQUIRED FLAGS | ID of the repo or fully qualified identifier for the repo. |
| `gcloud builds triggers create cloud-source-repositories` | `--description=DESCRIPTION` | REQUIRED FLAGS | Build trigger description. |
| `gcloud builds triggers create cloud-source-repositories` | `--ignored-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers create cloud-source-repositories` | `--included-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers create cloud-source-repositories` | `--name=NAME` | REQUIRED FLAGS | Build trigger name. |
| `gcloud builds triggers create cloud-source-repositories` | `--region=REGION` | REQUIRED FLAGS | The region of the Cloud Build Service to use. |
| `gcloud builds triggers create cloud-source-repositories` | `--[no-]require-approval` | REQUIRED FLAGS | Require manual approval for triggered builds. |
| `gcloud builds triggers create cloud-source-repositories` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The service account used for all user-controlled operations including UpdateBuildTrigger, RunBuildTrigger, CreateBuild, and CancelBuild. |
| `gcloud builds triggers create cloud-source-repositories` | `--substitutions=[KEY=VALUE,...]` | REQUIRED FLAGS | Parameters to be substituted in the build specification. |
| `gcloud builds triggers create cloud-source-repositories` | `--branch-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git branches to match. |
| `gcloud builds triggers create cloud-source-repositories` | `--tag-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git tags to match. |
| `gcloud builds triggers create cloud-source-repositories` | `--build-config=PATH` | REQUIRED FLAGS | Path to a YAML or JSON file containing the build configuration in the repository. |
| `gcloud builds triggers create cloud-source-repositories` | `--inline-config=PATH` | REQUIRED FLAGS | Local path to a YAML or JSON file containing a build configuration. |
| `gcloud builds triggers create cloud-source-repositories` | `--dockerfile=DOCKERFILE` | REQUIRED FLAGS | Path of Dockerfile to use for builds in the repository. |
| `gcloud builds triggers create cloud-source-repositories` | `--dockerfile-dir=DOCKERFILE_DIR` | REQUIRED FLAGS | Location of the directory containing the Dockerfile in the repository. Default: "/". |
| `gcloud builds triggers create cloud-source-repositories` | `--dockerfile-image=DOCKERFILE_IMAGE` | REQUIRED FLAGS | Docker image name to build. |
| `gcloud builds triggers create github` | `--trigger-config=PATH` | REQUIRED FLAGS | Path to Build Trigger config file (JSON or YAML format). |
| `gcloud builds triggers create github` | `--description=DESCRIPTION` | REQUIRED FLAGS | Build trigger description. |
| `gcloud builds triggers create github` | `--ignored-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers create github` | `--include-logs-with-status` | REQUIRED FLAGS | Build logs will be sent back to GitHub as part of the checkrun result. |
| `gcloud builds triggers create github` | `--included-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers create github` | `--name=NAME` | REQUIRED FLAGS | Build trigger name. |
| `gcloud builds triggers create github` | `--region=REGION` | REQUIRED FLAGS | The region of the Cloud Build Service to use. |
| `gcloud builds triggers create github` | `--[no-]require-approval` | REQUIRED FLAGS | Require manual approval for triggered builds. |
| `gcloud builds triggers create github` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The service account used for all user-controlled operations including UpdateBuildTrigger, RunBuildTrigger, CreateBuild, and CancelBuild. |
| `gcloud builds triggers create github` | `--substitutions=[KEY=VALUE,...]` | REQUIRED FLAGS | Parameters to be substituted in the build specification. |
| `gcloud builds triggers create github` | `--branch-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git branches to match. |
| `gcloud builds triggers create github` | `--tag-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git tags to match. |
| `gcloud builds triggers create github` | `--pull-request-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which base git branch to match for pull request events. |
| `gcloud builds triggers create github` | `--comment-control=COMMENT_CONTROL` | REQUIRED FLAGS | Require a repository collaborator or owner to comment '/gcbrun' on a pull request before running the build. Default: "COMMENTS\_ENABLED". |
| `gcloud builds triggers create github` | `--build-config=PATH` | REQUIRED FLAGS | Path to a YAML or JSON file containing the build configuration in the repository. |
| `gcloud builds triggers create github` | `--inline-config=PATH` | REQUIRED FLAGS | Local path to a YAML or JSON file containing a build configuration. |
| `gcloud builds triggers create github` | `--dockerfile=DOCKERFILE` | REQUIRED FLAGS | Path of Dockerfile to use for builds in the repository. |
| `gcloud builds triggers create github` | `--dockerfile-dir=DOCKERFILE_DIR` | REQUIRED FLAGS | Location of the directory containing the Dockerfile in the repository. Default: "/". |
| `gcloud builds triggers create github` | `--dockerfile-image=DOCKERFILE_IMAGE` | REQUIRED FLAGS | Docker image name to build. |
| `gcloud builds triggers create github` | `--repository=REPOSITORY` | REQUIRED FLAGS | Repository resource (2nd gen) to use, in the format "projects/\*/locations/\*/connections/\*/repositories/". |
| `gcloud builds triggers create github` | `--repo-name=REPO_NAME` | REQUIRED FLAGS | Name of the GitHub Repository (1st gen). |
| `gcloud builds triggers create github` | `--repo-owner=REPO_OWNER` | REQUIRED FLAGS | Owner of the GitHub Repository (1st gen). |
| `gcloud builds triggers create github` | `--enterprise-config=ENTERPRISE_CONFIG` | REQUIRED FLAGS | Resource name of the GitHub Enterprise config that should be applied to this installation. |
| `gcloud builds triggers create gitlab` | `--trigger-config=PATH` | REQUIRED FLAGS | Path to Build Trigger config file (JSON or YAML format). |
| `gcloud builds triggers create gitlab` | `--description=DESCRIPTION` | REQUIRED FLAGS | Build trigger description. |
| `gcloud builds triggers create gitlab` | `--ignored-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers create gitlab` | `--included-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers create gitlab` | `--name=NAME` | REQUIRED FLAGS | Build trigger name. |
| `gcloud builds triggers create gitlab` | `--region=REGION` | REQUIRED FLAGS | The region of the Cloud Build Service to use. |
| `gcloud builds triggers create gitlab` | `--repository=REPOSITORY` | REQUIRED FLAGS | Repository resource (2nd gen) to use, in the format "projects/\*/locations/\*/connections/\*/repositories/". |
| `gcloud builds triggers create gitlab` | `--[no-]require-approval` | REQUIRED FLAGS | Require manual approval for triggered builds. |
| `gcloud builds triggers create gitlab` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The service account used for all user-controlled operations including UpdateBuildTrigger, RunBuildTrigger, CreateBuild, and CancelBuild. |
| `gcloud builds triggers create gitlab` | `--substitutions=[KEY=VALUE,...]` | REQUIRED FLAGS | Parameters to be substituted in the build specification. |
| `gcloud builds triggers create gitlab` | `--branch-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git branches to match. |
| `gcloud builds triggers create gitlab` | `--tag-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git tags to match. |
| `gcloud builds triggers create gitlab` | `--pull-request-pattern=REGEX` | REQUIRED FLAGS | Regular expression specifying which base git branch to match for pull request events. |
| `gcloud builds triggers create gitlab` | `--comment-control=COMMENT_CONTROL` | REQUIRED FLAGS | Require a repository collaborator or owner to comment '/gcbrun' on a pull request before running the build. Default: "COMMENTS\_ENABLED". |
| `gcloud builds triggers create gitlab` | `--build-config=PATH` | REQUIRED FLAGS | Path to a YAML or JSON file containing the build configuration in the repository. |
| `gcloud builds triggers create gitlab` | `--inline-config=PATH` | REQUIRED FLAGS | Local path to a YAML or JSON file containing a build configuration. |
| `gcloud builds triggers create gitlab` | `--dockerfile=DOCKERFILE` | REQUIRED FLAGS | Path of Dockerfile to use for builds in the repository. |
| `gcloud builds triggers create gitlab` | `--dockerfile-image=DOCKERFILE_IMAGE` | REQUIRED FLAGS | Docker image name to build. |
| `gcloud builds triggers create gitlab` | `--dockerfile-dir=DOCKERFILE_DIR` | REQUIRED FLAGS | Location of the directory containing the Dockerfile in the repository. Default: "/". |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `bitbucket-cloud` / `bitbucket-data-center` / `bitbucketserver` / `cloud-source-repositories` / `github` / `gitlab` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`BITBUCKET_SERVER_CONFIG_ID`, `CONNECTION_ID`, `REPOSITORY_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/builds/triggers/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
