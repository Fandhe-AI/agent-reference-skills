---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/number-registry/custom-ranges
---

# gcloud number-registry custom-ranges

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha number-registry custom-ranges create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry custom-ranges create - create a custom range
        resource

SYNOPSIS
    gcloud alpha number-registry custom-ranges create CUSTOM_RANGE [--async]
        [--attributes=[key=KEY],[value=VALUE]] [--description=DESCRIPTION]
        [--labels=[LABELS,...]] [--location=LOCATION]
        [--parent-range=PARENT_RANGE] [--realm=REALM] [--request-id=REQUEST_ID]
        [--ipv4-cidr-range=IPV4_CIDR_RANGE | --ipv6-cidr-range=IPV6_CIDR_RANGE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a custom range my-custom-range run:

        $ gcloud alpha number-registry custom-ranges create \
            my-custom-range --location=global --realm=my-realm \
            --ipv4-cidr-range=10.0.0.0/24 \
            --project=PROJECT_ID
```

### gcloud alpha number-registry custom-ranges delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CUSTOM_RANGE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry custom-ranges delete - delete a single custom
        range resource

SYNOPSIS
    gcloud alpha number-registry custom-ranges delete
        (CUSTOM_RANGE : --location=LOCATION) [--async] [--force]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a custom range CUSTOM_RANGE_ID run:

        $ gcloud alpha number-registry custom-ranges delete \
            CUSTOM_RANGE_ID --location=global \
            --project=PROJECT_ID
```

### gcloud alpha number-registry custom-ranges describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CUSTOM_RANGE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry custom-ranges describe - gets details of a
        single custom range resource

SYNOPSIS
    gcloud alpha number-registry custom-ranges describe
        (CUSTOM_RANGE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the details of a single custom range CUSTOM_RANGE_ID run:

        $ gcloud alpha number-registry custom-ranges describe \
            CUSTOM_RANGE_ID --location=global \
            --project=PROJECT_ID
```

### gcloud alpha number-registry custom-ranges find-free-ip-ranges

Adapted (not in the official docs): in this help text, the `find-free-ip-ranges` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CUSTOM_RANGE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry custom-ranges find-free-ip-ranges - find free
        IP ranges in a custom range

SYNOPSIS
    gcloud alpha number-registry custom-ranges find-free-ip-ranges
        (CUSTOM_RANGE : --location=LOCATION)
        --cidr-prefix-length=CIDR_PREFIX_LENGTH [--range-count=RANGE_COUNT]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To find free IP ranges in a custom range CUSTOM_RANGE_ID run:

        $ gcloud alpha number-registry custom-ranges find-free-ip-ranges \
            CUSTOM_RANGE_ID --location=global --cidr-prefix-length=24 \
            --range-count=1 \
            --project=PROJECT_ID
```

### gcloud alpha number-registry custom-ranges list

```text
NAME
    gcloud alpha number-registry custom-ranges list - list custom range
        resources

SYNOPSIS
    gcloud alpha number-registry custom-ranges list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all custom ranges run:

        $ gcloud alpha number-registry custom-ranges list --location=global
```

### gcloud alpha number-registry custom-ranges show-utilization

```text
NAME
    gcloud alpha number-registry custom-ranges show-utilization - show
        utilization of a custom range

SYNOPSIS
    gcloud alpha number-registry custom-ranges show-utilization
        (CUSTOM_RANGE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To show the utilization of a custom range my-custom-range run:

        $ gcloud alpha number-registry custom-ranges show-utilization \
            my-custom-range --location=global
```

### gcloud alpha number-registry custom-ranges update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CUSTOM_RANGE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry custom-ranges update - update the parameters
        of a single custom range resource

SYNOPSIS
    gcloud alpha number-registry custom-ranges update CUSTOM_RANGE [--async]
        [--description=DESCRIPTION] [--location=LOCATION]
        [--request-id=REQUEST_ID]
        [--attributes=[key=KEY],[value=VALUE]
          | --add-attributes=[key=KEY],[value=VALUE] --clear-attributes
          | --remove-attributes=[key=KEY],[value=VALUE]]
        [--clear-parent-range | --parent-range=PARENT_RANGE]
        [--clear-realm | --realm=REALM]
        [--ipv4-cidr-range=IPV4_CIDR_RANGE | --ipv6-cidr-range=IPV6_CIDR_RANGE]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the labels of a custom range CUSTOM_RANGE_ID run:

        $ gcloud alpha number-registry custom-ranges update \
            CUSTOM_RANGE_ID --location=global --update-labels=key=value \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha number-registry custom-ranges create` | `CUSTOM_RANGE` | POSITIONAL ARGUMENTS | ID of the customRange or fully qualified identifier for the customRange. |
| `gcloud alpha number-registry custom-ranges create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha number-registry custom-ranges create` | `--attributes=[key=KEY],[value=VALUE]` | FLAGS | The attributes of the CustomRange. |
| `gcloud alpha number-registry custom-ranges create` | `--description=DESCRIPTION` | FLAGS | The description of the CustomRange. |
| `gcloud alpha number-registry custom-ranges create` | `--labels=[LABELS,...]` | FLAGS | User-defined labels. |
| `gcloud alpha number-registry custom-ranges create` | `--location=LOCATION` | FLAGS | For resources \[custom\_range, parent-range, realm\], provides fallback value for resource location attribute. |
| `gcloud alpha number-registry custom-ranges create` | `--parent-range=PARENT_RANGE` | FLAGS | ID of the customRange or fully qualified identifier for the customRange. |
| `gcloud alpha number-registry custom-ranges create` | `--realm=REALM` | FLAGS | ID of the realm or fully qualified identifier for the realm. |
| `gcloud alpha number-registry custom-ranges create` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud alpha number-registry custom-ranges create` | `--ipv4-cidr-range=IPV4_CIDR_RANGE` | FLAGS | The IPv4 CIDR range of the CustomRange. |
| `gcloud alpha number-registry custom-ranges create` | `--ipv6-cidr-range=IPV6_CIDR_RANGE` | FLAGS | The IPv6 CIDR range of the CustomRange. |
| `gcloud alpha number-registry custom-ranges delete` | `CUSTOM_RANGE` | POSITIONAL ARGUMENTS | ID of the customRange or fully qualified identifier for the customRange. |
| `gcloud alpha number-registry custom-ranges delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the customRange resource. |
| `gcloud alpha number-registry custom-ranges delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha number-registry custom-ranges delete` | `--force` | FLAGS | If set to true, all associated resources will be deleted. |
| `gcloud alpha number-registry custom-ranges delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud alpha number-registry custom-ranges describe` | `CUSTOM_RANGE` | POSITIONAL ARGUMENTS | ID of the customRange or fully qualified identifier for the customRange. |
| `gcloud alpha number-registry custom-ranges describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the customRange resource. |
| `gcloud alpha number-registry custom-ranges find-free-ip-ranges` | `CUSTOM_RANGE` | POSITIONAL ARGUMENTS | ID of the customRange or fully qualified identifier for the customRange. |
| `gcloud alpha number-registry custom-ranges find-free-ip-ranges` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the customRange resource. |
| `gcloud alpha number-registry custom-ranges find-free-ip-ranges` | `--cidr-prefix-length=CIDR_PREFIX_LENGTH` | REQUIRED FLAGS | The prefix length of the free IP ranges to find. |
| `gcloud alpha number-registry custom-ranges find-free-ip-ranges` | `--range-count=RANGE_COUNT` | OPTIONAL FLAGS | The number of free IP ranges to find. |
| `gcloud alpha number-registry custom-ranges find-free-ip-ranges` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional request ID to identify requests. |
| `gcloud alpha number-registry custom-ranges list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha number-registry custom-ranges list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha number-registry custom-ranges list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha number-registry custom-ranges list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha number-registry custom-ranges list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha number-registry custom-ranges list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha number-registry custom-ranges show-utilization` | `CUSTOM_RANGE` | POSITIONAL ARGUMENTS | ID of the customRange or fully qualified identifier for the customRange. |
| `gcloud alpha number-registry custom-ranges show-utilization` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the customRange resource. |
| `gcloud alpha number-registry custom-ranges update` | `CUSTOM_RANGE` | POSITIONAL ARGUMENTS | ID of the customRange or fully qualified identifier for the customRange. |
| `gcloud alpha number-registry custom-ranges update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha number-registry custom-ranges update` | `--description=DESCRIPTION` | FLAGS | The description of the CustomRange. |
| `gcloud alpha number-registry custom-ranges update` | `--location=LOCATION` | FLAGS | For resources \[custom\_range, parent-range, realm\], provides fallback value for resource location attribute. |
| `gcloud alpha number-registry custom-ranges update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud alpha number-registry custom-ranges update` | `--attributes=[key=KEY],[value=VALUE]` | FLAGS | Set attributes to new value. |
| `gcloud alpha number-registry custom-ranges update` | `--add-attributes=[key=KEY],[value=VALUE]` | FLAGS | Add new value to attributes list. |
| `gcloud alpha number-registry custom-ranges update` | `--clear-attributes` | FLAGS | Clear attributes value and set to empty list. |
| `gcloud alpha number-registry custom-ranges update` | `--remove-attributes=[key=KEY],[value=VALUE]` | FLAGS | Remove existing value from attributes list. |
| `gcloud alpha number-registry custom-ranges update` | `--clear-parent-range` | FLAGS | Clear parent\_range value and set to null. |
| `gcloud alpha number-registry custom-ranges update` | `--parent-range=PARENT_RANGE` | FLAGS | ID of the customRange or fully qualified identifier for the customRange. |
| `gcloud alpha number-registry custom-ranges update` | `--clear-realm` | FLAGS | Clear realm value and set to null. |
| `gcloud alpha number-registry custom-ranges update` | `--realm=REALM` | FLAGS | ID of the realm or fully qualified identifier for the realm. |
| `gcloud alpha number-registry custom-ranges update` | `--ipv4-cidr-range=IPV4_CIDR_RANGE` | FLAGS | The IPv4 CIDR range of the CustomRange. |
| `gcloud alpha number-registry custom-ranges update` | `--ipv6-cidr-range=IPV6_CIDR_RANGE` | FLAGS | The IPv6 CIDR range of the CustomRange. |
| `gcloud alpha number-registry custom-ranges update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud alpha number-registry custom-ranges update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud alpha number-registry custom-ranges update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud alpha number-registry custom-ranges update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `find-free-ip-ranges` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CUSTOM_RANGE_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/number-registry/custom-ranges (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
