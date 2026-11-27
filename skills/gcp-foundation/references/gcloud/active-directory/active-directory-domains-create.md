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

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NETWORK_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/active-directory/domains/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
