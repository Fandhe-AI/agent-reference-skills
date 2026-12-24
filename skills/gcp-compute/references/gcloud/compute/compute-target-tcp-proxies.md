---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-tcp-proxies
---

# gcloud compute target-tcp-proxies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute target-tcp-proxies create

```text
NAME
    gcloud compute target-tcp-proxies create - create a target TCP proxy

SYNOPSIS
    gcloud compute target-tcp-proxies create NAME
        [--backend-service=BACKEND_SERVICE] [--description=DESCRIPTION]
        [--load-balancing-scheme=LOAD_BALANCING_SCHEME] [--[no-]proxy-bind]
        [--proxy-header=PROXY_HEADER; default="NONE"]
        [--backend-service-region=BACKEND_SERVICE_REGION
          | --global-backend-service] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-tcp-proxies create is used to create target TCP
    proxies. A target TCP proxy is referenced by one or more forwarding rules
    which define which packets the proxy is responsible for routing. The target
    TCP proxy points to a backend service which handle the actual requests.

POSITIONAL ARGUMENTS
     NAME
        Name of the target TCP proxy to create.

FLAGS
     --backend-service=BACKEND_SERVICE
        A backend service that will be used for connections to the target TCP
        proxy.

     --description=DESCRIPTION
        An optional, textual description for the target TCP proxy.

     --load-balancing-scheme=LOAD_BALANCING_SCHEME
        Specifies the load balancing scheme for the target TCP proxy.
        LOAD_BALANCING_SCHEME must be one of:

         EXTERNAL
            Classic Proxy Network Load Balancers.
         EXTERNAL_MANAGED
            Envoy-based global and regional external Proxy Network Load
            Balancer.
         INTERNAL_MANAGED
            Envoy-based cross-region and regional internal Proxy Network Load
            Balancer.

     --[no-]proxy-bind
        This field only applies when the forwarding rule that references this
        target proxy has a --load-balancing-scheme set to
        INTERNAL_SELF_MANAGED.

        When this field is set to true, Envoy proxies set up inbound traffic
        interception and bind to the IP address and port specified in the
        forwarding rule. This is generally useful when using Traffic Director
        to configure Envoy as a gateway or middle proxy (in other words, not a
        sidecar proxy). The Envoy proxy listens for inbound requests and
        handles requests when it receives them.

        Use --proxy-bind to enable and --no-proxy-bind to disable.

     --proxy-header=PROXY_HEADER; default="NONE"
        The type of proxy protocol header to be sent to the backend.
        PROXY_HEADER must be one of:

         NONE
            No proxy header is added.
         PROXY_V1
            Enables PROXY protocol (version 1) for passing client connection
            information.

     At most one of these can be specified:

       --backend-service-region=BACKEND_SERVICE_REGION
          Region of the backend service to operate on. If not specified it will
          be set to the region of the TCP Proxy. Overrides the default
          compute/region property value for this command invocation.

       --global-backend-service
          If set, the backend service specified by --backend-service is a
          global resource.

     At most one of these can be specified:

       --global
          If set, the target TCP proxy is global.

       --region=REGION
          Region of the target TCP proxy to create. If not specified, you might
          be prompted to select a region (interactive mode only).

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

        $ gcloud alpha compute target-tcp-proxies create

        $ gcloud beta compute target-tcp-proxies create
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute target-tcp-proxies create NAME_ID
```

### gcloud compute target-tcp-proxies delete

```text
NAME
    gcloud compute target-tcp-proxies delete - delete target TCP proxies

SYNOPSIS
    gcloud compute target-tcp-proxies delete NAME [NAME ...]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-tcp-proxies delete deletes one or more target TCP
    proxies.

POSITIONAL ARGUMENTS
     NAME [NAME ...]
        Names of the target TCP proxies to delete.

FLAGS
     At most one of these can be specified:

       --global
          If set, the target TCP proxies are global.

       --region=REGION
          Region of the target TCP proxies to delete. If not specified, you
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

        $ gcloud alpha compute target-tcp-proxies delete

        $ gcloud beta compute target-tcp-proxies delete
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute target-tcp-proxies delete NAME_ID
```

### gcloud compute target-tcp-proxies describe

