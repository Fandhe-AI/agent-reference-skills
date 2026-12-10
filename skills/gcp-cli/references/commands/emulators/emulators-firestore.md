---
source: https://docs.cloud.google.com/sdk/gcloud/reference/emulators/firestore
---

# gcloud emulators firestore

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud emulators firestore start

Adapted (not in the official docs): in this help text, the `start` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`EDITION`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud emulators firestore start - start a local Firestore emulator

SYNOPSIS
    gcloud emulators firestore start [--database-mode=DATABASE_MODE]
        [--edition=EDITION; default="standard"]
        [--export-on-exit=EXPORT_ON_EXIT] [--host-port=HOST_PORT]
        [--import-data=IMPORT_DATA] [--index-file=INDEX_FILE] [--licenses]
        [--require-indexes] [--rules=RULES] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command starts a local Firestore emulator.

EXAMPLES
    To start the local Firestore emulator, run:

        $ gcloud emulators firestore start \
            --project=PROJECT_ID

    To bind to a specific host and port, run:

        $ gcloud emulators firestore start --host-port=0.0.0.0:8080 \
            --project=PROJECT_ID

    To run the local Firestore emulator with a Firebase Rules set, run:

        $ gcloud emulators firestore start --rules=firestore.rules \
            --project=PROJECT_ID

    To run the local Firestore emulator in Datastore Mode, run:

        $ gcloud emulators firestore start --database-mode=datastore-mode \
            --project=PROJECT_ID

    To import data at the start of the Firestore emulator, run:

        $ gcloud emulators firestore start --import-data=<path/to/file> \
            --project=PROJECT_ID

    To export emulator data upon emulator shutdown, run:

        $ gcloud emulators firestore start \
            --export-on-exit=<path/to/directory> \
            --project=PROJECT_ID

    To run the local Firestore emulator with a specific database edition, run:

        $ gcloud emulators firestore start --edition=EDITION \
            --project=PROJECT_ID

FLAGS
     --database-mode=DATABASE_MODE
        The database mode to start the Firestore Emulator in. The valid options
        are:

            `firestore-native` (default): start the emulator in Firestore Native
            `datastore-mode`: start the emulator in Datastore Mode

     --edition=EDITION; default="standard"
        The database edition to start the Firestore Emulator in. EDITION must
        be one of: standard, enterprise.

     --export-on-exit=EXPORT_ON_EXIT
        Directory path in which emulator data will be saved upon shutdown.
        Example: /home/user/myexports/2024-03-26/

     --host-port=HOST_PORT
        The host:port to which the emulator should be bound. Can take the form
        of a single address (hostname, IPv4, or IPv6) and/or port:

            [ADDRESS][:PORT]

        In this format you must enclose IPv6 addresses in square brackets: e.g.

            [2001:db8:0:0:0:ff00:42:8329]:8080

        The default value is localhost:8080.

     --import-data=IMPORT_DATA
        File path to the data to be loaded into the emulator upon start up.
        Example:
        /home/user/myexports/sampleExport/sampleExport.overall_export_metadata.

     --index-file=INDEX_FILE
        File path to the index file to be used by the emulator. Example:
        /home/user/firestore.indexes.yaml

        Only supported in Datastore Mode in conjunction with --require-indexes.

     --licenses
        If set, the emulator will print open-source dependencies and licenses,
        then exit.

     --require-indexes
        If set, the emulator will require composite indexes to be defined in
        the index file for all queries that require them.

        Only supported in Datastore Mode in conjunction with --index-file.

     --rules=RULES
        If set, all projects will use the security rules in this file. More
        information on Firebase Rules and the syntax for this file is available
        at https://firebase.google.com/docs/rules.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha emulators firestore start

        $ gcloud beta emulators firestore start
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud emulators firestore start \
    --host-port=localhost:8080 \
    --project=PROJECT_ID

gcloud emulators firestore start \
    --import-data=PATH_TO_FILE \
    --project=PROJECT_ID

gcloud emulators firestore start \
    --export-on-exit=PATH_TO_DIRECTORY \
    --project=PROJECT_ID

gcloud emulators firestore start \
    --edition=enterprise \
    --project=PROJECT_ID
```

### gcloud beta emulators firestore start

```text
NAME
    gcloud beta emulators firestore start - start a local Firestore emulator

SYNOPSIS
    gcloud beta emulators firestore start [--database-mode=DATABASE_MODE]
        [--edition=EDITION; default="standard"]
        [--export-on-exit=EXPORT_ON_EXIT] [--host-port=HOST_PORT]
        [--import-data=IMPORT_DATA] [--index-file=INDEX_FILE] [--licenses]
        [--require-indexes] [--rules=RULES] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha emulators firestore start

```text
NAME
    gcloud alpha emulators firestore start - start a local Firestore emulator

SYNOPSIS
    gcloud alpha emulators firestore start [--database-mode=DATABASE_MODE]
        [--edition=EDITION; default="standard"]
        [--export-on-exit=EXPORT_ON_EXIT] [--host-port=HOST_PORT]
        [--import-data=IMPORT_DATA] [--index-file=INDEX_FILE] [--licenses]
        [--require-indexes] [--rules=RULES] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud emulators firestore start` | `--database-mode=DATABASE_MODE` | FLAGS | The database mode to start the Firestore Emulator in. |
| `gcloud emulators firestore start` | `--edition=EDITION` | FLAGS | The database edition to start the Firestore Emulator in. Default: "standard". |
| `gcloud emulators firestore start` | `--export-on-exit=EXPORT_ON_EXIT` | FLAGS | Directory path in which emulator data will be saved upon shutdown. |
| `gcloud emulators firestore start` | `--host-port=HOST_PORT` | FLAGS | The host:port to which the emulator should be bound. |
| `gcloud emulators firestore start` | `--import-data=IMPORT_DATA` | FLAGS | File path to the data to be loaded into the emulator upon start up. |
| `gcloud emulators firestore start` | `--index-file=INDEX_FILE` | FLAGS | File path to the index file to be used by the emulator. |
| `gcloud emulators firestore start` | `--licenses` | FLAGS | If set, the emulator will print open-source dependencies and licenses, then exit. |
| `gcloud emulators firestore start` | `--require-indexes` | FLAGS | If set, the emulator will require composite indexes to be defined in the index file for all queries that require them. |
| `gcloud emulators firestore start` | `--rules=RULES` | FLAGS | If set, all projects will use the security rules in this file. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `start` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or generic names (`edition`) are written as placeholders (`EDITION`), also in their descriptions.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs: the `--edition=edition` example passes a placeholder that is not an accepted value (`EDITION must be one of: standard, enterprise`); the help text above writes it as `--edition=EDITION` (Adapted), and the runnable form uses `--edition=enterprise`.
- Corrected from the official docs (runnable form only; the help text above keeps `0.0.0.0:8080` apart from the added `--project=PROJECT_ID`): the `--host-port=0.0.0.0:8080` example exposes the unauthenticated emulator on every network interface; the runnable form binds to `localhost:8080` (bind to `0.0.0.0` only on an isolated network or behind a firewall).
- Corrected from the official docs (runnable form only; the help text above keeps the placeholders apart from the added `--project=PROJECT_ID`): the `<path/to/file>` and `<path/to/directory>` placeholders are bash redirections when pasted; the runnable form writes them as `PATH_TO_FILE` / `PATH_TO_DIRECTORY`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/emulators/firestore (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
