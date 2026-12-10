---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/multi-cluster-services/describe
---

# gcloud container fleet multi-cluster-services describe

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet multi-cluster-services describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet multi-cluster-services describe - describe the
        status of the Multi-cluster Services Feature resource

SYNOPSIS
    gcloud container fleet multi-cluster-services describe
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command gets the detailed status of the Multi-cluster Services Feature
    in a fleet.

EXAMPLES
    To describe the Multi-cluster Services Feature, run:

        $ gcloud container fleet multi-cluster-services describe \
            --project=PROJECT_ID

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet multi-cluster-services describe

        $ gcloud beta container fleet multi-cluster-services describe
```

### gcloud beta container fleet multi-cluster-services describe

```text
NAME
    gcloud beta container fleet multi-cluster-services describe - describe the
        status of the Multi-cluster Services Feature resource

SYNOPSIS
    gcloud beta container fleet multi-cluster-services describe
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet multi-cluster-services describe

```text
NAME
    gcloud alpha container fleet multi-cluster-services describe - describe the
        status of the Multi-cluster Services Feature resource

SYNOPSIS
    gcloud alpha container fleet multi-cluster-services describe
        [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/multi-cluster-services/describe (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
