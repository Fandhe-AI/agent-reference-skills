---
source: https://docs.cloud.google.com/sdk/gcloud/reference/builds/triggers/import
---

# gcloud builds triggers import

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud builds triggers import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds triggers import - import a build trigger

SYNOPSIS
    gcloud builds triggers import --source=PATH [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    To import a trigger from a file: $ cat > trigger.yaml <<EOF name:
    my-trigger github: owner: GoogleCloudPlatform name: cloud-builders push:
    branch: . EOF

EXAMPLES
    To import a build trigger from a file called trigger.yaml, run:

        $ gcloud builds triggers import --source=trigger.yaml \
            --project=PROJECT_ID

REQUIRED FLAGS
     --source=PATH
        File path where trigger should be imported from.

OPTIONAL FLAGS
     --region=REGION
        The region of the Cloud Build Service to use. Must be set to a
        supported region name (e.g. us-central1). If unset, builds/region,
        which is the default region to use when working with Cloud Build
        resources, is used. If builds/region is unset, region is set to global.
        Note: Region must be specified in 2nd gen repo; global is not
        supported.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds triggers import

        $ gcloud beta builds triggers import
```

### gcloud beta builds triggers import

```text
NAME
    gcloud beta builds triggers import - import a build trigger

SYNOPSIS
    gcloud beta builds triggers import --source=PATH [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds triggers import

```text
NAME
    gcloud alpha builds triggers import - import a build trigger

SYNOPSIS
    gcloud alpha builds triggers import --source=PATH [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `import` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/builds/triggers/import (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
