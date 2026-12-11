---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/security-policies/remove-layer7-ddos-defense-threshold-config
---

# gcloud compute security-policies remove-layer7-ddos-defense-threshold-config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute security-policies remove-layer7-ddos-defense-threshold-config

Adapted (not in the official docs): in this help text, the `remove-layer7-ddos-defense-threshold-config` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute security-policies
        remove-layer7-ddos-defense-threshold-config - remove a layer7 ddos
        defense threshold config from a Compute Engine security policy

SYNOPSIS
    gcloud compute security-policies
        remove-layer7-ddos-defense-threshold-config NAME
        --threshold-config-name=THRESHOLD_CONFIG_NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute security-policies
    remove-layer7-ddos-defense-threshold-config is used to remove layer7 ddos
    defense threshold configs from security policies.

EXAMPLES
    To remove a layer7 ddos defense threshold config run the following command:

        $ gcloud compute security-policies \
            remove-layer7-ddos-defense-threshold-config NAME \
            --threshold-config-name=my-threshold-config-name \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the security policy to update.

REQUIRED FLAGS
     --threshold-config-name=THRESHOLD_CONFIG_NAME
        The name for the threshold config.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute security-policies \
            remove-layer7-ddos-defense-threshold-config

        $ gcloud beta compute security-policies \
            remove-layer7-ddos-defense-threshold-config
```

### gcloud beta compute security-policies remove-layer7-ddos-defense-threshold-config

```text
NAME
    gcloud beta compute security-policies
        remove-layer7-ddos-defense-threshold-config - remove a layer7 ddos
        defense threshold config from a Compute Engine security policy

SYNOPSIS
    gcloud beta compute security-policies
        remove-layer7-ddos-defense-threshold-config NAME
        --threshold-config-name=THRESHOLD_CONFIG_NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute security-policies remove-layer7-ddos-defense-threshold-config

```text
NAME
    gcloud alpha compute security-policies
        remove-layer7-ddos-defense-threshold-config - remove a layer7 ddos
        defense threshold config from a Compute Engine security policy

SYNOPSIS
    gcloud alpha compute security-policies
        remove-layer7-ddos-defense-threshold-config NAME
        --threshold-config-name=THRESHOLD_CONFIG_NAME [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute security-policies remove-layer7-ddos-defense-threshold-config` | `NAME` | POSITIONAL ARGUMENTS | Name of the security policy to update. |
| `gcloud compute security-policies remove-layer7-ddos-defense-threshold-config` | `--threshold-config-name=THRESHOLD_CONFIG_NAME` | REQUIRED FLAGS | The name for the threshold config. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `remove-layer7-ddos-defense-threshold-config` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/security-policies/remove-layer7-ddos-defense-threshold-config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
