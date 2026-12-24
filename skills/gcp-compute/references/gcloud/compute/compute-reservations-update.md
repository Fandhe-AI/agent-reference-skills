---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/reservations/update
---

# gcloud compute reservations update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute reservations update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RESERVATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute reservations update - update Compute Engine reservations

SYNOPSIS
    gcloud compute reservations update RESERVATION
        [--add-share-with=PROJECT,[PROJECT,...]]
        [--add-share-with-project=PROJECT,[PROJECT,...]]
        [--early-access-maintenance=EARLY_ACCESS_MAINTENANCE]
        [--[no-]enable-emergent-maintenance]
        [--remove-share-with=PROJECT,[PROJECT,...]]
        [--[no-]require-specific-reservation]
        [--reservation-sharing-policy=RESERVATION_SHARING_POLICY]
        [--scheduling-type=SCHEDULING_TYPE] [--share-setting=SHARE_SETTING]
        [--vm-count=VM_COUNT] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update Compute Engine reservations.

EXAMPLES
    To add project-1,project-2,project-3 to the list of projects that are
    shared with a Compute Engine reservation, RESERVATION_ID in zone:
    us-central1-a, run:

        $ gcloud compute reservations update RESERVATION_ID \
          --add-share-with=project-1,project-2,project-3 \
          --zone=us-central1-a \
          --project=PROJECT_ID

    To remove project-1,project-2,project-3 from the list of projects that are
    shared with a Compute Engine reservation, RESERVATION_ID in zone:
    us-central1-a, run:

        $ gcloud compute reservations update RESERVATION_ID \
          --remove-share-with=project-1,project-2,project-3 \
          --zone=us-central1-a \
          --project=PROJECT_ID

    To update the number of reserved VM instances to 500 for a Compute Engine
    reservation, RESERVATION_ID in zone: us-central1-a, run:

        $ gcloud compute reservations update RESERVATION_ID \
          --zone=us-central1-a --vm-count=500 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RESERVATION
        The name or URI of the existing Compute Engine reservation that you
        want to update in the specified zone.

FLAGS
     --add-share-with=PROJECT,[PROJECT,...]
        If this reservation is shared (--share-setting is projects), then
        specify a comma-separated list of projects to share the reservation
        with. You must list the projects using project IDs or project numbers.

     --add-share-with-project=PROJECT,[PROJECT,...]
        Specify a comma-separated list of projects to share the reservation
        with. You must list the projects using project IDs or project numbers.

     --early-access-maintenance=EARLY_ACCESS_MAINTENANCE
        Enable this feature to receive quarterly updates and new features for
        your reservation earlier than the standard schedule..
        EARLY_ACCESS_MAINTENANCE must be one of:

         NO_EARLY_ACCESS
            Standard maintenance schedule. The reservation doesn't have early
            access maintenance.
         WAVE1
            Provides the earliest available notification and maintenance.
         WAVE2
            Provides notification and maintenance after WAVE1, but before the
            standard maintenance schedule.

     --[no-]enable-emergent-maintenance
        Enables the reservation to receive notifications when urgent
        maintenance for a GPU VM starts after the VM encounters a host error.
        Use --enable-emergent-maintenance to enable and
        --no-enable-emergent-maintenance to disable.

     --remove-share-with=PROJECT,[PROJECT,...]
        A list of specific projects to remove from the list of projects that
        this reservation is shared with. List must contain project IDs or
        project numbers.

     --[no-]require-specific-reservation
        Whether VMs with matching properties can automatically consume the
        reservation, or whether VMs must target the reservation to consume it.
        If enabled, then only VMs that target this reservation by name with the
        --reservation-affinity=specific flag can consume it. Before you enable
        or disable this configuration, you must stop, suspend, or delete all
        VMs that consume the reservation. Use --require-specific-reservation to
        enable and --no-require-specific-reservation to disable.

     --reservation-sharing-policy=RESERVATION_SHARING_POLICY
        Reservation sharing policy that specifies whether the reservation
        capacity can be shared with Google Cloud services.
        RESERVATION_SHARING_POLICY must be one of:

         ALLOW_ALL
            Reservation can be shared with Google Cloud services.
         DISALLOW_ALL
            Reservation cannot be shared with Google Cloud services. If you
            omit this flag during creation, then the default value is
            DISALLOW_ALL.

     --scheduling-type=SCHEDULING_TYPE
        How Compute Engine schedules maintenance events for your reserved
        hosts. SCHEDULING_TYPE must be one of:

         GROUPED
            In GROUPED mode, maintenance is synchronized across all your VMs.
         INDEPENDENT
            In INDEPENDENT mode, your VMs have different, unsynchronized
            maintenance schedules.

     --share-setting=SHARE_SETTING
        The projects that can use the reservation. SHARE_SETTING must be one
        of:

         local
            Only your project can use the reservation. This is the default
            value.
         projects
            Your project and up to 100 other projects within your project's
            organization can use the reservation. If you specify this value,
            then you must also include the --share-with flag in the command.

     --vm-count=VM_COUNT
        The number of VM instances that are allocated to this reservation. The
        value of this field must be an int in the range [1, 1000].

     --zone=ZONE
        Zone of the reservation to update. If not specified and the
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

        $ gcloud alpha compute reservations update

        $ gcloud beta compute reservations update
