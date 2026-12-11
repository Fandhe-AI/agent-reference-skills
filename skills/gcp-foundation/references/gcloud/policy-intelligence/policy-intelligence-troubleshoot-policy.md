---
source: https://docs.cloud.google.com/sdk/gcloud/reference/policy-intelligence/troubleshoot-policy
---

# gcloud policy-intelligence troubleshoot-policy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud policy-intelligence troubleshoot-policy iam

Adapted (not in the official docs): in this help text, the `iam` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`IMAGE_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud policy-intelligence troubleshoot-policy iam - troubleshoot IAM allow
        and deny policies

SYNOPSIS
    gcloud policy-intelligence troubleshoot-policy iam RESOURCE
        --permission=PERMISSION --principal-email=EMAIL
        [--destination-ip=DESTINATION_IP] [--destination-port=DESTINATION_PORT]
        [--request-time=REQUEST_TIME] [--resource-name=RESOURCE_NAME]
        [--resource-service=RESOURCE_SERVICE] [--resource-type=RESOURCE_TYPE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Uses a resource's effective IAM allow policy and IAM deny policy to check
    whether a principal has a specific permission on the resource.

EXAMPLES
    The following command checks whether the principal my-user@example.com has
    the permission resourcemanager.projects.get on the project PROJECT_ID:

        $ gcloud policy-intelligence troubleshoot-policy iam \
            //cloudresourcemanager.googleapis.com/projects/PROJECT_ID \
            --principal-email=my-user@example.com \
            --permission=resourcemanager.projects.get \
            --project=PROJECT_ID

    The following command checks whether the principal my-user@example.com has
    the compute.images.get permission on the project PROJECT_ID. The command
    also provides additional context that lets Troubleshooter evaluate
    conditional role bindings:

        $ gcloud policy-intelligence troubleshoot-policy iam \
            //cloudresourcemanager.googleapis.com/projects/PROJECT_ID \
            --principal-email=my-user@example.com \
            --permission=compute.images.get \
            --resource-name=//compute.googleapis.com/projects/PROJECT_ID/zones/images/IMAGE_ID'
         --resource-service='compute.googleapis.com'         \
            --resource-type='compute.googleapis.com/Image'         \
            --destination-ip='192.2.2.2'--destination-port=8080 \
            --request-time='2023-01-01T00:00:00Z'

POSITIONAL ARGUMENTS
     RESOURCE
        Full resource name that access is checked against. For a list of full
        resource name formats, see:
        https://cloud.google.com/iam/docs/resource-names.

REQUIRED FLAGS
     --permission=PERMISSION
        IAM permission to check. The permssion can be in the v1 or v2 format.
        For example, resourcemanager.projects.get or
        cloudresourcemanager.googleapis.com/projects.get. For a list of
        permissions, see
        https://cloud.google.com/iam/docs/permissions-reference and
        https://cloud.google.com/iam/docs/deny-permissions-support

     --principal-email=EMAIL
        Email address that identifies the principal to check. Only Google
        Accounts and service accounts are supported.

OPTIONAL FLAGS
     --destination-ip=DESTINATION_IP
        The request destination IP address to use when checking conditional
        bindings. For example, 198.1.1.1.

     --destination-port=DESTINATION_PORT
        The request destination port to use when checking conditional bindings.
        For example, 8080.

     --request-time=REQUEST_TIME
        The request timestamp to use when checking conditional bindings. This
        string must adhere to UTC format (RFC 3339). For
        example,2021-01-01T00:00:00Z. For more information, see:
        https://tools.ietf.org/html/rfc3339

     --resource-name=RESOURCE_NAME
        The resource name value to use when checking conditional bindings. For
        accepted values, see:
        https://cloud.google.com/iam/docs/conditions-resource-attributes#resource-name.

     --resource-service=RESOURCE_SERVICE
        The resource service value to use when checking conditional bindings.
        For accepted values, see:
        https://cloud.google.com/iam/docs/conditions-resource-attributes#resource-service

     --resource-type=RESOURCE_TYPE
        The resource type value to use when checking conditional bindings. For
        accepted values, see:
        https://cloud.google.com/iam/docs/conditions-resource-attributes#resource-type

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud policy-intelligence troubleshoot-policy iam //cloudresourcemanager.googleapis.com/projects/PROJECT_ID \
    --principal-email=my-user@example.com \
    --permission=compute.images.get \
    --resource-name=//compute.googleapis.com/projects/PROJECT_ID/zones/images/IMAGE_ID \
    --resource-service='compute.googleapis.com' \
    --resource-type='compute.googleapis.com/Image' \
    --destination-ip='192.2.2.2' \
    --destination-port=8080 \
    --request-time='2023-01-01T00:00:00Z' \
    --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud policy-intelligence troubleshoot-policy iam` | `RESOURCE` | POSITIONAL ARGUMENTS | Full resource name that access is checked against. |
| `gcloud policy-intelligence troubleshoot-policy iam` | `--permission=PERMISSION` | REQUIRED FLAGS | IAM permission to check. |
| `gcloud policy-intelligence troubleshoot-policy iam` | `--principal-email=EMAIL` | REQUIRED FLAGS | Email address that identifies the principal to check. |
| `gcloud policy-intelligence troubleshoot-policy iam` | `--destination-ip=DESTINATION_IP` | OPTIONAL FLAGS | The request destination IP address to use when checking conditional bindings. |
| `gcloud policy-intelligence troubleshoot-policy iam` | `--destination-port=DESTINATION_PORT` | OPTIONAL FLAGS | The request destination port to use when checking conditional bindings. |
| `gcloud policy-intelligence troubleshoot-policy iam` | `--request-time=REQUEST_TIME` | OPTIONAL FLAGS | The request timestamp to use when checking conditional bindings. |
| `gcloud policy-intelligence troubleshoot-policy iam` | `--resource-name=RESOURCE_NAME` | OPTIONAL FLAGS | The resource name value to use when checking conditional bindings. |
| `gcloud policy-intelligence troubleshoot-policy iam` | `--resource-service=RESOURCE_SERVICE` | OPTIONAL FLAGS | The resource service value to use when checking conditional bindings. |
| `gcloud policy-intelligence troubleshoot-policy iam` | `--resource-type=RESOURCE_TYPE` | OPTIONAL FLAGS | The resource type value to use when checking conditional bindings. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `iam` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`IMAGE_ID`, `PROJECT_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example has an unmatched `'` after `my-image` and no space before `--destination-port`; the runnable form replaces the quote with a line continuation and adds the space.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/policy-intelligence/troubleshoot-policy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
