---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/source-manager/issues/update
---

# gcloud source-manager issues update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta source-manager issues update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ISSUE_ID`, `REPOSITORY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta source-manager issues update - update a Secure Source Manager
        issue

SYNOPSIS
    gcloud beta source-manager issues update
        (ISSUE : --region=REGION --repository=REPOSITORY) [--async]
        [--body=BODY] [--endpoint-mode=ENDPOINT_MODE] [--title=TITLE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the title of issue ISSUE_ID in repository REPOSITORY_ID and location
    us-central1 to Updated Title, run the following command:

        $ gcloud beta source-manager issues update ISSUE_ID \
            --repository=REPOSITORY_ID --region=us-central1 \
            --title='Updated Title' \
            --project=PROJECT_ID
```

### gcloud alpha source-manager issues update

```text
NAME
    gcloud alpha source-manager issues update - update a Secure Source Manager
        issue

SYNOPSIS
    gcloud alpha source-manager issues update
        (ISSUE : --region=REGION --repository=REPOSITORY) [--async]
        [--body=BODY] [--endpoint-mode=ENDPOINT_MODE] [--title=TITLE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta source-manager issues update` | `ISSUE` | POSITIONAL ARGUMENTS | ID of the issue or fully qualified identifier for the issue. |
| `gcloud beta source-manager issues update` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud beta source-manager issues update` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | Secure Source Manager repository. |
| `gcloud beta source-manager issues update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta source-manager issues update` | `--body=BODY` | FLAGS | The body of the issue. |
| `gcloud beta source-manager issues update` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta source-manager issues update` | `--title=TITLE` | FLAGS | The title of the issue. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`ISSUE_ID`, `REPOSITORY_ID`), also in their descriptions.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/source-manager/issues/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
