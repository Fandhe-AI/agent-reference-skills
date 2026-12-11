---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/suspend
---

# gcloud compute instances suspend

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances suspend

Adapted (not in the official docs): in this help text, the `suspend` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instances suspend - suspend a virtual machine instance

SYNOPSIS
    gcloud compute instances suspend INSTANCE_NAMES [INSTANCE_NAMES ...]
        [--async] [--discard-local-ssd[=DISCARD_LOCAL_SSD]] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instances suspend is used to suspend a Compute Engine
    virtual machine. Suspending a VM is the equivalent of sleep or standby
    mode: the guest receives an ACPI S3 suspend signal, after which all VM
    state is saved to temporary storage. An instance can only be suspended
    while it is in the RUNNING state. A suspended instance will be put in
    SUSPENDED state.

    Note: A suspended instance can be resumed by running the gcloud compute
    instances resume command.

    If a VM has any attached Local SSD disks, you can preserve the Local SSD
    data when you suspend the VM by setting --discard-local-ssd=False.
    Preserving the Local SSD disk data incurs costs and is subject to
    limitations.

    Limitations:

      o Limitations for suspending a VM:
        https://cloud.google.com/compute/docs/instances/suspend-resume-instance#limitations
      o Limitations for preserving Local SSD data:
        https://cloud.google.com/compute/docs/disks/local-ssd#stop_instance

EXAMPLES
    To suspend an instance named test-instance, run:

        $ gcloud compute instances suspend test-instance \
            --project=PROJECT_ID

    To suspend an instance named test-instance that has a Local SSD, run:

        $ gcloud compute instances suspend test-instance \
            --discard-local-ssd=True \
            --project=PROJECT_ID

    Using --discard-local-ssd without a value defaults to True.

POSITIONAL ARGUMENTS
     INSTANCE_NAMES [INSTANCE_NAMES ...]
        Names of the instances to operate on. For details on valid instance
        names, refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --discard-local-ssd[=DISCARD_LOCAL_SSD]
        If set to true, local SSD data is discarded.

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

        $ gcloud alpha compute instances suspend

        $ gcloud beta compute instances suspend
```

### gcloud beta compute instances suspend

```text
NAME
    gcloud beta compute instances suspend - suspend a virtual machine instance

SYNOPSIS
    gcloud beta compute instances suspend INSTANCE_NAMES [INSTANCE_NAMES ...]
        [--async] [--discard-local-ssd[=DISCARD_LOCAL_SSD]] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances suspend

```text
NAME
    gcloud alpha compute instances suspend - suspend a virtual machine instance

SYNOPSIS
    gcloud alpha compute instances suspend INSTANCE_NAMES [INSTANCE_NAMES ...]
        [--async] [--discard-local-ssd[=DISCARD_LOCAL_SSD]] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instances suspend` | `INSTANCE_NAMES [INSTANCE_NAMES ...]` | POSITIONAL ARGUMENTS | Names of the instances to operate on. |
| `gcloud compute instances suspend` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute instances suspend` | `--discard-local-ssd[=DISCARD_LOCAL_SSD]` | FLAGS | If set to true, local SSD data is discarded. |
| `gcloud compute instances suspend` | `--zone=ZONE` | FLAGS | Zone of the instances to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `suspend` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/suspend (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