```text
NAME
    gcloud compute target-tcp-proxies describe - display detailed information
        about a target TCP proxy

SYNOPSIS
    gcloud compute target-tcp-proxies describe NAME
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-tcp-proxies describe displays all data associated
    with a target TCP proxy in a project.

POSITIONAL ARGUMENTS
     NAME
        Name of the target TCP proxy to describe.

FLAGS
     At most one of these can be specified:

       --global
          If set, the target TCP proxy is global.

       --region=REGION
          Region of the target TCP proxy to describe. If not specified, you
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

        $ gcloud alpha compute target-tcp-proxies describe

        $ gcloud beta compute target-tcp-proxies describe
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud compute target-tcp-proxies describe NAME_ID
```

### gcloud compute target-tcp-proxies list

```text
NAME
    gcloud compute target-tcp-proxies list - list Google Compute Engine target
        TCP proxies

SYNOPSIS
    gcloud compute target-tcp-proxies list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--global | --regions=[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-tcp-proxies list displays all Google Compute Engine
    target TCP proxies in a project.

    By default, global target TCP proxies and target TCP proxies from all
    regions are listed. The results can be narrowed down by providing the
    --global or --regions flag.

EXAMPLES
    To list all target TCP proxies in a project in table form, run:

        $ gcloud compute target-tcp-proxies list

    To list the URIs of all target TCP proxies in a project, run:

        $ gcloud compute target-tcp-proxies list --uri

    To list all global target TCP proxies in a project, run:

        $ gcloud compute target-tcp-proxies list --global

    To list all target TCP proxies in the us-central1 and europe-west1 regions,
    given they are regional resources, run:

        $ gcloud compute target-tcp-proxies list \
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

        $ gcloud alpha compute target-tcp-proxies list

        $ gcloud beta compute target-tcp-proxies list
```

### gcloud compute target-tcp-proxies test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute target-tcp-proxies test-iam-permissions - test IAM
        permissions for a target TCP proxy

SYNOPSIS
    gcloud compute target-tcp-proxies test-iam-permissions NAME
        --permissions=[PERMISSION,...] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-tcp-proxies test-iam-permissions tests the IAM
    permissions that a caller has on a target TCP proxy.

    Note: This operation is designed to be used for building permission-aware
    UIs and command-line tools, not for authorization checking. This operation
    may "fail open" without warning.

EXAMPLES
    To test if the caller has 'compute.targetTcpProxies.get' permission on a
    global target TCP proxy 'my-proxy', run:

        $ gcloud compute target-tcp-proxies test-iam-permissions my-proxy \
            --permissions=compute.targetTcpProxies.get \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the target TCP proxy to test IAM permissions for.

REQUIRED FLAGS
     --permissions=[PERMISSION,...]
        Set of permissions to check for the resource.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-tcp-proxies test-iam-permissions

        $ gcloud beta compute target-tcp-proxies test-iam-permissions
```

### gcloud compute target-tcp-proxies update

```text
NAME
    gcloud compute target-tcp-proxies update - update a target TCP proxy

SYNOPSIS
    gcloud compute target-tcp-proxies update NAME
        [--backend-service=BACKEND_SERVICE] [--proxy-header=PROXY_HEADER]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-tcp-proxies update is used to change the backend
    service or proxy header of existing target TCP proxies. A target TCP proxy
    is referenced by one or more forwarding rules which define which packets
    the proxy is responsible for routing. The target TCP proxy in turn points
    to a backend service which will handle the requests.

POSITIONAL ARGUMENTS
     NAME
        Name of the target TCP proxy to update.

FLAGS
     --backend-service=BACKEND_SERVICE
        A backend service that will be used for connections to the target TCP
        proxy.

     --proxy-header=PROXY_HEADER
        The type of proxy protocol header to be sent to the backend.
        PROXY_HEADER must be one of:

         NONE
            No proxy header is added.
         PROXY_V1
            Enables PROXY protocol (version 1) for passing client connection
            information.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-tcp-proxies update

        $ gcloud beta compute target-tcp-proxies update
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; the SYNOPSIS marks every update flag as optional, so add the flag for the field you want to change before running it, since the command needs at least one; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute target-tcp-proxies update NAME_ID
```

### gcloud beta compute target-tcp-proxies create

```text
NAME
    gcloud beta compute target-tcp-proxies create - create a target TCP proxy

SYNOPSIS
    gcloud beta compute target-tcp-proxies create NAME
        [--backend-service=BACKEND_SERVICE] [--description=DESCRIPTION]
        [--load-balancing-scheme=LOAD_BALANCING_SCHEME] [--[no-]proxy-bind]
        [--proxy-header=PROXY_HEADER; default="NONE"]
        [--backend-service-region=BACKEND_SERVICE_REGION
          | --global-backend-service] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-tcp-proxies delete

