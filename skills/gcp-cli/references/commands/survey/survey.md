---
source: https://docs.cloud.google.com/sdk/gcloud/reference/survey
---

# gcloud survey

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud survey

Adapted (not in the official docs): in this help text, the `survey` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud survey - invoke a customer satisfaction survey for Google Cloud CLI

SYNOPSIS
    gcloud survey [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    To permanently disable the survey prompt, run:

        $ gcloud config set survey/disable_prompts True

EXAMPLES
    To launch the survey, run:

        $ gcloud survey \
            --project=PROJECT_ID

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha survey

        $ gcloud beta survey
```

### gcloud beta survey

```text
NAME
    gcloud beta survey - invoke a customer satisfaction survey for Google Cloud
        CLI

SYNOPSIS
    gcloud beta survey [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha survey

```text
NAME
    gcloud alpha survey - invoke a customer satisfaction survey for Google
        Cloud CLI

SYNOPSIS
    gcloud alpha survey [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `survey` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/survey (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
