---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/org-security-policies/copy-rules
---

# gcloud compute org-security-policies copy-rules

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute org-security-policies copy-rules

Adapted (not in the official docs): in this help text, the `copy-rules` example names the existing resources with placeholders (`SECURITY_POLICY_ID`, `SOURCE_SECURITY_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute org-security-policies copy-rules - replace the rules of a
        Compute Engine organization security policy with rules from another
        policy

SYNOPSIS
    gcloud compute org-security-policies copy-rules SECURITY_POLICY
        --source-security-policy=SOURCE_SECURITY_POLICY
        [--organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute org-security-policies copy-rules is used to replace the
    rules of organization security policies. An organization security policy is
    a set of rules that controls access to various resources.

EXAMPLES
    To copy the rules of an organization security policy with ID SECURITY_POLICY_ID,
    from another organization security policy with ID SOURCE_SECURITY_POLICY_ID, run:

        $ gcloud compute org-security-policies copy-rules SECURITY_POLICY_ID \
            --source-security-policy=SOURCE_SECURITY_POLICY_ID

POSITIONAL ARGUMENTS
     SECURITY_POLICY
        Short name or numeric ID of the destination organization security
        policy to which the rules are copied. The value must be formatted as
        either a user-defined string representing the policy's short name (for
        example, prod-web-policy, which requires --organization) or a sequence
        of digits representing its system-generated ID (for example,
        123456789012).

REQUIRED FLAGS
     --source-security-policy=SOURCE_SECURITY_POLICY
        Numeric policy ID or resource URL of the source organization security
        policy from which to copy rules. This defines the origin policy whose
        rules are copied into the destination policy. The value can be
        formatted as a numeric policy ID (for example, 1234567890) or a
        resource URL (for example,
        https://www.googleapis.com/compute/v1/locations/global/securityPolicies/1234567890).

OPTIONAL FLAGS
     --organization=ORGANIZATION
        Organization in which the organization security policy to copy the
        rules to. Must be set if security-policy is the short name.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute org-security-policies copy-rules

        $ gcloud beta compute org-security-policies copy-rules
```

### gcloud beta compute org-security-policies copy-rules

```text
NAME
    gcloud beta compute org-security-policies copy-rules - replace the rules of
        a Compute Engine organization security policy with rules from another
        policy

SYNOPSIS
    gcloud beta compute org-security-policies copy-rules SECURITY_POLICY
        --source-security-policy=SOURCE_SECURITY_POLICY
        [--organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute org-security-policies copy-rules

```text
NAME
    gcloud alpha compute org-security-policies copy-rules - replace the rules
        of a Compute Engine organization security policy with rules from
        another policy

SYNOPSIS
    gcloud alpha compute org-security-policies copy-rules SECURITY_POLICY
        --source-security-policy=SOURCE_SECURITY_POLICY
        [--organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute org-security-policies copy-rules` | `SECURITY_POLICY` | POSITIONAL ARGUMENTS | Short name or numeric ID of the destination organization security policy to which the rules are copied. |
| `gcloud compute org-security-policies copy-rules` | `--source-security-policy=SOURCE_SECURITY_POLICY` | REQUIRED FLAGS | Numeric policy ID or resource URL of the source organization security policy from which to copy rules. |
| `gcloud compute org-security-policies copy-rules` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | Organization in which the organization security policy to copy the rules to. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `copy-rules` examples in `gcloud help` name existing resources with fixed IDs, so a copied command could act on a same-named resource. These commands are scoped by the policy ID or `--organization`, not by `--project`, so no `--project` is added. Replace the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same ID and organization as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`SECURITY_POLICY_ID`, `SOURCE_SECURITY_POLICY_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/org-security-policies/copy-rules (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
