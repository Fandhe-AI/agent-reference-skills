---
source: https://docs.cloud.google.com/sdk/gcloud/reference/domains/registrations/authorization-code
---

# gcloud domains registrations authorization-code

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud domains registrations authorization-code get

Adapted (not in the official docs): in this help text, the `get` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud domains registrations authorization-code get - get authorization
        code of a specific Cloud Domains registration

SYNOPSIS
    gcloud domains registrations authorization-code get REGISTRATION
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get authorization code of a specific registration.

    You can call this API only after 60 days have elapsed since initial
    registration.

EXAMPLES
    To get authorization code of example.com, run:

        $ gcloud domains registrations authorization-code get example.com \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Registration resource - The domain registration to get authorization code
     for. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument registration on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument registration on the command line with a fully
        specified name;
      * location is always global.

     This must be specified.

       REGISTRATION
          ID of the registration or fully qualified identifier for the
          registration.

          To set the registration attribute:
          + provide the argument registration on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha domains registrations authorization-code get

        $ gcloud beta domains registrations authorization-code get
```

### gcloud domains registrations authorization-code reset

Adapted (not in the official docs): in this help text, the `reset` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud domains registrations authorization-code reset - resets
        authorization code of a specific Cloud Domains registration

SYNOPSIS
    gcloud domains registrations authorization-code reset REGISTRATION
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Resets authorization code of a specific registration.

    You can call this API only after 60 days have elapsed since initial
    registration.

EXAMPLES
    To reset authorization code of example.com, run:

        $ gcloud domains registrations authorization-code reset example.com \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Registration resource - The domain registration to reset authorization
     code for. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument registration on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument registration on the command line with a fully
        specified name;
      * location is always global.

     This must be specified.

       REGISTRATION
          ID of the registration or fully qualified identifier for the
          registration.

          To set the registration attribute:
          + provide the argument registration on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha domains registrations authorization-code reset

        $ gcloud beta domains registrations authorization-code reset
```

### gcloud beta domains registrations authorization-code get

```text
NAME
    gcloud beta domains registrations authorization-code get - get
        authorization code of a specific Cloud Domains registration

SYNOPSIS
    gcloud beta domains registrations authorization-code get REGISTRATION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta domains registrations authorization-code reset

```text
NAME
    gcloud beta domains registrations authorization-code reset - resets
        authorization code of a specific Cloud Domains registration

SYNOPSIS
    gcloud beta domains registrations authorization-code reset REGISTRATION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha domains registrations authorization-code get

```text
NAME
    gcloud alpha domains registrations authorization-code get - get
        authorization code of a specific Cloud Domains registration

SYNOPSIS
    gcloud alpha domains registrations authorization-code get REGISTRATION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha domains registrations authorization-code reset

```text
NAME
    gcloud alpha domains registrations authorization-code reset - resets
        authorization code of a specific Cloud Domains registration

SYNOPSIS
    gcloud alpha domains registrations authorization-code reset REGISTRATION
        [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `get` / `reset` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/domains/registrations/authorization-code (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
