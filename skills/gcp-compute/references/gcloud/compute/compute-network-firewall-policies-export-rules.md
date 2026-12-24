---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/network-firewall-policies/export-rules
---

# gcloud compute network-firewall-policies export-rules

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute network-firewall-policies export-rules

Adapted (not in the official docs): in this help text, the `export-rules` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

Caution (not in the official docs): do not paste the example in this help text as it is: its angle-bracket placeholders (`<path-to-file>`) are shell redirections. Use the runnable form after the help text, which writes them as `PATH_TO_FILE` (Notes).

```text
NAME
    gcloud compute network-firewall-policies export-rules - export Compute
        Engine network firewall policy rules

SYNOPSIS
    gcloud compute network-firewall-policies export-rules FIREWALL_POLICY
        [--destination=DESTINATION] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Exports Firewall Policy rules configuration to a file.

EXAMPLES
    Firewall Policy rules can be exported by running:

        $ gcloud compute network-firewall-policies export-rules \
            FIREWALL_POLICY --destination=<path-to-file> --global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     FIREWALL_POLICY
        Name or fully qualified URI of the network firewall policy from which
        to export rules. This argument accepts a single string identifier
        referencing an existing network firewall policy, rather than a
        configuration file path or list.

FLAGS
     --destination=DESTINATION
        Path to a YAML file where the configuration will be exported.
        Alternatively, you may omit this flag to write to standard output. For
        a schema describing the export/import format, see:
        $CLOUDSDKROOT/lib/googlecloudsdk/schemas/compute/v1/FirewallPolicy.yaml.

     At most one of these can be specified:

       --global
          If set, the firewall policy is global.

       --region=REGION
          Region of the firewall policy to export-rules. Overrides the default
          compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute network-firewall-policies export-rules

        $ gcloud beta compute network-firewall-policies export-rules
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud compute network-firewall-policies export-rules FIREWALL_POLICY \
    --destination=PATH_TO_FILE \
    --global \
    --project=PROJECT_ID
```

### gcloud beta compute network-firewall-policies export-rules

```text
NAME
    gcloud beta compute network-firewall-policies export-rules - export Compute
        Engine network firewall policy rules

SYNOPSIS
    gcloud beta compute network-firewall-policies export-rules FIREWALL_POLICY
        [--destination=DESTINATION] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-firewall-policies export-rules

```text
NAME
    gcloud alpha compute network-firewall-policies export-rules - export
        Compute Engine network firewall policy rules

SYNOPSIS
    gcloud alpha compute network-firewall-policies export-rules FIREWALL_POLICY
        [--destination=DESTINATION] [--global | --region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute network-firewall-policies export-rules` | `FIREWALL_POLICY` | POSITIONAL ARGUMENTS | Name or fully qualified URI of the network firewall policy from which to export rules. |
| `gcloud compute network-firewall-policies export-rules` | `--destination=DESTINATION` | FLAGS | Path to a YAML file where the configuration will be exported. |
| `gcloud compute network-firewall-policies export-rules` | `--global` | FLAGS | If set, the firewall policy is global. |
| `gcloud compute network-firewall-policies export-rules` | `--region=REGION` | FLAGS | Region of the firewall policy to export-rules. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `export-rules` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above is verbatim): angle-bracket placeholders such as `<path-to-file>` are shell redirections when pasted into bash. In a shell, `<` and `>` are redirections, so a pasted example fails with "No such file or directory" (tested with bash and zsh), and if a file of that name exists, the command runs without the value and writes its output to a file named by the word after `>` (such as the next flag, which the command then does not receive). The runnable form writes them as upper-case placeholders (`PATH_TO_FILE`), and a Caution line before the help text points to it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/network-firewall-policies/export-rules (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
