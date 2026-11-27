---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/stop
---

# gcloud compute instances stop

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances stop

Adapted (not in the official docs): in this help text, the `stop` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instances stop - stop a virtual machine instance

SYNOPSIS
    gcloud compute instances stop INSTANCE_NAMES [INSTANCE_NAMES ...] [--async]
        [--discard-local-ssd[=DISCARD_LOCAL_SSD]] [--no-graceful-shutdown]
        [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instances stop is used to stop a Compute Engine virtual
    machine. Stopping a VM performs a clean shutdown, much like invoking the
    shutdown functionality of a workstation or laptop.

    If a VM has any attached Local SSD disks, you must use the
    --discard-local-ssd flag to indicate whether or not the Local SSD data
    should be discarded. To stop the VM and preserve the Local SSD data when
    you stop the VM by setting --discard-local-ssd=False.

    To stop the VM and discard the Local SSD data, specify
    --discard-local-ssd=True.

    Preserving the Local SSD disk data incurs costs and is subject to
    limitations. See
    https://cloud.google.com/compute/docs/disks/local-ssd#stop_instance for
    more information.

    Stopping a VM which is already stopped will return without errors.

EXAMPLES
    To stop an instance named test-instance, run:

        $ gcloud compute instances stop test-instance \
            --project=PROJECT_ID

    To stop an instance named test-instance that has a Local SSD, run:

        $ gcloud compute instances stop test-instance \
            --discard-local-ssd=True \
            --project=PROJECT_ID

    Using '--discard-local-ssd' without a value defaults to True.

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

     --no-graceful-shutdown
        Stops the instance immediately without gracefully shutting it down. If
        a graceful shutdown is in progress, then the instance is forcefully
        stopped.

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

        $ gcloud alpha compute instances stop

        $ gcloud beta compute instances stop
```

### gcloud beta compute instances stop

```text
NAME
    gcloud beta compute instances stop - stop a virtual machine instance

SYNOPSIS
    gcloud beta compute instances stop INSTANCE_NAMES [INSTANCE_NAMES ...]
        [--async] [--discard-local-ssd[=DISCARD_LOCAL_SSD]]
        [--no-graceful-shutdown] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances stop

```text
NAME
    gcloud alpha compute instances stop - stop a virtual machine instance

SYNOPSIS
    gcloud alpha compute instances stop INSTANCE_NAMES [INSTANCE_NAMES ...]
        [--async] [--discard-local-ssd[=DISCARD_LOCAL_SSD]]
        [--no-graceful-shutdown] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `stop` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/stop (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
