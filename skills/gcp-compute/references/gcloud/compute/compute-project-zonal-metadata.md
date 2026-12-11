---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/project-zonal-metadata
---

# gcloud compute project-zonal-metadata

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute project-zonal-metadata add

Adapted (not in the official docs): in this help text, the `add` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute project-zonal-metadata add - add or update project zonal
        metadata

SYNOPSIS
    gcloud compute project-zonal-metadata add
        --metadata=KEY=VALUE,[KEY=VALUE,...] --zone=ZONE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute project-zonal-metadata add is used to add or update project
    zonal metadata for your VM instances. Project zonal metadata values
    propagate to all VMs within the specified zone. Every VM has access to a
    metadata server that you can use to query the configured project zonal
    metadata values. To set metadata for individual instances, use gcloud
    compute instances add-metadata. For information about metadata, see
    https://cloud.google.com/compute/docs/metadata.

    Only the metadata keys that you provide in the command get mutated. All
    other existing metadata entries remain the same.

EXAMPLES
    To set the project zonal metadata with key=value in the zone us-central1-a
    for the project PROJECT_ID, run:

        $ gcloud compute project-zonal-metadata add --metadata=key=value \
            --zone=us-central1-a --project=PROJECT_ID

    For more information and examples for setting project zonal metadata, see
    https://cloud.google.com/compute/docs/metadata/setting-custom-metadata#set-custom-project-zonal-metadata

REQUIRED FLAGS
     --metadata=KEY=VALUE,[KEY=VALUE,...]
        The project zonal metadata key-value pairs that you want to add or
        update

     --zone=ZONE
        The zone in which you want to add or update project zonal metadata

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute project-zonal-metadata add

        $ gcloud beta compute project-zonal-metadata add
```

### gcloud compute project-zonal-metadata describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute project-zonal-metadata describe - describe project zonal
        metadata

SYNOPSIS
    gcloud compute project-zonal-metadata describe --zone=ZONE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe project zonal metadata.

EXAMPLES
    To describe the project zonal metadata in the zone us-central1-a for the
    project PROJECT_ID, run:

        $ gcloud compute project-zonal-metadata describe \
            --zone=us-central1-a --project=PROJECT_ID

REQUIRED FLAGS
     --zone=ZONE
        Zone for project zonal metadata

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute project-zonal-metadata describe

        $ gcloud beta compute project-zonal-metadata describe
```

### gcloud compute project-zonal-metadata remove

Adapted (not in the official docs): in this help text, the `remove` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`KEY`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute project-zonal-metadata remove - remove project zonal
        metadata

SYNOPSIS
    gcloud compute project-zonal-metadata remove --zone=ZONE
        [--all | --keys=KEY,[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute project-zonal-metadata remove is used to remove project
    zonal metadata from all VMs within the specified zone. For information
    about metadata, see https://cloud.google.com/compute/docs/metadata.

    Only the metadata keys that you provide in the command get removed. All
    other existing metadata entries remain the same.

    After you remove a specific project zonal metadata entry, if that metadata
    key has any project-wide value configured, then the VMs in the zone
    automatically inherit that project-wide value.

EXAMPLES
    To remove the project zonal metadata with key=value in the zone
    us-central1-a for the project PROJECT_ID, run:

        $ gcloud compute project-zonal-metadata remove --keys=KEY \
            --zone=us-central1-a --project=PROJECT_ID

    For more information and examples about how to remove project zonal
    metadata, see
    https://cloud.google.com/compute/docs/metadata/setting-custom-metadata#remove-custom-project-zonal-metadata

REQUIRED FLAGS
     --zone=ZONE
        The zone in which you want to remove project zonal metadata

OPTIONAL FLAGS
     At most one of these can be specified:

       --all
          If provided, all project zonal metadata entries are removed from VM
          instances in the zone.

       --keys=KEY,[KEY,...]
          The keys for which you want to remove project zonal metadata

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute project-zonal-metadata remove

        $ gcloud beta compute project-zonal-metadata remove
```

### gcloud beta compute project-zonal-metadata add

```text
NAME
    gcloud beta compute project-zonal-metadata add - add or update project
        zonal metadata

SYNOPSIS
    gcloud beta compute project-zonal-metadata add
        --metadata=KEY=VALUE,[KEY=VALUE,...] --zone=ZONE [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute project-zonal-metadata describe

```text
NAME
    gcloud beta compute project-zonal-metadata describe - describe project
        zonal metadata

SYNOPSIS
    gcloud beta compute project-zonal-metadata describe --zone=ZONE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute project-zonal-metadata remove

```text
NAME
    gcloud beta compute project-zonal-metadata remove - remove project zonal
        metadata

SYNOPSIS
    gcloud beta compute project-zonal-metadata remove --zone=ZONE
        [--all | --keys=KEY,[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute project-zonal-metadata add

```text
NAME
    gcloud alpha compute project-zonal-metadata add - add or update project
        zonal metadata

SYNOPSIS
    gcloud alpha compute project-zonal-metadata add
        --metadata=KEY=VALUE,[KEY=VALUE,...] --zone=ZONE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute project-zonal-metadata describe

```text
NAME
    gcloud alpha compute project-zonal-metadata describe - describe project
        zonal metadata

SYNOPSIS
    gcloud alpha compute project-zonal-metadata describe --zone=ZONE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute project-zonal-metadata remove

```text
NAME
    gcloud alpha compute project-zonal-metadata remove - remove project zonal
        metadata

SYNOPSIS
    gcloud alpha compute project-zonal-metadata remove --zone=ZONE
        [--all | --keys=KEY,[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute project-zonal-metadata add` | `--metadata=KEY=VALUE,[KEY=VALUE,...]` | REQUIRED FLAGS | The project zonal metadata key-value pairs that you want to add or update |
| `gcloud compute project-zonal-metadata add` | `--zone=ZONE` | REQUIRED FLAGS | The zone in which you want to add or update project zonal metadata |
| `gcloud compute project-zonal-metadata describe` | `--zone=ZONE` | REQUIRED FLAGS | Zone for project zonal metadata |
| `gcloud compute project-zonal-metadata remove` | `--zone=ZONE` | REQUIRED FLAGS | The zone in which you want to remove project zonal metadata |
| `gcloud compute project-zonal-metadata remove` | `--all` | OPTIONAL FLAGS | If provided, all project zonal metadata entries are removed from VM instances in the zone. |
| `gcloud compute project-zonal-metadata remove` | `--keys=KEY,[KEY,...]` | OPTIONAL FLAGS | The keys for which you want to remove project zonal metadata |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add` / `remove` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or generic names (`key`) are written as placeholders (`KEY`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/project-zonal-metadata (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
