---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workforce-pools/create
---

# gcloud iam workforce-pools create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam workforce-pools create

Adapted (not in the official docs): in this help text, the `create` example adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam workforce-pools create - create a new workforce pool under an
        organization

SYNOPSIS
    gcloud iam workforce-pools create (WORKFORCE_POOL : --location=LOCATION)
        --organization=ORGANIZATION [--allowed-services=[domain=DOMAIN]]
        [--async] [--description=DESCRIPTION] [--disable-programmatic-signin]
        [--disabled] [--display-name=DISPLAY_NAME]
        [--session-duration=SESSION_DURATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a workforce pool under an organization given a valid organization
    ID.

EXAMPLES
    The following command creates a workforce pool with ID my-workforce-pool in
    the organization 12345:

        $ gcloud iam workforce-pools create my-workforce-pool \
            --organization=12345 \
            --location=LOCATION

    The following command creates a workforce pool with ID my-workforce-pool
    with explicit values for all required and optional parameters:

        $ gcloud iam workforce-pools create my-workforce-pool \
            --organization=12345 --location=global \
            --display-name="My Workforce Pool" \
            --description="My workforce pool
        description." --session-duration="7200s" --disabled

POSITIONAL ARGUMENTS
     Workforce pool resource - The workforce pool to create. The arguments in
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

REQUIRED FLAGS
     --organization=ORGANIZATION
        The parent organization of the workforce pool to create.

OPTIONAL FLAGS
     --allowed-services=[domain=DOMAIN]
        Services allowed for web sign-in with the workforce pool. The flag
        accepts multiple values with the key as domain and value as the domain
        of the service allowed for web sign-in. If not set, by default all the
        services are allowed.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        A description for the workforce pool. Cannot exceed 256 characters in
        length.

     --disable-programmatic-signin
        Disable programmatic sign-in for workforce pool users.

     --disabled
        Whether or not the workforce pool is disabled.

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

NOTES
    These variants are also available:

        $ gcloud alpha iam workforce-pools create

        $ gcloud beta iam workforce-pools create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined.

```bash
gcloud iam workforce-pools create my-workforce-pool \
    --organization=12345 \
    --location=global \
    --display-name="My Workforce Pool" \
    --description="My workforce pool description." \
    --session-duration="7200s" \
    --disabled
```

### gcloud beta iam workforce-pools create

```text
NAME
    gcloud beta iam workforce-pools create - create a new workforce pool under
        an organization

SYNOPSIS
    gcloud beta iam workforce-pools create
        (WORKFORCE_POOL : --location=LOCATION) --organization=ORGANIZATION
        [--allowed-services=[domain=DOMAIN]] [--async]
        [--description=DESCRIPTION] [--disable-programmatic-signin]
        [--disabled] [--display-name=DISPLAY_NAME]
        [--session-duration=SESSION_DURATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam workforce-pools create

```text
NAME
    gcloud alpha iam workforce-pools create - create a new workforce pool under
        an organization

SYNOPSIS
    gcloud alpha iam workforce-pools create
        (WORKFORCE_POOL : --location=LOCATION) --organization=ORGANIZATION
        [--allowed-services=[domain=DOMAIN]] [--async]
        [--description=DESCRIPTION] [--disable-programmatic-signin]
        [--disabled] [--display-name=DISPLAY_NAME]
        [--session-duration=SESSION_DURATION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam workforce-pools create` | `WORKFORCE_POOL` | POSITIONAL ARGUMENTS | ID of the workforce pool or fully qualified identifier for the workforce pool. |
| `gcloud iam workforce-pools create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the workforce pool. |
| `gcloud iam workforce-pools create` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The parent organization of the workforce pool to create. |
| `gcloud iam workforce-pools create` | `--allowed-services=[domain=DOMAIN]` | OPTIONAL FLAGS | Services allowed for web sign-in with the workforce pool. |
| `gcloud iam workforce-pools create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud iam workforce-pools create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A description for the workforce pool. |
| `gcloud iam workforce-pools create` | `--disable-programmatic-signin` | OPTIONAL FLAGS | Disable programmatic sign-in for workforce pool users. |
| `gcloud iam workforce-pools create` | `--disabled` | OPTIONAL FLAGS | Whether or not the workforce pool is disabled. |
| `gcloud iam workforce-pools create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | A display name for the workforce pool. |
| `gcloud iam workforce-pools create` | `--session-duration=SESSION_DURATION` | OPTIONAL FLAGS | How long the Google Cloud access tokens, console sign-in sessions, and gcloud sign-in sessions from this workforce pool are valid. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workforce-pools/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
