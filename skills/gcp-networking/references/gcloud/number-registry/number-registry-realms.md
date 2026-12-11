---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/number-registry/realms
---

# gcloud number-registry realms

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha number-registry realms create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, and adds the required flags `--registry-book` and `--traffic-type` as placeholders; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry realms create - create a realm resource

SYNOPSIS
    gcloud alpha number-registry realms create REALM
        --registry-book=REGISTRY_BOOK --traffic-type=TRAFFIC_TYPE [--async]
        [--ip-version=IP_VERSION] [--labels=[LABELS,...]] [--location=LOCATION]
        [--management-type=MANAGEMENT_TYPE] [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a realm my-realm run:

        $ gcloud alpha number-registry realms create my-realm \
            --location=global --registry-book=REGISTRY_BOOK \
            --traffic-type=TRAFFIC_TYPE --project=PROJECT_ID
```

### gcloud alpha number-registry realms delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`REALM_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry realms delete - delete a single realm resource

SYNOPSIS
    gcloud alpha number-registry realms delete (REALM : --location=LOCATION)
        [--async] [--force] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a realm REALM_ID run:

        $ gcloud alpha number-registry realms delete REALM_ID \
            --location=global \
            --project=PROJECT_ID
```

### gcloud alpha number-registry realms describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`REALM_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry realms describe - gets details of a single
        realm resource

SYNOPSIS
    gcloud alpha number-registry realms describe (REALM : --location=LOCATION)
        [--view=VIEW] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the details of a single realm REALM_ID run:

        $ gcloud alpha number-registry realms describe REALM_ID \
            --location=global \
            --project=PROJECT_ID
```

### gcloud alpha number-registry realms list

```text
NAME
    gcloud alpha number-registry realms list - list realm resources

SYNOPSIS
    gcloud alpha number-registry realms list --location=LOCATION [--view=VIEW]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all realms run:

        $ gcloud alpha number-registry realms list --location=global
```

### gcloud alpha number-registry realms update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`REALM_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry realms update - update the parameters of a
        single realm resource

SYNOPSIS
    gcloud alpha number-registry realms update REALM [--async]
        [--ip-version=IP_VERSION] [--location=LOCATION]
        [--management-type=MANAGEMENT_TYPE] [--registry-book=REGISTRY_BOOK]
        [--request-id=REQUEST_ID] [--traffic-type=TRAFFIC_TYPE]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the labels of a realm REALM_ID run:

        $ gcloud alpha number-registry realms update REALM_ID \
            --location=global --update-labels=key=value \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha number-registry realms create` | `REALM` | POSITIONAL ARGUMENTS | ID of the realm or fully qualified identifier for the realm. |
| `gcloud alpha number-registry realms create` | `--registry-book=REGISTRY_BOOK` | REQUIRED FLAGS | ID of the registryBook or fully qualified identifier for the registryBook. |
| `gcloud alpha number-registry realms create` | `--traffic-type=TRAFFIC_TYPE` | REQUIRED FLAGS | Traffic type of the Realm. |
| `gcloud alpha number-registry realms create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha number-registry realms create` | `--ip-version=IP_VERSION` | OPTIONAL FLAGS | IP version of the Realm. |
| `gcloud alpha number-registry realms create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | User-defined labels. |
| `gcloud alpha number-registry realms create` | `--location=LOCATION` | OPTIONAL FLAGS | For resources \[realm, registry-book\], provides fallback value for resource location attribute. |
| `gcloud alpha number-registry realms create` | `--management-type=MANAGEMENT_TYPE` | OPTIONAL FLAGS | Management type of the Realm. |
| `gcloud alpha number-registry realms create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional request ID to identify requests. |
| `gcloud alpha number-registry realms delete` | `REALM` | POSITIONAL ARGUMENTS | ID of the realm or fully qualified identifier for the realm. |
| `gcloud alpha number-registry realms delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the realm resource. |
| `gcloud alpha number-registry realms delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha number-registry realms delete` | `--force` | FLAGS | If set to true, all associated resources will be deleted. |
| `gcloud alpha number-registry realms delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud alpha number-registry realms describe` | `REALM` | POSITIONAL ARGUMENTS | ID of the realm or fully qualified identifier for the realm. |
| `gcloud alpha number-registry realms describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the realm resource. |
| `gcloud alpha number-registry realms describe` | `--view=VIEW` | FLAGS | The view of the Realm to retrieve. |
| `gcloud alpha number-registry realms list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha number-registry realms list` | `--view=VIEW` | FLAGS | The view of the Realm to retrieve. |
| `gcloud alpha number-registry realms list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha number-registry realms list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha number-registry realms list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha number-registry realms list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha number-registry realms list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha number-registry realms update` | `REALM` | POSITIONAL ARGUMENTS | ID of the realm or fully qualified identifier for the realm. |
| `gcloud alpha number-registry realms update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha number-registry realms update` | `--ip-version=IP_VERSION` | FLAGS | IP version of the Realm. |
| `gcloud alpha number-registry realms update` | `--location=LOCATION` | FLAGS | For resources \[realm, registry-book\], provides fallback value for resource location attribute. |
| `gcloud alpha number-registry realms update` | `--management-type=MANAGEMENT_TYPE` | FLAGS | Management type of the Realm. |
| `gcloud alpha number-registry realms update` | `--registry-book=REGISTRY_BOOK` | FLAGS | ID of the registryBook or fully qualified identifier for the registryBook. |
| `gcloud alpha number-registry realms update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud alpha number-registry realms update` | `--traffic-type=TRAFFIC_TYPE` | FLAGS | Traffic type of the Realm. |
| `gcloud alpha number-registry realms update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud alpha number-registry realms update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud alpha number-registry realms update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud alpha number-registry realms update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`REALM_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/number-registry/realms (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
