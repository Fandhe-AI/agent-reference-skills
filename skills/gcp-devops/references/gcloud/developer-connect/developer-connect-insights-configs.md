---
source: https://docs.cloud.google.com/sdk/gcloud/reference/developer-connect/insights-configs
---

# gcloud developer-connect insights-configs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud developer-connect insights-configs create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APPLICATION_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud developer-connect insights-configs create - create an insight config

SYNOPSIS
    gcloud developer-connect insights-configs create
        (INSIGHTS_CONFIG : --location=LOCATION)
        (--app-hub-application=APP_HUB_APPLICATION
          | --target-projects=[TARGET_PROJECTS,...])
        [--artifact-config=ARTIFACT_CONFIG_ITEM] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an insights config.

EXAMPLES
    To create an insights config with an apphub application, run:

        $ gcloud developer-connect insights-configs create \
            insights-config-name \
            --app-hub-application=projects/PROJECT_ID/locations/us-central1/applications/APPLICATION_ID \
            --project=PROJECT_ID \
            --location=LOCATION

    To create an insights config with projects, run:

        $ gcloud developer-connect insights-configs create \
            insights-config-name --target-projects=project1,project2 \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Insights config resource - The insights config to create. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument insights_config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSIGHTS_CONFIG
          ID of the insights_config or fully qualified identifier for the
          insights_config.

          To set the insightsConfigs attribute:
          + provide the argument insights_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The region of the insight config.

          To set the location attribute:
          + provide the argument insights_config on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --app-hub-application=APP_HUB_APPLICATION
          The App Hub application to which the insight config is associated.

       --target-projects=[TARGET_PROJECTS,...]
          A comma-separated list of target project IDs/numbers to which the
          insight config is associated.

          Format examples: --target-projects=123567890,my-project
          --target-projects=projects/1234567890,projects/my-project

OPTIONAL FLAGS
     --artifact-config=ARTIFACT_CONFIG_ITEM
        Specifies a single artifact configuration. This flag can be repeated
        for multiple configurations.

        Each configuration can be provided in a key-value format.

        Format examples:
        --artifact-config=uri={REGION}-docker.pkg.dev/my-project/my-repo/my-image,buildProject=my-project
        --artifact-config=[uri={REGION}-docker.pkg.dev/my-project/my-repo/my-image,buildProject=my-project]

        Supported keys within a configuration:
        * buildProject: String, e.g., my-project
        * uri: String, e.g.,
          {REGION}-docker.pkg.dev/my-project/my-repo/my-image

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha developer-connect insights-configs create

        $ gcloud beta developer-connect insights-configs create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud developer-connect insights-configs create insights-config-name \
    --app-hub-application=projects/PROJECT_ID/locations/us-central1/applications/APPLICATION_ID \
    --location=us-central1 \
    --project=PROJECT_ID

gcloud developer-connect insights-configs create insights-config-name \
    --target-projects=project1,project2 \
    --location=us-central1 \
    --project=PROJECT_ID
```

### gcloud developer-connect insights-configs delete

Adapted (not in the official docs): in this help text, the `gcloud developer-connect insights-configs delete` example adds the arguments that the SYNOPSIS requires (`INSIGHTS_CONFIG --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud developer-connect insights-configs delete - delete insightsConfigs

SYNOPSIS
    gcloud developer-connect insights-configs delete
        (INSIGHTS_CONFIG : --location=LOCATION) [--async] [--etag=ETAG]
        [--request-id=REQUEST_ID] [--validate-only] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an insightsConfig

EXAMPLES
    To delete the insightsConfig, run:

        $ gcloud developer-connect insights-configs delete INSIGHTS_CONFIG --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     InsightsConfig resource - Value for parent. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument insights_config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSIGHTS_CONFIG
          ID of the insightsConfig or fully qualified identifier for the
          insightsConfig.

          To set the insights_config attribute:
          + provide the argument insights_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the insightsConfig resource.

          To set the location attribute:
          + provide the argument insights_config on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --etag=ETAG
        This checksum is computed by the server based on the value of other
        fields, and may be sent on update and delete requests to ensure the
        client has an up-to-date value before proceeding.

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes after the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

     --validate-only
        If set, validate the request, but do not actually post it.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the developerconnect/v1 API. The full documentation for
    this API can be found at:
    http://cloud.google.com/developer-connect/docs/overview

