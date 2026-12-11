---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/simulate-maintenance-event
---

# gcloud compute instances simulate-maintenance-event

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances simulate-maintenance-event

Adapted (not in the official docs): in this help text, the `simulate-maintenance-event` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instances simulate-maintenance-event - simulate host
        maintenance of VM instances

SYNOPSIS
    gcloud compute instances simulate-maintenance-event INSTANCE_NAMES
        [INSTANCE_NAMES ...] [--async]
        [--with-extended-notifications=WITH_EXTENDED_NOTIFICATIONS]
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instances simulate-maintenance-event simulates a host
    maintenance event on a Compute Engine VM. For more information, see
    https://cloud.google.com/compute/docs/instances/simulating-host-maintenance.

EXAMPLES
    To simulate a maintenance event on an instance named test-instance located
    in zone us-east1-d, run:

        $ gcloud compute instances simulate-maintenance-event \
            test-instance --zone=us-east1-d \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE_NAMES [INSTANCE_NAMES ...]
        Names of the instances to operate on. For details on valid instance
        names, refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --with-extended-notifications=WITH_EXTENDED_NOTIFICATIONS
        Send an extended notification before simulating a host maintenance
        event on a Compute Engine VM.

     --zone=ZONE
        Zone of the instances to operate on. If not specified, you might be
        prompted to select a zone (interactive mode only). gcloud attempts to
        identify the appropriate zone by searching for resources in your
        currently active project. If the zone cannot be determined, gcloud
        prompts you for a selection with all available Google Cloud Platform
        zones.

        To avoid prompting when this flag is omitted, the user can set the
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

        $ gcloud alpha compute instances simulate-maintenance-event

        $ gcloud beta compute instances simulate-maintenance-event
```

### gcloud beta compute instances simulate-maintenance-event

```text
NAME
    gcloud beta compute instances simulate-maintenance-event - simulate host
        maintenance of VM instances

SYNOPSIS
    gcloud beta compute instances simulate-maintenance-event INSTANCE_NAMES
        [INSTANCE_NAMES ...] [--async]
        [--with-extended-notifications=WITH_EXTENDED_NOTIFICATIONS]
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances simulate-maintenance-event

```text
NAME
    gcloud alpha compute instances simulate-maintenance-event - simulate host
        maintenance of VM instances

SYNOPSIS
    gcloud alpha compute instances simulate-maintenance-event INSTANCE_NAMES
        [INSTANCE_NAMES ...] [--async]
        [--with-extended-notifications=WITH_EXTENDED_NOTIFICATIONS]
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instances simulate-maintenance-event` | `INSTANCE_NAMES [INSTANCE_NAMES ...]` | POSITIONAL ARGUMENTS | Names of the instances to operate on. |
| `gcloud compute instances simulate-maintenance-event` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute instances simulate-maintenance-event` | `--with-extended-notifications=WITH_EXTENDED_NOTIFICATIONS` | FLAGS | Send an extended notification before simulating a host maintenance event on a Compute Engine VM. |
| `gcloud compute instances simulate-maintenance-event` | `--zone=ZONE` | FLAGS | Zone of the instances to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `simulate-maintenance-event` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/simulate-maintenance-event (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
