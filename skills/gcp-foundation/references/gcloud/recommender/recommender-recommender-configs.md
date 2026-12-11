---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/recommender/recommender-configs
---

# gcloud recommender recommender-configs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha recommender recommender-configs describe

```text
NAME
    gcloud alpha recommender recommender-configs describe - describe a
        Recommender Config

SYNOPSIS
    gcloud alpha recommender recommender-configs describe --location=LOCATION
        --project=PROJECT --recommender=RECOMMENDER [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a Recommender Config:

        $ gcloud alpha recommender recommender-configs describe \
            --project=${PROJECT} --location=${LOCATION} \
            --recommender=${RECOMMENDER}
```

Adapted (not in the official docs): runnable form of the example(s) above: `${VARIABLE}` placeholders are quoted and lines wrapped by `gcloud help` are joined.

```bash
gcloud alpha recommender recommender-configs describe \
    --project="${PROJECT}" \
    --location="${LOCATION}" \
    --recommender="${RECOMMENDER}"
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha recommender recommender-configs describe` | `--location=LOCATION` | REQUIRED FLAGS | Location |
| `gcloud alpha recommender recommender-configs describe` | `--project=PROJECT` | REQUIRED FLAGS | Project number |
| `gcloud alpha recommender recommender-configs describe` | `--recommender=RECOMMENDER` | REQUIRED FLAGS | Recommender for the recommender config |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Adapted from the official docs: where `gcloud help` leaves `${VARIABLE}` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text (`--etag=\"123\"` in the help is written as the `ETAG` placeholder: use the etag from the `describe` output of the same resource).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/recommender/recommender-configs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