```text
NAME
    gcloud beta compute target-tcp-proxies delete - delete target TCP proxies

SYNOPSIS
    gcloud beta compute target-tcp-proxies delete NAME [NAME ...]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-tcp-proxies describe

```text
NAME
    gcloud beta compute target-tcp-proxies describe - display detailed
        information about a target TCP proxy

SYNOPSIS
    gcloud beta compute target-tcp-proxies describe NAME
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-tcp-proxies list

```text
NAME
    gcloud beta compute target-tcp-proxies list - list Google Compute Engine
        target TCP proxies

SYNOPSIS
    gcloud beta compute target-tcp-proxies list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--global | --regions=[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-tcp-proxies test-iam-permissions

```text
NAME
    gcloud beta compute target-tcp-proxies test-iam-permissions - test IAM
        permissions for a target TCP proxy

SYNOPSIS
    gcloud beta compute target-tcp-proxies test-iam-permissions NAME
        --permissions=[PERMISSION,...] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-tcp-proxies update

```text
NAME
    gcloud beta compute target-tcp-proxies update - update a target TCP proxy

SYNOPSIS
    gcloud beta compute target-tcp-proxies update NAME
        [--backend-service=BACKEND_SERVICE] [--proxy-header=PROXY_HEADER]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-tcp-proxies config export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute target-tcp-proxies config export - export the
        configuration for a Compute Engine target tcp proxy

SYNOPSIS
    gcloud alpha compute target-tcp-proxies config export ([TARGET_TCP_PROXY]]
        --all) [--path=PATH; default="-"] [--resource-format=RESOURCE_FORMAT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a target tcp proxy, run:

        $ gcloud alpha compute target-tcp-proxies config export \
            my-target-tcp-proxy \
            --project=PROJECT_ID

    To export the configuration for a target tcp proxy to a file, run:

        $ gcloud alpha compute target-tcp-proxies config export \
            my-target-tcp-proxy --path=/path/to/dir/ \
            --project=PROJECT_ID

    To export the configuration for a target tcp proxy in Terraform HCL format,
    run:

        $ gcloud alpha compute target-tcp-proxies config export \
            my-target-tcp-proxy --resource-format=terraform \
            --project=PROJECT_ID

    To export the configurations for all target tcp proxies within a project,
    run:

        $ gcloud alpha compute target-tcp-proxies config export --all \
            --project=PROJECT_ID
```

### gcloud alpha compute target-tcp-proxies create

```text
NAME
    gcloud alpha compute target-tcp-proxies create - create a target TCP proxy

SYNOPSIS
    gcloud alpha compute target-tcp-proxies create NAME
        [--backend-service=BACKEND_SERVICE] [--description=DESCRIPTION]
        [--load-balancing-scheme=LOAD_BALANCING_SCHEME] [--[no-]proxy-bind]
        [--proxy-header=PROXY_HEADER; default="NONE"]
        [--backend-service-region=BACKEND_SERVICE_REGION
          | --global-backend-service] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-tcp-proxies delete

```text
NAME
    gcloud alpha compute target-tcp-proxies delete - delete target TCP proxies

SYNOPSIS
    gcloud alpha compute target-tcp-proxies delete NAME [NAME ...]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-tcp-proxies describe

```text
NAME
    gcloud alpha compute target-tcp-proxies describe - display detailed
        information about a target TCP proxy

SYNOPSIS
    gcloud alpha compute target-tcp-proxies describe NAME
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-tcp-proxies list

```text
NAME
    gcloud alpha compute target-tcp-proxies list - list Google Compute Engine
        target TCP proxies

