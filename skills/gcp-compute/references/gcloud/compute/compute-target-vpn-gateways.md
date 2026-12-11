---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-vpn-gateways
---

# gcloud compute target-vpn-gateways

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute target-vpn-gateways create

```text
NAME
    gcloud compute target-vpn-gateways create - create a Cloud VPN Classic
        Target VPN Gateway

SYNOPSIS
    gcloud compute target-vpn-gateways create NAME --network=NETWORK
        [--description=DESCRIPTION] [--region=REGION]
        [--resource-manager-tags=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-vpn-gateways create is used to create a Cloud VPN
    Classic Target VPN Gateway. A Target VPN Gateway can reference one or more
    VPN tunnels that connect it to the remote tunnel endpoint. A Target VPN
    Gateway may also be referenced by one or more forwarding rules that define
    which packets the gateway is responsible for routing.

POSITIONAL ARGUMENTS
     NAME
        Name of the Target VPN Gateway to create.

REQUIRED FLAGS
     --network=NETWORK
        A reference to a network in this project to contain the VPN Gateway.

OPTIONAL FLAGS
     --description=DESCRIPTION
        An optional, textual description for the target VPN Gateway.

     --region=REGION
        Region of the Target VPN Gateway to create. If not specified, you might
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

     --resource-manager-tags=[KEY=VALUE,...]
        A comma-separated list of Resource Manager tags to apply to the target
        VPN gateway.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-vpn-gateways create

        $ gcloud beta compute target-vpn-gateways create
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute target-vpn-gateways create NAME_ID \
    --network=NETWORK
```

### gcloud compute target-vpn-gateways delete

```text
NAME
    gcloud compute target-vpn-gateways delete - delete Cloud VPN Classic Target
        VPN Gateways

SYNOPSIS
    gcloud compute target-vpn-gateways delete NAME [NAME ...] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-vpn-gateways delete deletes one or more Compute
    Engine Cloud VPN Classic Target VPN Gateways.

POSITIONAL ARGUMENTS
     NAME [NAME ...]
        Names of the Target VPN Gateways to delete.

FLAGS
     --region=REGION
        Region of the Target VPN Gateways to delete. If not specified, you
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

        $ gcloud alpha compute target-vpn-gateways delete

        $ gcloud beta compute target-vpn-gateways delete
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute target-vpn-gateways delete NAME_ID
```

### gcloud compute target-vpn-gateways describe

```text
NAME
    gcloud compute target-vpn-gateways describe - describe a Compute Engine
        Cloud VPN Classic Target VPN Gateway

SYNOPSIS
    gcloud compute target-vpn-gateways describe NAME [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-vpn-gateways describe displays all data associated
    with a Compute Engine Cloud VPN Target VPN Gateway in a project.

POSITIONAL ARGUMENTS
     NAME
        Name of the Target VPN Gateway to describe.

FLAGS
     --region=REGION
        Region of the Target VPN Gateway to describe. If not specified, you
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

        $ gcloud alpha compute target-vpn-gateways describe

        $ gcloud beta compute target-vpn-gateways describe
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud compute target-vpn-gateways describe NAME_ID
```

### gcloud compute target-vpn-gateways list

```text
NAME
    gcloud compute target-vpn-gateways list - list Google Compute Engine Cloud
        VPN Classic Target VPN Gateways

SYNOPSIS
    gcloud compute target-vpn-gateways list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-vpn-gateways list displays all Google Compute Engine
    Cloud VPN Classic Target VPN Gateways in a project.

    By default, Cloud VPN Classic Target VPN Gateways from all regions are
    listed. The results can be narrowed down using a filter: --filter="region:(
    REGION ... )".

EXAMPLES
    To list all Cloud VPN Classic Target VPN Gateways in a project in table
    form, run:

        $ gcloud compute target-vpn-gateways list

    To list the URIs of all Cloud VPN Classic Target VPN Gateways in a project,
    run:

        $ gcloud compute target-vpn-gateways list --uri

    To list all Cloud VPN Classic Target VPN Gateways in the us-central1 and
    europe-west1 regions, run:

        $ gcloud compute target-vpn-gateways list \
            --filter="region:( us-central1 europe-west1 )"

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

     --regions=REGION,[REGION,...]
        If provided, only resources from the given regions are queried.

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

        $ gcloud alpha compute target-vpn-gateways list

        $ gcloud beta compute target-vpn-gateways list
```

