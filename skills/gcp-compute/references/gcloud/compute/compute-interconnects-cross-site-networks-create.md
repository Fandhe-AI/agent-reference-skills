---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/cross-site-networks/create
---

# gcloud compute interconnects cross-site-networks create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute interconnects cross-site-networks create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute interconnects cross-site-networks create - create a Compute
        Engine cross site network

SYNOPSIS
    gcloud compute interconnects cross-site-networks create NAME
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects cross-site-networks create is used to create
    cross site networks. A cross site network contains wire groups.

    For an example, refer to the EXAMPLES section below.

EXAMPLES
    To create a cross site network, run:

        $ gcloud compute interconnects cross-site-networks create \
            example-csn --description="Example cross site network" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the crossSiteNetwork to create.

FLAGS
     --description=DESCRIPTION
        An optional, textual description for the cross site network.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects cross-site-networks create

        $ gcloud beta compute interconnects cross-site-networks create
```

### gcloud beta compute interconnects cross-site-networks create

```text
NAME
    gcloud beta compute interconnects cross-site-networks create - create a
        Compute Engine cross site network

SYNOPSIS
    gcloud beta compute interconnects cross-site-networks create NAME
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects cross-site-networks create

```text
NAME
    gcloud alpha compute interconnects cross-site-networks create - create a
        Compute Engine cross site network

SYNOPSIS
    gcloud alpha compute interconnects cross-site-networks create NAME
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute interconnects cross-site-networks create` | `NAME` | POSITIONAL ARGUMENTS | Name of the crossSiteNetwork to create. |
| `gcloud compute interconnects cross-site-networks create` | `--description=DESCRIPTION` | FLAGS | An optional, textual description for the cross site network. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/cross-site-networks/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
