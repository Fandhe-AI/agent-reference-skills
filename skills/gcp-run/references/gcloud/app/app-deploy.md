---
source: https://docs.cloud.google.com/sdk/gcloud/reference/app/deploy
---

# gcloud app deploy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud app deploy

Adapted (not in the official docs): in this help text, the `deploy` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app deploy - deploy the local code and/or configuration of your app
        to App Engine

SYNOPSIS
    gcloud app deploy [DEPLOYABLES ...] [--appyaml=APPYAML] [--bucket=BUCKET]
        [--no-cache] [--ignore-file=IGNORE_FILE] [--image-url=IMAGE_URL]
        [--no-promote] [--service-account=SERVICE_ACCOUNT]
        [--no-stop-previous-version] [--version=VERSION, -v VERSION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command is used to deploy both code and configuration to the App
    Engine server. As an input it takes one or more DEPLOYABLES that should be
    uploaded. A DEPLOYABLE can be a service's .yaml file or a configuration's
    .yaml file (for more information about configuration files specific to your
    App Engine environment, refer to
    https://cloud.google.com/appengine/docs/standard/configuration-files or
    https://cloud.google.com/appengine/docs/flexible/configuration-files).
    Note, for Java 8 Standard apps or Java 11/17/21 Standard apps using bundled
    services, you must add the path to the appengine-web.xml file inside the
    WEB-INF directory. gcloud app deploy skips files specified in the
    .gcloudignore file (see gcloud topic gcloudignore for more information).
    For Java 11 Standard, you can either use the yaml file, a Maven pom.xml, or
    a Gradle build.gradle. Alternatively, if the application is a single
    self-contained jar, you can give the path to the jar and a simple service
    configuration will be generated. You can deploy Java 11 Maven source
    projects by specifying the location of your project's pom.xml file, and it
    will be built and deployed using App Engine Buildpacks.

EXAMPLES
    To deploy a single service, run:

        $ gcloud app deploy ~/my_app/app.yaml \
            --project=PROJECT_ID

    To deploy an App Engine Standard Java8 service or a Java11 service using
    bundled services, run:

        $ gcloud app deploy ~/my_app/WEB-INF/appengine-web.xml \
            --project=PROJECT_ID

    To deploy an App Engine Standard Java11 single jar, run:

        $ gcloud app deploy ~/my_app/my_jar.jar \
            --project=PROJECT_ID

    To deploy an App Engine Standard Java11 Maven source project, run:

        $ gcloud app deploy ~/my_app/pom.xml \
            --project=PROJECT_ID

    To deploy an App Engine Standard Java11 Gradle source project, run:

        $ gcloud app deploy ~/my_app/build.gradle \
            --project=PROJECT_ID

    By default, the service is deployed to the current project configured via:

        $ gcloud config set core/project PROJECT

    To override this value for a single deployment, use the --project flag:

        $ gcloud app deploy ~/my_app/app.yaml --project=PROJECT

    To deploy multiple services, run:

        $ gcloud app deploy ~/my_app/app.yaml ~/my_app/another_service.yaml \
            --project=PROJECT_ID

    To change the default --promote behavior for your current environment, run:

        $ gcloud config set app/promote_by_default false

    To deploy a service that will run as a service account, run:

        $ gcloud app deploy ~/my_app/app.yaml \
            --service-account=SERVICE_ACCOUNT \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     [DEPLOYABLES ...]
        The yaml files for the services or configurations you want to deploy.
        If not given, defaults to app.yaml in the current directory. If that is
        not found, attempts to automatically generate necessary configuration
        files (such as app.yaml) in the current directory.

FLAGS
     --appyaml=APPYAML
        Deploy with a specific app.yaml that will replace the one defined in
        the DEPLOYABLE.

     --bucket=BUCKET
        The Google Cloud Storage bucket used to stage files associated with the
        deployment. If this argument is not specified, the application's
        default code bucket is used.

     --cache
        Enable caching mechanisms involved in the deployment process,
        particularly in the build step. Enabled by default, use --no-cache to
        disable.

     --ignore-file=IGNORE_FILE
        Override the .gcloudignore file and use the specified file instead.

     --image-url=IMAGE_URL
        (App Engine flexible environment only.) Deploy with a specific Docker
        image. Docker url must be from one of the valid Artifact Registry
        hostnames.

     --promote
        Promote the deployed version to receive all traffic. Overrides the
        default app/promote_by_default property value for this command
        invocation. Use --no-promote to disable.

     --service-account=SERVICE_ACCOUNT
        The service account that this deployed version will run as. If this
        argument is not specified, the App Engine default service account will
        be used for your current deployed version.

     --stop-previous-version
        Stop the previously running version when deploying a new version that
        receives all traffic.

        Note that if the version is running on an instance of an auto-scaled
        service in the App Engine Standard environment, using
        --stop-previous-version will not work and the previous version will
        continue to run because auto-scaled service instances are always
        running.

        Overrides the default app/stop_previous_version property value for this
        command invocation. Use --no-stop-previous-version to disable.

     --version=VERSION, -v VERSION
        The version of the app that will be created or replaced by this
        deployment. If you do not specify a version, one will be generated for
        you.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta app deploy
```

### gcloud beta app deploy

```text
NAME
    gcloud beta app deploy - deploy the local code and/or configuration of your
        app to App Engine

SYNOPSIS
    gcloud beta app deploy [DEPLOYABLES ...] [--appyaml=APPYAML]
        [--bucket=BUCKET] [--no-cache] [--ignore-file=IGNORE_FILE]
        [--image-url=IMAGE_URL] [--no-promote]
        [--service-account=SERVICE_ACCOUNT] [--no-stop-previous-version]
        [--version=VERSION, -v VERSION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud app deploy` | `[DEPLOYABLES ...]` | POSITIONAL ARGUMENTS | The yaml files for the services or configurations you want to deploy. (When it is omitted, the help says: "If not given, defaults to app.yaml in the current directory.") |
| `gcloud app deploy` | `--appyaml=APPYAML` | FLAGS | Deploy with a specific app.yaml that will replace the one defined in the DEPLOYABLE. |
| `gcloud app deploy` | `--bucket=BUCKET` | FLAGS | The Google Cloud Storage bucket used to stage files associated with the deployment. |
| `gcloud app deploy` | `--cache` | FLAGS | Enable caching mechanisms involved in the deployment process, particularly in the build step. |
| `gcloud app deploy` | `--ignore-file=IGNORE_FILE` | FLAGS | Override the .gcloudignore file and use the specified file instead. |
| `gcloud app deploy` | `--image-url=IMAGE_URL` | FLAGS | (App Engine flexible environment only.) Deploy with a specific Docker image. |
| `gcloud app deploy` | `--promote` | FLAGS | Promote the deployed version to receive all traffic. |
| `gcloud app deploy` | `--service-account=SERVICE_ACCOUNT` | FLAGS | The service account that this deployed version will run as. |
| `gcloud app deploy` | `--stop-previous-version` | FLAGS | Stop the previously running version when deploying a new version that receives all traffic. |
| `gcloud app deploy` | `--version=VERSION, -v VERSION` | FLAGS | The version of the app that will be created or replaced by this deployment. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `deploy` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/app/deploy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
