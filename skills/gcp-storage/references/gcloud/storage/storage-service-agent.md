---
source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/service-agent
---

# gcloud storage service-agent

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud storage service-agent

Adapted (not in the official docs): in this help text, the `service-agent` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CRYPTO_KEY_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud storage service-agent - manage a project's Cloud Storage service
        agent, which is used to perform Cloud KMS operations

SYNOPSIS
    gcloud storage service-agent [--authorize-cmek=AUTHORIZE_CMEK]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud storage service-agent displays the Cloud Storage service agent,
    which is used to perform Cloud KMS operations against your a default or
    supplied project. If the project does not yet have a service agent, gcloud
    storage service-agent creates one.

EXAMPLES
    To show the service agent for your default project:

        $ gcloud storage service-agent \
            --project=PROJECT_ID

    To show the service account for my-project:

        $ gcloud storage service-agent --project=PROJECT_ID

    To authorize your default project to use a Cloud KMS key:

        $ gcloud storage service-agent \
            --authorize-cmek=projects/PROJECT_ID/locations/us-east1/keyRings/key-ring/cryptoKeys/CRYPTO_KEY_ID \
            --project=PROJECT_ID

FLAGS
     --authorize-cmek=AUTHORIZE_CMEK
        Adds appropriate encrypt/decrypt permissions to the specified Cloud KMS
        key. This allows the Cloud Storage service agent to write and read
        Cloud KMS-encrypted objects in buckets associated with the service
        agent's project.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha storage service-agent
```

### gcloud alpha storage service-agent

```text
NAME
    gcloud alpha storage service-agent - manage a project's Cloud Storage
        service agent, which is used to perform Cloud KMS operations

SYNOPSIS
    gcloud alpha storage service-agent [--authorize-cmek=AUTHORIZE_CMEK]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud storage service-agent` | `--authorize-cmek=AUTHORIZE_CMEK` | FLAGS | Adds appropriate encrypt/decrypt permissions to the specified Cloud KMS key. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `service-agent` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CRYPTO_KEY_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/storage/service-agent (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
