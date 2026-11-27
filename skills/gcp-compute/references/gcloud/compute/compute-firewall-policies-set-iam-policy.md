---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-policies/set-iam-policy
---

# gcloud compute firewall-policies set-iam-policy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute firewall-policies set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute firewall-policies set-iam-policy - set the IAM policy for a
        Compute Engine organization firewall policy

SYNOPSIS
    gcloud compute firewall-policies set-iam-policy FIREWALL_POLICY POLICY_FILE
        [--organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for the given organization firewall policy as defined
    in a JSON or YAML file.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     FIREWALL_POLICY
        Short name or ID of the firewall policy to set IAM policy.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

FLAGS
     --organization=ORGANIZATION
        Organization ID in which the organization firewall policy is to be set.
        Must be set if FIREWALL_POLICY is short name.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute firewall-policies set-iam-policy

        $ gcloud beta compute firewall-policies set-iam-policy
```

### gcloud beta compute firewall-policies set-iam-policy

```text
NAME
    gcloud beta compute firewall-policies set-iam-policy - set the IAM policy
        for a Compute Engine organization firewall policy

SYNOPSIS
    gcloud beta compute firewall-policies set-iam-policy FIREWALL_POLICY
        POLICY_FILE [--organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute firewall-policies set-iam-policy

```text
NAME
    gcloud alpha compute firewall-policies set-iam-policy - set the IAM policy
        for a Compute Engine organization firewall policy

SYNOPSIS
    gcloud alpha compute firewall-policies set-iam-policy FIREWALL_POLICY
        POLICY_FILE [--organization=ORGANIZATION] [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To see the current policy, use the `get-iam-policy` command of the same group where it exists. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`.
- Text taken verbatim (except the examples marked Adapted (see the Removed line above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Removed line above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-policies/set-iam-policy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
