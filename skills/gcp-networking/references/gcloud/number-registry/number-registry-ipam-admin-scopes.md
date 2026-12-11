---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/number-registry/ipam-admin-scopes
---

# gcloud number-registry ipam-admin-scopes

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha number-registry ipam-admin-scopes check-availability

Adapted (not in the official docs): in this help text, the `check-availability` example joins the wrapped command line (the help text has a backslash followed by spaces); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry ipam-admin-scopes check-availability - check
        the availability of IPAM admin scopes

SYNOPSIS
    gcloud alpha number-registry ipam-admin-scopes check-availability
        --location=LOCATION --scopes=[SCOPES,...] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To check the availability of an organization scope run:

    $ gcloud alpha number-registry ipam-admin-scopes check-availability \
        --location=global \
        --scopes organizations/123456789
```

### gcloud alpha number-registry ipam-admin-scopes cleanup

Adapted (not in the official docs): in this help text, the `cleanup` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`IPAM_ADMIN_SCOPE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry ipam-admin-scopes cleanup - clean up a single
        IPAM admin scope resource

SYNOPSIS
    gcloud alpha number-registry ipam-admin-scopes cleanup
        (IPAM_ADMIN_SCOPE : --location=LOCATION) [--async]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To clean up an IPAM admin scope IPAM_ADMIN_SCOPE_ID run:

        $ gcloud alpha number-registry ipam-admin-scopes cleanup \
            IPAM_ADMIN_SCOPE_ID --location=global \
            --project=PROJECT_ID
```

### gcloud alpha number-registry ipam-admin-scopes create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, and adds the required flags `--enabled-addon-platforms` and `--scopes` as placeholders; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry ipam-admin-scopes create - create an IPAM
        admin scope resource

SYNOPSIS
    gcloud alpha number-registry ipam-admin-scopes create
        (IPAM_ADMIN_SCOPE : --location=LOCATION)
        --enabled-addon-platforms=[ENABLED_ADDON_PLATFORMS,...]
        --scopes=[SCOPES,...] [--async] [--labels=[LABELS,...]]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create an IPAM admin scope my-ipam-admin-scope run:

        $ gcloud alpha number-registry ipam-admin-scopes create \
            my-ipam-admin-scope --location=global \
            --enabled-addon-platforms=ENABLED_ADDON_PLATFORMS \
            --scopes=SCOPES --project=PROJECT_ID
```

### gcloud alpha number-registry ipam-admin-scopes delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`IPAM_ADMIN_SCOPE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry ipam-admin-scopes delete - delete a single
        IPAM admin scope resource

SYNOPSIS
    gcloud alpha number-registry ipam-admin-scopes delete
        (IPAM_ADMIN_SCOPE : --location=LOCATION) [--async] [--force]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an IPAM admin scope IPAM_ADMIN_SCOPE_ID run:

        $ gcloud alpha number-registry ipam-admin-scopes delete \
            IPAM_ADMIN_SCOPE_ID --location=global \
            --project=PROJECT_ID
```

### gcloud alpha number-registry ipam-admin-scopes describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`IPAM_ADMIN_SCOPE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry ipam-admin-scopes describe - gets details of a
        single IPAM admin scope resource

