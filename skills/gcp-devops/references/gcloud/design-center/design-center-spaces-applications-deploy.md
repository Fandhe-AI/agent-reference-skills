---
source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/applications/deploy
---

# gcloud design-center spaces applications deploy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud design-center spaces applications deploy

Adapted (not in the official docs): in this help text, the `deploy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APPLICATION_ID`, `SPACE_ID`, `WORKER_POOL_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud design-center spaces applications deploy - deploy an application

SYNOPSIS
    gcloud design-center spaces applications deploy
        (APPLICATION : --location=LOCATION --space=SPACE) [--async]
        [--create-sa] [--replace] [--service-account=SERVICE_ACCOUNT]
        [--worker-pool=WORKER_POOL] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deploy an application in a space.

EXAMPLES
    To deploy the application APPLICATION_ID in space SPACE_ID, project
    PROJECT_ID and location us-central1, run:

        $ gcloud design-center spaces applications deploy APPLICATION_ID \
          --space=SPACE_ID --project=PROJECT_ID --location=us-central1

    Or run:

        $ gcloud design-center spaces applications deploy \
          projects/PROJECT_ID/locations/us-central1/spaces/SPACE_ID/applications/APPLICATION_ID

    To deploy the application APPLICATION_ID in space SPACE_ID, project
    PROJECT_ID and location us-central1 and replace the existing deployment,
    run:

        $ gcloud design-center spaces applications deploy APPLICATION_ID \
          --space=SPACE_ID --project=PROJECT_ID --location=us-central1 \
          --replace

    To deploy the application APPLICATION_ID in space SPACE_ID, project
    PROJECT_ID and location us-central1 using a worker pool
    projects/PROJECT_ID/locations/us-central1/workerPools/WORKER_POOL_ID, run:

        $ gcloud design-center spaces applications deploy APPLICATION_ID \
          --space=SPACE_ID --project=PROJECT_ID --location=us-central1 \
          --worker-pool=projects/PROJECT_ID/locations/us-central1/workerPools/WORKER_POOL_ID

    To deploy the application APPLICATION_ID and create a new service account
    for the deployment, run:

        $ gcloud design-center spaces applications deploy APPLICATION_ID \
          --space=SPACE_ID --project=PROJECT_ID --location=us-central1 \
          --create-sa

    To deploy the application APPLICATION_ID and create a new service account
    and create a specific service account for the deployment, run:

        $ gcloud design-center spaces applications deploy APPLICATION_ID \
          --space=SPACE_ID --project=PROJECT_ID --location=us-central1 \
          --create-sa \
          --service-account=my-service-account@PROJECT_ID.iam.gserviceaccount.com

    To deploy the application APPLICATION_ID and use a specific service account
    for the deployment, run:

        $ gcloud design-center spaces applications deploy APPLICATION_ID \
          --space=SPACE_ID --project=PROJECT_ID --location=us-central1 \
          --service-account=projects/PROJECT_ID/serviceAccounts/my-service-account@PROJECT_ID.iam.gserviceaccount.com

    To deploy the application APPLICATION_ID in space SPACE_ID, project
    PROJECT_ID and location us-central1 asynchronously, run:

        $ gcloud design-center spaces applications deploy APPLICATION_ID \
          --space=SPACE_ID --project=PROJECT_ID --location=us-central1 \
          --async

POSITIONAL ARGUMENTS
     Application resource - The application to deploy IaC. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument APPLICATION on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       APPLICATION
          ID of the application or fully qualified identifier for the
          application.

          To set the application attribute:
          + provide the argument APPLICATION on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Cloud location for the application.

          To set the location attribute:
          + provide the argument APPLICATION on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --space=SPACE
          The ID of the space.

          To set the space attribute:
          + provide the argument APPLICATION on the command line with a fully
            specified name;
          + provide the argument --space on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --create-sa
        Create a new service account for the deployment.

     --replace
        Flag to update the existing deployment. If not set or false, deploy
        will fail if application state is in the DEPLOYED state.

     --service-account=SERVICE_ACCOUNT
        The service account to use for this deployment.

        * If provided, this service account will be used to execute the
          deployment process, taking precedence over any service_account
          specified on the Application resource.
        * The caller must have the "iam.serviceAccounts.actAs" permission on
          this service account.
        * If this field is omitted, the system will use the "service_account"
          defined within the Application resource.
        * If this field is omitted with --create-sa flag, the system will
          create a new and unique service_account and use it for the
          deployment.
        * We recommend that you provide a service account here or on the
          Application resource. If you don't provide a service account, the
          deployment will fail.
        * If the --create-sa flag is also provided, this value is the ID of a
          new service account to be created (e.g., my-new-sa).

        Format: projects/{PROJECT}/serviceAccounts/{EMAIL_ADDRESS} (when not
        using --create-sa)

     --worker-pool=WORKER_POOL
        The user-specified Worker Pool resource in which the Cloud Build job
        will execute. Format:
        projects/{project}/locations/{location}/workerPools/{workerPoolId} If
        this flag is omitted, the worker pool already defined on the
        application will be used. If no worker pool is defined on the
        application, the default Cloud Build worker pool is used. The worker
        pool must exist in the same region as the application.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha design-center spaces applications deploy
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud design-center spaces applications deploy projects/PROJECT_ID/locations/us-central1/spaces/SPACE_ID/applications/APPLICATION_ID

gcloud design-center spaces applications deploy APPLICATION_ID \
    --space=SPACE_ID \
    --project=PROJECT_ID \
    --location=us-central1 \
    --worker-pool=projects/PROJECT_ID/locations/us-central1/workerPools/WORKER_POOL_ID

gcloud design-center spaces applications deploy APPLICATION_ID \
    --space=SPACE_ID \
    --project=PROJECT_ID \
    --location=us-central1 \
    --create-sa \
    --service-account=my-service-account

gcloud design-center spaces applications deploy APPLICATION_ID \
    --space=SPACE_ID \
    --project=PROJECT_ID \
    --location=us-central1 \
    --service-account=projects/PROJECT_ID/serviceAccounts/my-service-account@PROJECT_ID.iam.gserviceaccount.com
```

