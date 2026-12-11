---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/software-delivery-trust/settings
---

# gcloud software-delivery-trust settings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha software-delivery-trust settings binauthz-config describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha software-delivery-trust settings binauthz-config describe -
        retrieve details of a trusted Binary Authorization config

SYNOPSIS
    gcloud alpha software-delivery-trust settings binauthz-config describe
        --location=LOCATION [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the Binary Authorization config in location us-central1, run:

        $ gcloud alpha software-delivery-trust settings binauthz-config \
            describe --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud alpha software-delivery-trust settings binauthz-config update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`KEY_RING_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha software-delivery-trust settings binauthz-config update -
        update a Binary Authorization trust config

SYNOPSIS
    gcloud alpha software-delivery-trust settings binauthz-config update
        --location=LOCATION [--async] [--endpoint-mode=ENDPOINT_MODE]
        [--publish-destination=PUBLISH_DESTINATION]
        [--attestors-file=FILE_PATH | --clear-attestors
          | --add-attestor=[gate=GATE,
          signing-crypto-key-version=KEY_VERSION,...]
          --remove-attestor=[GATE,...], --remove-attestors=[GATE,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To enable automatic publishing and configure attestors for prod and staging
    in location us-central1, run:

        $ gcloud alpha software-delivery-trust settings binauthz-config \
            update --location=us-central1 \
            --publish-destination=container-analysis \
            --add-attestor="gate=prod,signing-crypto-key-version=projects/PROJECT_ID/locations/us-central1/keyRings/KEY_RING_ID/cryptoKeys/prod-key/cryptoKeyVersions/1" \
            --add-attestor="gate=staging,signing-crypto-key-version=projects/PROJECT_ID/locations/us-central1/keyRings/KEY_RING_ID/cryptoKeys/staging-key/cryptoKeyVersions/1" \
            --project=PROJECT_ID

    To disable automatic publishing in location us-central1, run:

        $ gcloud alpha software-delivery-trust settings binauthz-config \
            update --location=us-central1 --publish-destination=none \
            --project=PROJECT_ID

    To clear all configured attestors in location us-central1, run:

        $ gcloud alpha software-delivery-trust settings binauthz-config \
            update --location=us-central1 --clear-attestors \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha software-delivery-trust settings binauthz-config describe` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha software-delivery-trust settings binauthz-config describe` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha software-delivery-trust settings binauthz-config update` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha software-delivery-trust settings binauthz-config update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha software-delivery-trust settings binauthz-config update` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha software-delivery-trust settings binauthz-config update` | `--publish-destination=PUBLISH_DESTINATION` | OPTIONAL FLAGS | Destination where SD Trust automatically publishes signed VSAs upon evaluation. |
| `gcloud alpha software-delivery-trust settings binauthz-config update` | `--attestors-file=FILE_PATH` | OPTIONAL FLAGS | Path to a local YAML or JSON file defining the complete list of attestors. |
| `gcloud alpha software-delivery-trust settings binauthz-config update` | `--clear-attestors` | OPTIONAL FLAGS | Clears all configured attestors. |
| `gcloud alpha software-delivery-trust settings binauthz-config update` | `--add-attestor=[gate=GATE,signing-crypto-key-version=KEY_VERSION,...]` | OPTIONAL FLAGS | Key-value pair defining the lifecycle gate and asymmetric KMS signing key version. |
| `gcloud alpha software-delivery-trust settings binauthz-config update` | `--remove-attestor=[GATE,...], --remove-attestors=[GATE,...]` | OPTIONAL FLAGS | Comma-separated list of gate identifiers to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`KEY_RING_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/software-delivery-trust/settings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
