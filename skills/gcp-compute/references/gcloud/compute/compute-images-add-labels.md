---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/images/add-labels
---

# gcloud compute images add-labels

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute images add-labels

Adapted (not in the official docs): in this help text, the `add-labels` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute images add-labels - add labels to Google Compute Engine
        images

SYNOPSIS
    gcloud compute images add-labels IMAGE_NAME --labels=[KEY=VALUE,...]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute images add-labels adds labels to a Google Compute Engine
    image.

EXAMPLES
    To add key-value pairs k0=v0 and k1=v1 to 'example-image'

        $ gcloud compute images add-labels example-image --labels=k0=v0,k1=v1 \
            --project=PROJECT_ID

    Labels can be used to identify the image and to filter them. To find a
    image labeled with key-value pair k1, v2

        $ gcloud compute images list --filter='labels.k1:v2' \
            --project=PROJECT_ID

    To list only the labels when describing a resource, use --format

        $ gcloud compute images describe example-image \
            --format='default(labels)' \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     IMAGE_NAME
        Name of the disk image to operate on.

REQUIRED FLAGS
     --labels=[KEY=VALUE,...]
        A list of labels to add.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute images add-labels

        $ gcloud beta compute images add-labels
```

### gcloud beta compute images add-labels

```text
NAME
    gcloud beta compute images add-labels - add labels to Google Compute Engine
        images

SYNOPSIS
    gcloud beta compute images add-labels IMAGE_NAME --labels=[KEY=VALUE,...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute images add-labels

```text
NAME
    gcloud alpha compute images add-labels - add labels to Google Compute
        Engine images

SYNOPSIS
    gcloud alpha compute images add-labels IMAGE_NAME --labels=[KEY=VALUE,...]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute images add-labels` | `IMAGE_NAME` | POSITIONAL ARGUMENTS | Name of the disk image to operate on. |
| `gcloud compute images add-labels` | `--labels=[KEY=VALUE,...]` | REQUIRED FLAGS | A list of labels to add. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add-labels` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/images/add-labels (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
