---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/run/services/ssh
---

# gcloud run services ssh

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta run services ssh

Adapted (not in the official docs): in this help text, the `ssh` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVICE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta run services ssh - SSH into a service instance

SYNOPSIS
    gcloud beta run services ssh SERVICE [--container=CONTAINER]
        [--instance=INSTANCE] [--region=REGION] [--revision=REVISION]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To start an interactive shell session with a Cloud Run service:

        $ gcloud beta run services ssh SERVICE_ID \
            --project=PROJECT_ID

    To connect to a specific instance of a specific revision:

        $ gcloud beta run services ssh SERVICE_ID --revision=my-revision \
          --instance=my-instance-id \
          --project=PROJECT_ID
```

### gcloud alpha run services ssh

```text
NAME
    gcloud alpha run services ssh - SSH into a service instance

SYNOPSIS
    gcloud alpha run services ssh SERVICE [--container=CONTAINER]
        [--region=REGION] [--revision=REVISION]
        [--instance=INSTANCE | --session=SESSION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta run services ssh` | `SERVICE` | POSITIONAL ARGUMENTS | The name of the service to SSH into. |
| `gcloud beta run services ssh` | `--container=CONTAINER` | FLAGS | Name of a specific container to SSH into. |
| `gcloud beta run services ssh` | `--instance=INSTANCE` | FLAGS | ID of a specific instance to SSH into. |
| `gcloud beta run services ssh` | `--region=REGION` | FLAGS | Region in which the resource can be found. |
| `gcloud beta run services ssh` | `--revision=REVISION` | FLAGS | Name of a specific revision to SSH into. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `ssh` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SERVICE_ID`), also in their descriptions.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/run/services/ssh (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