### gcloud beta compute target-vpn-gateways create

```text
NAME
    gcloud beta compute target-vpn-gateways create - create a Cloud VPN Classic
        Target VPN Gateway

SYNOPSIS
    gcloud beta compute target-vpn-gateways create NAME --network=NETWORK
        [--description=DESCRIPTION] [--region=REGION]
        [--resource-manager-tags=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-vpn-gateways delete

```text
NAME
    gcloud beta compute target-vpn-gateways delete - delete Cloud VPN Classic
        Target VPN Gateways

SYNOPSIS
    gcloud beta compute target-vpn-gateways delete NAME [NAME ...]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-vpn-gateways describe

```text
NAME
    gcloud beta compute target-vpn-gateways describe - describe a Compute
        Engine Cloud VPN Classic Target VPN Gateway

SYNOPSIS
    gcloud beta compute target-vpn-gateways describe NAME [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-vpn-gateways list

```text
NAME
    gcloud beta compute target-vpn-gateways list - list Google Compute Engine
        Cloud VPN Classic Target VPN Gateways

SYNOPSIS
    gcloud beta compute target-vpn-gateways list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute target-vpn-gateways update

```text
NAME
    gcloud beta compute target-vpn-gateways update - update a Compute Engine
        Cloud VPN Classic Target VPN Gateway

SYNOPSIS
    gcloud beta compute target-vpn-gateways update NAME [--region=REGION]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-vpn-gateways config export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder, and adds `--region=REGION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute target-vpn-gateways config export - export the
        configuration for a Compute Engine target vpn gateway

