---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/network-firewall-policies/describe
---

# gcloud compute network-firewall-policies describe

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute network-firewall-policies describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FIREWALL_POLICY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-firewall-policies describe - describe a Compute
        Engine network firewall policy

SYNOPSIS
    gcloud compute network-firewall-policies describe FIREWALL_POLICY
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute network-firewall-policies describe is used to describe
    network firewall policies. A network firewall policy is a set of rules that
    controls access to various resources.

EXAMPLES
    To describe a global network firewall policy with name FIREWALL_POLICY_ID, run:

        $ gcloud compute network-firewall-policies describe FIREWALL_POLICY_ID \
            --global \
            --project=PROJECT_ID

    To describe a regional network firewall policy with name FIREWALL_POLICY_ID, in
    region my-region, run:

        $ gcloud compute network-firewall-policies describe FIREWALL_POLICY_ID \
            --region=my-region \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     FIREWALL_POLICY
        Name or fully qualified URI of the network firewall policy to retrieve.
        This value must be a single string identifier referencing an existing
        policy (for example, prod-firewall-policy), rather than a complex
        configuration string, list, or file format.

FLAGS
     At most one of these can be specified:

       --global
          If set, the firewall policy is global.

       --region=REGION
          Region of the firewall policy to get. Overrides the default
          compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute network-firewall-policies describe

        $ gcloud beta compute network-firewall-policies describe
```

### gcloud beta compute network-firewall-policies describe

```text
NAME
    gcloud beta compute network-firewall-policies describe - describe a Compute
        Engine network firewall policy

SYNOPSIS
    gcloud beta compute network-firewall-policies describe FIREWALL_POLICY
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-firewall-policies describe

```text
NAME
    gcloud alpha compute network-firewall-policies describe - describe a
        Compute Engine network firewall policy

SYNOPSIS
    gcloud alpha compute network-firewall-policies describe FIREWALL_POLICY
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute network-firewall-policies describe` | `FIREWALL_POLICY` | POSITIONAL ARGUMENTS | Name or fully qualified URI of the network firewall policy to retrieve. |
| `gcloud compute network-firewall-policies describe` | `--global` | FLAGS | If set, the firewall policy is global. |
| `gcloud compute network-firewall-policies describe` | `--region=REGION` | FLAGS | Region of the firewall policy to get. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/network-firewall-policies/describe (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
