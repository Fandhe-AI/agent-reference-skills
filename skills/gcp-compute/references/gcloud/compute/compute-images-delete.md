---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/images/delete
---

# gcloud compute images delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute images delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`IMAGE_NAME_ID`, `IMAGE_NAME_ID_2`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute images delete - delete Compute Engine images

SYNOPSIS
    gcloud compute images delete IMAGE_NAME [IMAGE_NAME ...]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute images delete deletes one or more Compute Engine images.

EXAMPLES
    To delete images 'IMAGE_NAME_ID' and 'IMAGE_NAME_ID_2', run:

        $ gcloud compute images delete IMAGE_NAME_ID IMAGE_NAME_ID_2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     IMAGE_NAME [IMAGE_NAME ...]
        Names of the disk images to delete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute images delete

        $ gcloud beta compute images delete
```

### gcloud beta compute images delete

```text
NAME
    gcloud beta compute images delete - delete Compute Engine images

SYNOPSIS
    gcloud beta compute images delete IMAGE_NAME [IMAGE_NAME ...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute images delete

```text
NAME
    gcloud alpha compute images delete - delete Compute Engine images

SYNOPSIS
    gcloud alpha compute images delete IMAGE_NAME [IMAGE_NAME ...]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute images delete` | `IMAGE_NAME [IMAGE_NAME ...]` | POSITIONAL ARGUMENTS | Names of the disk images to delete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`IMAGE_NAME_ID`, `IMAGE_NAME_ID_2`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/images/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
