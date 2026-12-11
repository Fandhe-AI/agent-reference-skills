---
source: https://docs.cloud.google.com/sdk/gcloud/reference/builds/triggers/update
---

# gcloud builds triggers update (part 1/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud builds triggers update bitbucket-cloud

Adapted (not in the official docs): in this help text, the `bitbucket-cloud` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONNECTION_ID`, `REPOSITORY_ID`, `TRIGGER_ID`), and adds `--region=REGION`, which the SYNOPSIS requires; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds triggers update bitbucket-cloud - updates Bitbucket Cloud
        trigger used by Cloud Build

SYNOPSIS
    gcloud builds triggers update bitbucket-cloud (TRIGGER : --region=REGION)
        (--trigger-config=PATH | --description=DESCRIPTION
          --ignored-files=[GLOB,...] --included-files=[GLOB,...]
          --repository=REPOSITORY --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --branch-pattern=REGEX
          | --tag-pattern=REGEX | --comment-control=COMMENT_CONTROL
          --pull-request-pattern=REGEX --build-config=PATH
          | --inline-config=PATH
          | [--dockerfile=DOCKERFILE --dockerfile-image=DOCKERFILE_IMAGE
          : --dockerfile-dir=DOCKERFILE_DIR] --clear-substitutions
          | --remove-substitutions=[KEY,...]
          | --update-substitutions=[KEY=VALUE,...]) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates Bitbucket Cloud trigger used by Cloud Build.

EXAMPLES
    To update the branch pattern of the trigger:

        $ gcloud builds triggers update bitbucket-cloud TRIGGER_ID \
            --branch-pattern=".*" \
            --project=PROJECT_ID \
            --region=REGION

    To update the build config of the trigger:

        $ gcloud builds triggers update bitbucket-cloud TRIGGER_ID \
            --build-config="cloudbuild.yaml" \
            --project=PROJECT_ID \
            --region=REGION

    To update the substitutions of the trigger:

        $ gcloud builds triggers update bitbucket-cloud TRIGGER_ID \
            --update-substitutions=_REPO_NAME=my-repo,_BRANCH_NAME=master \
            --project=PROJECT_ID \
            --region=REGION

    To update the 2nd-gen repository resource of the trigger:

        $ gcloud builds triggers update bitbucket-cloud TRIGGER_ID \
            --repository=projects/PROJECT_ID/locations/us-west1/connections/CONNECTION_ID/repositories/REPOSITORY_ID \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Trigger resource - Build Trigger. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument TRIGGER on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TRIGGER
          ID of the trigger or fully qualified identifier for the trigger.

          To set the trigger attribute:
          + provide the argument TRIGGER on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The Cloud location for the trigger.

          To set the region attribute:
          + provide the argument TRIGGER on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property builds/region.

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

         At most one of these can be specified:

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

             --comment-control=COMMENT_CONTROL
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

             --pull-request-pattern=REGEX
                A regular expression specifying which base git branch to match
                for pull request events.

                This pattern is used as a regular expression search for the
                base branch (the branch you are trying to merge into) for pull
                request updates. For example, --pull-request-pattern=foo will
                match "foo", "foobar", and "barfoo".

                The syntax of the regular expressions accepted is the syntax
                accepted by RE2 and described at
                https://github.com/google/re2/wiki/Syntax.

         At most one of these can be specified:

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

             --dockerfile-dir=DOCKERFILE_DIR
                Location of the directory containing the Dockerfile in the
                repository.

                The directory will also be used as the Docker build context.

         At most one of these can be specified:

           --clear-substitutions
              Clear existing substitutions.

           --remove-substitutions=[KEY,...]
              Remove existing substitutions if present.

           --update-substitutions=[KEY=VALUE,...]
              Update or add to existing substitutions. Substitutions are
              parameters to be substituted or add in the build specification.

              For example (using some nonsensical substitution keys; all keys
              must begin with an underscore):

                  $ gcloud builds triggers update ...
                      --update-substitutions _FAVORITE_COLOR=blue,_NUM_CANDIES=10

              This will add the provided substitutions to the existing
              substitutions and results in a build where every occurrence of
              ${_FAVORITE_COLOR} in certain fields is replaced by "blue", and
              similarly for ${_NUM_CANDIES} and "10".

              Only the following built-in variables can be specified with the
              --substitutions flag: REPO_NAME, BRANCH_NAME, TAG_NAME,
              REVISION_ID, COMMIT_SHA, SHORT_SHA.

              For more details, see:
              https://cloud.google.com/build/docs/build-config-file-schema#substitutions

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds triggers update bitbucket-cloud

        $ gcloud beta builds triggers update bitbucket-cloud
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud builds triggers update bitbucket-cloud TRIGGER_ID \
    --repository=projects/PROJECT_ID/locations/us-west1/connections/CONNECTION_ID/repositories/REPOSITORY_ID \
    --region=us-west1 \
    --project=PROJECT_ID
```

### gcloud builds triggers update bitbucket-data-center

