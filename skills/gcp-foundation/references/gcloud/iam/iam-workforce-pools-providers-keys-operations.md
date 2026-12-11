---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workforce-pools/providers/keys/operations
---

# gcloud iam workforce-pools providers keys operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam workforce-pools providers keys operations describe

```text
NAME
    gcloud iam workforce-pools providers keys operations describe - describe a
        workforce pool provider key operation

SYNOPSIS
    gcloud iam workforce-pools providers keys operations describe
        (OPERATION : --key=KEY --location=LOCATION
          --provider=PROVIDER --workforce-pool=WORKFORCE_POOL)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a workforce pool provider key operation.

EXAMPLES
    To describe the long-running workforce pool provider key operation with the
    ID my-operation, run:

        $ gcloud iam workforce-pools providers keys operations describe \
            my-operation --workforce-pool="my-workforce-pool" \
            --provider="my-provider" --key="my-key" --location="global"

POSITIONAL ARGUMENTS
     Workforce pool provider key operation resource - The workforce pool
     provider key long-running operation to describe. The arguments in this
     group can be used to specify the attributes of this resource.

     This must be specified.

       OPERATION
          ID of the workforce pool provider key operation or fully qualified
          identifier for the workforce pool provider key operation.

          To set the operation attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --key=KEY
          The ID for the key, which becomes the final component of the resource
          name. This value must be 4-32 characters, and may contain the
          characters [a-z0-9-]. The prefix gcp- is reserved for use by Google,
          and may not be specified.

          To set the key attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --key on the command line.

       --location=LOCATION
          The location for the workforce pool.

          To set the location attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --provider=PROVIDER
          The ID to use for the workforce pool provider, which becomes the
          final component of the resource name. This value must be unique
          within the workforce pool, 4-32 characters in length, and may contain
          the characters [a-z0-9-]. The prefix gcp- is reserved for use by
          Google, and may not be specified.

          To set the provider attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --provider on the command line.

       --workforce-pool=WORKFORCE_POOL
          The ID to use for the workforce pool, which becomes the final
          component of the resource name. This value must be a globally unique
          string of 6 to 63 lowercase letters, digits, or hyphens. It must
          start with a letter, and cannot have a trailing hyphen. The prefix
          gcp- is reserved for use by Google, and may not be specified.

          To set the workforce-pool attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --workforce-pool on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    These variants are also available:

        $ gcloud alpha iam workforce-pools providers keys operations describe

        $ gcloud beta iam workforce-pools providers keys operations describe
```

### gcloud beta iam workforce-pools providers keys operations describe

```text
NAME
    gcloud beta iam workforce-pools providers keys operations describe -
        describe a workforce pool provider key operation

SYNOPSIS
    gcloud beta iam workforce-pools providers keys operations describe
        (OPERATION : --key=KEY --location=LOCATION
          --provider=PROVIDER --workforce-pool=WORKFORCE_POOL)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam workforce-pools providers keys operations describe

```text
NAME
    gcloud alpha iam workforce-pools providers keys operations describe -
        describe a workforce pool provider key operation

SYNOPSIS
    gcloud alpha iam workforce-pools providers keys operations describe
        (OPERATION : --key=KEY --location=LOCATION
          --provider=PROVIDER --workforce-pool=WORKFORCE_POOL)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam workforce-pools providers keys operations describe` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the workforce pool provider key operation or fully qualified identifier for the workforce pool provider key operation. |
| `gcloud iam workforce-pools providers keys operations describe` | `--key=KEY` | POSITIONAL ARGUMENTS | The ID for the key, which becomes the final component of the resource name. |
| `gcloud iam workforce-pools providers keys operations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the workforce pool. |
| `gcloud iam workforce-pools providers keys operations describe` | `--provider=PROVIDER` | POSITIONAL ARGUMENTS | The ID to use for the workforce pool provider, which becomes the final component of the resource name. |
| `gcloud iam workforce-pools providers keys operations describe` | `--workforce-pool=WORKFORCE_POOL` | POSITIONAL ARGUMENTS | The ID to use for the workforce pool, which becomes the final component of the resource name. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workforce-pools/providers/keys/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