```

### gcloud beta compute reservations update

```text
NAME
    gcloud beta compute reservations update - update Compute Engine
        reservations

SYNOPSIS
    gcloud beta compute reservations update RESERVATION
        [--add-share-with=PROJECT,[PROJECT,...]]
        [--add-share-with-project=PROJECT,[PROJECT,...]]
        [--early-access-maintenance=EARLY_ACCESS_MAINTENANCE]
        [--[no-]enable-emergent-maintenance]
        [--remove-share-with=PROJECT,[PROJECT,...]]
        [--[no-]require-specific-reservation]
        [--reservation-sharing-policy=RESERVATION_SHARING_POLICY]
        [--scheduling-type=SCHEDULING_TYPE] [--share-setting=SHARE_SETTING]
        [--share-with=SHARE_WITH,[SHARE_WITH,...]] [--vm-count=VM_COUNT]
        [--zone=ZONE]
        [--delete-after-duration=DELETE_AFTER_DURATION
          | --delete-at-time=DELETE_AT_TIME | --disable-auto-delete]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute reservations update

```text
NAME
    gcloud alpha compute reservations update - update Compute Engine
        reservations

SYNOPSIS
    gcloud alpha compute reservations update RESERVATION
        [--add-share-with=PROJECT,[PROJECT,...]]
        [--add-share-with-folder=FOLDER,[FOLDER,...]]
        [--add-share-with-project=PROJECT,[PROJECT,...]]
        [--early-access-maintenance=EARLY_ACCESS_MAINTENANCE]
        [--[no-]enable-emergent-maintenance]
        [--remove-share-with=PROJECT,[PROJECT,...]]
        [--remove-share-with-folder=FOLDER,[FOLDER,...]]
        [--remove-share-with-project=PROJECT,[PROJECT,...]]
        [--[no-]require-specific-reservation]
        [--reservation-sharing-policy=RESERVATION_SHARING_POLICY]
        [--scheduling-type=SCHEDULING_TYPE] [--share-setting=SHARE_SETTING]
        [--share-with=SHARE_WITH,[SHARE_WITH,...]] [--vm-count=VM_COUNT]
        [--zone=ZONE]
        [--delete-after-duration=DELETE_AFTER_DURATION
          | --delete-at-time=DELETE_AT_TIME | --disable-auto-delete]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute reservations update` | `RESERVATION` | POSITIONAL ARGUMENTS | The name or URI of the existing Compute Engine reservation that you want to update in the specified zone. |
| `gcloud compute reservations update` | `--add-share-with=PROJECT,[PROJECT,...]` | FLAGS | If this reservation is shared (--share-setting is projects), then specify a comma-separated list of projects to share the reservation with. |
| `gcloud compute reservations update` | `--add-share-with-project=PROJECT,[PROJECT,...]` | FLAGS | Specify a comma-separated list of projects to share the reservation with. |
| `gcloud compute reservations update` | `--early-access-maintenance=EARLY_ACCESS_MAINTENANCE` | FLAGS | Enable this feature to receive quarterly updates and new features for your reservation earlier than the standard schedule.. |
| `gcloud compute reservations update` | `--[no-]enable-emergent-maintenance` | FLAGS | Enables the reservation to receive notifications when urgent maintenance for a GPU VM starts after the VM encounters a host error. |
| `gcloud compute reservations update` | `--remove-share-with=PROJECT,[PROJECT,...]` | FLAGS | A list of specific projects to remove from the list of projects that this reservation is shared with. |
| `gcloud compute reservations update` | `--[no-]require-specific-reservation` | FLAGS | Whether VMs with matching properties can automatically consume the reservation, or whether VMs must target the reservation to consume it. |
| `gcloud compute reservations update` | `--reservation-sharing-policy=RESERVATION_SHARING_POLICY` | FLAGS | Reservation sharing policy that specifies whether the reservation capacity can be shared with Google Cloud services. |
| `gcloud compute reservations update` | `--scheduling-type=SCHEDULING_TYPE` | FLAGS | How Compute Engine schedules maintenance events for your reserved hosts. |
| `gcloud compute reservations update` | `--share-setting=SHARE_SETTING` | FLAGS | The projects that can use the reservation. |
| `gcloud compute reservations update` | `--vm-count=VM_COUNT` | FLAGS | The number of VM instances that are allocated to this reservation. |
| `gcloud compute reservations update` | `--zone=ZONE` | FLAGS | Zone of the reservation to update. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`RESERVATION_ID`), also in their descriptions.
- Corrected from the official docs (the help text above is verbatim): the `--share-setting` value `projects` says "you must also include the --share-with flag in the command", but `update` has no `--share-with` flag (its SYNOPSIS has `--add-share-with`, `--add-share-with-project` and `--remove-share-with`); use `--add-share-with` to list the projects to share the reservation with.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/reservations/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
