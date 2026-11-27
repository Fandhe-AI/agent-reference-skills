---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/data-fusion/remove-iam-policy-binding
---

# gcloud data-fusion remove-iam-policy-binding

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta data-fusion remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and name the existing resources with placeholders (`INSTANCE_ID`), also in their descriptions; the description of the first example says that it removes the binding (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta data-fusion remove-iam-policy-binding - removes an IAM policy
        binding to a Cloud Data Fusion instance

SYNOPSIS
    gcloud beta data-fusion remove-iam-policy-binding
        (INSTANCE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [--endpoint-mode=ENDPOINT_MODE] [--namespace=NAMESPACE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To remove the roles/datafusion.admin permission of someone@example.com for
    instance INSTANCE_ID in project my-project, location in my-location, run:

        $ gcloud beta data-fusion remove-iam-policy-binding INSTANCE_ID \
            --location=my-location --member=user:someone@example.com \
            --role=roles/datafusion.admin \
            --project=PROJECT_ID

    To run the same command for a specific namespace on the instance, run:

        $ gcloud beta data-fusion remove-iam-policy-binding INSTANCE_ID \
            --location=my-location --member=user:someone@example.com \
            --role=roles/datafusion.admin --namespace=my-namespace \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta data-fusion remove-iam-policy-binding` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud beta data-fusion remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Compute Engine region in which to create the instance. |
| `gcloud beta data-fusion remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud beta data-fusion remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud beta data-fusion remove-iam-policy-binding` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta data-fusion remove-iam-policy-binding` | `--namespace=NAMESPACE` | OPTIONAL FLAGS | CDAP Namespace whose IAM policy we wish to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`INSTANCE_ID`), also in their descriptions.
- Corrected from the official docs: the description of the first `gcloud beta data-fusion remove-iam-policy-binding` example says "To set someone@example.com to have roles/datafusion.admin permission for instance my-instance in project my-project, location in my-location, run:", the description of the `add-iam-policy-binding` example, while the command removes that binding (NAME: "removes an IAM policy binding to a Cloud Data Fusion instance"); this page writes "To remove the roles/datafusion.admin permission of someone@example.com for instance INSTANCE_ID ..." there (Adapted). The namespace example after it is described as "the same command" and is left as it is.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28), except the examples and flag descriptions marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/data-fusion/remove-iam-policy-binding (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
