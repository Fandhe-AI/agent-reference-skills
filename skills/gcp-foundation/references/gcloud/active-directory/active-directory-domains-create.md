---
source: https://docs.cloud.google.com/sdk/gcloud/reference/active-directory/domains/create
---

# gcloud active-directory domains create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud active-directory domains create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud active-directory domains create - create a Managed Microsoft AD
        domain

SYNOPSIS
    gcloud active-directory domains create DOMAIN --region=[REGION,...]
        --reserved-ip-range=RESERVED_IP_RANGE [--admin-name=ADMIN_NAME]
        [--async] [--authorized-networks=[AUTHORIZED_NETWORKS,...]]
        [--enable-audit-logs] [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Managed Microsoft AD domain with the given name using Google
    Cloud's Managed Service for Microsoft Active Directory.

    This command can fail for the following reasons:
      o An AD domain with the same name already exists.
      o The active account does not have permission to create AD domains.
      o There is an overlap between the provided CIDR range and authorized
        network's CIDR.
      o A valid region was not provided.

EXAMPLES
    The following command creates an AD domain with the name my-domain.com in
    region us-central1, a network peering to NETWORK_ID and consuming the IP
    address range 10.172.0.0/24.

        $ gcloud active-directory domains create my-domain.com \
            --region=us-central1 --reserved-ip-range="10.172.0.0/24" \
            --authorized-networks=projects/PROJECT_ID/global/networks/NETWORK_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Domain resource - Name of the managed Managed Microsoft AD domain you want
     to create. This represents a Cloud resource. (NOTE) Some attributes are
     not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument domain on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DOMAIN
          ID of the domain or fully qualified identifier for the domain.

          To set the domain attribute:
          + provide the argument domain on the command line.

REQUIRED FLAGS
     --region=[REGION,...]
        Google Compute Engine region in which to provision domain controllers.

     --reserved-ip-range=RESERVED_IP_RANGE
        Classless Inter-Domain Routing range of internal addresses that are
        reserved for this domain.

OPTIONAL FLAGS
     --admin-name=ADMIN_NAME
        Name of the administrator that may be used to perform Active Directory
        operations. This is a delegated administrator account provisioned by
        our service. If left unspecified MIAdmin will be used. This is
        different from both the domain administrator and the Directory Services
        Restore Mode (DSRM) administrator.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --authorized-networks=[AUTHORIZED_NETWORKS,...]
        Names of the Google Compute Engine networks to which the domain will be
        connected.

     --enable-audit-logs
        If specified, Active Directory data audit logs are enabled for the
        domain.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the managedidentities/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/managed-microsoft-ad/

NOTES
    These variants are also available:

        $ gcloud alpha active-directory domains create

        $ gcloud beta active-directory domains create
```

### gcloud beta active-directory domains create

```text
NAME
    gcloud beta active-directory domains create - create a Managed Microsoft AD
        domain

SYNOPSIS
    gcloud beta active-directory domains create DOMAIN --region=[REGION,...]
        --reserved-ip-range=RESERVED_IP_RANGE [--admin-name=ADMIN_NAME]
        [--async] [--authorized-networks=[AUTHORIZED_NETWORKS,...]]
        [--enable-audit-logs] [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha active-directory domains create

```text
NAME
    gcloud alpha active-directory domains create - create a Managed Microsoft
        AD domain

SYNOPSIS
    gcloud alpha active-directory domains create DOMAIN --region=[REGION,...]
        --reserved-ip-range=RESERVED_IP_RANGE [--admin-name=ADMIN_NAME]
        [--async] [--authorized-networks=[AUTHORIZED_NETWORKS,...]]
        [--enable-audit-logs] [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud active-directory domains create` | `DOMAIN` | POSITIONAL ARGUMENTS | ID of the domain or fully qualified identifier for the domain. |
| `gcloud active-directory domains create` | `--region=[REGION,...]` | REQUIRED FLAGS | Google Compute Engine region in which to provision domain controllers. |
| `gcloud active-directory domains create` | `--reserved-ip-range=RESERVED_IP_RANGE` | REQUIRED FLAGS | Classless Inter-Domain Routing range of internal addresses that are reserved for this domain. |
| `gcloud active-directory domains create` | `--admin-name=ADMIN_NAME` | OPTIONAL FLAGS | Name of the administrator that may be used to perform Active Directory operations. |
| `gcloud active-directory domains create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud active-directory domains create` | `--authorized-networks=[AUTHORIZED_NETWORKS,...]` | OPTIONAL FLAGS | Names of the Google Compute Engine networks to which the domain will be connected. |
| `gcloud active-directory domains create` | `--enable-audit-logs` | OPTIONAL FLAGS | If specified, Active Directory data audit logs are enabled for the domain. |
| `gcloud active-directory domains create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NETWORK_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/active-directory/domains/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
