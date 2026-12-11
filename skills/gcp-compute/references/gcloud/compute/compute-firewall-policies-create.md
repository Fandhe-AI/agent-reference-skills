---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-policies/create
---

# gcloud compute firewall-policies create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute firewall-policies create

```text
NAME
    gcloud compute firewall-policies create - create a Compute Engine
        organization firewall policy

SYNOPSIS
    gcloud compute firewall-policies create --short-name=SHORT_NAME
        (--folder=FOLDER | --organization=ORGANIZATION)
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute firewall-policies create is used to create organization
    firewall policies. An organization firewall policy is a set of rules that
    controls access to various resources.

EXAMPLES
    To create an organization firewall policy under folder with ID
    ``123456789", run:

        $ gcloud compute firewall-policies create --short-name=my-policy \
            --folder=123456789

REQUIRED FLAGS
     --short-name=SHORT_NAME
        A textual name of the firewall policy. The name must be 1-63 characters
        long, and comply with RFC 1035.

     Exactly one of these must be specified:

       --folder=FOLDER
          Folder in which the organization firewall policy is to be created.

       --organization=ORGANIZATION
          Organization in which the organization firewall policy is to be
          created.

OPTIONAL FLAGS
     --description=DESCRIPTION
        An optional, textual description for the organization security policy.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

IAM PERMISSIONS
    To create rules to a firewall policy, the user must have the following
    permission: compute.firewallPolicies.create.

    To find predefined roles that contain those permissions, see the Compute
    Engine IAM roles (https://cloud.google.com/compute/docs/access/iam).

NOTES
    These variants are also available:

        $ gcloud alpha compute firewall-policies create

        $ gcloud beta compute firewall-policies create
```

### gcloud beta compute firewall-policies create

```text
NAME
    gcloud beta compute firewall-policies create - create a Compute Engine
        organization firewall policy

SYNOPSIS
    gcloud beta compute firewall-policies create --short-name=SHORT_NAME
        (--folder=FOLDER | --organization=ORGANIZATION)
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute firewall-policies create

```text
NAME
    gcloud alpha compute firewall-policies create - create a Compute Engine
        organization firewall policy

SYNOPSIS
    gcloud alpha compute firewall-policies create --short-name=SHORT_NAME
        (--folder=FOLDER | --organization=ORGANIZATION)
        [--description=DESCRIPTION]
        [--security-profile-fallback-action=SECURITY_PROFILE_FALLBACK_ACTION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute firewall-policies create` | `--short-name=SHORT_NAME` | REQUIRED FLAGS | A textual name of the firewall policy. |
| `gcloud compute firewall-policies create` | `--folder=FOLDER` | REQUIRED FLAGS | Folder in which the organization firewall policy is to be created. |
| `gcloud compute firewall-policies create` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization in which the organization firewall policy is to be created. |
| `gcloud compute firewall-policies create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An optional, textual description for the organization security policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-policies/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
