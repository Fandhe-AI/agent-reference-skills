---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/backend-buckets/set-iam-policy
---

# gcloud compute backend-buckets set-iam-policy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute backend-buckets set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` examples are removed because they replace the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute backend-buckets set-iam-policy - set the IAM policy binding
        for a Compute Engine backend bucket

SYNOPSIS
    gcloud compute backend-buckets set-iam-policy BACKEND_BUCKET POLICY_FILE
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for the given backend bucket as defined in a JSON or
    YAML file.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     BACKEND_BUCKET
        ID of the backend bucket or fully qualified identifier for the backend
        bucket.

            To set the backend_bucket attribute:
            + provide the argument backend_bucket on the command line.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

FLAGS
     At most one of these can be specified:

       --global
          If set, the backend bucket is global.

       --region=REGION
          Region of the backend bucket to setIamPolicy. Overrides the default
          compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute API. The full documentation for this API can
    be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute backend-buckets set-iam-policy

        $ gcloud beta compute backend-buckets set-iam-policy
```

Adapted (not in the official docs): read-only examples in place of the removed `set-iam-policy` examples; they show the current IAM policy of the same resource and change nothing (see Notes).

```bash
gcloud compute backend-buckets get-iam-policy BACKEND_BUCKET_ID \
    --region=REGION \
    --project=PROJECT_ID

gcloud compute backend-buckets get-iam-policy BACKEND_BUCKET_ID \
    --global \
    --project=PROJECT_ID

gcloud compute backend-buckets get-iam-policy BACKEND_BUCKET_ID \
    --project=PROJECT_ID
```

### gcloud beta compute backend-buckets set-iam-policy

```text
NAME
    gcloud beta compute backend-buckets set-iam-policy - set the IAM policy
        binding for a Compute Engine backend bucket

SYNOPSIS
    gcloud beta compute backend-buckets set-iam-policy BACKEND_BUCKET
        POLICY_FILE [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute backend-buckets set-iam-policy

```text
NAME
    gcloud alpha compute backend-buckets set-iam-policy - set the IAM policy
        binding for a Compute Engine backend bucket

SYNOPSIS
    gcloud alpha compute backend-buckets set-iam-policy BACKEND_BUCKET
        POLICY_FILE [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute backend-buckets set-iam-policy` | `BACKEND_BUCKET` | POSITIONAL ARGUMENTS | ID of the backend bucket or fully qualified identifier for the backend bucket. |
| `gcloud compute backend-buckets set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud compute backend-buckets set-iam-policy` | `--global` | FLAGS | If set, the backend bucket is global. |
| `gcloud compute backend-buckets set-iam-policy` | `--region=REGION` | FLAGS | Region of the backend bucket to setIamPolicy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/backend-buckets/set-iam-policy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