SYNOPSIS
    gcloud alpha compute target-tcp-proxies list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--global | --regions=[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-tcp-proxies test-iam-permissions

```text
NAME
    gcloud alpha compute target-tcp-proxies test-iam-permissions - test IAM
        permissions for a target TCP proxy

SYNOPSIS
    gcloud alpha compute target-tcp-proxies test-iam-permissions NAME
        --permissions=[PERMISSION,...] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-tcp-proxies update

```text
NAME
    gcloud alpha compute target-tcp-proxies update - update a target TCP proxy

SYNOPSIS
    gcloud alpha compute target-tcp-proxies update NAME
        [--backend-service=BACKEND_SERVICE] [--proxy-header=PROXY_HEADER]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute target-tcp-proxies create` | `NAME` | POSITIONAL ARGUMENTS | Name of the target TCP proxy to create. |
| `gcloud compute target-tcp-proxies create` | `--backend-service=BACKEND_SERVICE` | FLAGS | A backend service that will be used for connections to the target TCP proxy. |
| `gcloud compute target-tcp-proxies create` | `--description=DESCRIPTION` | FLAGS | An optional, textual description for the target TCP proxy. |
| `gcloud compute target-tcp-proxies create` | `--load-balancing-scheme=LOAD_BALANCING_SCHEME` | FLAGS | Specifies the load balancing scheme for the target TCP proxy. |
| `gcloud compute target-tcp-proxies create` | `--[no-]proxy-bind` | FLAGS | This field only applies when the forwarding rule that references this target proxy has a --load-balancing-scheme set to INTERNAL\_SELF\_MANAGED. |
| `gcloud compute target-tcp-proxies create` | `--proxy-header=PROXY_HEADER` | FLAGS | The type of proxy protocol header to be sent to the backend. Default: "NONE". |
| `gcloud compute target-tcp-proxies create` | `--backend-service-region=BACKEND_SERVICE_REGION` | FLAGS | Region of the backend service to operate on. |
| `gcloud compute target-tcp-proxies create` | `--global-backend-service` | FLAGS | If set, the backend service specified by --backend-service is a global resource. |
| `gcloud compute target-tcp-proxies create` | `--global` | FLAGS | If set, the target TCP proxy is global. |
| `gcloud compute target-tcp-proxies create` | `--region=REGION` | FLAGS | Region of the target TCP proxy to create. |
| `gcloud compute target-tcp-proxies delete` | `NAME [NAME ...]` | POSITIONAL ARGUMENTS | Names of the target TCP proxies to delete. |
| `gcloud compute target-tcp-proxies delete` | `--global` | FLAGS | If set, the target TCP proxies are global. |
| `gcloud compute target-tcp-proxies delete` | `--region=REGION` | FLAGS | Region of the target TCP proxies to delete. |
| `gcloud compute target-tcp-proxies describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the target TCP proxy to describe. |
| `gcloud compute target-tcp-proxies describe` | `--global` | FLAGS | If set, the target TCP proxy is global. |
| `gcloud compute target-tcp-proxies describe` | `--region=REGION` | FLAGS | Region of the target TCP proxy to describe. |
| `gcloud compute target-tcp-proxies list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute target-tcp-proxies list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute target-tcp-proxies list` | `--global` | FLAGS | If provided, only global resources are shown. |
| `gcloud compute target-tcp-proxies list` | `--regions=[REGION,...]` | FLAGS | If provided, only regional resources are shown. |
| `gcloud compute target-tcp-proxies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute target-tcp-proxies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute target-tcp-proxies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute target-tcp-proxies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute target-tcp-proxies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute target-tcp-proxies test-iam-permissions` | `NAME` | POSITIONAL ARGUMENTS | Name of the target TCP proxy to test IAM permissions for. |
| `gcloud compute target-tcp-proxies test-iam-permissions` | `--permissions=[PERMISSION,...]` | REQUIRED FLAGS | Set of permissions to check for the resource. |
| `gcloud compute target-tcp-proxies update` | `NAME` | POSITIONAL ARGUMENTS | Name of the target TCP proxy to update. |
| `gcloud compute target-tcp-proxies update` | `--backend-service=BACKEND_SERVICE` | FLAGS | A backend service that will be used for connections to the target TCP proxy. |
| `gcloud compute target-tcp-proxies update` | `--proxy-header=PROXY_HEADER` | FLAGS | The type of proxy protocol header to be sent to the backend. |
| `gcloud alpha compute target-tcp-proxies config export` | `TARGET_TCP_PROXY` | POSITIONAL ARGUMENTS | ID of the target TCP proxy or fully qualified identifier for the target TCP proxy. |
| `gcloud alpha compute target-tcp-proxies config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha compute target-tcp-proxies config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha compute target-tcp-proxies config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute target-tcp-proxies create` / `gcloud compute target-tcp-proxies delete` / `gcloud compute target-tcp-proxies describe` / `gcloud compute target-tcp-proxies update` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute target-tcp-proxies create` / `gcloud compute target-tcp-proxies delete` / `gcloud compute target-tcp-proxies update`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The minimal example of `gcloud compute target-tcp-proxies update` has no update flag, because the SYNOPSIS marks every update flag as optional: add the flag for the field to change (see the update flags on this page) before running it.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute target-tcp-proxies list NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute target-tcp-proxies list --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-tcp-proxies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
