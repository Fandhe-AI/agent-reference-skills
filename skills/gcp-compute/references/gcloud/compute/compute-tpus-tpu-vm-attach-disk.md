---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/tpus/tpu-vm/attach-disk
---

# gcloud compute tpus tpu-vm attach-disk

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha compute tpus tpu-vm attach-disk

Adapted (not in the official docs): in this help text, the `attach-disk` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TPU_ID`), and adds `--zone=ZONE`, which the SYNOPSIS requires, also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes), and writes the regional disk path as `projects/PROJECT_ID/regions/REGION/disks/DISK` (`/regions/` in place of the `/region/` of the help); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha compute tpus tpu-vm attach-disk - attach disk to TPU VM

SYNOPSIS
    gcloud alpha compute tpus tpu-vm attach-disk (TPU : --zone=ZONE)
        --disk=DISK [--mode=MODE; default="read-write"] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To attach a disk named 'my-disk' for read-only access to a TPU named
    'TPU_ID', run:

        $ gcloud alpha compute tpus tpu-vm attach-disk TPU_ID \
            --disk=my-disk --mode=read-only \
            --project=PROJECT_ID \
            --zone=ZONE

    To attach a disk named 'my-read-write-disk' for read-write access to a TPU
    named 'TPU_ID', run:

        $ gcloud alpha compute tpus tpu-vm attach-disk TPU_ID \
            --disk=my-read-write-disk \
            --project=PROJECT_ID \
            --zone=ZONE

    To attach a regional disk named for read-write access to a TPU named
    'TPU_ID', run:

        $ gcloud alpha compute tpus tpu-vm attach-disk TPU_ID \
            --disk=projects/PROJECT_ID/regions/us-central1/disks/example-disk \
            --project=PROJECT_ID \
            --zone=ZONE
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha compute tpus tpu-vm attach-disk` | `TPU` | POSITIONAL ARGUMENTS | ID of the TPU or fully qualified identifier for the TPU. |
| `gcloud alpha compute tpus tpu-vm attach-disk` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The Cloud zone for the TPU. |
| `gcloud alpha compute tpus tpu-vm attach-disk` | `--disk=DISK` | REQUIRED FLAGS | The name of the disk to attach to the TPU VM. |
| `gcloud alpha compute tpus tpu-vm attach-disk` | `--mode=MODE` | OPTIONAL FLAGS | Specifies the mode of the disk. Default: "read-write". |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: the regional-disk example of `attach-disk` in `gcloud alpha ... --help` (retrieved 2026-12-01) writes `projects/PROJECT_ID/region/us-central1/disks/example-disk`; the Compute Engine regional disk path is `projects/PROJECT_ID/regions/REGION/disks/DISK` (https://docs.cloud.google.com/compute/docs/reference/rest/v1/regionDisks), so the example here uses `/regions/`.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `attach-disk` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`TPU_ID`), also in their descriptions. Examples that omit the `--zone` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--zone=ZONE`.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/tpus/tpu-vm/attach-disk (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
