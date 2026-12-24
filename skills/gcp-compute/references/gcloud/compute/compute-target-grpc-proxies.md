---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-grpc-proxies
---

# gcloud compute target-grpc-proxies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute target-grpc-proxies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute target-grpc-proxies create - create a target gRPC proxy

SYNOPSIS
    gcloud compute target-grpc-proxies create NAME --url-map=URL_MAP
        [--description=DESCRIPTION] [--validate-for-proxyless]
        [--global-url-map | --url-map-region=URL_MAP_REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-grpc-proxies create is used to create target gRPC
    proxies. A target gRPC proxy is a component of load balancers intended for
    load balancing gRPC traffic. Global forwarding rules reference a target
    gRPC proxy. The Target gRPC proxy references a URL map which specifies how
    traffic routes to gRPC backend services.

EXAMPLES
    If there is an already-created URL map with the name URL_MAP, create a
    global target gRPC proxy pointing to this map by running:

        $ gcloud compute target-grpc-proxies create PROXY_NAME \
            --url-map=URL_MAP \
            --project=PROJECT_ID

    To create a proxy with a textual description, run:

        $ gcloud compute target-grpc-proxies create PROXY_NAME \
            --url-map=URL_MAP --description="default proxy" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the target gRPC proxy to create.

REQUIRED FLAGS
     --url-map=URL_MAP
        Existing name or URI of a URL map resource (for example, my-url-map)
        defining the mapping of URLs to backend services. Before you can refer
        to a URL map, you must create the URL map. To delete a URL map that a
        target proxy is referring to, you must first delete or update the
        target gRPC proxy.

OPTIONAL FLAGS
     --description=DESCRIPTION
        An optional, textual description for the target gRPC proxy.

     --validate-for-proxyless
        If specified, configuration in the associated urlMap and the
        BackendServices is checked to allow only the features that are
        supported in the latest release of gRPC.

        If unspecified, no such configuration checks are performed. This may
        cause unexpected behavior in gRPC applications if unsupported features
        are configured.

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

        $ gcloud alpha compute target-grpc-proxies create

        $ gcloud beta compute target-grpc-proxies create
```

### gcloud compute target-grpc-proxies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute target-grpc-proxies delete - delete one or more target gRPC
        proxy

SYNOPSIS
    gcloud compute target-grpc-proxies delete NAME [NAME ...]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-grpc-proxies delete deletes one or more target gRPC
    proxies.

EXAMPLES
    Delete a global target gRPC proxy by running:

        $ gcloud compute target-grpc-proxies delete PROXY_NAME \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME [NAME ...]
        Names of the target gRPC proxies to delete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-grpc-proxies delete

        $ gcloud beta compute target-grpc-proxies delete
```

### gcloud compute target-grpc-proxies describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute target-grpc-proxies describe - display detailed information
        about a target gRPC proxy

SYNOPSIS
    gcloud compute target-grpc-proxies describe NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-grpc-proxies describe displays all data associated
    with a Compute Engine target gRPC proxy.

EXAMPLES
    To describe a global target gRPC proxy, run:

        $ gcloud compute target-grpc-proxies describe PROXY_NAME \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the target gRPC proxy to describe.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-grpc-proxies describe

        $ gcloud beta compute target-grpc-proxies describe
```

### gcloud compute target-grpc-proxies list

```text
NAME
    gcloud compute target-grpc-proxies list - list Google Compute Engine target
        gRPC proxies

SYNOPSIS
    gcloud compute target-grpc-proxies list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-grpc-proxies list displays all Google Compute Engine
    target gRPC proxies in a project.

EXAMPLES
    To list all target gRPC proxies in a project in table form, run:

        $ gcloud compute target-grpc-proxies list

    To list the URIs of all target gRPC proxies in a project, run:

        $ gcloud compute target-grpc-proxies list --uri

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

        $ gcloud alpha compute target-grpc-proxies list

        $ gcloud beta compute target-grpc-proxies list
```

### gcloud beta compute target-grpc-proxies create

```text
NAME
    gcloud beta compute target-grpc-proxies create - create a target gRPC proxy

SYNOPSIS
    gcloud beta compute target-grpc-proxies create NAME --url-map=URL_MAP
        [--description=DESCRIPTION] [--validate-for-proxyless]
        [--global-url-map | --url-map-region=URL_MAP_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-grpc-proxies delete

```text
NAME
    gcloud beta compute target-grpc-proxies delete - delete one or more target
        gRPC proxy

SYNOPSIS
    gcloud beta compute target-grpc-proxies delete NAME [NAME ...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-grpc-proxies describe

```text
NAME
    gcloud beta compute target-grpc-proxies describe - display detailed
        information about a target gRPC proxy

SYNOPSIS
    gcloud beta compute target-grpc-proxies describe NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-grpc-proxies list

```text
NAME
    gcloud beta compute target-grpc-proxies list - list Google Compute Engine
        target gRPC proxies

SYNOPSIS
    gcloud beta compute target-grpc-proxies list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-grpc-proxies config export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute target-grpc-proxies config export - export the
        configuration for a Compute Engine target grpc proxy

SYNOPSIS
    gcloud alpha compute target-grpc-proxies config export
        ([TARGET_GRPC_PROXY]] --all) [--path=PATH; default="-"]
        [--resource-format=RESOURCE_FORMAT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a target grpc proxy, run:

        $ gcloud alpha compute target-grpc-proxies config export \
            my-target-grpc-proxy \
            --project=PROJECT_ID

    To export the configuration for a target grpc proxy to a file, run:

        $ gcloud alpha compute target-grpc-proxies config export \
            my-target-grpc-proxy --path=/path/to/dir/ \
            --project=PROJECT_ID

    To export the configuration for a target grpc proxy in Terraform HCL
    format, run:

        $ gcloud alpha compute target-grpc-proxies config export \
            my-target-grpc-proxy --resource-format=terraform \
            --project=PROJECT_ID

    To export the configurations for all target grpc proxies within a project,
    run:

        $ gcloud alpha compute target-grpc-proxies config export --all \
            --project=PROJECT_ID
```

### gcloud alpha compute target-grpc-proxies create

```text
NAME
    gcloud alpha compute target-grpc-proxies create - create a target gRPC
        proxy

SYNOPSIS
    gcloud alpha compute target-grpc-proxies create NAME --url-map=URL_MAP
        [--description=DESCRIPTION] [--validate-for-proxyless]
        [--global-url-map | --url-map-region=URL_MAP_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-grpc-proxies delete

```text
NAME
    gcloud alpha compute target-grpc-proxies delete - delete one or more target
        gRPC proxy

SYNOPSIS
    gcloud alpha compute target-grpc-proxies delete NAME [NAME ...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-grpc-proxies describe

```text
NAME
    gcloud alpha compute target-grpc-proxies describe - display detailed
        information about a target gRPC proxy

SYNOPSIS
    gcloud alpha compute target-grpc-proxies describe NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-grpc-proxies export

```text
NAME
    gcloud alpha compute target-grpc-proxies export - export a target gRPC
        proxy

SYNOPSIS
    gcloud alpha compute target-grpc-proxies export NAME
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha compute target-grpc-proxies export NAME_ID
```

### gcloud alpha compute target-grpc-proxies import

```text
NAME
    gcloud alpha compute target-grpc-proxies import - import a target gRPC
        proxy

SYNOPSIS
    gcloud alpha compute target-grpc-proxies import NAME [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha compute target-grpc-proxies import NAME_ID
```

### gcloud alpha compute target-grpc-proxies list

```text
NAME
    gcloud alpha compute target-grpc-proxies list - list Google Compute Engine
        target gRPC proxies

SYNOPSIS
    gcloud alpha compute target-grpc-proxies list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-grpc-proxies test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute target-grpc-proxies test-iam-permissions - test IAM
        permissions for a Compute Engine target gRPC proxy

SYNOPSIS
    gcloud alpha compute target-grpc-proxies test-iam-permissions
        TARGET_GRPC_PROXY --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To test if the caller has 'compute.targetGrpcProxies.get' permission on a
    target gRPC proxy my-proxy, run:

        $ gcloud alpha compute target-grpc-proxies test-iam-permissions \
            my-proxy --permissions=compute.targetGrpcProxies.get \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute target-grpc-proxies create` | `NAME` | POSITIONAL ARGUMENTS | Name of the target gRPC proxy to create. |
| `gcloud compute target-grpc-proxies create` | `--url-map=URL_MAP` | REQUIRED FLAGS | Existing name or URI of a URL map resource (for example, my-url-map) defining the mapping of URLs to backend services. |
| `gcloud compute target-grpc-proxies create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the target gRPC proxy. |
| `gcloud compute target-grpc-proxies create` | `--validate-for-proxyless` | OPTIONAL FLAGS | If specified, configuration in the associated urlMap and the BackendServices is checked to allow only the features that are supported in the latest release of gRPC. |
| `gcloud compute target-grpc-proxies create` | `--global-url-map` | OPTIONAL FLAGS | If set, the URL map specified by --url-map is a global resource rather than a regional one. |
| `gcloud compute target-grpc-proxies create` | `--url-map-region=URL_MAP_REGION` | OPTIONAL FLAGS | Google Cloud region of the regional URL map to operate on (for example, us-central1). |
| `gcloud compute target-grpc-proxies delete` | `NAME [NAME ...]` | POSITIONAL ARGUMENTS | Names of the target gRPC proxies to delete. |
| `gcloud compute target-grpc-proxies describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the target gRPC proxy to describe. |
| `gcloud compute target-grpc-proxies list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute target-grpc-proxies list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute target-grpc-proxies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute target-grpc-proxies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute target-grpc-proxies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute target-grpc-proxies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute target-grpc-proxies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha compute target-grpc-proxies config export` | `TARGET_GRPC_PROXY` | POSITIONAL ARGUMENTS | ID of the target GRPC proxy or fully qualified identifier for the target GRPC proxy. |
| `gcloud alpha compute target-grpc-proxies config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha compute target-grpc-proxies config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha compute target-grpc-proxies config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |
| `gcloud alpha compute target-grpc-proxies export` | `NAME` | POSITIONAL ARGUMENTS | Name of the target gRPC proxy to export. |
| `gcloud alpha compute target-grpc-proxies export` | `--destination=DESTINATION` | FLAGS | Path to a YAML file where the configuration will be exported. |
| `gcloud alpha compute target-grpc-proxies import` | `NAME` | POSITIONAL ARGUMENTS | Name of the target gRPC proxy to import. |
| `gcloud alpha compute target-grpc-proxies import` | `--source=SOURCE` | FLAGS | Path to a YAML file containing configuration export data. |
| `gcloud alpha compute target-grpc-proxies test-iam-permissions` | `TARGET_GRPC_PROXY` | POSITIONAL ARGUMENTS | ID of the target GRPC proxy or fully qualified identifier for the target GRPC proxy. |
| `gcloud alpha compute target-grpc-proxies test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | Permissions to test. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud alpha compute target-grpc-proxies export` / `gcloud alpha compute target-grpc-proxies import` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud alpha compute target-grpc-proxies export` / `gcloud alpha compute target-grpc-proxies import`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute target-grpc-proxies list NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute target-grpc-proxies list --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-grpc-proxies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
