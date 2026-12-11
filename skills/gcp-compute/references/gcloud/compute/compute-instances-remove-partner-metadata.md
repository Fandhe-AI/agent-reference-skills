---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/instances/remove-partner-metadata
---

# gcloud compute instances remove-partner-metadata

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta compute instances remove-partner-metadata

Adapted (not in the official docs): in this help text, the `remove-partner-metadata` example names the target project with the `PROJECT_ID` placeholder; the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta compute instances remove-partner-metadata - remove partner
        metadata

SYNOPSIS
    gcloud beta compute instances remove-partner-metadata INSTANCE_NAME
        [--zone=ZONE] [--all | --keys=KEY,[KEY,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To remove partner metadata specific entry in a namespace
    test.compute.googleapis.com/entries/engine an instance named INSTANCE_NAME,
    run:

        $ gcloud beta compute instances remove-partner-metadata \
            INSTANCE_NAME --keys=test.compute.googleapis.com/entries/engine \
            --project=PROJECT_ID

    To remove specific namespace with its data, run:

        $ gcloud beta compute instances remove-partner-metadata \
            INSTANCE_NAME --keys=test.compute.googleapis.com \
            --project=PROJECT_ID

    To remove all namespaces, run:

        $ gcloud beta compute instances remove-partner-metadata \
            INSTANCE_NAME --all \
            --project=PROJECT_ID
```

### gcloud alpha compute instances remove-partner-metadata

```text
NAME
    gcloud alpha compute instances remove-partner-metadata - remove partner
        metadata

SYNOPSIS
    gcloud alpha compute instances remove-partner-metadata INSTANCE_NAME
        [--zone=ZONE] [--all | --keys=KEY,[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta compute instances remove-partner-metadata` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to set partner metadata on. |
| `gcloud beta compute instances remove-partner-metadata` | `--zone=ZONE` | FLAGS | Zone of the instance to set partner metadata on. |
| `gcloud beta compute instances remove-partner-metadata` | `--all` | FLAGS | If provided, all partner metadata namespaces are removed. |
| `gcloud beta compute instances remove-partner-metadata` | `--keys=KEY,[KEY,...]` | FLAGS | The namespaces partner metadata to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `remove-partner-metadata` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: the help puts the `gcloud beta compute instances remove-partner-metadata` example on the same line as the sentence before it ("... run:        $ gcloud beta compute instances remove-partner-metadata ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/compute/instances/remove-partner-metadata (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
