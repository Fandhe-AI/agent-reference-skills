---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/disk-settings
---

# gcloud compute disk-settings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta compute disk-settings describe

```text
NAME
    gcloud beta compute disk-settings describe - describe a Google Compute
        Engine disk setting

SYNOPSIS
    gcloud beta compute disk-settings describe (--region=REGION | --zone=ZONE)
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; for each required choice it uses the first alternative (`--region=REGION`).

```bash
gcloud beta compute disk-settings describe \
    --region=REGION
```

### gcloud beta compute disk-settings update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute disk-settings update - update disk settings

SYNOPSIS
    gcloud beta compute disk-settings update (--region=REGION | --zone=ZONE)
        [--access-location-policy=ACCESS_LOCATION_POLICY]
        [--add-access-locations=[ADD_ACCESS_LOCATIONS,...]]
        [--remove-access-locations=[REMOVE_ACCESS_LOCATIONS,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the disk settings in zone us-west1-a, add the access location
    ``us-central1 `` and remove the access location ``us-central2`` in the
    project PROJECT_ID, run:

        $ gcloud beta compute disk-settings update \
            --add-access-locations=us-central1 \
            --remove-access-locations=us-central2 --project=PROJECT_ID \
            --zone=us-west1-a
```

### gcloud alpha compute disk-settings describe

```text
NAME
    gcloud alpha compute disk-settings describe - describe a Google Compute
        Engine disk setting

SYNOPSIS
    gcloud alpha compute disk-settings describe (--region=REGION | --zone=ZONE)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute disk-settings update

```text
NAME
    gcloud alpha compute disk-settings update - update disk settings

SYNOPSIS
    gcloud alpha compute disk-settings update (--region=REGION | --zone=ZONE)
        [--access-location-policy=ACCESS_LOCATION_POLICY]
        [--add-access-locations=[ADD_ACCESS_LOCATIONS,...]]
        [--remove-access-locations=[REMOVE_ACCESS_LOCATIONS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta compute disk-settings describe` | `--region=REGION` | REQUIRED FLAGS | region for disk settings |
| `gcloud beta compute disk-settings describe` | `--zone=ZONE` | REQUIRED FLAGS | Zone for disk settings |
| `gcloud beta compute disk-settings update` | `--region=REGION` | REQUIRED FLAGS | region for disk settings |
| `gcloud beta compute disk-settings update` | `--zone=ZONE` | REQUIRED FLAGS | Zone for disk settings |
| `gcloud beta compute disk-settings update` | `--access-location-policy=ACCESS_LOCATION_POLICY` | OPTIONAL FLAGS | The access location policy for disk settings. |
| `gcloud beta compute disk-settings update` | `--add-access-locations=[ADD_ACCESS_LOCATIONS,...]` | OPTIONAL FLAGS | Access locations to add to disk settings |
| `gcloud beta compute disk-settings update` | `--remove-access-locations=[REMOVE_ACCESS_LOCATIONS,...]` | OPTIONAL FLAGS | Access locations to remove from disk settings |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud beta compute disk-settings describe` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/disk-settings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
