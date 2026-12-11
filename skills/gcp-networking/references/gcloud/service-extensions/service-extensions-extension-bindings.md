---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/service-extensions/extension-bindings
---

# gcloud service-extensions extension-bindings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta service-extensions extension-bindings create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and adds the arguments and required flags that the SYNOPSIS requires as placeholders; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta service-extensions extension-bindings create - create
        extensionBindings

SYNOPSIS
    gcloud beta service-extensions extension-bindings create
        (EXTENSION_BINDING : --location=LOCATION)
        --producer-extension=PRODUCER_EXTENSION
        (--target-resources=[TARGET_RESOURCES,...] --scope-parent=SCOPE_PARENT
          --scope-resource-types=[SCOPE_RESOURCE_TYPES,...]) [--async]
        [--description=DESCRIPTION] [--etag=ETAG] [--fail-open]
        [--labels=[LABELS,...]] [--match-conditions=[to=TO]]
        [--producer-metadata=[PRODUCER_METADATA,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create the extensionBinding, run:

        $ gcloud beta service-extensions extension-bindings create \
            EXTENSION_BINDING --location=LOCATION \
            --producer-extension=PRODUCER_EXTENSION \
            --target-resources=TARGET_RESOURCES --scope-parent=SCOPE_PARENT \
            --scope-resource-types=SCOPE_RESOURCE_TYPES --project=PROJECT_ID
```

### gcloud beta service-extensions extension-bindings delete

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud beta service-extensions extension-bindings delete` example adds the arguments that the SYNOPSIS requires (`EXTENSION_BINDING --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta service-extensions extension-bindings delete - delete
        extensionBindings

SYNOPSIS
    gcloud beta service-extensions extension-bindings delete
        (EXTENSION_BINDING : --location=LOCATION) [--async] [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete the extensionBinding, run:

        $ gcloud beta service-extensions extension-bindings delete EXTENSION_BINDING --location=LOCATION --project=PROJECT_ID
```

### gcloud beta service-extensions extension-bindings describe

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud beta service-extensions extension-bindings describe` example adds the arguments that the SYNOPSIS requires (`EXTENSION_BINDING --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta service-extensions extension-bindings describe - describe
        extensionBindings

SYNOPSIS
    gcloud beta service-extensions extension-bindings describe
        (EXTENSION_BINDING : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the extensionBinding, run:

        $ gcloud beta service-extensions extension-bindings describe EXTENSION_BINDING --location=LOCATION --project=PROJECT_ID
```

### gcloud beta service-extensions extension-bindings import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta service-extensions extension-bindings import - import
        (create or update) extensionBinding from a file

SYNOPSIS
    gcloud beta service-extensions extension-bindings import
        (EXTENSION_BINDING : --location=LOCATION) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To import ExtensionBinding resource named my-extension-binding from a YAML
    file in us-central1, run:

        $ gcloud beta service-extensions extension-bindings import \
          my-extension-binding --source=my-extension-binding.yaml \
          --location=us-central1 \
          --project=PROJECT_ID
```

### gcloud beta service-extensions extension-bindings list

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud beta service-extensions extension-bindings list` example adds the arguments that the SYNOPSIS requires (`--location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta service-extensions extension-bindings list - list
        extensionBindings

SYNOPSIS
    gcloud beta service-extensions extension-bindings list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all extensionBindings, run:

        $ gcloud beta service-extensions extension-bindings list --location=LOCATION --project=PROJECT_ID
```

### gcloud beta service-extensions extension-bindings update

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud beta service-extensions extension-bindings update` example adds the arguments that the SYNOPSIS requires and a field to change (`EXTENSION_BINDING --location=LOCATION --description=DESCRIPTION`) and the target project (`--project=PROJECT_ID`), and its description is changed to match those arguments; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta service-extensions extension-bindings update - update
        extensionBindings

SYNOPSIS
    gcloud beta service-extensions extension-bindings update
        (EXTENSION_BINDING : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--etag=ETAG] [--[no-]fail-open]
        [--producer-extension=PRODUCER_EXTENSION]
        [--clear-target --scope-parent=SCOPE_PARENT
          --scope-resource-types=[SCOPE_RESOURCE_TYPES,...]
          --target-resources=[TARGET_RESOURCES,...]
          | --add-target-resources=[ADD_TARGET_RESOURCES,...]
          --clear-target-resources
          | --remove-target-resources=[REMOVE_TARGET_RESOURCES,...]]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS]
        [--match-conditions=[to=TO]
          | --add-match-conditions=[to=TO] --clear-match-conditions
          | --remove-match-conditions=[to=TO]]
        [--producer-metadata=[PRODUCER_METADATA,...]
          | --update-producer-metadata=[UPDATE_PRODUCER_METADATA,...]
          --clear-producer-metadata
          | --remove-producer-metadata=REMOVE_PRODUCER_METADATA]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the description of the extensionBinding, run:

        $ gcloud beta service-extensions extension-bindings update EXTENSION_BINDING --location=LOCATION --description=DESCRIPTION --project=PROJECT_ID
```

### gcloud alpha service-extensions extension-bindings create

```text
NAME
    gcloud alpha service-extensions extension-bindings create - create
        extensionBindings

SYNOPSIS
    gcloud alpha service-extensions extension-bindings create
        (EXTENSION_BINDING : --location=LOCATION)
        --producer-extension=PRODUCER_EXTENSION
        (--target-resources=[TARGET_RESOURCES,...] --scope-parent=SCOPE_PARENT
          --scope-resource-types=[SCOPE_RESOURCE_TYPES,...]) [--async]
        [--description=DESCRIPTION] [--etag=ETAG] [--fail-open]
        [--labels=[LABELS,...]] [--match-conditions=[to=TO]]
        [--producer-metadata=[PRODUCER_METADATA,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-extensions extension-bindings delete

```text
NAME
    gcloud alpha service-extensions extension-bindings delete - delete
        extensionBindings

SYNOPSIS
    gcloud alpha service-extensions extension-bindings delete
        (EXTENSION_BINDING : --location=LOCATION) [--async] [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-extensions extension-bindings describe

```text
NAME
    gcloud alpha service-extensions extension-bindings describe - describe
        extensionBindings

SYNOPSIS
    gcloud alpha service-extensions extension-bindings describe
        (EXTENSION_BINDING : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-extensions extension-bindings import

```text
NAME
    gcloud alpha service-extensions extension-bindings import - import
        (create or update) extensionBinding from a file

SYNOPSIS
    gcloud alpha service-extensions extension-bindings import
        (EXTENSION_BINDING : --location=LOCATION) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-extensions extension-bindings list

```text
NAME
    gcloud alpha service-extensions extension-bindings list - list
        extensionBindings

SYNOPSIS
    gcloud alpha service-extensions extension-bindings list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha service-extensions extension-bindings update

```text
NAME
    gcloud alpha service-extensions extension-bindings update - update
        extensionBindings

SYNOPSIS
    gcloud alpha service-extensions extension-bindings update
        (EXTENSION_BINDING : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--etag=ETAG] [--[no-]fail-open]
        [--producer-extension=PRODUCER_EXTENSION]
        [--clear-target --scope-parent=SCOPE_PARENT
          --scope-resource-types=[SCOPE_RESOURCE_TYPES,...]
          --target-resources=[TARGET_RESOURCES,...]
          | --add-target-resources=[ADD_TARGET_RESOURCES,...]
          --clear-target-resources
          | --remove-target-resources=[REMOVE_TARGET_RESOURCES,...]]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS]
        [--match-conditions=[to=TO]
          | --add-match-conditions=[to=TO] --clear-match-conditions
          | --remove-match-conditions=[to=TO]]
        [--producer-metadata=[PRODUCER_METADATA,...]
          | --update-producer-metadata=[UPDATE_PRODUCER_METADATA,...]
          --clear-producer-metadata
          | --remove-producer-metadata=REMOVE_PRODUCER_METADATA]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta service-extensions extension-bindings create` | `EXTENSION_BINDING` | POSITIONAL ARGUMENTS | ID of the extensionBinding or fully qualified identifier for the extensionBinding. |
| `gcloud beta service-extensions extension-bindings create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the extensionBinding resource. |
| `gcloud beta service-extensions extension-bindings create` | `--producer-extension=PRODUCER_EXTENSION` | REQUIRED FLAGS | The name of the extension that this binding should attach to target resources. |
| `gcloud beta service-extensions extension-bindings create` | `--target-resources=[TARGET_RESOURCES,...]` | REQUIRED FLAGS | The references to the target resources to which this binding should attach. |
| `gcloud beta service-extensions extension-bindings create` | `--scope-parent=SCOPE_PARENT` | REQUIRED FLAGS | The parent resource that defines the scope, in the format projects/{project\_number}. |
| `gcloud beta service-extensions extension-bindings create` | `--scope-resource-types=[SCOPE_RESOURCE_TYPES,...]` | REQUIRED FLAGS | The types of resources to which the binding should attach. |
| `gcloud beta service-extensions extension-bindings create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta service-extensions extension-bindings create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A human-readable description of the resource. |
| `gcloud beta service-extensions extension-bindings create` | `--etag=ETAG` | OPTIONAL FLAGS | Etag of the resource. |
| `gcloud beta service-extensions extension-bindings create` | `--fail-open` | OPTIONAL FLAGS | Determines the behavior of the extension binding when the call to the extension fails or times out. |
| `gcloud beta service-extensions extension-bindings create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Set of labels associated with the ExtensionBinding resource. |
| `gcloud beta service-extensions extension-bindings create` | `--match-conditions=[to=TO]` | OPTIONAL FLAGS | A list of match conditions to evaluate against the incoming request. |
| `gcloud beta service-extensions extension-bindings create` | `--producer-metadata=[PRODUCER_METADATA,...]` | OPTIONAL FLAGS | Additional metadata that should be passed to the attached extension with each request. |
| `gcloud beta service-extensions extension-bindings delete` | `EXTENSION_BINDING` | POSITIONAL ARGUMENTS | ID of the extensionBinding or fully qualified identifier for the extensionBinding. |
| `gcloud beta service-extensions extension-bindings delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the extensionBinding resource. |
| `gcloud beta service-extensions extension-bindings delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta service-extensions extension-bindings delete` | `--etag=ETAG` | FLAGS | The etag of the ExtensionBinding to delete. |
| `gcloud beta service-extensions extension-bindings describe` | `EXTENSION_BINDING` | POSITIONAL ARGUMENTS | ID of the extensionBinding or fully qualified identifier for the extensionBinding. |
| `gcloud beta service-extensions extension-bindings describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the extensionBinding resource. |
| `gcloud beta service-extensions extension-bindings import` | `EXTENSION_BINDING` | POSITIONAL ARGUMENTS | ID of the ExtensionBinding or fully qualified identifier for the ExtensionBinding. |
| `gcloud beta service-extensions extension-bindings import` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Cloud region in which the resource is located. |
| `gcloud beta service-extensions extension-bindings import` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta service-extensions extension-bindings import` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta service-extensions extension-bindings import` | `--source=SOURCE` | FLAGS | Path to a YAML file containing the configuration export data. |
| `gcloud beta service-extensions extension-bindings list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta service-extensions extension-bindings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta service-extensions extension-bindings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta service-extensions extension-bindings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta service-extensions extension-bindings list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta service-extensions extension-bindings list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta service-extensions extension-bindings update` | `EXTENSION_BINDING` | POSITIONAL ARGUMENTS | ID of the extensionBinding or fully qualified identifier for the extensionBinding. |
| `gcloud beta service-extensions extension-bindings update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the extensionBinding resource. |
| `gcloud beta service-extensions extension-bindings update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta service-extensions extension-bindings update` | `--description=DESCRIPTION` | FLAGS | A human-readable description of the resource. |
| `gcloud beta service-extensions extension-bindings update` | `--etag=ETAG` | FLAGS | Etag of the resource. |
| `gcloud beta service-extensions extension-bindings update` | `--[no-]fail-open` | FLAGS | Determines the behavior of the extension binding when the call to the extension fails or times out. |
| `gcloud beta service-extensions extension-bindings update` | `--producer-extension=PRODUCER_EXTENSION` | FLAGS | The name of the extension that this binding should attach to target resources. |
| `gcloud beta service-extensions extension-bindings update` | `--clear-target` | FLAGS | Set extensionBinding.target back to default value. |
| `gcloud beta service-extensions extension-bindings update` | `--scope-parent=SCOPE_PARENT` | FLAGS | The parent resource that defines the scope, in the format projects/{project\_number}. |
| `gcloud beta service-extensions extension-bindings update` | `--scope-resource-types=[SCOPE_RESOURCE_TYPES,...]` | FLAGS | The types of resources to which the binding should attach. |
| `gcloud beta service-extensions extension-bindings update` | `--target-resources=[TARGET_RESOURCES,...]` | FLAGS | Set target\_resources to new value. |
| `gcloud beta service-extensions extension-bindings update` | `--add-target-resources=[ADD_TARGET_RESOURCES,...]` | FLAGS | Add new value to target\_resources list. |
| `gcloud beta service-extensions extension-bindings update` | `--clear-target-resources` | FLAGS | Clear target\_resources value and set to empty list. |
| `gcloud beta service-extensions extension-bindings update` | `--remove-target-resources=[REMOVE_TARGET_RESOURCES,...]` | FLAGS | Remove existing value from target\_resources list. |
| `gcloud beta service-extensions extension-bindings update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud beta service-extensions extension-bindings update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud beta service-extensions extension-bindings update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud beta service-extensions extension-bindings update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |
| `gcloud beta service-extensions extension-bindings update` | `--match-conditions=[to=TO]` | FLAGS | Set match\_conditions to new value. |
| `gcloud beta service-extensions extension-bindings update` | `--add-match-conditions=[to=TO]` | FLAGS | Add new value to match\_conditions list. |
| `gcloud beta service-extensions extension-bindings update` | `--clear-match-conditions` | FLAGS | Clear match\_conditions value and set to empty list. |
| `gcloud beta service-extensions extension-bindings update` | `--remove-match-conditions=[to=TO]` | FLAGS | Remove existing value from match\_conditions list. |
| `gcloud beta service-extensions extension-bindings update` | `--producer-metadata=[PRODUCER_METADATA,...]` | FLAGS | Set producer\_metadata to new value. |
| `gcloud beta service-extensions extension-bindings update` | `--update-producer-metadata=[UPDATE_PRODUCER_METADATA,...]` | FLAGS | Update producer\_metadata value or add key value pair. |
| `gcloud beta service-extensions extension-bindings update` | `--clear-producer-metadata` | FLAGS | Clear producer\_metadata value and set to empty map. |
| `gcloud beta service-extensions extension-bindings update` | `--remove-producer-metadata=REMOVE_PRODUCER_METADATA` | FLAGS | Remove existing value from map producer\_metadata. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `import` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: the `gcloud beta service-extensions extension-bindings delete` example in `gcloud beta service-extensions extension-bindings delete --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`EXTENSION_BINDING --location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs: the `gcloud beta service-extensions extension-bindings describe` example in `gcloud beta service-extensions extension-bindings describe --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`EXTENSION_BINDING --location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs: the `gcloud beta service-extensions extension-bindings list` example in `gcloud beta service-extensions extension-bindings list --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`--location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs: the `gcloud beta service-extensions extension-bindings update` example in `gcloud beta service-extensions extension-bindings update --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`EXTENSION_BINDING --location=LOCATION --description=DESCRIPTION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs (update example): the `gcloud beta service-extensions extension-bindings update` example names no field to change; the example here adds `--description=DESCRIPTION`, the first update flag in the SYNOPSIS that takes a single value, and its description says which field it changes. Use the update flags on this page for other fields.
- Corrected from the official docs (example description): the description of the `gcloud beta service-extensions extension-bindings update` example in `gcloud help` ("To update the extensionBinding, run:") does not match the arguments that the example now passes; this page writes "To update the description of the extensionBinding, run:" (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Corrected from the official docs: the `gcloud beta service-extensions extension-bindings create` example in `gcloud beta service-extensions extension-bindings create --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`EXTENSION_BINDING --location=LOCATION --producer-extension=PRODUCER_EXTENSION --target-resources=TARGET_RESOURCES --scope-parent=SCOPE_PARENT --scope-resource-types=SCOPE_RESOURCE_TYPES`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/service-extensions/extension-bindings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
