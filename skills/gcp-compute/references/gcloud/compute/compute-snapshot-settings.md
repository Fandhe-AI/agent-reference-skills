---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/snapshot-settings
---

# gcloud compute snapshot-settings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute snapshot-settings describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute snapshot-settings describe - describe snapshot settings

SYNOPSIS
    gcloud compute snapshot-settings describe [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe the snapshot settings of a project.

EXAMPLES
    To display the snapshot settings of a project called PROJECT_ID, run:

        $ gcloud compute snapshot-settings describe --project=PROJECT_ID

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/alpha or compute/beta or comptue/v1 API. The
    full documentation for this API can be found at:
    https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute snapshot-settings describe

        $ gcloud beta compute snapshot-settings describe
```

### gcloud compute snapshot-settings update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute snapshot-settings update - update snapshot settings

SYNOPSIS
    gcloud compute snapshot-settings update [--async]
        [--storage-location-names=[STORAGE_LOCATION_NAMES,...]]
        [--storage-location-policy=STORAGE_LOCATION_POLICY]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the snapshot settings of a project.

EXAMPLES
    To update the snapshot settings and set the storage location policy to the
    nearest multi-region as the source disk, run:

        $ gcloud compute snapshot-settings update \
        --storage-location-policy=nearest-multi-region \
        --project=PROJECT_ID

    To update the snapshot settings and set the storage location policy to the
    same region as the source disk, run:

        $ gcloud compute snapshot-settings update \
        --storage-location-policy=local-region \
        --project=PROJECT_ID

    To update the snapshot settings and set the storage location policy to
    store snapshots in a specific location like us-west1, run:

        $ gcloud compute snapshot-settings update \
        --storage-location-policy=specific-locations \
        --storage-location-names=us-west1 \
        --project=PROJECT_ID

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --storage-location-names=[STORAGE_LOCATION_NAMES,...]
        The custom storage location that you specify for the project's
        snapshots. You can specify only a single location. Use this flag only
        when you use the specific-locations value for the
        --storage-location-policy flag. For more information, refer to the
        snapshot settings documentation at
        https://cloud.google.com/compute/docs/disks/snapshot-settings.

     --storage-location-policy=STORAGE_LOCATION_POLICY
        The storage location policy. For more information, refer to the
        snapshot settings documentation at
        https://cloud.google.com/compute/docs/disks/snapshot-settings.
        STORAGE_LOCATION_POLICY must be one of: local-region,
        nearest-multi-region, specific-locations.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/alpha or compute/beta or compute/v1 API. The
    full documentation for this API can be found at:
    https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute snapshot-settings update

        $ gcloud beta compute snapshot-settings update
```

### gcloud beta compute snapshot-settings describe

```text
NAME
    gcloud beta compute snapshot-settings describe - describe snapshot settings

SYNOPSIS
    gcloud beta compute snapshot-settings describe [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute snapshot-settings update

```text
NAME
    gcloud beta compute snapshot-settings update - update snapshot settings

SYNOPSIS
    gcloud beta compute snapshot-settings update
        [--access-location-policy=ACCESS_LOCATION_POLICY]
        [--add-access-locations=[ADD_ACCESS_LOCATIONS,...]] [--async]
        [--region=REGION]
        [--remove-access-locations=[REMOVE_ACCESS_LOCATIONS,...]]
        [--storage-location-names=[STORAGE_LOCATION_NAMES,...]]
        [--storage-location-policy=STORAGE_LOCATION_POLICY]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute snapshot-settings describe

```text
NAME
    gcloud alpha compute snapshot-settings describe - describe snapshot
        settings

SYNOPSIS
    gcloud alpha compute snapshot-settings describe [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute snapshot-settings update

```text
NAME
    gcloud alpha compute snapshot-settings update - update snapshot settings

SYNOPSIS
    gcloud alpha compute snapshot-settings update
        [--access-location-policy=ACCESS_LOCATION_POLICY]
        [--add-access-locations=[ADD_ACCESS_LOCATIONS,...]] [--async]
        [--region=REGION]
        [--remove-access-locations=[REMOVE_ACCESS_LOCATIONS,...]]
        [--storage-location-names=[STORAGE_LOCATION_NAMES,...]]
        [--storage-location-policy=STORAGE_LOCATION_POLICY]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute snapshot-settings update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute snapshot-settings update` | `--storage-location-names=[STORAGE_LOCATION_NAMES,...]` | FLAGS | The custom storage location that you specify for the project's snapshots. |
| `gcloud compute snapshot-settings update` | `--storage-location-policy=STORAGE_LOCATION_POLICY` | FLAGS | The storage location policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/snapshot-settings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
