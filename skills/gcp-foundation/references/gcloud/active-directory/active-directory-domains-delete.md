---
source: https://docs.cloud.google.com/sdk/gcloud/reference/active-directory/domains/delete
---

# gcloud active-directory domains delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud active-directory domains delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud active-directory domains delete - delete a managed Microsoft Active
        Directory domain

SYNOPSIS
    gcloud active-directory domains delete DOMAIN [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a managed Microsoft Active Directory (AD) domain with the given
    fully-qualified domain name.

    This command can fail for the following reasons:
      o The AD domain specified does not exist.
      o The active account does not have permission to access the given AD
        domain.

EXAMPLES
    The following command deletes an AD domain with the name my-domain.com.

        $ gcloud active-directory domains delete my-domain.com \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Domain resource - Name of the managed Managed Microsoft AD domain you want
     to delete. This represents a Cloud resource. (NOTE) Some attributes are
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

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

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

        $ gcloud alpha active-directory domains delete

        $ gcloud beta active-directory domains delete
```

### gcloud beta active-directory domains delete

```text
NAME
    gcloud beta active-directory domains delete - delete a managed Microsoft
        Active Directory domain

SYNOPSIS
    gcloud beta active-directory domains delete DOMAIN [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha active-directory domains delete

```text
NAME
    gcloud alpha active-directory domains delete - delete a managed Microsoft
        Active Directory domain

SYNOPSIS
    gcloud alpha active-directory domains delete DOMAIN [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/active-directory/domains/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
