---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/network-services/regional-multicast-group-consumer-activations
---

# gcloud network-services regional-multicast-group-consumer-activations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha network-services regional-multicast-group-consumer-activations create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha network-services regional-multicast-group-consumer-activations
        create - create a regional multicast group consumer activation

SYNOPSIS
    gcloud alpha network-services regional-multicast-group-consumer-activations
        create
        (REGIONAL_MULTICAST_GROUP_CONSUMER_ACTIVATION : --location=LOCATION)
        --regional-multicast-consumer-association=REGIONAL_MULTICAST_CONSUMER_ASSOCIATION
        --regional-multicast-group-range-activation=REGIONAL_MULTICAST_GROUP_RANGE_ACTIVATION
        [--async] [--description=DESCRIPTION] [--[no-]enable-logging]
        [--interconnect-attachments=[INTERCONNECT_ATTACHMENTS,...]]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Create a regional multicast group consumer activation with the name
    'my-rmgca', regional-multicast-group-range-activation 'path-to-rmgra',
    multicast-consumer-association 'path-to-rmca', and location 'region'.

        $ gcloud alpha network-services \
            regional-multicast-group-consumer-activations create my-rmgca \
            --regional-multicast-group-range-activation=path-to-rmgra \
            --regional-multicast-consumer-association=path-to-rmca \
            --location=region \
            --project=PROJECT_ID
```

### gcloud alpha network-services regional-multicast-group-consumer-activations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`REGIONAL_MULTICAST_GROUP_CONSUMER_ACTIVATION_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha network-services regional-multicast-group-consumer-activations
        delete - delete a regional multicast group consumer activation

SYNOPSIS
    gcloud alpha network-services regional-multicast-group-consumer-activations
        delete
        (REGIONAL_MULTICAST_GROUP_CONSUMER_ACTIVATION : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a regional multicast group consumer activation in the current
    project, run:

        $ gcloud alpha network-services \
            regional-multicast-group-consumer-activations delete REGIONAL_MULTICAST_GROUP_CONSUMER_ACTIVATION_ID \
            --location=region \
            --project=PROJECT_ID
```

### gcloud alpha network-services regional-multicast-group-consumer-activations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`REGIONAL_MULTICAST_GROUP_CONSUMER_ACTIVATION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha network-services regional-multicast-group-consumer-activations
        describe - describe a regional multicast group consumer activation

SYNOPSIS
    gcloud alpha network-services regional-multicast-group-consumer-activations
        describe
        (REGIONAL_MULTICAST_GROUP_CONSUMER_ACTIVATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe details of a regional multicast group consumer activation in
    the current project and location, run:

        $ gcloud alpha network-services \
            regional-multicast-group-consumer-activations describe \
            REGIONAL_MULTICAST_GROUP_CONSUMER_ACTIVATION_ID --location=region \
            --project=PROJECT_ID
```

### gcloud alpha network-services regional-multicast-group-consumer-activations list

```text
NAME
    gcloud alpha network-services regional-multicast-group-consumer-activations
        list - list regional multicast group consumer activations

SYNOPSIS
    gcloud alpha network-services regional-multicast-group-consumer-activations
        list --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list regional multicast group consumer activations in the current
    project and location, run:

        $ gcloud alpha network-services \
            regional-multicast-group-consumer-activations list \
            --location=region
```

### gcloud alpha network-services regional-multicast-group-consumer-activations update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`REGIONAL_MULTICAST_GROUP_CONSUMER_ACTIVATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha network-services regional-multicast-group-consumer-activations
        update - update a regional multicast group consumer activation

SYNOPSIS
    gcloud alpha network-services regional-multicast-group-consumer-activations
        update
        (REGIONAL_MULTICAST_GROUP_CONSUMER_ACTIVATION : --location=LOCATION)
        [--async] [--description=DESCRIPTION] [--[no-]enable-logging]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--interconnect-attachments=[INTERCONNECT_ATTACHMENTS,...]
          | --add-interconnect-attachments=[ADD_INTERCONNECT_ATTACHMENTS,...]
          --clear-interconnect-attachments
          | --remove-interconnect-attachments=[REMOVE_INTERCONNECT_ATTACHMENTS,
          ...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Update a regional multicast group consumer activation with the name
    REGIONAL_MULTICAST_GROUP_CONSUMER_ACTIVATION_ID and location region.

        $ gcloud alpha network-services \
            regional-multicast-group-consumer-activations update REGIONAL_MULTICAST_GROUP_CONSUMER_ACTIVATION_ID \
            --enable-logging --location=region \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha network-services regional-multicast-group-consumer-activations create` | `REGIONAL_MULTICAST_GROUP_CONSUMER_ACTIVATION` | POSITIONAL ARGUMENTS | ID of the regional multicast group consumer activation or fully qualified identifier for the regional multicast group consumer activation. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations create` | `--regional-multicast-consumer-association=REGIONAL_MULTICAST_CONSUMER_ASSOCIATION` | REQUIRED FLAGS | The regional multicast consumer association to be used. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations create` | `--regional-multicast-group-range-activation=REGIONAL_MULTICAST_GROUP_RANGE_ACTIVATION` | REQUIRED FLAGS | The regional multicast group range activation to be used. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The description for the regional multicast group consumer activation. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations create` | `--[no-]enable-logging` | OPTIONAL FLAGS | Whether to enable logging for this regional multicast group consumer activation. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations create` | `--interconnect-attachments=[INTERCONNECT_ATTACHMENTS,...]` | OPTIONAL FLAGS | The interconnect attachments to be used. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations delete` | `REGIONAL_MULTICAST_GROUP_CONSUMER_ACTIVATION` | POSITIONAL ARGUMENTS | ID of the regional multicast group consumer activation or fully qualified identifier for the regional multicast group consumer activation. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations describe` | `REGIONAL_MULTICAST_GROUP_CONSUMER_ACTIVATION` | POSITIONAL ARGUMENTS | ID of the regional multicast group consumer activation or fully qualified identifier for the regional multicast group consumer activation. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations update` | `REGIONAL_MULTICAST_GROUP_CONSUMER_ACTIVATION` | POSITIONAL ARGUMENTS | ID of the regional multicast group consumer activation or fully qualified identifier for the regional multicast group consumer activation. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations update` | `--description=DESCRIPTION` | FLAGS | The description for the regional multicast group consumer activation. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations update` | `--[no-]enable-logging` | FLAGS | Whether to enable logging for this regional multicast group consumer activation. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations update` | `--interconnect-attachments=[INTERCONNECT_ATTACHMENTS,...]` | FLAGS | Set interconnect\_attachments to new value. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations update` | `--add-interconnect-attachments=[ADD_INTERCONNECT_ATTACHMENTS,...]` | FLAGS | Add new value to interconnect\_attachments list. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations update` | `--clear-interconnect-attachments` | FLAGS | Clear interconnect\_attachments value and set to empty list. |
| `gcloud alpha network-services regional-multicast-group-consumer-activations update` | `--remove-interconnect-attachments=[REMOVE_INTERCONNECT_ATTACHMENTS,...]` | FLAGS | Remove existing value from interconnect\_attachments list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`REGIONAL_MULTICAST_GROUP_CONSUMER_ACTIVATION_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/network-services/regional-multicast-group-consumer-activations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
