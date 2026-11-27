---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/remove-labels
---

# gcloud compute instances remove-labels

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances remove-labels

Adapted (not in the official docs): in this help text, the `remove-labels` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instances remove-labels - remove labels from Google Compute
        Engine virtual machine instances

SYNOPSIS
    gcloud compute instances remove-labels INSTANCE_NAME
        (--all | --labels=KEY,[KEY,...]) [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instances remove-labels removes labels from a Google Compute
    Engine virtual machine instance.

EXAMPLES
    To remove existing labels with key k0 and k1 from 'example-instance'

        $ gcloud compute instances remove-labels example-instance \
            --labels=k0,k1 \
            --project=PROJECT_ID

    Labels can be used to identify the instance and to filter them. To find a
    instance labeled with key-value pair k1, v2

        $ gcloud compute instances list --filter='labels.k1:v2' \
            --project=PROJECT_ID

    To list only the labels when describing a resource, use --format

        $ gcloud compute instances describe example-instance \
            --format='default(labels)' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE_NAME
        Name of the instance to operate on. For details on valid instance
        names, refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

REQUIRED FLAGS
     Exactly one of these must be specified:

       --all
          Remove all labels from the resource.

       --labels=KEY,[KEY,...]
          A comma-separated list of label keys to remove from the resource.

OPTIONAL FLAGS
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

        $ gcloud alpha compute instances remove-labels

        $ gcloud beta compute instances remove-labels
```

### gcloud beta compute instances remove-labels

```text
NAME
    gcloud beta compute instances remove-labels - remove labels from Google
        Compute Engine virtual machine instances

SYNOPSIS
    gcloud beta compute instances remove-labels INSTANCE_NAME
        (--all | --labels=KEY,[KEY,...]) [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances remove-labels

```text
NAME
    gcloud alpha compute instances remove-labels - remove labels from Google
        Compute Engine virtual machine instances

SYNOPSIS
    gcloud alpha compute instances remove-labels INSTANCE_NAME
        (--all | --labels=KEY,[KEY,...]) [--zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `remove-labels` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/remove-labels (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
