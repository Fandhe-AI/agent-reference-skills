---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-http-proxies
---

# gcloud compute target-http-proxies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute target-http-proxies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute target-http-proxies create - create a target HTTP proxy

SYNOPSIS
    gcloud compute target-http-proxies create NAME --url-map=URL_MAP
        [--description=DESCRIPTION]
        [--http-keep-alive-timeout-sec=HTTP_KEEP_ALIVE_TIMEOUT_SEC]
        [--global | --region=REGION]
        [--global-url-map | --url-map-region=URL_MAP_REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-http-proxies create is used to create target HTTP
    proxies. A target HTTP proxy is referenced by one or more forwarding rules
    which specify the network traffic that the proxy is responsible for
    routing. The target HTTP proxy points to a URL map that defines the rules
    for routing the requests. The URL map's job is to map URLs to backend
    services which handle the actual requests.

EXAMPLES
    If there is an already-created URL map with the name URL_MAP, create a
    global target HTTP proxy pointing to this map by running:

        $ gcloud compute target-http-proxies create PROXY_NAME \
            --url-map=URL_MAP \
            --project=PROJECT_ID

    Create a regional target HTTP proxy by running:

        $ gcloud compute target-http-proxies create PROXY_NAME \
            --url-map=URL_MAP --region=REGION_NAME \
            --project=PROJECT_ID

    To create a proxy with a textual description, run:

        $ gcloud compute target-http-proxies create PROXY_NAME \
            --url-map=URL_MAP --description="default proxy" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the target HTTP proxy to create.

REQUIRED FLAGS
     --url-map=URL_MAP
        Existing name or URI of a URL map resource (for example, my-url-map)
        defining the mapping of URLs to backend services. Before you can refer
        to a URL map, you must create the URL map. To delete a URL map that a
        target proxy is referring to, you must first delete or update the
        target HTTP proxy.

OPTIONAL FLAGS
     --description=DESCRIPTION
        An optional, textual description for the target HTTP proxy.

     --http-keep-alive-timeout-sec=HTTP_KEEP_ALIVE_TIMEOUT_SEC
        Represents the maximum amount of time that a TCP connection can be idle
        between the (downstream) client and the target HTTP proxy. If an HTTP
        keepalive timeout is not specified, the default value is 610 seconds.
        For global external Application Load Balancers, the minimum allowed
        value is 5 seconds and the maximum allowed value is 1200 seconds.

     At most one of these can be specified:

       --global
          If set, the target HTTP proxy is global.

       --region=REGION
          Region of the target HTTP proxy to create. If not specified, you
          might be prompted to select a region (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/region property:

              $ gcloud config set compute/region REGION

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          To unset the property, run:

              $ gcloud config unset compute/region

          Alternatively, the region can be stored in the environment variable
          CLOUDSDK_COMPUTE_REGION.

     At most one of these can be specified:

       --global-url-map
          If set, the URL map specified by --url-map is a global resource
          rather than a regional one.

       --url-map-region=URL_MAP_REGION
          Google Cloud region of the regional URL map to operate on (for
          example, us-central1). Overrides the default compute/region property
          value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-http-proxies create

        $ gcloud beta compute target-http-proxies create
```

### gcloud compute target-http-proxies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute target-http-proxies delete - delete target HTTP proxies

SYNOPSIS
    gcloud compute target-http-proxies delete NAME [NAME ...]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-http-proxies delete deletes one or more target HTTP
    proxies.

EXAMPLES
    Delete a global target HTTP proxy by running:

        $ gcloud compute target-http-proxies delete PROXY_NAME \
            --project=PROJECT_ID

    Delete a regional target HTTP proxy by running:

        $ gcloud compute target-http-proxies delete PROXY_NAME \
            --region=REGION_NAME \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME [NAME ...]
        Names of the target HTTP proxies to delete.

FLAGS
     At most one of these can be specified:

       --global
          If set, the target HTTP proxies are global.

       --region=REGION
          Region of the target HTTP proxies to delete. If not specified, you
          might be prompted to select a region (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/region property:

              $ gcloud config set compute/region REGION

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          To unset the property, run:

              $ gcloud config unset compute/region

          Alternatively, the region can be stored in the environment variable
          CLOUDSDK_COMPUTE_REGION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-http-proxies delete

        $ gcloud beta compute target-http-proxies delete
```

### gcloud compute target-http-proxies describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute target-http-proxies describe - display detailed information
        about a target HTTP proxy

SYNOPSIS
    gcloud compute target-http-proxies describe NAME
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-http-proxies describe displays all data associated
    with a target HTTP proxy in a project.

EXAMPLES
    To describe a global target HTTP proxy, run:

        $ gcloud compute target-http-proxies describe PROXY_NAME \
            --project=PROJECT_ID

    To describe a regional target HTTP proxy, run:

        $ gcloud compute target-http-proxies describe PROXY_NAME \
            --region=REGION_NAME \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the target HTTP proxy to describe.

FLAGS
     At most one of these can be specified:

       --global
          If set, the target HTTP proxy is global.

       --region=REGION
          Region of the target HTTP proxy to describe. If not specified, you
          might be prompted to select a region (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/region property:

              $ gcloud config set compute/region REGION

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          To unset the property, run:

              $ gcloud config unset compute/region

          Alternatively, the region can be stored in the environment variable
          CLOUDSDK_COMPUTE_REGION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-http-proxies describe

        $ gcloud beta compute target-http-proxies describe
```

### gcloud compute target-http-proxies export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute target-http-proxies export - export a target HTTP proxy

SYNOPSIS
    gcloud compute target-http-proxies export NAME [--destination=DESTINATION]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Exports a target HTTP proxy's configuration to a file. This configuration
    can be imported at a later time.

EXAMPLES
    A target HTTP proxy can be exported by running:

        $ gcloud compute target-http-proxies export NAME \
            --destination=<path-to-file> \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the target HTTP proxy to export.

FLAGS
     --destination=DESTINATION
        Path to a YAML file where the configuration will be exported.
        Alternatively, you may omit this flag to write to standard output. For
        a schema describing the export/import format, see:
        $CLOUDSDKROOT/lib/googlecloudsdk/schemas/compute/v1/TargetHttpProxy.yaml.

     At most one of these can be specified:

       --global
          If set, the target HTTP proxy is global.

       --region=REGION
          Region of the target HTTP proxy to export. If not specified, you
          might be prompted to select a region (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/region property:

              $ gcloud config set compute/region REGION

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          To unset the property, run:

              $ gcloud config unset compute/region

          Alternatively, the region can be stored in the environment variable
          CLOUDSDK_COMPUTE_REGION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-http-proxies export

        $ gcloud beta compute target-http-proxies export
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud compute target-http-proxies export NAME \
    --destination=PATH_TO_FILE \
    --project=PROJECT_ID
```

### gcloud compute target-http-proxies import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute target-http-proxies import - import a target HTTP proxy

SYNOPSIS
    gcloud compute target-http-proxies import NAME [--source=SOURCE]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Imports a target HTTP proxy's configuration from a file.

EXAMPLES
    A target HTTP proxy can be imported by running:

        $ gcloud compute target-http-proxies import NAME \
            --source=<path-to-file> \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the target HTTP proxy to import.

FLAGS
     --source=SOURCE
        Path to a YAML file containing configuration export data.
        Alternatively, you may omit this flag to read from standard input. For
        a schema describing the export/import format, see:
        $CLOUDSDKROOT/lib/googlecloudsdk/schemas/compute/v1/TargetHttpProxy.yaml.

            Note: $CLOUDSDKROOT represents the Google Cloud CLI's installation directory.

     At most one of these can be specified:

       --global
          If set, the target HTTP proxy is global.

       --region=REGION
          Region of the target HTTP proxy to import. If not specified, you
          might be prompted to select a region (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/region property:

              $ gcloud config set compute/region REGION

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          To unset the property, run:

              $ gcloud config unset compute/region

          Alternatively, the region can be stored in the environment variable
          CLOUDSDK_COMPUTE_REGION.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-http-proxies import

        $ gcloud beta compute target-http-proxies import
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud compute target-http-proxies import NAME \
    --source=PATH_TO_FILE \
    --project=PROJECT_ID
```

### gcloud compute target-http-proxies list

```text
NAME
    gcloud compute target-http-proxies list - list Google Compute Engine target
        HTTP proxies

SYNOPSIS
    gcloud compute target-http-proxies list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--global | --regions=[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-http-proxies list displays all Google Compute Engine
    target HTTP proxies in a project.

    By default, global target HTTP proxies and target HTTP proxies from all
    regions are listed. The results can be narrowed down by providing the
    --global or --regions flag.

EXAMPLES
    To list all target HTTP proxies in a project in table form, run:

        $ gcloud compute target-http-proxies list

    To list the URIs of all target HTTP proxies in a project, run:

        $ gcloud compute target-http-proxies list --uri

    To list all global target HTTP proxies in a project, run:

        $ gcloud compute target-http-proxies list --global

    To list all target HTTP proxies in the us-central1 and europe-west1
    regions, given they are regional resources, run:

        $ gcloud compute target-http-proxies list \
            --filter="region:( europe-west1 us-central1 )"

POSITIONAL ARGUMENTS
     [NAME ...]
        (DEPRECATED) If provided, show details for the specified names and/or
        URIs of resources.

        Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )"
        instead.

FLAGS
     --regexp=REGEXP, -r REGEXP
        (DEPRECATED) Regular expression to filter the names of the results on.
        Any names that do not match the entire regular expression will be
        filtered out.

        Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.

     At most one of these can be specified:

       --global
          If provided, only global resources are shown.

       --regions=[REGION,...]
          If provided, only regional resources are shown. If arguments are
          provided, only resources from the given regions are shown.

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

        $ gcloud alpha compute target-http-proxies list

        $ gcloud beta compute target-http-proxies list
```

### gcloud compute target-http-proxies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute target-http-proxies update - update a target HTTP proxy

SYNOPSIS
    gcloud compute target-http-proxies update NAME --url-map=URL_MAP
        [--clear-http-keep-alive-timeout-sec
          | --http-keep-alive-timeout-sec=HTTP_KEEP_ALIVE_TIMEOUT_SEC]
        [--global | --region=REGION]
        [--global-url-map | --url-map-region=URL_MAP_REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-http-proxies update is used to change the URL map of
    existing target HTTP proxies. A target HTTP proxy is referenced by one or
    more forwarding rules which specify the network traffic that the proxy is
    responsible for routing. The target HTTP proxy points to a URL map that
    defines the rules for routing the requests. The URL map's job is to map
    URLs to backend services which handle the actual requests.

EXAMPLES
    If there is an already-created URL map with the name URL_MAP, update a
    global target HTTP proxy pointing to this map by running:

        $ gcloud compute target-http-proxies update PROXY_NAME \
            --url-map=URL_MAP \
            --project=PROJECT_ID

    Update a regional target HTTP proxy by running:

        $ gcloud compute target-http-proxies update PROXY_NAME \
            --url-map=URL_MAP --region=REGION_NAME \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the target HTTP proxy to update.

REQUIRED FLAGS
     --url-map=URL_MAP
        Existing name or URI of a URL map resource (for example, my-url-map)
        defining the mapping of URLs to backend services. Before you can refer
        to a URL map, you must create the URL map. To delete a URL map that a
        target proxy is referring to, you must first delete or update the
        target HTTP proxy.

OPTIONAL FLAGS
     At most one of these can be specified:

       --clear-http-keep-alive-timeout-sec
          If set, clears the previously configured HTTP keepalive timeout on
          the target proxy and reverts to the default timeout behavior. Cannot
          be specified together with --http-keep-alive-timeout-sec.

       --http-keep-alive-timeout-sec=HTTP_KEEP_ALIVE_TIMEOUT_SEC
          Represents the maximum amount of time that a TCP connection can be
          idle between the (downstream) client and the target HTTP proxy. If an
          HTTP keepalive timeout is not specified, the default value is 610
          seconds. For global external Application Load Balancers, the minimum
          allowed value is 5 seconds and the maximum allowed value is 1200
          seconds.

     At most one of these can be specified:

       --global
          If set, the target HTTP proxy is global.

       --region=REGION
          Region of the target HTTP proxy to update. If not specified, you
          might be prompted to select a region (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/region property:

              $ gcloud config set compute/region REGION

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          To unset the property, run:

              $ gcloud config unset compute/region

          Alternatively, the region can be stored in the environment variable
          CLOUDSDK_COMPUTE_REGION.

     At most one of these can be specified:

       --global-url-map
          If set, the URL map specified by --url-map is a global resource
          rather than a regional one.

       --url-map-region=URL_MAP_REGION
          Google Cloud region of the regional URL map to operate on (for
          example, us-central1). Overrides the default compute/region property
          value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-http-proxies update

        $ gcloud beta compute target-http-proxies update
```

### gcloud beta compute target-http-proxies create

```text
NAME
    gcloud beta compute target-http-proxies create - create a target HTTP proxy

SYNOPSIS
    gcloud beta compute target-http-proxies create NAME --url-map=URL_MAP
        [--description=DESCRIPTION]
        [--http-keep-alive-timeout-sec=HTTP_KEEP_ALIVE_TIMEOUT_SEC]
        [--global | --region=REGION]
        [--global-url-map | --url-map-region=URL_MAP_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-http-proxies delete

```text
NAME
    gcloud beta compute target-http-proxies delete - delete target HTTP proxies

SYNOPSIS
    gcloud beta compute target-http-proxies delete NAME [NAME ...]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-http-proxies describe

```text
NAME
    gcloud beta compute target-http-proxies describe - display detailed
        information about a target HTTP proxy

SYNOPSIS
    gcloud beta compute target-http-proxies describe NAME
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-http-proxies export

```text
NAME
    gcloud beta compute target-http-proxies export - export a target HTTP proxy

SYNOPSIS
    gcloud beta compute target-http-proxies export NAME
        [--destination=DESTINATION] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-http-proxies import

```text
NAME
    gcloud beta compute target-http-proxies import - import a target HTTP proxy

SYNOPSIS
    gcloud beta compute target-http-proxies import NAME [--source=SOURCE]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-http-proxies list

```text
NAME
    gcloud beta compute target-http-proxies list - list Google Compute Engine
        target HTTP proxies

SYNOPSIS
    gcloud beta compute target-http-proxies list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--global | --regions=[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-http-proxies update

```text
NAME
    gcloud beta compute target-http-proxies update - update a target HTTP proxy

SYNOPSIS
    gcloud beta compute target-http-proxies update NAME --url-map=URL_MAP
        [--clear-http-keep-alive-timeout-sec
          | --http-keep-alive-timeout-sec=HTTP_KEEP_ALIVE_TIMEOUT_SEC]
        [--global | --region=REGION]
        [--global-url-map | --url-map-region=URL_MAP_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-http-proxies config export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute target-http-proxies config export - export the
        configuration for a Compute Engine target http proxy

SYNOPSIS
    gcloud alpha compute target-http-proxies config export
        ([TARGET_HTTP_PROXY]] --all) [--path=PATH; default="-"]
        [--resource-format=RESOURCE_FORMAT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a target http proxy, run:

        $ gcloud alpha compute target-http-proxies config export \
            my-target-http-proxy \
            --project=PROJECT_ID

    To export the configuration for a target http proxy to a file, run:

        $ gcloud alpha compute target-http-proxies config export \
            my-target-http-proxy --path=/path/to/dir/ \
            --project=PROJECT_ID

    To export the configuration for a target http proxy in Terraform HCL
    format, run:

        $ gcloud alpha compute target-http-proxies config export \
            my-target-http-proxy --resource-format=terraform \
            --project=PROJECT_ID

    To export the configurations for all target http proxies within a project,
    run:

        $ gcloud alpha compute target-http-proxies config export --all \
            --project=PROJECT_ID
```

### gcloud alpha compute target-http-proxies create

```text
NAME
    gcloud alpha compute target-http-proxies create - create a target HTTP
        proxy

SYNOPSIS
    gcloud alpha compute target-http-proxies create NAME --url-map=URL_MAP
        [--description=DESCRIPTION] [--http-filters=[HTTP_FILTERS,...]]
        [--http-keep-alive-timeout-sec=HTTP_KEEP_ALIVE_TIMEOUT_SEC]
        [--proxy-bind] [--global | --region=REGION]
        [--global-url-map | --url-map-region=URL_MAP_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-http-proxies delete

```text
NAME
    gcloud alpha compute target-http-proxies delete - delete target HTTP
        proxies

SYNOPSIS
    gcloud alpha compute target-http-proxies delete NAME [NAME ...]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-http-proxies describe

```text
NAME
    gcloud alpha compute target-http-proxies describe - display detailed
        information about a target HTTP proxy

SYNOPSIS
    gcloud alpha compute target-http-proxies describe NAME
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-http-proxies export

```text
NAME
    gcloud alpha compute target-http-proxies export - export a target HTTP
        proxy

SYNOPSIS
    gcloud alpha compute target-http-proxies export NAME
        [--destination=DESTINATION] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-http-proxies import

```text
NAME
    gcloud alpha compute target-http-proxies import - import a target HTTP
        proxy

SYNOPSIS
    gcloud alpha compute target-http-proxies import NAME [--source=SOURCE]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-http-proxies list

```text
NAME
    gcloud alpha compute target-http-proxies list - list Google Compute Engine
        target HTTP proxies

SYNOPSIS
    gcloud alpha compute target-http-proxies list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--global | --regions=[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-http-proxies test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute target-http-proxies test-iam-permissions - test IAM
        permissions for a Compute Engine target HTTP proxy

SYNOPSIS
    gcloud alpha compute target-http-proxies test-iam-permissions
        TARGET_HTTP_PROXY --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To test if the caller has 'compute.targetHttpProxies.get' permission on a
    target HTTP proxy my-proxy, run:

        $ gcloud alpha compute target-http-proxies test-iam-permissions \
            my-proxy --permissions=compute.targetHttpProxies.get \
            --project=PROJECT_ID
```

### gcloud alpha compute target-http-proxies update

```text
NAME
    gcloud alpha compute target-http-proxies update - update a target HTTP
        proxy

SYNOPSIS
    gcloud alpha compute target-http-proxies update NAME [--url-map=URL_MAP]
        [--clear-http-filters | --http-filters=[HTTP_FILTERS,...]]
        [--clear-http-keep-alive-timeout-sec
          | --http-keep-alive-timeout-sec=HTTP_KEEP_ALIVE_TIMEOUT_SEC]
        [--global | --region=REGION]
        [--global-url-map | --url-map-region=URL_MAP_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute target-http-proxies create` | `NAME` | POSITIONAL ARGUMENTS | Name of the target HTTP proxy to create. |
| `gcloud compute target-http-proxies create` | `--url-map=URL_MAP` | REQUIRED FLAGS | Existing name or URI of a URL map resource (for example, my-url-map) defining the mapping of URLs to backend services. |
| `gcloud compute target-http-proxies create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the target HTTP proxy. |
| `gcloud compute target-http-proxies create` | `--http-keep-alive-timeout-sec=HTTP_KEEP_ALIVE_TIMEOUT_SEC` | OPTIONAL FLAGS | Represents the maximum amount of time that a TCP connection can be idle between the (downstream) client and the target HTTP proxy. |
| `gcloud compute target-http-proxies create` | `--global` | OPTIONAL FLAGS | If set, the target HTTP proxy is global. |
| `gcloud compute target-http-proxies create` | `--region=REGION` | OPTIONAL FLAGS | Region of the target HTTP proxy to create. |
| `gcloud compute target-http-proxies create` | `--global-url-map` | OPTIONAL FLAGS | If set, the URL map specified by --url-map is a global resource rather than a regional one. |
| `gcloud compute target-http-proxies create` | `--url-map-region=URL_MAP_REGION` | OPTIONAL FLAGS | Google Cloud region of the regional URL map to operate on (for example, us-central1). |
| `gcloud compute target-http-proxies delete` | `NAME [NAME ...]` | POSITIONAL ARGUMENTS | Names of the target HTTP proxies to delete. |
| `gcloud compute target-http-proxies delete` | `--global` | FLAGS | If set, the target HTTP proxies are global. |
| `gcloud compute target-http-proxies delete` | `--region=REGION` | FLAGS | Region of the target HTTP proxies to delete. |
| `gcloud compute target-http-proxies describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the target HTTP proxy to describe. |
| `gcloud compute target-http-proxies describe` | `--global` | FLAGS | If set, the target HTTP proxy is global. |
| `gcloud compute target-http-proxies describe` | `--region=REGION` | FLAGS | Region of the target HTTP proxy to describe. |
| `gcloud compute target-http-proxies export` | `NAME` | POSITIONAL ARGUMENTS | Name of the target HTTP proxy to export. |
| `gcloud compute target-http-proxies export` | `--destination=DESTINATION` | FLAGS | Path to a YAML file where the configuration will be exported. |
| `gcloud compute target-http-proxies export` | `--global` | FLAGS | If set, the target HTTP proxy is global. |
| `gcloud compute target-http-proxies export` | `--region=REGION` | FLAGS | Region of the target HTTP proxy to export. |
| `gcloud compute target-http-proxies import` | `NAME` | POSITIONAL ARGUMENTS | Name of the target HTTP proxy to import. |
| `gcloud compute target-http-proxies import` | `--source=SOURCE` | FLAGS | Path to a YAML file containing configuration export data. |
| `gcloud compute target-http-proxies import` | `--global` | FLAGS | If set, the target HTTP proxy is global. |
| `gcloud compute target-http-proxies import` | `--region=REGION` | FLAGS | Region of the target HTTP proxy to import. |
| `gcloud compute target-http-proxies list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute target-http-proxies list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute target-http-proxies list` | `--global` | FLAGS | If provided, only global resources are shown. |
| `gcloud compute target-http-proxies list` | `--regions=[REGION,...]` | FLAGS | If provided, only regional resources are shown. |
| `gcloud compute target-http-proxies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute target-http-proxies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute target-http-proxies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute target-http-proxies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute target-http-proxies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute target-http-proxies update` | `NAME` | POSITIONAL ARGUMENTS | Name of the target HTTP proxy to update. |
| `gcloud compute target-http-proxies update` | `--url-map=URL_MAP` | REQUIRED FLAGS | Existing name or URI of a URL map resource (for example, my-url-map) defining the mapping of URLs to backend services. |
| `gcloud compute target-http-proxies update` | `--clear-http-keep-alive-timeout-sec` | OPTIONAL FLAGS | If set, clears the previously configured HTTP keepalive timeout on the target proxy and reverts to the default timeout behavior. |
| `gcloud compute target-http-proxies update` | `--http-keep-alive-timeout-sec=HTTP_KEEP_ALIVE_TIMEOUT_SEC` | OPTIONAL FLAGS | Represents the maximum amount of time that a TCP connection can be idle between the (downstream) client and the target HTTP proxy. |
| `gcloud compute target-http-proxies update` | `--global` | OPTIONAL FLAGS | If set, the target HTTP proxy is global. |
| `gcloud compute target-http-proxies update` | `--region=REGION` | OPTIONAL FLAGS | Region of the target HTTP proxy to update. |
| `gcloud compute target-http-proxies update` | `--global-url-map` | OPTIONAL FLAGS | If set, the URL map specified by --url-map is a global resource rather than a regional one. |
| `gcloud compute target-http-proxies update` | `--url-map-region=URL_MAP_REGION` | OPTIONAL FLAGS | Google Cloud region of the regional URL map to operate on (for example, us-central1). |
| `gcloud alpha compute target-http-proxies config export` | `TARGET_HTTP_PROXY` | POSITIONAL ARGUMENTS | ID of the target HTTP proxy or fully qualified identifier for the target HTTP proxy. |
| `gcloud alpha compute target-http-proxies config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha compute target-http-proxies config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha compute target-http-proxies config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |
| `gcloud alpha compute target-http-proxies test-iam-permissions` | `TARGET_HTTP_PROXY` | POSITIONAL ARGUMENTS | ID of the target HTTP proxy or fully qualified identifier for the target HTTP proxy. |
| `gcloud alpha compute target-http-proxies test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | The permissions to test. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `export` / `import` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute target-http-proxies list NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute target-http-proxies list --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): angle-bracket placeholders such as `<service-name>` are shell redirections when pasted into bash; the runnable form writes them as upper-case placeholders (`SERVICE_NAME`).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-http-proxies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
