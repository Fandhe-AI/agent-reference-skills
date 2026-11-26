---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/agent-identity/access-events
---

# gcloud agent-identity access-events

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha agent-identity access-events describe

```text
NAME
    gcloud alpha agent-identity access-events describe - describe accessEvents

SYNOPSIS
    gcloud alpha agent-identity access-events describe
        (ACCESS_EVENT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the accessEvent, run:

        $ gcloud alpha agent-identity access-events describe
```

### gcloud alpha agent-identity access-events list

```text
NAME
    gcloud alpha agent-identity access-events list - list accessEvents

SYNOPSIS
    gcloud alpha agent-identity access-events list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list access events for a workload, run:

        $ gcloud alpha agent-identity access-events list \
          --location=us-central1 --filter='workload_id="my-workload"' \
          --project="my-project"
```

## Notes

- The EXAMPLES of alpha / beta commands that have no GA version are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-26), like the rest of the help text.
- Incomplete example: the `gcloud alpha agent-identity access-events describe` example gives only the command, without the arguments that the SYNOPSIS requires (`(ACCESS_EVENT : --location=LOCATION)`); complete it from the SYNOPSIS and flags on this page.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/agent-identity/access-events (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
