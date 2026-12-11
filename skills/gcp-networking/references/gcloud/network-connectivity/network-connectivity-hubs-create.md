---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-connectivity/hubs/create
---

# gcloud network-connectivity hubs create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-connectivity hubs create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-connectivity hubs create - create a new hub

SYNOPSIS
    gcloud network-connectivity hubs create HUB [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--policy-mode=POLICY_MODE] [--preset-topology=PRESET_TOPOLOGY]
        [--export-psc | --export-psc-global-google-apis
          --export-psc-published-services-and-regional-google-apis]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new hub with the given name.

EXAMPLES
    To create a hub with the name my-hub and the description optional
    description, run:

        $ gcloud network-connectivity hubs create my-hub \
            --description="optional description" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Hub resource - Name of the hub to be created. This represents a Cloud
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
        Description of the hub.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --policy-mode=POLICY_MODE
        Policy mode of the hub. POLICY_MODE must be one of:
        policy-mode-unspecified, preset.

     --preset-topology=PRESET_TOPOLOGY
        Topology of the hub. Only applicable when --policy-mode=PRESET.
        PRESET_TOPOLOGY must be one of: hybrid-inspection, mesh,
        preset-topology-unspecified, star.

     At most one of these can be specified:

       --export-psc
          This boolean controls whether Private Service Connect transitivity is
          enabled for the hub.

       Or at least one of these can be specified:

         --export-psc-global-google-apis
            This boolean controls whether Private Service Connect endpoints for
            global Google APIs should be propagated.

         --export-psc-published-services-and-regional-google-apis
            This boolean controls whether Private Service Connect endpoints for
            regional ILBs and regional Google APIs should be propagated.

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

        $ gcloud alpha network-connectivity hubs create

        $ gcloud beta network-connectivity hubs create
```

### gcloud beta network-connectivity hubs create

```text
NAME
    gcloud beta network-connectivity hubs create - create a new hub

SYNOPSIS
    gcloud beta network-connectivity hubs create HUB [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--policy-mode=POLICY_MODE] [--preset-topology=PRESET_TOPOLOGY]
        [--export-psc | --export-psc-global-google-apis
          --export-psc-published-services-and-regional-google-apis]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-connectivity hubs create

```text
NAME
    gcloud alpha network-connectivity hubs create - create a new hub

SYNOPSIS
    gcloud alpha network-connectivity hubs create HUB [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-connectivity hubs create` | `HUB` | POSITIONAL ARGUMENTS | ID of the hub or fully qualified identifier for the hub. |
| `gcloud network-connectivity hubs create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-connectivity hubs create` | `--description=DESCRIPTION` | FLAGS | Description of the hub. |
| `gcloud network-connectivity hubs create` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud network-connectivity hubs create` | `--policy-mode=POLICY_MODE` | FLAGS | Policy mode of the hub. |
| `gcloud network-connectivity hubs create` | `--preset-topology=PRESET_TOPOLOGY` | FLAGS | Topology of the hub. |
| `gcloud network-connectivity hubs create` | `--export-psc` | FLAGS | This boolean controls whether Private Service Connect transitivity is enabled for the hub. |
| `gcloud network-connectivity hubs create` | `--export-psc-global-google-apis` | FLAGS | This boolean controls whether Private Service Connect endpoints for global Google APIs should be propagated. |
| `gcloud network-connectivity hubs create` | `--export-psc-published-services-and-regional-google-apis` | FLAGS | This boolean controls whether Private Service Connect endpoints for regional ILBs and regional Google APIs should be propagated. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-connectivity/hubs/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
