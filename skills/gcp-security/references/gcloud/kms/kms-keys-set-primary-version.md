---
source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/keys/set-primary-version
---

# gcloud kms keys set-primary-version

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud kms keys set-primary-version

Adapted (not in the official docs): in this help text, the `set-primary-version` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms keys set-primary-version - set the primary version of a key

SYNOPSIS
    gcloud kms keys set-primary-version
        (KEY : --keyring=KEYRING --location=LOCATION) --version=VERSION
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the specified version as the primary version of the given key. The
    version is specified by its version number assigned on creation.

EXAMPLES
    The following command sets version 9 as the primary version of the key
    samwise within keyring fellowship and location global:

        $ gcloud kms keys set-primary-version samwise --version=9 \
            --keyring=fellowship --location=global \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Key resource - The KMS key resource. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument key on the command line with a fully specified
        name;
      * set the property core/project.

     This must be specified.

       KEY
          ID of the key or fully qualified identifier for the key.

          To set the key attribute:
          + provide the argument key on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --keyring=KEYRING
          The KMS keyring of the key.

          To set the keyring attribute:
          + provide the argument key on the command line with a fully
            specified name;
          + provide the argument --keyring on the command line.

       --location=LOCATION
          The Google Cloud location for the key.

          To set the location attribute:
          + provide the argument key on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --version=VERSION
        Version to make primary.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms keys set-primary-version

        $ gcloud beta kms keys set-primary-version
```

### gcloud beta kms keys set-primary-version

```text
NAME
    gcloud beta kms keys set-primary-version - set the primary version of a key

SYNOPSIS
    gcloud beta kms keys set-primary-version
        (KEY : --keyring=KEYRING --location=LOCATION) --version=VERSION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms keys set-primary-version

```text
NAME
    gcloud alpha kms keys set-primary-version - set the primary version of a
        key

SYNOPSIS
    gcloud alpha kms keys set-primary-version
        (KEY : --keyring=KEYRING --location=LOCATION) --version=VERSION
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud kms keys set-primary-version` | `KEY` | POSITIONAL ARGUMENTS | ID of the key or fully qualified identifier for the key. |
| `gcloud kms keys set-primary-version` | `--keyring=KEYRING` | POSITIONAL ARGUMENTS | The KMS keyring of the key. |
| `gcloud kms keys set-primary-version` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Google Cloud location for the key. |
| `gcloud kms keys set-primary-version` | `--version=VERSION` | REQUIRED FLAGS | Version to make primary. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `set-primary-version` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/keys/set-primary-version (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
