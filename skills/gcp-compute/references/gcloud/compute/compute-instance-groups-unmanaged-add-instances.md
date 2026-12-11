---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/unmanaged/add-instances
---

# gcloud compute instance-groups unmanaged add-instances

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instance-groups unmanaged add-instances

```text
NAME
    gcloud compute instance-groups unmanaged add-instances - adds instances to
        an unmanaged instance group by name

SYNOPSIS
    gcloud compute instance-groups unmanaged add-instances NAME
        --instances=INSTANCE,[INSTANCE,...] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instance-groups unmanaged add-instances adds existing
    instances to an unmanaged instance group by name. For example:

        $ gcloud compute instance-groups unmanaged add-instances my-group \
            --instances my-instance-1,my-instance-2 --zone us-central1-a

POSITIONAL ARGUMENTS
     NAME
        Name of the instance group to operate on.

REQUIRED FLAGS
     --instances=INSTANCE,[INSTANCE,...]
        A list of names of instances to add to the instance group. These must
        exist beforehand and must live in the same zone as the instance group.

OPTIONAL FLAGS
     --zone=ZONE
        Zone of the instance group to operate on. If not specified and the
        compute/zone property isn't set, you might be prompted to select a zone
        (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instance-groups unmanaged add-instances

        $ gcloud beta compute instance-groups unmanaged add-instances
```

### gcloud beta compute instance-groups unmanaged add-instances

```text
NAME
    gcloud beta compute instance-groups unmanaged add-instances - adds
        instances to an unmanaged instance group by name

SYNOPSIS
    gcloud beta compute instance-groups unmanaged add-instances NAME
        --instances=INSTANCE,[INSTANCE,...] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups unmanaged add-instances

```text
NAME
    gcloud alpha compute instance-groups unmanaged add-instances - adds
        instances to an unmanaged instance group by name

SYNOPSIS
    gcloud alpha compute instance-groups unmanaged add-instances NAME
        --instances=INSTANCE,[INSTANCE,...] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instance-groups unmanaged add-instances` | `NAME` | POSITIONAL ARGUMENTS | Name of the instance group to operate on. |
| `gcloud compute instance-groups unmanaged add-instances` | `--instances=INSTANCE,[INSTANCE,...]` | REQUIRED FLAGS | A list of names of instances to add to the instance group. |
| `gcloud compute instance-groups unmanaged add-instances` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the instance group to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/unmanaged/add-instances (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
