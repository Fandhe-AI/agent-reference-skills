---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/tpus/tpu-vm/service-identity
---

# gcloud compute tpus tpu-vm service-identity

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute tpus tpu-vm service-identity create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute tpus tpu-vm service-identity create - create a Cloud TPU VM
        service identity for a project

SYNOPSIS
    gcloud compute tpus tpu-vm service-identity create [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Cloud TPU VM service identity for a project.

    The Cloud TPU VM creates a service identity (Google-owned service account)
    for management of resources when the first Cloud TPU VM is created in a
    project after TPU service activation. However, there are cases where the
    service identity may need to be created beforehand to grant specific IAM
    permissions to it, like access to a Google Cloud Storage bucket. This
    method generates the service account without need to first create a Cloud
    TPU VM.

    This command generates a service identity valid for Cloud TPU VMs across
    all zones in a project. The zone is required (either set in the gcloud
    config defaults, as an environment variable, or --zone flag), but the
    service identity generated will work across all Cloud TPU VM zones.

EXAMPLES
    To generate a Cloud TPU VM service identity for a project (using zone
    europe-west4-a), run:

        $ gcloud compute tpus tpu-vm service-identity create \
            --zone=europe-west4-a \
            --project=PROJECT_ID

FLAGS
     Location resource - Zone to use for the request.

     If not specified, will use the value of the [compute/zone] property in the
     current gcloud configuration. This represents a Cloud resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument --zone on the command line with a fully
        specified name;
      * set the property compute/zone with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --zone=ZONE
        ID of the location or fully qualified identifier for the location.

        To set the zone attribute:
        * provide the argument --zone on the command line;
        * set the property compute/zone.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the tpu/v2 API. The full documentation for this API can
    be found at: https://cloud.google.com/tpu/

NOTES
    This variant is also available:

        $ gcloud alpha compute tpus tpu-vm service-identity create
```

### gcloud alpha compute tpus tpu-vm service-identity create

```text
NAME
    gcloud alpha compute tpus tpu-vm service-identity create - create a Cloud
        TPU VM service identity for a project

SYNOPSIS
    gcloud alpha compute tpus tpu-vm service-identity create [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute tpus tpu-vm service-identity create` | `--zone=ZONE` | FLAGS | ID of the location or fully qualified identifier for the location. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/tpus/tpu-vm/service-identity (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
