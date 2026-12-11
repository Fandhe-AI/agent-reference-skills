---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-policies/import-rules
---

# gcloud compute firewall-policies import-rules

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute firewall-policies import-rules

```text
NAME
    gcloud compute firewall-policies import-rules - import Compute Engine
        organization firewall policy rules

SYNOPSIS
    gcloud compute firewall-policies import-rules FIREWALL_POLICY
        [--organization=ORGANIZATION] [--source=SOURCE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Imports Firewall Policy rules configuration from a file.

EXAMPLES
    Firewall Policy rules can be imported by running:

        $ gcloud compute firewall-policies import-rules FIREWALL_POLICY \
            --source=<path-to-file> --organization=<organization>

POSITIONAL ARGUMENTS
     FIREWALL_POLICY
        Short name or ID of the firewall policy to imports rules to.

FLAGS
     --organization=ORGANIZATION
        Organization in which the organization firewall policy rules import to.
        Must be set if FIREWALL_POLICY is short name.

     --source=SOURCE
        Path to a YAML file containing configuration export data.
        Alternatively, you may omit this flag to read from standard input. For
        a schema describing the export/import format, see:
        $CLOUDSDKROOT/lib/googlecloudsdk/schemas/compute/v1/FirewallPolicy.yaml.

            Note: $CLOUDSDKROOT represents the Google Cloud CLI's installation directory.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute firewall-policies import-rules

        $ gcloud beta compute firewall-policies import-rules
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud compute firewall-policies import-rules FIREWALL_POLICY \
    --source=PATH_TO_FILE \
    --organization=ORGANIZATION
```

### gcloud beta compute firewall-policies import-rules

```text
NAME
    gcloud beta compute firewall-policies import-rules - import Compute Engine
        organization firewall policy rules

SYNOPSIS
    gcloud beta compute firewall-policies import-rules FIREWALL_POLICY
        [--organization=ORGANIZATION] [--source=SOURCE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute firewall-policies import-rules

```text
NAME
    gcloud alpha compute firewall-policies import-rules - import Compute Engine
        organization firewall policy rules

SYNOPSIS
    gcloud alpha compute firewall-policies import-rules FIREWALL_POLICY
        [--organization=ORGANIZATION] [--source=SOURCE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute firewall-policies import-rules` | `FIREWALL_POLICY` | POSITIONAL ARGUMENTS | Short name or ID of the firewall policy to imports rules to. |
| `gcloud compute firewall-policies import-rules` | `--organization=ORGANIZATION` | FLAGS | Organization in which the organization firewall policy rules import to. |
| `gcloud compute firewall-policies import-rules` | `--source=SOURCE` | FLAGS | Path to a YAML file containing configuration export data. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above is verbatim): angle-bracket placeholders such as `<service-name>` are shell redirections when pasted into bash; the runnable form writes them as upper-case placeholders (`SERVICE_NAME`).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-policies/import-rules (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
