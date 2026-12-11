---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workforce-pools/create-login-config
---

# gcloud iam workforce-pools create-login-config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam workforce-pools create-login-config

Adapted (not in the official docs): in this help text, the `create-login-config` example writes the `--project` value as the `PROJECT_ID` placeholder (a workforce pool has no project component); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam workforce-pools create-login-config - create a login
        configuration file to enable sign-in via a web-based authorization flow
        using Workforce Identity Federation

SYNOPSIS
    gcloud iam workforce-pools create-login-config AUDIENCE
        --output-file=OUTPUT_FILE [--activate] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command creates a configuration file to enable browser based
    third-party sign in with Workforce Identity Federation through gcloud auth
    login --login-config=/path/to/config.json.

EXAMPLES
    To create a login configuration by using the short-format audience, run:

        $ gcloud iam workforce-pools create-login-config \
            $WORKFORCE_POOL_ID/$PROVIDER_ID --output-file=login-config.json \
            --project=PROJECT_ID

    To create a login configuration by using the full resource name audience,
    run:

        $ gcloud iam workforce-pools create-login-config \
            locations/global/workforcePools/$WORKFORCE_POOL_ID/providers/$PROVIDER_ID --output-file=login-config.json \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     AUDIENCE
        The workforce pool provider resource name in the format
        "<pool>/<provider>" or
        "locations/<location>/workforcePools/<pool>/providers/<provider>".

REQUIRED FLAGS
     --output-file=OUTPUT_FILE
        Location to store the generated login configuration file.

OPTIONAL FLAGS
     --activate
        Sets the property auth/login_config_file to the created login
        configuration file. Calling gcloud auth login will automatically use
        this login configuration unless it is explicitly unset.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha iam workforce-pools create-login-config

        $ gcloud beta iam workforce-pools create-login-config
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and `$VARIABLE` placeholders are quoted and the corrections listed in Notes are applied.

```bash
gcloud iam workforce-pools create-login-config "${WORKFORCE_POOL_ID}/${PROVIDER_ID}" \
    --output-file=login-config.json \
    --project=PROJECT_ID

gcloud iam workforce-pools create-login-config "locations/global/workforcePools/${WORKFORCE_POOL_ID}/providers/${PROVIDER_ID}" \
    --output-file=login-config.json \
    --project=PROJECT_ID
```

### gcloud beta iam workforce-pools create-login-config

```text
NAME
    gcloud beta iam workforce-pools create-login-config - create a login
        configuration file to enable sign-in via a web-based authorization flow
        using Workforce Identity Federation

SYNOPSIS
    gcloud beta iam workforce-pools create-login-config AUDIENCE
        --output-file=OUTPUT_FILE [--activate] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam workforce-pools create-login-config

```text
NAME
    gcloud alpha iam workforce-pools create-login-config - create a login
        configuration file to enable sign-in via a web-based authorization flow
        using Workforce Identity Federation

SYNOPSIS
    gcloud alpha iam workforce-pools create-login-config AUDIENCE
        --output-file=OUTPUT_FILE [--activate] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam workforce-pools create-login-config` | `AUDIENCE` | POSITIONAL ARGUMENTS | The workforce pool provider resource name in the format "\<pool\>/\<provider\>" or "locations/\<location\>/workforcePools/\<pool\>/providers/\<provider\>". |
| `gcloud iam workforce-pools create-login-config` | `--output-file=OUTPUT_FILE` | REQUIRED FLAGS | Location to store the generated login configuration file. |
| `gcloud iam workforce-pools create-login-config` | `--activate` | OPTIONAL FLAGS | Sets the property auth/login\_config\_file to the created login configuration file. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create-login-config` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command depends on the `core/project` property; the examples here use `--project=PROJECT_ID` explicitly. A workforce pool is identified by `locations/{location}/workforcePools/{id}`, which has no project component, so `--project` does not select the pool, provider or key: check its full name before the change. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workforce-pools/create-login-config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
