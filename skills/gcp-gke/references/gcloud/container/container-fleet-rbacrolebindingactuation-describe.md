---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/rbacrolebindingactuation/describe
---

# gcloud container fleet rbacrolebindingactuation describe

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet rbacrolebindingactuation describe

```text
NAME
    gcloud container fleet rbacrolebindingactuation describe - describe the
        status of the RbacRoleBinding Actuation Feature in a fleet

SYNOPSIS
    gcloud container fleet rbacrolebindingactuation describe
        [GCLOUD_WIDE_FLAG ...]

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet rbacrolebindingactuation describe

        $ gcloud beta container fleet rbacrolebindingactuation describe
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud container fleet rbacrolebindingactuation describe \
    --project=PROJECT_ID
```

### gcloud beta container fleet rbacrolebindingactuation describe

```text
NAME
    gcloud beta container fleet rbacrolebindingactuation describe - describe
        the status of the RbacRoleBinding Actuation Feature in a fleet

SYNOPSIS
    gcloud beta container fleet rbacrolebindingactuation describe
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet rbacrolebindingactuation describe

```text
NAME
    gcloud alpha container fleet rbacrolebindingactuation describe - describe
        the status of the RbacRoleBinding Actuation Feature in a fleet

SYNOPSIS
    gcloud alpha container fleet rbacrolebindingactuation describe
        [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Adapted from the official docs: the help of `gcloud container fleet rbacrolebindingactuation describe` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/rbacrolebindingactuation/describe (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