Adapted (not in the official docs): in this help text, the `bitbucket-data-center` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONNECTION_ID`, `REPOSITORY_ID`, `TRIGGER_ID`), and adds `--region=REGION`, which the SYNOPSIS requires; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds triggers update bitbucket-data-center - updates Bitbucket
        Data Center trigger used by Cloud Build

SYNOPSIS
    gcloud builds triggers update bitbucket-data-center
        (TRIGGER : --region=REGION)
        (--trigger-config=PATH | --description=DESCRIPTION
          --ignored-files=[GLOB,...] --included-files=[GLOB,...]
          --repository=REPOSITORY --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --branch-pattern=REGEX
          | --tag-pattern=REGEX | --comment-control=COMMENT_CONTROL
          --pull-request-pattern=REGEX --build-config=PATH
          | --inline-config=PATH
          | [--dockerfile=DOCKERFILE --dockerfile-image=DOCKERFILE_IMAGE
          : --dockerfile-dir=DOCKERFILE_DIR] --clear-substitutions
          | --remove-substitutions=[KEY,...]
          | --update-substitutions=[KEY=VALUE,...]) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates Bitbucket Data Center trigger used by Cloud Build.

EXAMPLES
    To update the branch pattern of the trigger:

        $ gcloud builds triggers update bitbucket-data-center TRIGGER_ID \
            --branch-pattern=".*" \
            --project=PROJECT_ID \
            --region=REGION

    To update the build config of the trigger:

        $ gcloud builds triggers update bitbucket-data-center TRIGGER_ID \
            --build-config="cloudbuild.yaml" \
            --project=PROJECT_ID \
            --region=REGION

    To update the substitutions of the trigger:

        $ gcloud builds triggers update bitbucket-data-center TRIGGER_ID \
            --update-substitutions=_REPO_NAME=my-repo,_BRANCH_NAME=master \
            --project=PROJECT_ID \
            --region=REGION

    To update the 2nd-gen repository resource of the trigger:

        $ gcloud builds triggers update bitbucket-data-center TRIGGER_ID \
            --repository=projects/PROJECT_ID/locations/us-west1/connections/CONNECTION_ID/repositories/REPOSITORY_ID \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Trigger resource - Build Trigger. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument TRIGGER on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TRIGGER
          ID of the trigger or fully qualified identifier for the trigger.

          To set the trigger attribute:
          + provide the argument TRIGGER on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The Cloud location for the trigger.

          To set the region attribute:
          + provide the argument TRIGGER on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property builds/region.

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

         At most one of these can be specified:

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

             --comment-control=COMMENT_CONTROL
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

             --pull-request-pattern=REGEX
                A regular expression specifying which base git branch to match
                for pull request events.

                This pattern is used as a regular expression search for the
                base branch (the branch you are trying to merge into) for pull
                request updates. For example, --pull-request-pattern=foo will
                match "foo", "foobar", and "barfoo".

                The syntax of the regular expressions accepted is the syntax
                accepted by RE2 and described at
                https://github.com/google/re2/wiki/Syntax.

         At most one of these can be specified:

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

             --dockerfile-dir=DOCKERFILE_DIR
                Location of the directory containing the Dockerfile in the
                repository.

                The directory will also be used as the Docker build context.

         At most one of these can be specified:

           --clear-substitutions
              Clear existing substitutions.

           --remove-substitutions=[KEY,...]
              Remove existing substitutions if present.

           --update-substitutions=[KEY=VALUE,...]
              Update or add to existing substitutions. Substitutions are
              parameters to be substituted or add in the build specification.

              For example (using some nonsensical substitution keys; all keys
              must begin with an underscore):

                  $ gcloud builds triggers update ...
                      --update-substitutions _FAVORITE_COLOR=blue,_NUM_CANDIES=10

              This will add the provided substitutions to the existing
              substitutions and results in a build where every occurrence of
              ${_FAVORITE_COLOR} in certain fields is replaced by "blue", and
              similarly for ${_NUM_CANDIES} and "10".

              Only the following built-in variables can be specified with the
              --substitutions flag: REPO_NAME, BRANCH_NAME, TAG_NAME,
              REVISION_ID, COMMIT_SHA, SHORT_SHA.

              For more details, see:
              https://cloud.google.com/build/docs/build-config-file-schema#substitutions

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds triggers update bitbucket-data-center

        $ gcloud beta builds triggers update bitbucket-data-center
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud builds triggers update bitbucket-data-center TRIGGER_ID \
    --repository=projects/PROJECT_ID/locations/us-west1/connections/CONNECTION_ID/repositories/REPOSITORY_ID \
    --region=us-west1 \
    --project=PROJECT_ID
```

### gcloud builds triggers update bitbucketserver