### gcloud alpha design-center spaces applications deploy

```text
NAME
    gcloud alpha design-center spaces applications deploy - deploy an
        application

SYNOPSIS
    gcloud alpha design-center spaces applications deploy
        (APPLICATION : --location=LOCATION --space=SPACE) [--async]
        [--create-sa] [--replace] [--service-account=SERVICE_ACCOUNT]
        [--worker-pool=WORKER_POOL] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud design-center spaces applications deploy` | `APPLICATION` | POSITIONAL ARGUMENTS | ID of the application or fully qualified identifier for the application. |
| `gcloud design-center spaces applications deploy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the application. |
| `gcloud design-center spaces applications deploy` | `--space=SPACE` | POSITIONAL ARGUMENTS | The ID of the space. |
| `gcloud design-center spaces applications deploy` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud design-center spaces applications deploy` | `--create-sa` | FLAGS | Create a new service account for the deployment. |
| `gcloud design-center spaces applications deploy` | `--replace` | FLAGS | Flag to update the existing deployment. |
| `gcloud design-center spaces applications deploy` | `--service-account=SERVICE_ACCOUNT` | FLAGS | The service account to use for this deployment. |
| `gcloud design-center spaces applications deploy` | `--worker-pool=WORKER_POOL` | FLAGS | The user-specified Worker Pool resource in which the Cloud Build job will execute. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `deploy` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`APPLICATION_ID`, `SPACE_ID`, `WORKER_POOL_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example that creates "a specific service account" passes `--create-sa` with an email address (`my-service-account@my-project.iam.gserviceaccount.com` in the help text, `my-service-account@PROJECT_ID.iam.gserviceaccount.com` in the runnable form); the `--service-account` description on this page says that with `--create-sa` "this value is the ID of a new service account to be created (e.g., my-new-sa)", and the email format applies only "when not using --create-sa"; the runnable form passes the ID `my-service-account`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/applications/deploy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
