---
source: https://docs.cloud.google.com/sdk/gcloud/reference/policy-troubleshoot/iam
---

# gcloud policy-troubleshoot iam

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud policy-troubleshoot iam

Adapted (not in the official docs): in this help text, the `iam` example names the target project with the `PROJECT_ID` placeholder; the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud policy-troubleshoot iam - troubleshoot the IAM Policy

SYNOPSIS
    gcloud policy-troubleshoot iam RESOURCE --permission=PERMISSION
        --principal-email=PRINCIPAL_EMAIL [--destination-ip=DESTINATION_IP]
        [--destination-port=DESTINATION_PORT] [--request-time=REQUEST_TIME]
        [--resource-name=RESOURCE_NAME] [--resource-service=RESOURCE_SERVICE]
        [--resource-type=RESOURCE_TYPE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Performs a check on whether a principal is granted a permission on a
    resource and how that access is determined according to the resource's
    effective IAM policy interpretation.

EXAMPLES
    To troubleshoot a permission of a principal on a resource, run:

        $ gcloud policy-troubleshoot iam \
            //cloudresourcemanager.googleapis.com/projects/project-id \
            --principal-email=my-iam-account@example.com \
            --permission=resourcemanager.projects.get \
            --project=PROJECT_ID

    See https://cloud.google.com/iam/help/allow-policies/overview for more
    information about IAM policies.

POSITIONAL ARGUMENTS
     RESOURCE
        Full resource name that access is checked against. See:
        https://cloud.google.com/iam/docs/resource-names.

REQUIRED FLAGS
     --permission=PERMISSION
        Cloud IAM permission to check, e.g. "resourcemanager.projects.get".

     --principal-email=PRINCIPAL_EMAIL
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
        example,2021-01-01T00:00:00Z. See: https://tools.ietf.org/html/rfc3339

     --resource-name=RESOURCE_NAME
        The resource name value to use when checking conditional bindings. See:
        https://cloud.google.com/iam/docs/conditions-resource-attributes#resource-name.

     --resource-service=RESOURCE_SERVICE
        The resource service value to use when checking conditional bindings.
        See:
        https://cloud.google.com/iam/docs/conditions-resource-attributes#resource-service

     --resource-type=RESOURCE_TYPE
        The resource type value to use when checking conditional bindings. See:
        https://cloud.google.com/iam/docs/conditions-resource-attributes#resource-type

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the policytroubleshooter/v2alpha1 API. The full
    documentation for this API can be found at: https://cloud.google.com/iam/

NOTES
    These variants are also available:

        $ gcloud alpha policy-troubleshoot iam

        $ gcloud beta policy-troubleshoot iam
```

### gcloud beta policy-troubleshoot iam

```text
NAME
    gcloud beta policy-troubleshoot iam - troubleshoot the IAM Policy

SYNOPSIS
    gcloud beta policy-troubleshoot iam RESOURCE --permission=PERMISSION
        --principal-email=PRINCIPAL_EMAIL [--destination-ip=DESTINATION_IP]
        [--destination-port=DESTINATION_PORT] [--request-time=REQUEST_TIME]
        [--resource-name=RESOURCE_NAME] [--resource-service=RESOURCE_SERVICE]
        [--resource-type=RESOURCE_TYPE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha policy-troubleshoot iam

```text
NAME
    gcloud alpha policy-troubleshoot iam - troubleshoot the IAM Policy

SYNOPSIS
    gcloud alpha policy-troubleshoot iam RESOURCE --permission=PERMISSION
        --principal-email=PRINCIPAL_EMAIL [--destination-ip=DESTINATION_IP]
        [--destination-port=DESTINATION_PORT] [--request-time=REQUEST_TIME]
        [--resource-name=RESOURCE_NAME] [--resource-service=RESOURCE_SERVICE]
        [--resource-type=RESOURCE_TYPE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud policy-troubleshoot iam` | `RESOURCE` | POSITIONAL ARGUMENTS | Full resource name that access is checked against. |
| `gcloud policy-troubleshoot iam` | `--permission=PERMISSION` | REQUIRED FLAGS | Cloud IAM permission to check, e.g. "resourcemanager.projects.get". |
| `gcloud policy-troubleshoot iam` | `--principal-email=PRINCIPAL_EMAIL` | REQUIRED FLAGS | Email address that identifies the principal to check. |
| `gcloud policy-troubleshoot iam` | `--destination-ip=DESTINATION_IP` | OPTIONAL FLAGS | The request destination IP address to use when checking conditional bindings. |
| `gcloud policy-troubleshoot iam` | `--destination-port=DESTINATION_PORT` | OPTIONAL FLAGS | The request destination port to use when checking conditional bindings. |
| `gcloud policy-troubleshoot iam` | `--request-time=REQUEST_TIME` | OPTIONAL FLAGS | The request timestamp to use when checking conditional bindings. |
| `gcloud policy-troubleshoot iam` | `--resource-name=RESOURCE_NAME` | OPTIONAL FLAGS | The resource name value to use when checking conditional bindings. |
| `gcloud policy-troubleshoot iam` | `--resource-service=RESOURCE_SERVICE` | OPTIONAL FLAGS | The resource service value to use when checking conditional bindings. |
| `gcloud policy-troubleshoot iam` | `--resource-type=RESOURCE_TYPE` | OPTIONAL FLAGS | The resource type value to use when checking conditional bindings. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `iam` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `my-iam-account@somedomain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `my-iam-account@example.com` for `my-iam-account@somedomain.com`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/policy-troubleshoot/iam (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