Adapted (not in the official docs): in this help text, the `bitbucketserver` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TRIGGER_ID`), and adds `--region=REGION`, which the SYNOPSIS requires; the example starts on its own line instead of after "trigger:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds triggers update bitbucketserver - updates Bitbucket Server
        trigger used by Cloud Build

SYNOPSIS
    gcloud builds triggers update bitbucketserver (TRIGGER : --region=REGION)
        (--trigger-config=PATH
          | --bitbucket-server-config-resource=BITBUCKET_SERVER_CONFIG_RESOURCE
          --description=DESCRIPTION --ignored-files=[GLOB,...]
          --included-files=[GLOB,...] --project-key=PROJECT_KEY
          --repo-slug=REPO_SLUG --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --branch-pattern=REGEX
          | --tag-pattern=REGEX | --comment-control=COMMENT_CONTROL;
          default="COMMENTS_ENABLED"
          --pull-request-pattern=REGEX --build-config=PATH
          | --inline-config=PATH
          | [--dockerfile=DOCKERFILE --dockerfile-image=DOCKERFILE_IMAGE
          : --dockerfile-dir=DOCKERFILE_DIR] --clear-substitutions
          | --remove-substitutions=[KEY,...]
          | --update-substitutions=[KEY=VALUE,...]) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates Bitbucket Server trigger used by Cloud Build.

EXAMPLES
    To update the branch pattern of the trigger:

        $ gcloud builds triggers update bitbucketserver TRIGGER_ID \
            --branch-pattern=".*" \
            --project=PROJECT_ID \
            --region=REGION

    To update the build config of the trigger:

        $ gcloud builds triggers update bitbucketserver TRIGGER_ID \
            --build-config="cloudbuild.yaml" \
            --project=PROJECT_ID \
            --region=REGION

    To update the substitutions of the trigger:

        $ gcloud builds triggers update bitbucketserver TRIGGER_ID \
            --update-substitutions=_REPO_NAME=my-repo,_BRANCH_NAME=master \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Trigger resource - Build Trigger. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument TRIGGER on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TRIGGER
          ID of the trigger or fully qualified identifier for the trigger.

          To set the trigger attribute:
          + provide the argument TRIGGER on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The Cloud location for the trigger.

          To set the region attribute:
          + provide the argument TRIGGER on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property builds/region.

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

         --description=DESCRIPTION
            Build trigger description.

         --ignored-files=[GLOB,...]
            Glob filter. Changes only affecting ignored files won't trigger
            builds.

         --included-files=[GLOB,...]
            Glob filter. Changes affecting at least one included file will
            trigger builds.

         --project-key=PROJECT_KEY
            Bitbucket Server project key.

         --repo-slug=REPO_SLUG
            Bitbucket Server repository slug.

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

         At most one of these can be specified:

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

             --pull-request-pattern=REGEX
                A regular expression specifying which base git branch to match
                for pull request events.

                This pattern is used as a regular expression search for the
                base branch (the branch you are trying to merge into) for pull
                request updates. For example, --pull-request-pattern=foo will
                match "foo", "foobar", and "barfoo".

                The syntax of the regular expressions accepted is the syntax
                accepted by RE2 and described at
                https://github.com/google/re2/wiki/Syntax.

         At most one of these can be specified:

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

             --dockerfile-dir=DOCKERFILE_DIR
                Location of the directory containing the Dockerfile in the
                repository.

                The directory will also be used as the Docker build context.

         At most one of these can be specified:

           --clear-substitutions
              Clear existing substitutions.

           --remove-substitutions=[KEY,...]
              Remove existing substitutions if present.

           --update-substitutions=[KEY=VALUE,...]
              Update or add to existing substitutions. Substitutions are
              parameters to be substituted or add in the build specification.

              For example (using some nonsensical substitution keys; all keys
              must begin with an underscore):

                  $ gcloud builds triggers update ...
                      --update-substitutions _FAVORITE_COLOR=blue,_NUM_CANDIES=10

              This will add the provided substitutions to the existing
              substitutions and results in a build where every occurrence of
              ${_FAVORITE_COLOR} in certain fields is replaced by "blue", and
              similarly for ${_NUM_CANDIES} and "10".

              Only the following built-in variables can be specified with the
              --substitutions flag: REPO_NAME, BRANCH_NAME, TAG_NAME,
              REVISION_ID, COMMIT_SHA, SHORT_SHA.

              For more details, see:
              https://cloud.google.com/build/docs/build-config-file-schema#substitutions

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds triggers update bitbucketserver

        $ gcloud beta builds triggers update bitbucketserver
```

### gcloud builds triggers update cloud-source-repositories

Adapted (not in the official docs): in this help text, the `cloud-source-repositories` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TRIGGER_ID`), and adds `--region=REGION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds triggers update cloud-source-repositories - updates Cloud
        Source Repositories trigger used by Cloud Build

SYNOPSIS
    gcloud builds triggers update cloud-source-repositories
        (TRIGGER : --region=REGION)
        (--trigger-config=PATH | --description=DESCRIPTION
          --ignored-files=[GLOB,...] --included-files=[GLOB,...] --repo=REPO
          --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --branch-pattern=REGEX
          | --tag-pattern=REGEX --build-config=PATH | --inline-config=PATH
          | [--dockerfile=DOCKERFILE --dockerfile-image=DOCKERFILE_IMAGE
          : --dockerfile-dir=DOCKERFILE_DIR] --clear-substitutions
          | --remove-substitutions=[KEY,...]
          | --update-substitutions=[KEY=VALUE,...]) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates Cloud Source Repositories trigger used by Cloud Build.

