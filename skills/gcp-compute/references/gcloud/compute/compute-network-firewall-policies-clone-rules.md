---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/network-firewall-policies/clone-rules
---

# gcloud compute network-firewall-policies clone-rules

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute network-firewall-policies clone-rules

Adapted (not in the official docs): in this help text, the `clone-rules` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FIREWALL_POLICY_ID`, `SOURCE_FIREWALL_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-firewall-policies clone-rules - replace the rules of
        a Compute Engine network firewall policy with rules from another policy

SYNOPSIS
    gcloud compute network-firewall-policies clone-rules FIREWALL_POLICY
        --source-firewall-policy=SOURCE_FIREWALL_POLICY
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute network-firewall-policies clone-rules is used to replace the
    rules of network firewall policies. A network firewall policy is a set of
    rules that controls access to various resources.

EXAMPLES
    To clone the rules of a global network firewall policy with NAME FIREWALL_POLICY_ID,
    from another network firewall policy with NAME SOURCE_FIREWALL_POLICY_ID, run:

        $ gcloud compute network-firewall-policies clone-rules FIREWALL_POLICY_ID \
            --source-firewall-policy=SOURCE_FIREWALL_POLICY_ID --global \
            --project=PROJECT_ID

    To clone the rules of a region network firewall policy with NAME
    FIREWALL_POLICY_ID, in region region-a, from another network firewall policy
    with NAME SOURCE_FIREWALL_POLICY_ID, run:

        $ gcloud compute network-firewall-policies clone-rules \
            FIREWALL_POLICY_ID --source-firewall-policy=SOURCE_FIREWALL_POLICY_ID \
            --region=region-a \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     FIREWALL_POLICY
        Name or fully qualified URI of the destination network firewall policy
        receiving the cloned rules. This value is a standard string identifier
        (not a file path or complex configuration object) that specifies the
        target policy where rules from the source policy are copied. The format
        can be a simple short name (for example, target-policy) or a complete
        resource URI.

REQUIRED FLAGS
     --source-firewall-policy=SOURCE_FIREWALL_POLICY
        Name or fully qualified URI of the source network firewall policy from
        which to copy rules. This parameter identifies the existing policy
        acting as the template for the clone operation and must be provided as
        a single contiguous string.

OPTIONAL FLAGS
     At most one of these can be specified:

       --global
          If set, the firewall policy is global.

       --region=REGION
          Region of the firewall policy to clone-rules. Overrides the default
          compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute network-firewall-policies clone-rules

        $ gcloud beta compute network-firewall-policies clone-rules
```

### gcloud beta compute network-firewall-policies clone-rules

```text
NAME
    gcloud beta compute network-firewall-policies clone-rules - replace the
        rules of a Compute Engine network firewall policy with rules from
        another policy

SYNOPSIS
    gcloud beta compute network-firewall-policies clone-rules FIREWALL_POLICY
        --source-firewall-policy=SOURCE_FIREWALL_POLICY
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-firewall-policies clone-rules

```text
NAME
    gcloud alpha compute network-firewall-policies clone-rules - replace the
        rules of a Compute Engine network firewall policy with rules from
        another policy

SYNOPSIS
    gcloud alpha compute network-firewall-policies clone-rules FIREWALL_POLICY
        --source-firewall-policy=SOURCE_FIREWALL_POLICY
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute network-firewall-policies clone-rules` | `FIREWALL_POLICY` | POSITIONAL ARGUMENTS | Name or fully qualified URI of the destination network firewall policy receiving the cloned rules. |
| `gcloud compute network-firewall-policies clone-rules` | `--source-firewall-policy=SOURCE_FIREWALL_POLICY` | REQUIRED FLAGS | Name or fully qualified URI of the source network firewall policy from which to copy rules. |
| `gcloud compute network-firewall-policies clone-rules` | `--global` | OPTIONAL FLAGS | If set, the firewall policy is global. |
| `gcloud compute network-firewall-policies clone-rules` | `--region=REGION` | OPTIONAL FLAGS | Region of the firewall policy to clone-rules. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `clone-rules` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`FIREWALL_POLICY_ID`, `SOURCE_FIREWALL_POLICY_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/network-firewall-policies/clone-rules (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
