---
source: https://docs.cloud.google.com/sdk/gcloud/reference/domains/verify
---

# gcloud domains verify

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud domains verify

Adapted (not in the official docs): in this help text, the `verify` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud domains verify - verifies a domain via an in-browser workflow

SYNOPSIS
    gcloud domains verify DOMAIN [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Verifies a domain via an in-browser workflow.

EXAMPLES
    To verify a domain for the current user, run:

        $ gcloud domains verify example.com \
            --project=PROJECT_ID

    This will allow the domain to be used with App Engine through gcloud
    domains app domain-mappings and across Google Cloud products.

POSITIONAL ARGUMENTS
     DOMAIN
        The domain to be verified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta domains verify
```

### gcloud beta domains verify

```text
NAME
    gcloud beta domains verify - verifies a domain via an in-browser workflow

SYNOPSIS
    gcloud beta domains verify DOMAIN [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `verify` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (the help text above is verbatim): the example text refers to `gcloud domains app domain-mappings`; App Engine domain mappings are managed with `gcloud app domain-mappings`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/domains/verify (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