EXAMPLES
    To update the branch pattern of the trigger:

        $ gcloud builds triggers update cloud-source-repositories \
            TRIGGER_ID --branch-pattern=".*" \
            --project=PROJECT_ID \
            --region=REGION

    To update the build config of the trigger:

        $ gcloud builds triggers update cloud-source-repositories \
            TRIGGER_ID --build-config="cloudbuild.yaml" \
            --project=PROJECT_ID \
            --region=REGION

    To update the substitutions of the trigger:

        $ gcloud builds triggers update cloud-source-repositories \
            TRIGGER_ID \
            --update-substitutions=_REPO_NAME=my-repo,_BRANCH_NAME=master \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Trigger resource - Build Trigger. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument TRIGGER on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TRIGGER
          ID of the trigger or fully qualified identifier for the trigger.

          To set the trigger attribute:
          + provide the argument TRIGGER on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The Cloud location for the trigger.

          To set the region attribute:
          + provide the argument TRIGGER on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property builds/region.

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

         Repo resource - Cloud Source Repository. This represents a Cloud
         resource. (NOTE) Some attributes are not given arguments in this group
         but can be set in other ways.

         To set the project attribute:
          - provide the argument --repo on the command line with a fully
            specified name;
          - set the property core/project.

         --repo=REPO
            ID of the repo or fully qualified identifier for the repo.

            To set the repo attribute:
            - provide the argument --repo on the command line.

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

         At most one of these can be specified:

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

         At most one of these can be specified:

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

             --dockerfile-dir=DOCKERFILE_DIR
                Location of the directory containing the Dockerfile in the
                repository.

                The directory will also be used as the Docker build context.

         At most one of these can be specified:

           --clear-substitutions
              Clear existing substitutions.

           --remove-substitutions=[KEY,...]
              Remove existing substitutions if present.

           --update-substitutions=[KEY=VALUE,...]
              Update or add to existing substitutions. Substitutions are
              parameters to be substituted or add in the build specification.

              For example (using some nonsensical substitution keys; all keys
              must begin with an underscore):

                  $ gcloud builds triggers update ...
                      --update-substitutions _FAVORITE_COLOR=blue,_NUM_CANDIES=10

              This will add the provided substitutions to the existing
              substitutions and results in a build where every occurrence of
              ${_FAVORITE_COLOR} in certain fields is replaced by "blue", and
              similarly for ${_NUM_CANDIES} and "10".

              Only the following built-in variables can be specified with the
              --substitutions flag: REPO_NAME, BRANCH_NAME, TAG_NAME,
              REVISION_ID, COMMIT_SHA, SHORT_SHA.

              For more details, see:
              https://cloud.google.com/build/docs/build-config-file-schema#substitutions

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds triggers update cloud-source-repositories

        $ gcloud beta builds triggers update cloud-source-repositories
