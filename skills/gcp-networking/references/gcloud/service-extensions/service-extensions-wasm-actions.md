---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/service-extensions/wasm-actions
---

# gcloud service-extensions wasm-actions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha service-extensions wasm-actions create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha service-extensions wasm-actions create - create a WasmAction
        resource

SYNOPSIS
    gcloud alpha service-extensions wasm-actions create
        (WASM_ACTION : --location=LOCATION) --wasm-plugin=WASM_PLUGIN [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--supported-events=[EVENT,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a WasmAction called my-action using the my-plugin plugin, run:

        $ gcloud alpha service-extensions wasm-actions create my-action \
            --wasm-plugin=my-plugin \
            --project=PROJECT_ID

    You may also specify the full resource path to a plugin, for example,
    projects/my-project/locations/global/wasmPlugins/my-plugin
```

### gcloud alpha service-extensions wasm-actions delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`WASM_ACTION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha service-extensions wasm-actions delete - delete a WasmAction
        resource

SYNOPSIS
    gcloud alpha service-extensions wasm-actions delete
        (WASM_ACTION : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a WasmAction called 'WASM_ACTION_ID', run:

        $ gcloud alpha service-extensions wasm-actions delete WASM_ACTION_ID \
            --project=PROJECT_ID
```

### gcloud alpha service-extensions wasm-actions describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`WASM_ACTION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha service-extensions wasm-actions describe - show details about
        a WasmAction resource

SYNOPSIS
    gcloud alpha service-extensions wasm-actions describe
        (WASM_ACTION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To show details about a WasmAction, run:

        $ gcloud alpha service-extensions wasm-actions describe \
            WASM_ACTION_ID \
            --project=PROJECT_ID
```

### gcloud alpha service-extensions wasm-actions list

```text
NAME
    gcloud alpha service-extensions wasm-actions list - list all WasmAction
        resources

SYNOPSIS
    gcloud alpha service-extensions wasm-actions list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list existing WasmAction resources, run:

        $ gcloud alpha service-extensions wasm-actions list
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha service-extensions wasm-actions create` | `WASM_ACTION` | POSITIONAL ARGUMENTS | ID of the WasmAction or fully qualified identifier for the WasmAction. |
| `gcloud alpha service-extensions wasm-actions create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location ID. |
| `gcloud alpha service-extensions wasm-actions create` | `--wasm-plugin=WASM_PLUGIN` | REQUIRED FLAGS | ID of the WasmPlugin or fully qualified identifier for the WasmPlugin. |
| `gcloud alpha service-extensions wasm-actions create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha service-extensions wasm-actions create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A human-readable description of the resource. |
| `gcloud alpha service-extensions wasm-actions create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud alpha service-extensions wasm-actions create` | `--supported-events=[EVENT,...]` | OPTIONAL FLAGS | Specify the portion of the request/response payload to be processed by the plugin. |
| `gcloud alpha service-extensions wasm-actions delete` | `WASM_ACTION` | POSITIONAL ARGUMENTS | ID of the WasmAction or fully qualified identifier for the WasmAction. |
| `gcloud alpha service-extensions wasm-actions delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location ID. |
| `gcloud alpha service-extensions wasm-actions delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha service-extensions wasm-actions describe` | `WASM_ACTION` | POSITIONAL ARGUMENTS | ID of the WasmAction or fully qualified identifier for the WasmAction. |
| `gcloud alpha service-extensions wasm-actions describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location ID. |
| `gcloud alpha service-extensions wasm-actions list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha service-extensions wasm-actions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha service-extensions wasm-actions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha service-extensions wasm-actions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha service-extensions wasm-actions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha service-extensions wasm-actions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`WASM_ACTION_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/service-extensions/wasm-actions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