NOTES
    These variants are also available:

        $ gcloud alpha developer-connect insights-configs delete

        $ gcloud beta developer-connect insights-configs delete
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud developer-connect insights-configs delete INSIGHTS_CONFIG_ID \
    --location=us-central1 \
    --project=PROJECT_ID
```

### gcloud developer-connect insights-configs deployment-events describe

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud developer-connect insights-configs deployment-events describe -
        describe a deploymentEvent

SYNOPSIS
    gcloud developer-connect insights-configs deployment-events describe
        (DEPLOYMENT_EVENT
          : --insights-config=INSIGHTS_CONFIG --location=LOCATION)
        [--show-details] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a deploymentEvent

EXAMPLES
    To describe a deploymentEvent, run:

        $ gcloud developer-connect insights-configs deployment-events \
          describe \
          projects/PROJECT/locations/LOCATION/insightsConfigs/INSIGHTS_CONFIG/deploymentEvents/DEPLOYMENT_EVENT

POSITIONAL ARGUMENTS
     DeploymentEvent resource - The deployment event to describe. Format:
     projects/{project}/locations/{location}/insightsConfigs/{insights_config}/deploymentEvents/{deployment_event}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument deployment_event on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DEPLOYMENT_EVENT
          ID of the deploymentEvent or fully qualified identifier for the
          deploymentEvent.

          To set the deployment_event attribute:
          + provide the argument deployment_event on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --insights-config=INSIGHTS_CONFIG
          The insightsConfig id of the deploymentEvent resource.

          To set the insights-config attribute:
          + provide the argument deployment_event on the command line with a
            fully specified name;
          + provide the argument --insights-config on the command line.

       --location=LOCATION
          The location id of the deploymentEvent resource.

          To set the location attribute:
          + provide the argument deployment_event on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --show-details
        If true, enriches the deployment event with vulnerability and package
        dependency details from Container Analysis.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the developerconnect/v1 API. The full documentation for
    this API can be found at:
    http://cloud.google.com/developer-connect/docs/overview

NOTES
    This variant is also available:

        $ gcloud alpha developer-connect insights-configs \
            deployment-events describe
```

### gcloud developer-connect insights-configs deployment-events list