```

### gcloud builds triggers update github

Adapted (not in the official docs): in this help text, the `github` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TRIGGER_ID`), and adds `--region=REGION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds triggers update github - update GitHub trigger used by Cloud
        Build

SYNOPSIS
    gcloud builds triggers update github (TRIGGER : --region=REGION)
        (--trigger-config=PATH | --description=DESCRIPTION
          --ignored-files=[GLOB,...] --include-logs-with-status
          --included-files=[GLOB,...] --[no-]require-approval
          --service-account=SERVICE_ACCOUNT --branch-pattern=REGEX
          | --tag-pattern=REGEX | --comment-control=COMMENT_CONTROL;
          default="COMMENTS_ENABLED"
          --pull-request-pattern=REGEX --build-config=PATH
          | --inline-config=PATH
          | [--dockerfile=DOCKERFILE --dockerfile-image=DOCKERFILE_IMAGE
          : --dockerfile-dir=DOCKERFILE_DIR] --clear-substitutions
          | --remove-substitutions=[KEY,...]
          | --update-substitutions=[KEY=VALUE,...] --repository=REPOSITORY
          | --enterprise-config=ENTERPRISE_CONFIG
          --repo-name=REPO_NAME --repo-owner=REPO_OWNER) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update GitHub trigger used by Cloud Build.

EXAMPLES
    To update the branch pattern of the trigger:

        $ gcloud builds triggers update github TRIGGER_ID \
            --branch-pattern=".*" \
            --project=PROJECT_ID \
            --region=REGION

    To update the build config of the trigger:

        $ gcloud builds triggers update github TRIGGER_ID \
            --build-config="cloudbuild.yaml" \
            --project=PROJECT_ID \
            --region=REGION

    To update the substitutions of the trigger:

        $ gcloud builds triggers update github TRIGGER_ID \
            --update-substitutions=_REPO_NAME=my-repo,_BRANCH_NAME=master \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Trigger resource - Build Trigger. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument TRIGGER on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TRIGGER
          ID of the trigger or fully qualified identifier for the trigger.

          To set the trigger attribute:
          + provide the argument TRIGGER on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The Cloud location for the trigger.

          To set the region attribute:
          + provide the argument TRIGGER on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property builds/region.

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

         At most one of these can be specified:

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

         At most one of these can be specified:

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

             --dockerfile-dir=DOCKERFILE_DIR
                Location of the directory containing the Dockerfile in the
                repository.

                The directory will also be used as the Docker build context.

         At most one of these can be specified:

           --clear-substitutions
              Clear existing substitutions.

           --remove-substitutions=[KEY,...]
              Remove existing substitutions if present.

           --update-substitutions=[KEY=VALUE,...]
              Update or add to existing substitutions. Substitutions are
              parameters to be substituted or add in the build specification.

              For example (using some nonsensical substitution keys; all keys
              must begin with an underscore):

                  $ gcloud builds triggers update ...
                      --update-substitutions _FAVORITE_COLOR=blue,_NUM_CANDIES=10

              This will add the provided substitutions to the existing
              substitutions and results in a build where every occurrence of
              ${_FAVORITE_COLOR} in certain fields is replaced by "blue", and
              similarly for ${_NUM_CANDIES} and "10".

              Only the following built-in variables can be specified with the
              --substitutions flag: REPO_NAME, BRANCH_NAME, TAG_NAME,
              REVISION_ID, COMMIT_SHA, SHORT_SHA.

              For more details, see:
              https://cloud.google.com/build/docs/build-config-file-schema#substitutions

         At most one of these can be specified:

           --repository=REPOSITORY
              Repository resource (2nd gen) to use, in the format
              "projects/*/locations/*/connections/*/repositories/".

           Or at least one of these can be specified:

             --enterprise-config=ENTERPRISE_CONFIG
                Resource name of the GitHub Enterprise config that should be
                applied to this installation.

                For example:
                "projects/{$project_id}/locations/{$location_id}/githubEnterpriseConfigs/{$config_id}

             --repo-name=REPO_NAME
                Name of the GitHub Repository.

             --repo-owner=REPO_OWNER
                Owner of the GitHub Repository.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds triggers update github

        $ gcloud beta builds triggers update github
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud builds triggers update bitbucket-cloud` | `TRIGGER` | POSITIONAL ARGUMENTS | ID of the trigger or fully qualified identifier for the trigger. |
| `gcloud builds triggers update bitbucket-cloud` | `--region=REGION` | POSITIONAL ARGUMENTS | The Cloud location for the trigger. |
| `gcloud builds triggers update bitbucket-cloud` | `--trigger-config=PATH` | REQUIRED FLAGS | Path to Build Trigger config file (JSON or YAML format). |
| `gcloud builds triggers update bitbucket-cloud` | `--description=DESCRIPTION` | REQUIRED FLAGS | Build trigger description. |
| `gcloud builds triggers update bitbucket-cloud` | `--ignored-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers update bitbucket-cloud` | `--included-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers update bitbucket-cloud` | `--repository=REPOSITORY` | REQUIRED FLAGS | Repository resource (2nd gen) to use, in the format "projects/\*/locations/\*/connections/\*/repositories/". |
| `gcloud builds triggers update bitbucket-cloud` | `--[no-]require-approval` | REQUIRED FLAGS | Require manual approval for triggered builds. |
| `gcloud builds triggers update bitbucket-cloud` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The service account used for all user-controlled operations including UpdateBuildTrigger, RunBuildTrigger, CreateBuild, and CancelBuild. |
| `gcloud builds triggers update bitbucket-cloud` | `--branch-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git branches to match. |
| `gcloud builds triggers update bitbucket-cloud` | `--tag-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git tags to match. |
| `gcloud builds triggers update bitbucket-cloud` | `--comment-control=COMMENT_CONTROL` | REQUIRED FLAGS | Require a repository collaborator or owner to comment '/gcbrun' on a pull request before running the build. |
| `gcloud builds triggers update bitbucket-cloud` | `--pull-request-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which base git branch to match for pull request events. |
| `gcloud builds triggers update bitbucket-cloud` | `--build-config=PATH` | REQUIRED FLAGS | Path to a YAML or JSON file containing the build configuration in the repository. |
| `gcloud builds triggers update bitbucket-cloud` | `--inline-config=PATH` | REQUIRED FLAGS | Local path to a YAML or JSON file containing a build configuration. |
| `gcloud builds triggers update bitbucket-cloud` | `--dockerfile=DOCKERFILE` | REQUIRED FLAGS | Path of Dockerfile to use for builds in the repository. |
| `gcloud builds triggers update bitbucket-cloud` | `--dockerfile-image=DOCKERFILE_IMAGE` | REQUIRED FLAGS | Docker image name to build. |
| `gcloud builds triggers update bitbucket-cloud` | `--dockerfile-dir=DOCKERFILE_DIR` | REQUIRED FLAGS | Location of the directory containing the Dockerfile in the repository. |
| `gcloud builds triggers update bitbucket-cloud` | `--clear-substitutions` | REQUIRED FLAGS | Clear existing substitutions. |
| `gcloud builds triggers update bitbucket-cloud` | `--remove-substitutions=[KEY,...]` | REQUIRED FLAGS | Remove existing substitutions if present. |
| `gcloud builds triggers update bitbucket-cloud` | `--update-substitutions=[KEY=VALUE,...]` | REQUIRED FLAGS | Update or add to existing substitutions. |
| `gcloud builds triggers update bitbucket-data-center` | `TRIGGER` | POSITIONAL ARGUMENTS | ID of the trigger or fully qualified identifier for the trigger. |
| `gcloud builds triggers update bitbucket-data-center` | `--region=REGION` | POSITIONAL ARGUMENTS | The Cloud location for the trigger. |
| `gcloud builds triggers update bitbucket-data-center` | `--trigger-config=PATH` | REQUIRED FLAGS | Path to Build Trigger config file (JSON or YAML format). |
| `gcloud builds triggers update bitbucket-data-center` | `--description=DESCRIPTION` | REQUIRED FLAGS | Build trigger description. |
| `gcloud builds triggers update bitbucket-data-center` | `--ignored-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers update bitbucket-data-center` | `--included-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers update bitbucket-data-center` | `--repository=REPOSITORY` | REQUIRED FLAGS | Repository resource (2nd gen) to use, in the format "projects/\*/locations/\*/connections/\*/repositories/". |
| `gcloud builds triggers update bitbucket-data-center` | `--[no-]require-approval` | REQUIRED FLAGS | Require manual approval for triggered builds. |
| `gcloud builds triggers update bitbucket-data-center` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The service account used for all user-controlled operations including UpdateBuildTrigger, RunBuildTrigger, CreateBuild, and CancelBuild. |
| `gcloud builds triggers update bitbucket-data-center` | `--branch-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git branches to match. |
| `gcloud builds triggers update bitbucket-data-center` | `--tag-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git tags to match. |
| `gcloud builds triggers update bitbucket-data-center` | `--comment-control=COMMENT_CONTROL` | REQUIRED FLAGS | Require a repository collaborator or owner to comment '/gcbrun' on a pull request before running the build. |
| `gcloud builds triggers update bitbucket-data-center` | `--pull-request-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which base git branch to match for pull request events. |
| `gcloud builds triggers update bitbucket-data-center` | `--build-config=PATH` | REQUIRED FLAGS | Path to a YAML or JSON file containing the build configuration in the repository. |
| `gcloud builds triggers update bitbucket-data-center` | `--inline-config=PATH` | REQUIRED FLAGS | Local path to a YAML or JSON file containing a build configuration. |
| `gcloud builds triggers update bitbucket-data-center` | `--dockerfile=DOCKERFILE` | REQUIRED FLAGS | Path of Dockerfile to use for builds in the repository. |
| `gcloud builds triggers update bitbucket-data-center` | `--dockerfile-image=DOCKERFILE_IMAGE` | REQUIRED FLAGS | Docker image name to build. |
| `gcloud builds triggers update bitbucket-data-center` | `--dockerfile-dir=DOCKERFILE_DIR` | REQUIRED FLAGS | Location of the directory containing the Dockerfile in the repository. |
| `gcloud builds triggers update bitbucket-data-center` | `--clear-substitutions` | REQUIRED FLAGS | Clear existing substitutions. |
| `gcloud builds triggers update bitbucket-data-center` | `--remove-substitutions=[KEY,...]` | REQUIRED FLAGS | Remove existing substitutions if present. |
| `gcloud builds triggers update bitbucket-data-center` | `--update-substitutions=[KEY=VALUE,...]` | REQUIRED FLAGS | Update or add to existing substitutions. |
| `gcloud builds triggers update bitbucketserver` | `TRIGGER` | POSITIONAL ARGUMENTS | ID of the trigger or fully qualified identifier for the trigger. |
| `gcloud builds triggers update bitbucketserver` | `--region=REGION` | POSITIONAL ARGUMENTS | The Cloud location for the trigger. |
| `gcloud builds triggers update bitbucketserver` | `--trigger-config=PATH` | REQUIRED FLAGS | Path to Build Trigger config file (JSON or YAML format). |
| `gcloud builds triggers update bitbucketserver` | `--bitbucket-server-config-resource=BITBUCKET_SERVER_CONFIG_RESOURCE` | REQUIRED FLAGS | Bitbucket Server config resource name. |
| `gcloud builds triggers update bitbucketserver` | `--description=DESCRIPTION` | REQUIRED FLAGS | Build trigger description. |
| `gcloud builds triggers update bitbucketserver` | `--ignored-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers update bitbucketserver` | `--included-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers update bitbucketserver` | `--project-key=PROJECT_KEY` | REQUIRED FLAGS | Bitbucket Server project key. |
| `gcloud builds triggers update bitbucketserver` | `--repo-slug=REPO_SLUG` | REQUIRED FLAGS | Bitbucket Server repository slug. |
| `gcloud builds triggers update bitbucketserver` | `--[no-]require-approval` | REQUIRED FLAGS | Require manual approval for triggered builds. |
| `gcloud builds triggers update bitbucketserver` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The service account used for all user-controlled operations including UpdateBuildTrigger, RunBuildTrigger, CreateBuild, and CancelBuild. |
| `gcloud builds triggers update bitbucketserver` | `--branch-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git branches to match. |
| `gcloud builds triggers update bitbucketserver` | `--tag-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git tags to match. |
| `gcloud builds triggers update bitbucketserver` | `--comment-control=COMMENT_CONTROL` | REQUIRED FLAGS | Require a repository collaborator or owner to comment '/gcbrun' on a pull request before running the build. Default: "COMMENTS\_ENABLED". |
| `gcloud builds triggers update bitbucketserver` | `--pull-request-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which base git branch to match for pull request events. |
| `gcloud builds triggers update bitbucketserver` | `--build-config=PATH` | REQUIRED FLAGS | Path to a YAML or JSON file containing the build configuration in the repository. |
| `gcloud builds triggers update bitbucketserver` | `--inline-config=PATH` | REQUIRED FLAGS | Local path to a YAML or JSON file containing a build configuration. |
| `gcloud builds triggers update bitbucketserver` | `--dockerfile=DOCKERFILE` | REQUIRED FLAGS | Path of Dockerfile to use for builds in the repository. |
| `gcloud builds triggers update bitbucketserver` | `--dockerfile-image=DOCKERFILE_IMAGE` | REQUIRED FLAGS | Docker image name to build. |
| `gcloud builds triggers update bitbucketserver` | `--dockerfile-dir=DOCKERFILE_DIR` | REQUIRED FLAGS | Location of the directory containing the Dockerfile in the repository. |
| `gcloud builds triggers update bitbucketserver` | `--clear-substitutions` | REQUIRED FLAGS | Clear existing substitutions. |
| `gcloud builds triggers update bitbucketserver` | `--remove-substitutions=[KEY,...]` | REQUIRED FLAGS | Remove existing substitutions if present. |
| `gcloud builds triggers update bitbucketserver` | `--update-substitutions=[KEY=VALUE,...]` | REQUIRED FLAGS | Update or add to existing substitutions. |
| `gcloud builds triggers update cloud-source-repositories` | `TRIGGER` | POSITIONAL ARGUMENTS | ID of the trigger or fully qualified identifier for the trigger. |
| `gcloud builds triggers update cloud-source-repositories` | `--region=REGION` | POSITIONAL ARGUMENTS | The Cloud location for the trigger. |
| `gcloud builds triggers update cloud-source-repositories` | `--trigger-config=PATH` | REQUIRED FLAGS | Path to Build Trigger config file (JSON or YAML format). |
| `gcloud builds triggers update cloud-source-repositories` | `--description=DESCRIPTION` | REQUIRED FLAGS | Build trigger description. |
| `gcloud builds triggers update cloud-source-repositories` | `--ignored-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers update cloud-source-repositories` | `--included-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers update cloud-source-repositories` | `--repo=REPO` | REQUIRED FLAGS | ID of the repo or fully qualified identifier for the repo. |
| `gcloud builds triggers update cloud-source-repositories` | `--[no-]require-approval` | REQUIRED FLAGS | Require manual approval for triggered builds. |
| `gcloud builds triggers update cloud-source-repositories` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The service account used for all user-controlled operations including UpdateBuildTrigger, RunBuildTrigger, CreateBuild, and CancelBuild. |
| `gcloud builds triggers update cloud-source-repositories` | `--branch-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git branches to match. |
| `gcloud builds triggers update cloud-source-repositories` | `--tag-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git tags to match. |
| `gcloud builds triggers update cloud-source-repositories` | `--build-config=PATH` | REQUIRED FLAGS | Path to a YAML or JSON file containing the build configuration in the repository. |
| `gcloud builds triggers update cloud-source-repositories` | `--inline-config=PATH` | REQUIRED FLAGS | Local path to a YAML or JSON file containing a build configuration. |
| `gcloud builds triggers update cloud-source-repositories` | `--dockerfile=DOCKERFILE` | REQUIRED FLAGS | Path of Dockerfile to use for builds in the repository. |
| `gcloud builds triggers update cloud-source-repositories` | `--dockerfile-image=DOCKERFILE_IMAGE` | REQUIRED FLAGS | Docker image name to build. |
| `gcloud builds triggers update cloud-source-repositories` | `--dockerfile-dir=DOCKERFILE_DIR` | REQUIRED FLAGS | Location of the directory containing the Dockerfile in the repository. |
| `gcloud builds triggers update cloud-source-repositories` | `--clear-substitutions` | REQUIRED FLAGS | Clear existing substitutions. |
| `gcloud builds triggers update cloud-source-repositories` | `--remove-substitutions=[KEY,...]` | REQUIRED FLAGS | Remove existing substitutions if present. |
| `gcloud builds triggers update cloud-source-repositories` | `--update-substitutions=[KEY=VALUE,...]` | REQUIRED FLAGS | Update or add to existing substitutions. |
| `gcloud builds triggers update github` | `TRIGGER` | POSITIONAL ARGUMENTS | ID of the trigger or fully qualified identifier for the trigger. |
| `gcloud builds triggers update github` | `--region=REGION` | POSITIONAL ARGUMENTS | The Cloud location for the trigger. |
| `gcloud builds triggers update github` | `--trigger-config=PATH` | REQUIRED FLAGS | Path to Build Trigger config file (JSON or YAML format). |
| `gcloud builds triggers update github` | `--description=DESCRIPTION` | REQUIRED FLAGS | Build trigger description. |
| `gcloud builds triggers update github` | `--ignored-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers update github` | `--include-logs-with-status` | REQUIRED FLAGS | Build logs will be sent back to GitHub as part of the checkrun result. |
| `gcloud builds triggers update github` | `--included-files=[GLOB,...]` | REQUIRED FLAGS | Glob filter. |
| `gcloud builds triggers update github` | `--[no-]require-approval` | REQUIRED FLAGS | Require manual approval for triggered builds. |
| `gcloud builds triggers update github` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The service account used for all user-controlled operations including UpdateBuildTrigger, RunBuildTrigger, CreateBuild, and CancelBuild. |
| `gcloud builds triggers update github` | `--branch-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git branches to match. |
| `gcloud builds triggers update github` | `--tag-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which git tags to match. |
| `gcloud builds triggers update github` | `--comment-control=COMMENT_CONTROL` | REQUIRED FLAGS | Require a repository collaborator or owner to comment '/gcbrun' on a pull request before running the build. Default: "COMMENTS\_ENABLED". |
| `gcloud builds triggers update github` | `--pull-request-pattern=REGEX` | REQUIRED FLAGS | A regular expression specifying which base git branch to match for pull request events. |
| `gcloud builds triggers update github` | `--build-config=PATH` | REQUIRED FLAGS | Path to a YAML or JSON file containing the build configuration in the repository. |
| `gcloud builds triggers update github` | `--inline-config=PATH` | REQUIRED FLAGS | Local path to a YAML or JSON file containing a build configuration. |
| `gcloud builds triggers update github` | `--dockerfile=DOCKERFILE` | REQUIRED FLAGS | Path of Dockerfile to use for builds in the repository. |
| `gcloud builds triggers update github` | `--dockerfile-image=DOCKERFILE_IMAGE` | REQUIRED FLAGS | Docker image name to build. |
| `gcloud builds triggers update github` | `--dockerfile-dir=DOCKERFILE_DIR` | REQUIRED FLAGS | Location of the directory containing the Dockerfile in the repository. |
| `gcloud builds triggers update github` | `--clear-substitutions` | REQUIRED FLAGS | Clear existing substitutions. |
| `gcloud builds triggers update github` | `--remove-substitutions=[KEY,...]` | REQUIRED FLAGS | Remove existing substitutions if present. |
| `gcloud builds triggers update github` | `--update-substitutions=[KEY=VALUE,...]` | REQUIRED FLAGS | Update or add to existing substitutions. |
| `gcloud builds triggers update github` | `--repository=REPOSITORY` | REQUIRED FLAGS | Repository resource (2nd gen) to use, in the format "projects/\*/locations/\*/connections/\*/repositories/". |
| `gcloud builds triggers update github` | `--enterprise-config=ENTERPRISE_CONFIG` | REQUIRED FLAGS | Resource name of the GitHub Enterprise config that should be applied to this installation. |
| `gcloud builds triggers update github` | `--repo-name=REPO_NAME` | REQUIRED FLAGS | Name of the GitHub Repository. |
| `gcloud builds triggers update github` | `--repo-owner=REPO_OWNER` | REQUIRED FLAGS | Owner of the GitHub Repository. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `bitbucket-cloud` / `bitbucket-data-center` / `bitbucketserver` / `cloud-source-repositories` / `github` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CONNECTION_ID`, `REPOSITORY_ID`, `TRIGGER_ID`), also in their descriptions. Examples that omit the `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION`.
- Corrected from the official docs: the help puts the `gcloud builds triggers update bitbucketserver` example on the same line as the sentence before it ("... trigger:        $ gcloud builds triggers update bitbucketserver ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the 2nd gen repository examples name a repository in `us-west1` but omit `--region`; without it (and without the `builds/region` property) the trigger is created in, or looked up in, `global`, and the `--region` description of `triggers create` says that a region must be specified for 2nd gen repositories ("global is not supported"); the runnable form adds `--region=us-west1`, the location in the repository name.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/builds/triggers/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
