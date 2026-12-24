---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/org-security-policies/describe
---

# gcloud compute org-security-policies describe

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute org-security-policies describe

Adapted (not in the official docs): in this help text, the `describe` example names the existing resources with placeholders (`SECURITY_POLICY_ID`), for checking a resource before a change (give it the same ID and organization as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute org-security-policies describe - describe a Compute Engine
        organization security policy

SYNOPSIS
    gcloud compute org-security-policies describe SECURITY_POLICY
        [--organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute org-security-policies describe is used to describe
    organization security policies. An organization security policy is a set of
    rules that controls access to various resources.

EXAMPLES
    To describe an organization security policy with ID SECURITY_POLICY_ID, run:

        $ gcloud compute org-security-policies describe SECURITY_POLICY_ID

POSITIONAL ARGUMENTS
     SECURITY_POLICY
        Short name or numeric ID of the organization security policy to
        describe. This argument accepts either the short name assigned during
        creation (for example, my-org-policy, which requires --organization) or
        the system-generated numeric ID (for example, 123456789012).

FLAGS
     --organization=ORGANIZATION
        Organization in which the organization security policy is to be
        described. Must be set if SECURITY_POLICY is short name.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute org-security-policies describe

        $ gcloud beta compute org-security-policies describe
```

### gcloud beta compute org-security-policies describe

```text
NAME
    gcloud beta compute org-security-policies describe - describe a Compute
        Engine organization security policy

SYNOPSIS
    gcloud beta compute org-security-policies describe SECURITY_POLICY
        [--organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute org-security-policies describe

```text
NAME
    gcloud alpha compute org-security-policies describe - describe a Compute
        Engine organization security policy

SYNOPSIS
    gcloud alpha compute org-security-policies describe SECURITY_POLICY
        [--organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute org-security-policies describe` | `SECURITY_POLICY` | POSITIONAL ARGUMENTS | Short name or numeric ID of the organization security policy to describe. |
| `gcloud compute org-security-policies describe` | `--organization=ORGANIZATION` | FLAGS | Organization in which the organization security policy is to be described. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use placeholders for resource IDs, for checking a resource before a change. Organization security policies are scoped by the policy ID or `--organization`, so no `--project` is added. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same ID and organization as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/org-security-policies/describe (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
