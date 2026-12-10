---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/binauthz/policy/update
---

# gcloud container binauthz policy update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta container binauthz policy update

```text
NAME
    gcloud beta container binauthz policy update - update a Binary
        Authorization platform policy

SYNOPSIS
    gcloud beta container binauthz policy update
        (POLICY_RESOURCE_NAME : --platform=PLATFORM) --policy-file=POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update an existing policy using its resource name:

        $ gcloud beta container binauthz policy update \
            projects/my_proj/platforms/gke/policies/policy1 \
            --policy-file=policy1.json

    To update the same policy using flags:

        $ gcloud beta container binauthz policy update policy1 \
            --platform=gke --project=my_proj --policy-file=policy1.json
```

### gcloud alpha container binauthz policy update

```text
NAME
    gcloud alpha container binauthz policy update - update a Binary
        Authorization platform policy

SYNOPSIS
    gcloud alpha container binauthz policy update
        (POLICY_RESOURCE_NAME : --platform=PLATFORM) --policy-file=POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta container binauthz policy update` | `POLICY_RESOURCE_NAME` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud beta container binauthz policy update` | `--platform=PLATFORM` | POSITIONAL ARGUMENTS | The platform that the policy belongs to. |
| `gcloud beta container binauthz policy update` | `--policy-file=POLICY_FILE` | REQUIRED FLAGS | The JSON or YAML file containing the new policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/binauthz/policy/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
