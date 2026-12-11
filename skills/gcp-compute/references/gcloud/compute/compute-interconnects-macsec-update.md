---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/macsec/update
---

# gcloud compute interconnects macsec update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute interconnects macsec update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute interconnects macsec update - update a Compute Engine
        interconnect MACsec configuration

SYNOPSIS
    gcloud compute interconnects macsec update NAME [--enabled] [--fail-open]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute interconnects macsec update is used to update MACsec
    configuration of interconnect. An interconnect represents a single specific
    connection between Google and the customer.

    For an example, refer to the EXAMPLES section below.

EXAMPLES
    To enable MACsec on an interconnect, run:

        $ gcloud compute interconnects macsec update example-interconnect \
            --enabled \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the interconnect to update.

FLAGS
     --enabled
        Enable or disable MACsec on this Interconnect. MACsec enablement will
        fail if the MACsec configuration is not specified. Use --no-enabled to
        disable it.

     --fail-open
        If enabled, the Interconnect will be configured with a should-secure
        MACsec security policy, that allows the Google router to fallback to
        cleartext traffic if the MKA session cannot be established. By default,
        the Interconnect will be configured with a must-secure security policy
        that drops all traffic if the MKA session cannot be established with
        your router. Use --no-fail-open to disable it.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute interconnects macsec update

        $ gcloud beta compute interconnects macsec update
```

### gcloud beta compute interconnects macsec update

```text
NAME
    gcloud beta compute interconnects macsec update - update a Compute Engine
        interconnect MACsec configuration

SYNOPSIS
    gcloud beta compute interconnects macsec update NAME [--enabled]
        [--fail-open] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute interconnects macsec update

```text
NAME
    gcloud alpha compute interconnects macsec update - update a Compute Engine
        interconnect MACsec configuration

SYNOPSIS
    gcloud alpha compute interconnects macsec update NAME [--enabled]
        [--fail-open] [--clear-key-group | --key-group=KEY_GROUP]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute interconnects macsec update` | `NAME` | POSITIONAL ARGUMENTS | Name of the interconnect to update. |
| `gcloud compute interconnects macsec update` | `--enabled` | FLAGS | Enable or disable MACsec on this Interconnect. |
| `gcloud compute interconnects macsec update` | `--fail-open` | FLAGS | If enabled, the Interconnect will be configured with a should-secure MACsec security policy, that allows the Google router to fallback to cleartext traffic if the MKA session cannot be established. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/interconnects/macsec/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
