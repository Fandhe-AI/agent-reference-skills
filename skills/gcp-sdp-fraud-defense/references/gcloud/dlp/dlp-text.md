---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dlp/text
---

# gcloud dlp text

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha dlp text inspect

```text
NAME
    gcloud alpha dlp text inspect - find potentially sensitive data in text
        content

SYNOPSIS
    gcloud alpha dlp text inspect
        (--content=CONTENT | --content-file=PATH_TO_FILE)
        [--exclude-info-types] [--include-quote] [--info-types=[INFOTYPE,...]]
        [--max-findings=MAX_FINDINGS]
        [--min-likelihood=MIN_LIKELIHOOD; default="possible"]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; for each required choice it uses the first alternative (`--content=CONTENT`); check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha dlp text inspect \
    --content=CONTENT \
    --project=PROJECT_ID
```

### gcloud alpha dlp text redact

Adapted (not in the official docs): in this help text, the `redact` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dlp text redact - redact potentially sensitive data from text
        content

SYNOPSIS
    gcloud alpha dlp text redact --info-types=[INFOTYPE,...]
        (--content=CONTENT | --content-file=PATH_TO_FILE)
        (--remove-findings | --replace-with-info-type
          | --replacement-text=REPLACEMENT_TEXT)
        [--min-likelihood=MIN_LIKELIHOOD; default="possible"]
        [--output-file=OUTPUT_FILE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To redact email addresses from a file named my-data.csv and write the
    redacted contents to my-redacted-data.csv, run:

        $ gcloud alpha dlp text redact --info-types EMAIL_ADDRESS \
            --replace-with-info-type --content-file my-data.csv \
            --output-file my-redacted-data.csv \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha dlp text inspect` | `--content=CONTENT` | REQUIRED FLAGS | Text content to inspect for sensitive data. |
| `gcloud alpha dlp text inspect` | `--content-file=PATH_TO_FILE` | REQUIRED FLAGS | Text file to inspect for sensitive data. |
| `gcloud alpha dlp text inspect` | `--exclude-info-types` | OPTIONAL FLAGS | Whether or not to exclude type information of the findings. |
| `gcloud alpha dlp text inspect` | `--include-quote` | OPTIONAL FLAGS | If True, a contextual quote from the data that triggered a finding is included in the response. |
| `gcloud alpha dlp text inspect` | `--info-types=[INFOTYPE,...]` | OPTIONAL FLAGS | Which infoTypes to scan input for. |
| `gcloud alpha dlp text inspect` | `--max-findings=MAX_FINDINGS` | OPTIONAL FLAGS | Maximum number of findings that will be returned per execution. |
| `gcloud alpha dlp text inspect` | `--min-likelihood=MIN_LIKELIHOOD` | OPTIONAL FLAGS | Only return findings equal to or above this threshold. Default: "possible". |
| `gcloud alpha dlp text redact` | `--info-types=[INFOTYPE,...]` | REQUIRED FLAGS | Which infoTypes to scan input for. |
| `gcloud alpha dlp text redact` | `--content=CONTENT` | REQUIRED FLAGS | Text content to redact sensitive data from. |
| `gcloud alpha dlp text redact` | `--content-file=PATH_TO_FILE` | REQUIRED FLAGS | Text file to scan for sensitive data to redact. |
| `gcloud alpha dlp text redact` | `--remove-findings` | REQUIRED FLAGS | If specified, all sensitive data will be removed, instead of replaced. |
| `gcloud alpha dlp text redact` | `--replace-with-info-type` | REQUIRED FLAGS | If specified, all sensitive data will be replaced with its infoType. |
| `gcloud alpha dlp text redact` | `--replacement-text=REPLACEMENT_TEXT` | REQUIRED FLAGS | Text to replace each sensitive data finding with. |
| `gcloud alpha dlp text redact` | `--min-likelihood=MIN_LIKELIHOOD` | OPTIONAL FLAGS | Only return findings equal to or above this threshold. Default: "possible". |
| `gcloud alpha dlp text redact` | `--output-file=OUTPUT_FILE` | OPTIONAL FLAGS | Path to the file to write redacted contents to. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud alpha dlp text inspect` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud alpha dlp text inspect`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `redact` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dlp/text (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
