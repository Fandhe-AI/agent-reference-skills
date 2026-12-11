---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/kms/kaj-enrollment
---

# gcloud kms kaj-enrollment

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta kms kaj-enrollment show-effective-config

```text
NAME
    gcloud beta kms kaj-enrollment show-effective-config - gets the effective
        KAJ enrollment config for a given project

SYNOPSIS
    gcloud beta kms kaj-enrollment show-effective-config [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command retrieves the effective KAJ enrollment config for a
    given project my-project:

        $ gcloud beta kms kaj-enrollment show-effective-config \
            --project=my-project

    If --project flag is not provided, then the current project will be used.
```

### gcloud alpha kms kaj-enrollment show-effective-config

```text
NAME
    gcloud alpha kms kaj-enrollment show-effective-config - gets the effective
        KAJ enrollment config for a given project

SYNOPSIS
    gcloud alpha kms kaj-enrollment show-effective-config
        [GCLOUD_WIDE_FLAG ...]
```

## Notes

- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/kms/kaj-enrollment (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
