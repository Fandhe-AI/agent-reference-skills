---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-connectivity/hubs/update
---

# gcloud network-connectivity hubs update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-connectivity hubs update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`HUB --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`HUB_ID`), also in its description, and drops the period after the closing quote of `--description` (the shell would append it to the value); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity hubs update - update a hub

SYNOPSIS
    gcloud network-connectivity hubs update HUB [--async]
        [--description=DESCRIPTION] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--[no-]export-psc | --[no-]export-psc-global-google-apis
          --[no-]export-psc-published-services-and-regional-google-apis]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the details of a hub.

EXAMPLES
    To update the description of a hub named HUB_ID, run:

        $ gcloud network-connectivity hubs update HUB_ID \
             --description="The new description of my-hub" \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Hub resource - Name of the hub to be updated. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument hub on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       HUB
          ID of the hub or fully qualified identifier for the hub.

          To set the hub attribute:
          + provide the argument hub on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        New description of the hub.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud network-connectivity hubs update HUB --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud network-connectivity hubs update HUB --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     At most one of these can be specified:

       --[no-]export-psc
          Whether Private Service Connect propagation is enabled for the hub.
          Use --export-psc to enable and --no-export-psc to disable.

       Or at least one of these can be specified:

         --[no-]export-psc-global-google-apis
            Whether propagation for Private Service Connect for global Google
            APIs is enabled for the hub. Use --export-psc-global-google-apis to
            enable and --no-export-psc-global-google-apis to disable.

         --[no-]export-psc-published-services-and-regional-google-apis
            Whether propagation for Private Service Connect for published
            services and regional Google APIs is enabled for the hub. Use
            --export-psc-published-services-and-regional-google-apis to enable
            and --no-export-psc-published-services-and-regional-google-apis to
            disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networkconnectivity/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest

NOTES
    These variants are also available:

        $ gcloud alpha network-connectivity hubs update

        $ gcloud beta network-connectivity hubs update
```

### gcloud beta network-connectivity hubs update

```text
NAME
    gcloud beta network-connectivity hubs update - update a hub

SYNOPSIS
    gcloud beta network-connectivity hubs update HUB [--async]
        [--description=DESCRIPTION] [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--[no-]export-psc | --[no-]export-psc-global-google-apis
          --[no-]export-psc-published-services-and-regional-google-apis]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-connectivity hubs update

```text
NAME
    gcloud alpha network-connectivity hubs update - update a hub

SYNOPSIS
    gcloud alpha network-connectivity hubs update HUB [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-connectivity hubs update` | `HUB` | POSITIONAL ARGUMENTS | ID of the hub or fully qualified identifier for the hub. |
| `gcloud network-connectivity hubs update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-connectivity hubs update` | `--description=DESCRIPTION` | FLAGS | New description of the hub. |
| `gcloud network-connectivity hubs update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud network-connectivity hubs update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud network-connectivity hubs update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud network-connectivity hubs update` | `--[no-]export-psc` | FLAGS | Whether Private Service Connect propagation is enabled for the hub. |
| `gcloud network-connectivity hubs update` | `--[no-]export-psc-global-google-apis` | FLAGS | Whether propagation for Private Service Connect for global Google APIs is enabled for the hub. |
| `gcloud network-connectivity hubs update` | `--[no-]export-psc-published-services-and-regional-google-apis` | FLAGS | Whether propagation for Private Service Connect for published services and regional Google APIs is enabled for the hub. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`HUB_ID`), also in their descriptions.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud network-connectivity hubs update` (added: `HUB --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-connectivity/hubs/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