Adapted (not in the official docs): in this help text, the `gcloud developer-connect insights-configs deployment-events list` example adds the arguments that the SYNOPSIS requires (`--insights-config=INSIGHTS_CONFIG --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud developer-connect insights-configs deployment-events list - list
        deploymentEvents

SYNOPSIS
    gcloud developer-connect insights-configs deployment-events list
        (--insights-config=INSIGHTS_CONFIG : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List deploymentEvents

EXAMPLES
    To list all deploymentEvents, run:

        $ gcloud developer-connect insights-configs deployment-events list --insights-config=INSIGHTS_CONFIG --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     InsightsConfig resource - The parent insights config that owns this
     collection of deployment events. Format:
     projects/{project}/locations/{location}/insightsConfigs/{insights_config}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --insights-config on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --insights-config=INSIGHTS_CONFIG
          ID of the insightsConfig or fully qualified identifier for the
          insightsConfig.

          To set the insights-config attribute:
          + provide the argument --insights-config on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The location id of the insightsConfig resource.

          To set the location attribute:
          + provide the argument --insights-config on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the developerconnect/v1 API. The full documentation for
    this API can be found at:
    http://cloud.google.com/developer-connect/docs/overview

NOTES
    This variant is also available:

        $ gcloud alpha developer-connect insights-configs \
            deployment-events list
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud developer-connect insights-configs deployment-events list \
    --insights-config=my-insights-config \
    --location=us-central1
```

### gcloud developer-connect insights-configs describe

Adapted (not in the official docs): in this help text, the `gcloud developer-connect insights-configs describe` example adds the arguments that the SYNOPSIS requires (`INSIGHTS_CONFIG --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud developer-connect insights-configs describe - describe
        insightsConfigs

SYNOPSIS
    gcloud developer-connect insights-configs describe
        (INSIGHTS_CONFIG : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an insightsConfig

EXAMPLES
    To describe the insightsConfig, run:

        $ gcloud developer-connect insights-configs describe INSIGHTS_CONFIG --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     InsightsConfig resource - Name of the resource. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument insights_config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSIGHTS_CONFIG
          ID of the insightsConfig or fully qualified identifier for the
          insightsConfig.

          To set the insights_config attribute:
          + provide the argument insights_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the insightsConfig resource.

          To set the location attribute:
          + provide the argument insights_config on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the developerconnect/v1 API. The full documentation for
    this API can be found at:
    http://cloud.google.com/developer-connect/docs/overview

NOTES
    These variants are also available:

        $ gcloud alpha developer-connect insights-configs describe

        $ gcloud beta developer-connect insights-configs describe
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud developer-connect insights-configs describe INSIGHTS_CONFIG_ID \
    --location=us-central1 \
    --project=PROJECT_ID
```

### gcloud developer-connect insights-configs list

Adapted (not in the official docs): in this help text, the `gcloud developer-connect insights-configs list` example adds the arguments that the SYNOPSIS requires (`--location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud developer-connect insights-configs list - list insightsConfigs

SYNOPSIS
    gcloud developer-connect insights-configs list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List insightsConfigs

EXAMPLES
    To list all insightsConfigs, run:

        $ gcloud developer-connect insights-configs list --location=LOCATION --project=PROJECT_ID

REQUIRED FLAGS
     Location resource - Parent value for ListInsightsConfigsRequest. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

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
    This command uses the developerconnect/v1 API. The full documentation for
    this API can be found at:
    http://cloud.google.com/developer-connect/docs/overview

NOTES
    These variants are also available:

        $ gcloud alpha developer-connect insights-configs list

        $ gcloud beta developer-connect insights-configs list
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud developer-connect insights-configs list \
    --location=us-central1
```

### gcloud developer-connect insights-configs update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud developer-connect insights-configs update - update the configuration
        of an insight config

SYNOPSIS
    gcloud developer-connect insights-configs update
        (INSIGHTS_CONFIG : --location=LOCATION)
        (--run-discovery
          --artifact-uri=ARTIFACT_URI --build-project=BUILD_PROJECT)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the configuration of an insights config.

EXAMPLES
    To update the state of an insights config, run:

        $ gcloud developer-connect insights-configs update \
            insights-config-name --run-discovery \
            --project=PROJECT_ID \
            --location=LOCATION

    To update the Artifact Analysis project for an artifact in an insights
    config, run:

        $ gcloud developer-connect insights-configs update \
            insights-config-name \
            --artifact-uri=us-{location}-docker.pkg.dev/my-project/my-artifact-repo/my-image --build-project={build_project} \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Insights config resource - The insights config to update. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument insights_config on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSIGHTS_CONFIG
          ID of the insights_config or fully qualified identifier for the
          insights_config.

          To set the insightsConfigs attribute:
          + provide the argument insights_config on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The region of the insight config.

          To set the location attribute:
          + provide the argument insights_config on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     Update the insight config.

     At least one of these must be specified:

       --run-discovery
          Sets the state of the insight config to PENDING and kicks off the
          discovery flow.

       --artifact-uri=ARTIFACT_URI
          Identifier for the specific artifact you want to update

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --build-project=BUILD_PROJECT
          The project ID of the project to where the artifact is built.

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

        $ gcloud alpha developer-connect insights-configs update

        $ gcloud beta developer-connect insights-configs update
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud developer-connect insights-configs update insights-config-name \
    --run-discovery \
    --location=us-central1 \
    --project=PROJECT_ID

gcloud developer-connect insights-configs update insights-config-name \
    --artifact-uri=us-central1-docker.pkg.dev/PROJECT_ID/REPOSITORY_ID/IMAGE_NAME \
    --build-project=BUILD_PROJECT_ID \
    --location=us-central1 \
    --project=PROJECT_ID
```

### gcloud beta developer-connect insights-configs create

```text
NAME
    gcloud beta developer-connect insights-configs create - create an insight
        config

SYNOPSIS
    gcloud beta developer-connect insights-configs create
        (INSIGHTS_CONFIG : --location=LOCATION)
        (--app-hub-application=APP_HUB_APPLICATION
          | --target-projects=[TARGET_PROJECTS,...])
        [--artifact-config=ARTIFACT_CONFIG_ITEM] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta developer-connect insights-configs delete

```text
NAME
    gcloud beta developer-connect insights-configs delete - delete
        insightsConfigs

SYNOPSIS
    gcloud beta developer-connect insights-configs delete
        (INSIGHTS_CONFIG : --location=LOCATION) [--async] [--etag=ETAG]
        [--request-id=REQUEST_ID] [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta developer-connect insights-configs describe

```text
NAME
    gcloud beta developer-connect insights-configs describe - describe
        insightsConfigs

SYNOPSIS
    gcloud beta developer-connect insights-configs describe
        (INSIGHTS_CONFIG : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta developer-connect insights-configs list

```text
NAME
    gcloud beta developer-connect insights-configs list - list insightsConfigs

SYNOPSIS
    gcloud beta developer-connect insights-configs list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta developer-connect insights-configs update

```text
NAME
    gcloud beta developer-connect insights-configs update - update the
        configuration of an insight config

SYNOPSIS
    gcloud beta developer-connect insights-configs update
        (INSIGHTS_CONFIG : --location=LOCATION)
        (--run-discovery
          --artifact-uri=ARTIFACT_URI --build-project=BUILD_PROJECT)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha developer-connect insights-configs create

```text
NAME
    gcloud alpha developer-connect insights-configs create - create an insight
        config

SYNOPSIS
    gcloud alpha developer-connect insights-configs create
        (INSIGHTS_CONFIG : --location=LOCATION)
        [--artifact-config=ARTIFACT_CONFIG_ITEM]
        [--app-hub-application=APP_HUB_APPLICATION
          | --target-projects=[TARGET_PROJECTS,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha developer-connect insights-configs delete

```text
NAME
    gcloud alpha developer-connect insights-configs delete - delete
        insightsConfigs

SYNOPSIS
    gcloud alpha developer-connect insights-configs delete
        (INSIGHTS_CONFIG : --location=LOCATION) [--async] [--etag=ETAG]
        [--request-id=REQUEST_ID] [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha developer-connect insights-configs deployment-events describe

```text
NAME
    gcloud alpha developer-connect insights-configs deployment-events describe
        - describe a deploymentEvent

SYNOPSIS
    gcloud alpha developer-connect insights-configs deployment-events describe
        (DEPLOYMENT_EVENT
          : --insights-config=INSIGHTS_CONFIG --location=LOCATION)
        [--show-details] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha developer-connect insights-configs deployment-events list

```text
NAME
    gcloud alpha developer-connect insights-configs deployment-events list -
        list deploymentEvents

SYNOPSIS
    gcloud alpha developer-connect insights-configs deployment-events list
        (--insights-config=INSIGHTS_CONFIG : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha developer-connect insights-configs describe

```text
NAME
    gcloud alpha developer-connect insights-configs describe - describe
        insightsConfigs

SYNOPSIS
    gcloud alpha developer-connect insights-configs describe
        (INSIGHTS_CONFIG : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha developer-connect insights-configs list

```text
NAME
    gcloud alpha developer-connect insights-configs list - list insightsConfigs

SYNOPSIS
    gcloud alpha developer-connect insights-configs list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha developer-connect insights-configs update

```text
NAME
    gcloud alpha developer-connect insights-configs update - update command for
        insight configurations in Alpha

SYNOPSIS
    gcloud alpha developer-connect insights-configs update
        (INSIGHTS_CONFIG : --location=LOCATION)
        (--run-discovery
          --artifact-uri=ARTIFACT_URI --build-project=BUILD_PROJECT)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud developer-connect insights-configs create` | `INSIGHTS_CONFIG` | POSITIONAL ARGUMENTS | ID of the insights\_config or fully qualified identifier for the insights\_config. |
| `gcloud developer-connect insights-configs create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The region of the insight config. |
| `gcloud developer-connect insights-configs create` | `--app-hub-application=APP_HUB_APPLICATION` | REQUIRED FLAGS | The App Hub application to which the insight config is associated. |
| `gcloud developer-connect insights-configs create` | `--target-projects=[TARGET_PROJECTS,...]` | REQUIRED FLAGS | A comma-separated list of target project IDs/numbers to which the insight config is associated. |
| `gcloud developer-connect insights-configs create` | `--artifact-config=ARTIFACT_CONFIG_ITEM` | OPTIONAL FLAGS | Specifies a single artifact configuration. |
| `gcloud developer-connect insights-configs delete` | `INSIGHTS_CONFIG` | POSITIONAL ARGUMENTS | ID of the insightsConfig or fully qualified identifier for the insightsConfig. |
| `gcloud developer-connect insights-configs delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the insightsConfig resource. |
| `gcloud developer-connect insights-configs delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud developer-connect insights-configs delete` | `--etag=ETAG` | FLAGS | This checksum is computed by the server based on the value of other fields, and may be sent on update and delete requests to ensure the client has an up-to-date value before proceeding. |
| `gcloud developer-connect insights-configs delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud developer-connect insights-configs delete` | `--validate-only` | FLAGS | If set, validate the request, but do not actually post it. |
| `gcloud developer-connect insights-configs deployment-events describe` | `DEPLOYMENT_EVENT` | POSITIONAL ARGUMENTS | ID of the deploymentEvent or fully qualified identifier for the deploymentEvent. |
| `gcloud developer-connect insights-configs deployment-events describe` | `--insights-config=INSIGHTS_CONFIG` | POSITIONAL ARGUMENTS | The insightsConfig id of the deploymentEvent resource. |
| `gcloud developer-connect insights-configs deployment-events describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the deploymentEvent resource. |
| `gcloud developer-connect insights-configs deployment-events describe` | `--show-details` | FLAGS | If true, enriches the deployment event with vulnerability and package dependency details from Container Analysis. |
| `gcloud developer-connect insights-configs deployment-events list` | `--insights-config=INSIGHTS_CONFIG` | REQUIRED FLAGS | ID of the insightsConfig or fully qualified identifier for the insightsConfig. |
| `gcloud developer-connect insights-configs deployment-events list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the insightsConfig resource. |
| `gcloud developer-connect insights-configs deployment-events list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud developer-connect insights-configs deployment-events list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud developer-connect insights-configs deployment-events list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud developer-connect insights-configs deployment-events list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud developer-connect insights-configs describe` | `INSIGHTS_CONFIG` | POSITIONAL ARGUMENTS | ID of the insightsConfig or fully qualified identifier for the insightsConfig. |
| `gcloud developer-connect insights-configs describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the insightsConfig resource. |
| `gcloud developer-connect insights-configs list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud developer-connect insights-configs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud developer-connect insights-configs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud developer-connect insights-configs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud developer-connect insights-configs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud developer-connect insights-configs list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud developer-connect insights-configs update` | `INSIGHTS_CONFIG` | POSITIONAL ARGUMENTS | ID of the insights\_config or fully qualified identifier for the insights\_config. |
| `gcloud developer-connect insights-configs update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The region of the insight config. |
| `gcloud developer-connect insights-configs update` | `--run-discovery` | REQUIRED FLAGS | Sets the state of the insight config to PENDING and kicks off the discovery flow. |
| `gcloud developer-connect insights-configs update` | `--artifact-uri=ARTIFACT_URI` | REQUIRED FLAGS | Identifier for the specific artifact you want to update |
| `gcloud developer-connect insights-configs update` | `--build-project=BUILD_PROJECT` | REQUIRED FLAGS | The project ID of the project to where the artifact is built. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`APPLICATION_ID`, `BUILD_PROJECT_ID`, `INSIGHTS_CONFIG_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (examples that give only the command): the examples of `gcloud developer-connect insights-configs delete` (added: `INSIGHTS_CONFIG --location=LOCATION`); `gcloud developer-connect insights-configs deployment-events list` (added: `--insights-config=INSIGHTS_CONFIG --location=LOCATION`); `gcloud developer-connect insights-configs describe` (added: `INSIGHTS_CONFIG --location=LOCATION`); `gcloud developer-connect insights-configs list` (added: `--location=LOCATION`) in `gcloud help` give only the command, without the arguments that the SYNOPSIS requires; the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `create` and `update` examples pass the short insights config name `insights-config-name` without `--location`, which the SYNOPSIS requires with a short name (`INSIGHTS_CONFIG : --location=LOCATION`); the location inside the `--app-hub-application` / artifact names is not used for the insights config; the runnable form adds `--location=us-central1`, the location of the other examples on this page.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `update` example writes the artifact URI host as `us-{location}-docker.pkg.dev` and the build project as `{build_project}`, template placeholders that are not valid values; the runnable form uses `us-central1-docker.pkg.dev` (an Artifact Registry host is `LOCATION-docker.pkg.dev`; `us-central1` is the location of the other examples on this page), and the placeholders `PROJECT_ID` / `REPOSITORY_ID` / `IMAGE_NAME` in the artifact URI and `BUILD_PROJECT_ID` for the build project.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example gives only the command, without the `--insights-config` and `--location` that the SYNOPSIS requires (gcloud 593.0.0: "argument (--insights-config : --location): Must be specified"); the runnable form adds sample values.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example gives only the command, without the `--location` that the SYNOPSIS requires (gcloud 593.0.0: "argument --location: Must be specified"); the runnable form adds sample values.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example gives only the command, without the insights config name and `--location` that the SYNOPSIS requires (gcloud 593.0.0: "argument (INSIGHTS_CONFIG : --location=LOCATION): Must be specified"); the runnable form adds sample values.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them); the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/developer-connect/insights-configs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
