---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/tail-serial-port-output
---

# gcloud compute instances tail-serial-port-output

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances tail-serial-port-output

Adapted (not in the official docs): in this help text, the `tail-serial-port-output` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instances tail-serial-port-output - periodically fetch new
        output from a virtual machine instance's serial port and display it as
        it becomes available

SYNOPSIS
    gcloud compute instances tail-serial-port-output INSTANCE_NAME
        [--port=PORT] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instances tail-serial-port-output is used to tail the output
    from a Compute Engine virtual machine instance's serial port. The serial
    port output from the instance will be printed to standard output. This
    information can be useful for diagnostic purposes.

EXAMPLES
    To fetch new output from instance's serial port and display it, run:

        $ gcloud compute instances tail-serial-port-output \
            example-instance --zone=us-central1-b \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE_NAME
        Name of the instance to operate on. For details on valid instance
        names, refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

FLAGS
     --port=PORT
        Instances can support up to four serial port outputs, numbered 1
        through 4. By default, this command will return the output of the first
        serial port. Setting this flag will return the output of the requested
        serial port.

     --zone=ZONE
        Zone of the instance to operate on. If not specified, you might be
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

        $ gcloud alpha compute instances tail-serial-port-output

        $ gcloud beta compute instances tail-serial-port-output
```

### gcloud beta compute instances tail-serial-port-output

```text
NAME
    gcloud beta compute instances tail-serial-port-output - periodically fetch
        new output from a virtual machine instance's serial port and display it
        as it becomes available

SYNOPSIS
    gcloud beta compute instances tail-serial-port-output INSTANCE_NAME
        [--port=PORT] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances tail-serial-port-output

```text
NAME
    gcloud alpha compute instances tail-serial-port-output - periodically fetch
        new output from a virtual machine instance's serial port and display it
        as it becomes available

SYNOPSIS
    gcloud alpha compute instances tail-serial-port-output INSTANCE_NAME
        [--port=PORT] [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `tail-serial-port-output` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/tail-serial-port-output (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
