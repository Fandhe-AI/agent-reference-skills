---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/images/update
---

# gcloud compute images update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute images update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`IMAGE_NAME --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute images update - update a Compute Engine image

SYNOPSIS
    gcloud compute images update IMAGE_NAME [--architecture=ARCHITECTURE]
        [--description=DESCRIPTION] [--family=FAMILY]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute images update updates labels for a Compute Engine image.

EXAMPLES
    To update labels k0 and k1 and remove labels with key k3, run:

        $ gcloud compute images update example-image \
            --update-labels=k0=value1,k1=value2 --remove-labels=k3 \
            --project=PROJECT_ID

        k0 and k1 will be added as new labels if not already present.

    Labels can be used to identify the image and to filter them like:

        $ gcloud compute images list --filter='labels.k1:value2' \
            --project=PROJECT_ID

    To list only the labels when describing a resource, use --format:

        $ gcloud compute images describe example-image \
            --format="default(labels)" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     IMAGE_NAME
        Name of the disk image to update.

FLAGS
     --architecture=ARCHITECTURE
        Specifies the architecture or processor type that this image can
        support. For available processor types on Compute Engine, see
        https://cloud.google.com/compute/docs/cpu-platforms. ARCHITECTURE must
        be one of: ARM64, X86_64.

     --description=DESCRIPTION
        An optional text description for the image.

     --family=FAMILY
        Name of the image family to use. If an image family is specified when
        you create an instance or disk, the latest non-deprecated image in the
        family is used.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud compute images update IMAGE_NAME --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud compute images update IMAGE_NAME --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute images update

        $ gcloud beta compute images update
```

### gcloud beta compute images update

```text
NAME
    gcloud beta compute images update - update a Compute Engine image

SYNOPSIS
    gcloud beta compute images update IMAGE_NAME [--architecture=ARCHITECTURE]
        [--description=DESCRIPTION] [--family=FAMILY]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--clear-user-licenses | --update-user-licenses=[LICENSE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute images update

```text
NAME
    gcloud alpha compute images update - update a Compute Engine image

SYNOPSIS
    gcloud alpha compute images update IMAGE_NAME [--architecture=ARCHITECTURE]
        [--description=DESCRIPTION] [--family=FAMILY]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--clear-user-licenses | --update-user-licenses=[LICENSE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute images update` | `IMAGE_NAME` | POSITIONAL ARGUMENTS | Name of the disk image to update. |
| `gcloud compute images update` | `--architecture=ARCHITECTURE` | FLAGS | Specifies the architecture or processor type that this image can support. |
| `gcloud compute images update` | `--description=DESCRIPTION` | FLAGS | An optional text description for the image. |
| `gcloud compute images update` | `--family=FAMILY` | FLAGS | Name of the image family to use. |
| `gcloud compute images update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud compute images update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud compute images update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud compute images update` (added: `IMAGE_NAME --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/images/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
