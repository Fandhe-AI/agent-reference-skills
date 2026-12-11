---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workforce-pools/update
---

# gcloud iam workforce-pools update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam workforce-pools update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`WORKFORCE_POOL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam workforce-pools update - update a workforce pool

SYNOPSIS
    gcloud iam workforce-pools update (WORKFORCE_POOL : --location=LOCATION)
        [--async] [--description=DESCRIPTION] [--disable-programmatic-signin]
        [--disabled] [--display-name=DISPLAY_NAME]
        [--session-duration=SESSION_DURATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a workforce pool.

EXAMPLES
    The following command updates a workforce pool with ID WORKFORCE_POOL_ID
    with explicit values for all required and optional parameters:

        $ gcloud iam workforce-pools update WORKFORCE_POOL_ID \
            --location=global --display-name="My Workforce Pool" \
            --description="My workforce pool description." \
            --session-duration="7200s" --disabled \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Workforce pool resource - The workforce pool to update. The arguments in
     this group can be used to specify the attributes of this resource.

     This must be specified.

       WORKFORCE_POOL
          ID of the workforce pool or fully qualified identifier for the
          workforce pool.

          To set the workforce_pool attribute:
          + provide the argument workforce_pool on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the workforce pool.

          To set the location attribute:
          + provide the argument workforce_pool on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        A description for the workforce pool. Cannot exceed 256 characters in
        length.

     --disable-programmatic-signin
        Disables the programmatic sign-in for workforce pool users. Specify
        --no-disable-security-token-exchange to enable programmatic sign-in.
        For more information, refer to Obtain short-lived tokens for workforce
        identity federation at
        https://cloud.google.com/iam/docs/workforce-obtaining-short-lived-credentials

     --disabled
        Disables the workforce pool. You cannot use a disabled workforce pool
        to perform new token exchanges or sign-ins using any provider in the
        workforce pool. Specify --no-disabled to enable a disabled pool.

     --display-name=DISPLAY_NAME
        A display name for the workforce pool. Cannot exceed 32 characters in
        length.

     --session-duration=SESSION_DURATION
        How long the Google Cloud access tokens, console sign-in sessions, and
        gcloud sign-in sessions from this workforce pool are valid. Must be
        greater than 15 minutes (900s) and less than 12 hours (43200s). If not
        configured, minted credentials will have a default duration of one hour
        (3600s).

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

        $ gcloud alpha iam workforce-pools update

        $ gcloud beta iam workforce-pools update
```

### gcloud beta iam workforce-pools update

```text
NAME
    gcloud beta iam workforce-pools update - update a workforce pool

SYNOPSIS
    gcloud beta iam workforce-pools update
        (WORKFORCE_POOL : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--disable-programmatic-signin]
        [--disabled] [--display-name=DISPLAY_NAME]
        [--session-duration=SESSION_DURATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam workforce-pools update

```text
NAME
    gcloud alpha iam workforce-pools update - update a workforce pool

SYNOPSIS
    gcloud alpha iam workforce-pools update
        (WORKFORCE_POOL : --location=LOCATION) [--async]
        [--description=DESCRIPTION] [--disable-programmatic-signin]
        [--disabled] [--display-name=DISPLAY_NAME]
        [--session-duration=SESSION_DURATION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam workforce-pools update` | `WORKFORCE_POOL` | POSITIONAL ARGUMENTS | ID of the workforce pool or fully qualified identifier for the workforce pool. |
| `gcloud iam workforce-pools update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the workforce pool. |
| `gcloud iam workforce-pools update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud iam workforce-pools update` | `--description=DESCRIPTION` | FLAGS | A description for the workforce pool. |
| `gcloud iam workforce-pools update` | `--disable-programmatic-signin` | FLAGS | Disables the programmatic sign-in for workforce pool users. |
| `gcloud iam workforce-pools update` | `--disabled` | FLAGS | Disables the workforce pool. |
| `gcloud iam workforce-pools update` | `--display-name=DISPLAY_NAME` | FLAGS | A display name for the workforce pool. |
| `gcloud iam workforce-pools update` | `--session-duration=SESSION_DURATION` | FLAGS | How long the Google Cloud access tokens, console sign-in sessions, and gcloud sign-in sessions from this workforce pool are valid. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`WORKFORCE_POOL_ID`), also in their descriptions.
- Corrected from the official docs (the help text above is verbatim): the `--disable-programmatic-signin` description says to use `--no-disable-security-token-exchange` to re-enable programmatic sign-in; the negated form of the flag defined in the SYNOPSIS is `--no-disable-programmatic-signin`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workforce-pools/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
