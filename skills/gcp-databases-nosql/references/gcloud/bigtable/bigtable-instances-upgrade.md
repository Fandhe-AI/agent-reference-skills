---
source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/instances/upgrade
---

# gcloud bigtable instances upgrade

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud bigtable instances upgrade

Adapted (not in the official docs): in this help text, the `upgrade` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable instances upgrade - upgrade an existing instance's type
        from development to production

SYNOPSIS
    gcloud bigtable instances upgrade INSTANCE [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Upgrade an existing instance's type from development to production.

EXAMPLES
    To upgrade a DEVELOPMENT instance to PRODUCTION, run:

        $ gcloud bigtable instances upgrade INSTANCE_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - The instance to upgrade. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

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

NOTES
    These variants are also available:

        $ gcloud alpha bigtable instances upgrade

        $ gcloud beta bigtable instances upgrade
```

### gcloud beta bigtable instances upgrade

```text
NAME
    gcloud beta bigtable instances upgrade - upgrade an existing instance's
        type from development to production

SYNOPSIS
    gcloud beta bigtable instances upgrade INSTANCE [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable instances upgrade

```text
NAME
    gcloud alpha bigtable instances upgrade - upgrade an existing instance's
        type from development to production

SYNOPSIS
    gcloud alpha bigtable instances upgrade INSTANCE [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `upgrade` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/instances/upgrade (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
