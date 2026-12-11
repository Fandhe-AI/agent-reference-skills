---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/device-run/operations
---

# gcloud device-run operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha device-run operations cancel

```text
NAME
    gcloud alpha device-run operations cancel - cancel a Device Run operation

SYNOPSIS
    gcloud alpha device-run operations cancel (OPERATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha device-run operations describe

```text
NAME
    gcloud alpha device-run operations describe - describe a Device Run
        operation

SYNOPSIS
    gcloud alpha device-run operations describe
        (OPERATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha device-run operations list

```text
NAME
    gcloud alpha device-run operations list - list all Device Run operations

SYNOPSIS
    gcloud alpha device-run operations list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha device-run operations wait

```text
NAME
    gcloud alpha device-run operations wait - wait for asynchronous operation
        to complete

SYNOPSIS
    gcloud alpha device-run operations wait (OPERATION : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/device-run/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