SYNOPSIS
    gcloud alpha number-registry ipam-admin-scopes describe
        (IPAM_ADMIN_SCOPE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the details of a single IPAM admin scope IPAM_ADMIN_SCOPE_ID run:

        $ gcloud alpha number-registry ipam-admin-scopes describe \
            IPAM_ADMIN_SCOPE_ID --location=global \
            --project=PROJECT_ID
```

### gcloud alpha number-registry ipam-admin-scopes disable

Adapted (not in the official docs): in this help text, the `disable` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`IPAM_ADMIN_SCOPE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry ipam-admin-scopes disable - disable a single
        IPAM admin scope resource

SYNOPSIS
    gcloud alpha number-registry ipam-admin-scopes disable
        (IPAM_ADMIN_SCOPE : --location=LOCATION) [--async]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To disable an IPAM admin scope IPAM_ADMIN_SCOPE_ID run:

        $ gcloud alpha number-registry ipam-admin-scopes disable \
            IPAM_ADMIN_SCOPE_ID --location=global \
            --project=PROJECT_ID
```

### gcloud alpha number-registry ipam-admin-scopes list

```text
NAME
    gcloud alpha number-registry ipam-admin-scopes list - list IPAM admin scope
        resources

SYNOPSIS
    gcloud alpha number-registry ipam-admin-scopes list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all IPAM admin scopes run:

        $ gcloud alpha number-registry ipam-admin-scopes list \
            --location=global
```

### gcloud alpha number-registry ipam-admin-scopes update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`IPAM_ADMIN_SCOPE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry ipam-admin-scopes update - update the
        parameters of a single IPAM admin scope resource

SYNOPSIS
    gcloud alpha number-registry ipam-admin-scopes update
        (IPAM_ADMIN_SCOPE : --location=LOCATION) [--async]
        [--enabled-addon-platforms=[ENABLED_ADDON_PLATFORMS,...]]
        [--request-id=REQUEST_ID] [--scopes=[SCOPES,...]]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the labels of an IPAM admin scope IPAM_ADMIN_SCOPE_ID run:

        $ gcloud alpha number-registry ipam-admin-scopes update \
            IPAM_ADMIN_SCOPE_ID --location=global --update-labels=key=value \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha number-registry ipam-admin-scopes check-availability` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha number-registry ipam-admin-scopes check-availability` | `--scopes=[SCOPES,...]` | REQUIRED FLAGS | The administrative scopes to check for availability. |
| `gcloud alpha number-registry ipam-admin-scopes cleanup` | `IPAM_ADMIN_SCOPE` | POSITIONAL ARGUMENTS | ID of the ipamAdminScope or fully qualified identifier for the ipamAdminScope. |
| `gcloud alpha number-registry ipam-admin-scopes cleanup` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the ipamAdminScope resource. |
| `gcloud alpha number-registry ipam-admin-scopes cleanup` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha number-registry ipam-admin-scopes cleanup` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud alpha number-registry ipam-admin-scopes create` | `IPAM_ADMIN_SCOPE` | POSITIONAL ARGUMENTS | ID of the ipamAdminScope or fully qualified identifier for the ipamAdminScope. |
| `gcloud alpha number-registry ipam-admin-scopes create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the ipamAdminScope resource. |
| `gcloud alpha number-registry ipam-admin-scopes create` | `--enabled-addon-platforms=[ENABLED_ADDON_PLATFORMS,...]` | REQUIRED FLAGS | Add-on platforms that are enabled for this IpamAdminScope. |
| `gcloud alpha number-registry ipam-admin-scopes create` | `--scopes=[SCOPES,...]` | REQUIRED FLAGS | Administrative scopes enabled for IP address discovery and management. |
| `gcloud alpha number-registry ipam-admin-scopes create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha number-registry ipam-admin-scopes create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | User-defined labels. |
| `gcloud alpha number-registry ipam-admin-scopes create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional request ID to identify requests. |
| `gcloud alpha number-registry ipam-admin-scopes delete` | `IPAM_ADMIN_SCOPE` | POSITIONAL ARGUMENTS | ID of the ipamAdminScope or fully qualified identifier for the ipamAdminScope. |
| `gcloud alpha number-registry ipam-admin-scopes delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the ipamAdminScope resource. |
| `gcloud alpha number-registry ipam-admin-scopes delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha number-registry ipam-admin-scopes delete` | `--force` | FLAGS | If set to true, all associated resources will be deleted. |
| `gcloud alpha number-registry ipam-admin-scopes delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud alpha number-registry ipam-admin-scopes describe` | `IPAM_ADMIN_SCOPE` | POSITIONAL ARGUMENTS | ID of the ipamAdminScope or fully qualified identifier for the ipamAdminScope. |
| `gcloud alpha number-registry ipam-admin-scopes describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the ipamAdminScope resource. |
| `gcloud alpha number-registry ipam-admin-scopes disable` | `IPAM_ADMIN_SCOPE` | POSITIONAL ARGUMENTS | ID of the ipamAdminScope or fully qualified identifier for the ipamAdminScope. |
| `gcloud alpha number-registry ipam-admin-scopes disable` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the ipamAdminScope resource. |
| `gcloud alpha number-registry ipam-admin-scopes disable` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha number-registry ipam-admin-scopes disable` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud alpha number-registry ipam-admin-scopes list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha number-registry ipam-admin-scopes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha number-registry ipam-admin-scopes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha number-registry ipam-admin-scopes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha number-registry ipam-admin-scopes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha number-registry ipam-admin-scopes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha number-registry ipam-admin-scopes update` | `IPAM_ADMIN_SCOPE` | POSITIONAL ARGUMENTS | ID of the ipamAdminScope or fully qualified identifier for the ipamAdminScope. |
| `gcloud alpha number-registry ipam-admin-scopes update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the ipamAdminScope resource. |
| `gcloud alpha number-registry ipam-admin-scopes update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha number-registry ipam-admin-scopes update` | `--enabled-addon-platforms=[ENABLED_ADDON_PLATFORMS,...]` | FLAGS | Add-on platforms that are enabled for this IpamAdminScope. |
| `gcloud alpha number-registry ipam-admin-scopes update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud alpha number-registry ipam-admin-scopes update` | `--scopes=[SCOPES,...]` | FLAGS | Administrative scopes enabled for IP address discovery and management. |
| `gcloud alpha number-registry ipam-admin-scopes update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud alpha number-registry ipam-admin-scopes update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud alpha number-registry ipam-admin-scopes update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud alpha number-registry ipam-admin-scopes update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cleanup` / `create` / `delete` / `disable` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`IPAM_ADMIN_SCOPE_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/number-registry/ipam-admin-scopes (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
