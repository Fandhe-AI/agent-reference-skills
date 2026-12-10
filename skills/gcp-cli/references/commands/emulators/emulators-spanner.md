---
source: https://docs.cloud.google.com/sdk/gcloud/reference/emulators/spanner
---

# gcloud emulators spanner

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud emulators spanner env-init

Adapted (not in the official docs): in this help text, the `env-init` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud emulators spanner env-init - print the commands required to export
        Spanner emulator's env variables

SYNOPSIS
    gcloud emulators spanner env-init [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Print the commands required to export Spanner emulator's env variables.

EXAMPLES
    To print the env variables exports for a Spanner emulator, run:

        $ gcloud emulators spanner env-init \
            --project=PROJECT_ID

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha emulators spanner env-init

        $ gcloud beta emulators spanner env-init
```

### gcloud emulators spanner notices

Adapted (not in the official docs): in this help text, the `notices` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud emulators spanner notices - print third-party notices for the local
        Cloud Spanner emulator

SYNOPSIS
    gcloud emulators spanner notices [--use-docker] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Print third-party notices for the local Cloud Spanner emulator.

EXAMPLES
    To print third-party notices for the local Cloud Spanner emulator, run:

        $ gcloud emulators spanner notices \
            --project=PROJECT_ID

FLAGS
     --use-docker
        Use the Cloud Spanner emulator docker image even if the platform has a
        native binary available in the gcloud CLI. Currently we only provide a
        native binary for Linux. For other systems, you must install Docker for
        your platform before starting the emulator.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha emulators spanner notices

        $ gcloud beta emulators spanner notices
```

### gcloud emulators spanner start

Adapted (not in the official docs): in this help text, the `start` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud emulators spanner start - start a local Cloud Spanner emulator

SYNOPSIS
    gcloud emulators spanner start
        [--enable-fault-injection=ENABLE_FAULT_INJECTION]
        [--host-port=HOST_PORT]
        [--remote-functions-host-port=REMOTE_FUNCTIONS_HOST_PORT]
        [--rest-port=REST_PORT] [--use-docker=USE_DOCKER]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command starts a local Cloud Spanner emulator.

EXAMPLES
    To start a local Cloud Spanner emulator, run:

        $ gcloud emulators spanner start \
            --project=PROJECT_ID

FLAGS
     --enable-fault-injection=ENABLE_FAULT_INJECTION
        If true, the emulator will randomly inject faults into transactions.
        This facilitates application abort-retry testing.

     --host-port=HOST_PORT
        The host:port to which the emulator should be bound. The default value
        is localhost:9010. Note that this port serves gRPC requests. To
        override the default port serving REST requests, use --rest-port. If
        using Docker to run the emulator, the host must be specified as an
        ipaddress.

     --remote-functions-host-port=REMOTE_FUNCTIONS_HOST_PORT
        The host:port address of the Functions Framework instance hosting
        remote functions. Only localhost addresses are supported.

     --rest-port=REST_PORT
        The port at which REST requests are served. gcloud uses REST to
        communicate with the emulator. The default value is 9020.

     --use-docker=USE_DOCKER
        Use the Cloud Spanner emulator docker image even if the platform has a
        native binary available in the gcloud CLI. Currently we only provide a
        native binary for Linux. For other systems, you must install Docker for
        your platform before starting the emulator.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha emulators spanner start

        $ gcloud beta emulators spanner start
```

### gcloud beta emulators spanner env-init

```text
NAME
    gcloud beta emulators spanner env-init - print the commands required to
        export Spanner emulator's env variables

SYNOPSIS
    gcloud beta emulators spanner env-init [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta emulators spanner notices

```text
NAME
    gcloud beta emulators spanner notices - print third-party notices for the
        local Cloud Spanner emulator

SYNOPSIS
    gcloud beta emulators spanner notices [--use-docker] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta emulators spanner start

```text
NAME
    gcloud beta emulators spanner start - start a local Cloud Spanner emulator

SYNOPSIS
    gcloud beta emulators spanner start
        [--enable-fault-injection=ENABLE_FAULT_INJECTION]
        [--host-port=HOST_PORT]
        [--remote-functions-host-port=REMOTE_FUNCTIONS_HOST_PORT]
        [--rest-port=REST_PORT] [--use-docker=USE_DOCKER]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha emulators spanner env-init

```text
NAME
    gcloud alpha emulators spanner env-init - print the commands required to
        export Spanner emulator's env variables

SYNOPSIS
    gcloud alpha emulators spanner env-init [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha emulators spanner notices

```text
NAME
    gcloud alpha emulators spanner notices - print third-party notices for the
        local Cloud Spanner emulator

SYNOPSIS
    gcloud alpha emulators spanner notices [--use-docker]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha emulators spanner start

```text
NAME
    gcloud alpha emulators spanner start - start a local Cloud Spanner emulator

SYNOPSIS
    gcloud alpha emulators spanner start
        [--enable-fault-injection=ENABLE_FAULT_INJECTION]
        [--host-port=HOST_PORT]
        [--remote-functions-host-port=REMOTE_FUNCTIONS_HOST_PORT]
        [--rest-port=REST_PORT] [--use-docker=USE_DOCKER]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud emulators spanner notices` | `--use-docker` | FLAGS | Use the Cloud Spanner emulator docker image even if the platform has a native binary available in the gcloud CLI. |
| `gcloud emulators spanner start` | `--enable-fault-injection=ENABLE_FAULT_INJECTION` | FLAGS | If true, the emulator will randomly inject faults into transactions. |
| `gcloud emulators spanner start` | `--host-port=HOST_PORT` | FLAGS | The host:port to which the emulator should be bound. |
| `gcloud emulators spanner start` | `--remote-functions-host-port=REMOTE_FUNCTIONS_HOST_PORT` | FLAGS | The host:port address of the Functions Framework instance hosting remote functions. |
| `gcloud emulators spanner start` | `--rest-port=REST_PORT` | FLAGS | The port at which REST requests are served. gcloud uses REST to communicate with the emulator. |
| `gcloud emulators spanner start` | `--use-docker=USE_DOCKER` | FLAGS | Use the Cloud Spanner emulator docker image even if the platform has a native binary available in the gcloud CLI. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `env-init` / `notices` / `start` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/emulators/spanner (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