SYNOPSIS
    gcloud alpha compute target-vpn-gateways config export
        ([TARGET_VPN_GATEWAY : --region=REGION] --all)
        [--path=PATH; default="-"] [--resource-format=RESOURCE_FORMAT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a target vpn gateway, run:

        $ gcloud alpha compute target-vpn-gateways config export \
            my-target-vpn-gateway \
            --project=PROJECT_ID \
            --region=REGION

    To export the configuration for a target vpn gateway to a file, run:

        $ gcloud alpha compute target-vpn-gateways config export \
            my-target-vpn-gateway --path=/path/to/dir/ \
            --project=PROJECT_ID \
            --region=REGION

    To export the configuration for a target vpn gateway in Terraform HCL
    format, run:

        $ gcloud alpha compute target-vpn-gateways config export \
            my-target-vpn-gateway --resource-format=terraform \
            --project=PROJECT_ID \
            --region=REGION

    To export the configurations for all target vpn gateways within a project,
    run:

        $ gcloud alpha compute target-vpn-gateways config export --all \
            --project=PROJECT_ID
```

### gcloud alpha compute target-vpn-gateways create

```text
NAME
    gcloud alpha compute target-vpn-gateways create - create a Cloud VPN
        Classic Target VPN Gateway

SYNOPSIS
    gcloud alpha compute target-vpn-gateways create NAME --network=NETWORK
        [--description=DESCRIPTION] [--region=REGION]
        [--resource-manager-tags=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-vpn-gateways delete

```text
NAME
    gcloud alpha compute target-vpn-gateways delete - delete Cloud VPN Classic
        Target VPN Gateways

SYNOPSIS
    gcloud alpha compute target-vpn-gateways delete NAME [NAME ...]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-vpn-gateways describe

```text
NAME
    gcloud alpha compute target-vpn-gateways describe - describe a Compute
        Engine Cloud VPN Classic Target VPN Gateway

SYNOPSIS
    gcloud alpha compute target-vpn-gateways describe NAME [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-vpn-gateways list

```text
NAME
    gcloud alpha compute target-vpn-gateways list - list Google Compute Engine
        Cloud VPN Classic Target VPN Gateways

SYNOPSIS
    gcloud alpha compute target-vpn-gateways list [NAME ...]
        [--regexp=REGEXP, -r REGEXP] [--regions=REGION,[REGION,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-vpn-gateways test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute target-vpn-gateways test-iam-permissions - test IAM
        permissions for a Compute Engine target VPN gateway

SYNOPSIS
    gcloud alpha compute target-vpn-gateways test-iam-permissions
        (TARGET_VPN_GATEWAY : --region=REGION) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To test if the caller has 'compute.targetVpnGateways.get' permission on a
    target VPN gateway, run:

        $ gcloud alpha compute target-vpn-gateways test-iam-permissions \
            my-target-vpn-gateway --region=REGION \
            --permissions=compute.targetVpnGateways.get \
            --project=PROJECT_ID
```

### gcloud alpha compute target-vpn-gateways update

```text
NAME
    gcloud alpha compute target-vpn-gateways update - update a Compute Engine
        Cloud VPN Classic Target VPN Gateway

SYNOPSIS
    gcloud alpha compute target-vpn-gateways update NAME [--region=REGION]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute target-vpn-gateways create` | `NAME` | POSITIONAL ARGUMENTS | Name of the Target VPN Gateway to create. |
| `gcloud compute target-vpn-gateways create` | `--network=NETWORK` | REQUIRED FLAGS | A reference to a network in this project to contain the VPN Gateway. |
| `gcloud compute target-vpn-gateways create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the target VPN Gateway. |
| `gcloud compute target-vpn-gateways create` | `--region=REGION` | OPTIONAL FLAGS | Region of the Target VPN Gateway to create. |
| `gcloud compute target-vpn-gateways create` | `--resource-manager-tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | A comma-separated list of Resource Manager tags to apply to the target VPN gateway. |
| `gcloud compute target-vpn-gateways delete` | `NAME [NAME ...]` | POSITIONAL ARGUMENTS | Names of the Target VPN Gateways to delete. |
| `gcloud compute target-vpn-gateways delete` | `--region=REGION` | FLAGS | Region of the Target VPN Gateways to delete. |
| `gcloud compute target-vpn-gateways describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the Target VPN Gateway to describe. |
| `gcloud compute target-vpn-gateways describe` | `--region=REGION` | FLAGS | Region of the Target VPN Gateway to describe. |
| `gcloud compute target-vpn-gateways list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute target-vpn-gateways list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute target-vpn-gateways list` | `--regions=REGION,[REGION,...]` | FLAGS | If provided, only resources from the given regions are queried. |
| `gcloud compute target-vpn-gateways list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute target-vpn-gateways list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute target-vpn-gateways list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute target-vpn-gateways list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute target-vpn-gateways list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta compute target-vpn-gateways update` | `NAME` | POSITIONAL ARGUMENTS | Name of the Target VPN Gateway to operate on. |
| `gcloud beta compute target-vpn-gateways update` | `--region=REGION` | FLAGS | Region of the Target VPN Gateway to operate on. |
| `gcloud beta compute target-vpn-gateways update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud beta compute target-vpn-gateways update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud beta compute target-vpn-gateways update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud alpha compute target-vpn-gateways config export` | `TARGET_VPN_GATEWAY` | POSITIONAL ARGUMENTS | ID of the target VPN gateway or fully qualified identifier for the target VPN gateway. |
| `gcloud alpha compute target-vpn-gateways config export` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud alpha compute target-vpn-gateways config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha compute target-vpn-gateways config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha compute target-vpn-gateways config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |
| `gcloud alpha compute target-vpn-gateways test-iam-permissions` | `TARGET_VPN_GATEWAY` | POSITIONAL ARGUMENTS | ID of the target VPN gateway or fully qualified identifier for the target VPN gateway. |
| `gcloud alpha compute target-vpn-gateways test-iam-permissions` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine region. |
| `gcloud alpha compute target-vpn-gateways test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | Permissions to be tested. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute target-vpn-gateways create` / `gcloud compute target-vpn-gateways delete` / `gcloud compute target-vpn-gateways describe` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute target-vpn-gateways create` / `gcloud compute target-vpn-gateways delete`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- No example (not in the official docs): the help of `gcloud beta compute target-vpn-gateways update` has no EXAMPLES in any release track on this page, and its SYNOPSIS has no update flag that takes a single value to use as a placeholder, so this page adds no minimal example for it; see the SYNOPSIS and the flag descriptions above.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION`.
- Corrected from the official docs (IAM policy examples): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud compute target-vpn-gateways list NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute target-vpn-gateways list --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-vpn-gateways (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
