---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/workspace-key-access/endpoints
---

# gcloud workspace-key-access endpoints

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta workspace-key-access endpoints create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONFIG_ID`, `CRYPTO_KEY_ID`, `KEY_RING_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta workspace-key-access endpoints create - create a Workspace Key
        Access endpoint

SYNOPSIS
    gcloud beta workspace-key-access endpoints create ENDPOINT --config=CONFIG
        --kms-key=KMS_KEY [--annotations=[ANNOTATIONS,...]] [--async]
        [--labels=[LABELS,...]] [--location=LOCATION] [--request-id=REQUEST_ID]
        [--tags=[TAGS,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create endpoint my-endpoint attached to config CONFIG_ID and Cloud KMS
    key CRYPTO_KEY_ID, run:

        $ gcloud beta workspace-key-access endpoints create my-endpoint \
            --location=us \
            --config=projects/PROJECT_ID/locations/us/configs/CONFIG_ID \
            --kms-key=projects/PROJECT_ID/locations/us-east1/keyRings/KEY_RING_ID/cryptoKeys/CRYPTO_KEY_ID \
            --project=PROJECT_ID
```

### gcloud beta workspace-key-access endpoints describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta workspace-key-access endpoints describe - describe a Workspace
        Key Access endpoint

SYNOPSIS
    gcloud beta workspace-key-access endpoints describe
        (ENDPOINT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe endpoint ENDPOINT_ID, run:

        $ gcloud beta workspace-key-access endpoints describe ENDPOINT_ID \
            --location=us \
            --project=PROJECT_ID
```

### gcloud beta workspace-key-access endpoints disable

Adapted (not in the official docs): in this help text, the `disable` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta workspace-key-access endpoints disable - disable a Workspace
        Key Access endpoint

SYNOPSIS
    gcloud beta workspace-key-access endpoints disable
        (ENDPOINT : --location=LOCATION) [--async] [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To disable endpoint ENDPOINT_ID, run:

        $ gcloud beta workspace-key-access endpoints disable ENDPOINT_ID \
            --location=us \
            --project=PROJECT_ID
```

### gcloud beta workspace-key-access endpoints enable

Adapted (not in the official docs): in this help text, the `enable` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENDPOINT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta workspace-key-access endpoints enable - enable a Workspace Key
        Access endpoint

SYNOPSIS
    gcloud beta workspace-key-access endpoints enable
        (ENDPOINT : --location=LOCATION) [--async] [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To enable endpoint ENDPOINT_ID, run:

        $ gcloud beta workspace-key-access endpoints enable ENDPOINT_ID \
            --location=us \
            --project=PROJECT_ID
```

### gcloud beta workspace-key-access endpoints list

```text
NAME
    gcloud beta workspace-key-access endpoints list - list Workspace Key Access
        endpoints

SYNOPSIS
    gcloud beta workspace-key-access endpoints list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list endpoints, run:

        $ gcloud beta workspace-key-access endpoints list --location=us
```

### gcloud beta workspace-key-access endpoints update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONFIG_ID`, `ENDPOINT_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta workspace-key-access endpoints update - update a Workspace Key
        Access endpoint

SYNOPSIS
    gcloud beta workspace-key-access endpoints update ENDPOINT [--async]
        [--config=CONFIG] [--location=LOCATION] [--request-id=REQUEST_ID]
        [--annotations=[ANNOTATIONS,...]
          | --update-annotations=[UPDATE_ANNOTATIONS,...] --clear-annotations
          | --remove-annotations=REMOVE_ANNOTATIONS]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS]
        [--tags=[TAGS,...] | --update-tags=[UPDATE_TAGS,...] --clear-tags
          | --remove-tags=REMOVE_TAGS] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update endpoint ENDPOINT_ID to use config CONFIG_ID, run:

        $ gcloud beta workspace-key-access endpoints update ENDPOINT_ID \
            --location=us \
            --config=projects/PROJECT_ID/locations/us/configs/CONFIG_ID \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta workspace-key-access endpoints create` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud beta workspace-key-access endpoints create` | `--config=CONFIG` | REQUIRED FLAGS | ID of the config or fully qualified identifier for the config. |
| `gcloud beta workspace-key-access endpoints create` | `--kms-key=KMS_KEY` | REQUIRED FLAGS | The Cloud KMS CryptoKey resource name. |
| `gcloud beta workspace-key-access endpoints create` | `--annotations=[ANNOTATIONS,...]` | OPTIONAL FLAGS | Annotations as key-value pairs. |
| `gcloud beta workspace-key-access endpoints create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta workspace-key-access endpoints create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Labels as key-value pairs. |
| `gcloud beta workspace-key-access endpoints create` | `--location=LOCATION` | OPTIONAL FLAGS | For resources \[endpoint, config\], provides fallback value for resource location attribute. |
| `gcloud beta workspace-key-access endpoints create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional request ID to identify requests. |
| `gcloud beta workspace-key-access endpoints create` | `--tags=[TAGS,...]` | OPTIONAL FLAGS | Tag bindings as key-value pairs. |
| `gcloud beta workspace-key-access endpoints describe` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud beta workspace-key-access endpoints describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the endpoint resource. |
| `gcloud beta workspace-key-access endpoints disable` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud beta workspace-key-access endpoints disable` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the endpoint resource. |
| `gcloud beta workspace-key-access endpoints disable` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta workspace-key-access endpoints disable` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud beta workspace-key-access endpoints enable` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud beta workspace-key-access endpoints enable` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the endpoint resource. |
| `gcloud beta workspace-key-access endpoints enable` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta workspace-key-access endpoints enable` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud beta workspace-key-access endpoints list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta workspace-key-access endpoints list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta workspace-key-access endpoints list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta workspace-key-access endpoints list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta workspace-key-access endpoints list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta workspace-key-access endpoints list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta workspace-key-access endpoints update` | `ENDPOINT` | POSITIONAL ARGUMENTS | ID of the endpoint or fully qualified identifier for the endpoint. |
| `gcloud beta workspace-key-access endpoints update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta workspace-key-access endpoints update` | `--config=CONFIG` | FLAGS | ID of the config or fully qualified identifier for the config. |
| `gcloud beta workspace-key-access endpoints update` | `--location=LOCATION` | FLAGS | For resources \[endpoint, config\], provides fallback value for resource location attribute. |
| `gcloud beta workspace-key-access endpoints update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud beta workspace-key-access endpoints update` | `--annotations=[ANNOTATIONS,...]` | FLAGS | Set annotations to new value. |
| `gcloud beta workspace-key-access endpoints update` | `--update-annotations=[UPDATE_ANNOTATIONS,...]` | FLAGS | Update annotations value or add key value pair. |
| `gcloud beta workspace-key-access endpoints update` | `--clear-annotations` | FLAGS | Clear annotations value and set to empty map. |
| `gcloud beta workspace-key-access endpoints update` | `--remove-annotations=REMOVE_ANNOTATIONS` | FLAGS | Remove existing value from map annotations. |
| `gcloud beta workspace-key-access endpoints update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud beta workspace-key-access endpoints update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud beta workspace-key-access endpoints update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud beta workspace-key-access endpoints update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |
| `gcloud beta workspace-key-access endpoints update` | `--tags=[TAGS,...]` | FLAGS | Set tags to new value. |
| `gcloud beta workspace-key-access endpoints update` | `--update-tags=[UPDATE_TAGS,...]` | FLAGS | Update tags value or add key value pair. |
| `gcloud beta workspace-key-access endpoints update` | `--clear-tags` | FLAGS | Clear tags value and set to empty map. |
| `gcloud beta workspace-key-access endpoints update` | `--remove-tags=REMOVE_TAGS` | FLAGS | Remove existing value from map tags. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `disable` / `enable` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CONFIG_ID`, `CRYPTO_KEY_ID`, `ENDPOINT_ID`, `KEY_RING_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/workspace-key-access/endpoints (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
