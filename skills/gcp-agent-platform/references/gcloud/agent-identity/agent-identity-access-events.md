---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/agent-identity/access-events
---

# gcloud agent-identity access-events

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha agent-identity access-events describe

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha agent-identity access-events describe` example adds the arguments that the SYNOPSIS requires (`ACCESS_EVENT --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha agent-identity access-events describe - describe accessEvents

SYNOPSIS
    gcloud alpha agent-identity access-events describe
        (ACCESS_EVENT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the accessEvent, run:

        $ gcloud alpha agent-identity access-events describe ACCESS_EVENT --location=LOCATION --project=PROJECT_ID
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

- Corrected from the official docs: the `gcloud alpha agent-identity access-events describe` example in `gcloud alpha agent-identity access-events describe --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`ACCESS_EVENT --location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-26), like the rest of the help text, except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/agent-identity/access-events (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
