---
source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/cli
---

# gcloud spanner cli

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud spanner cli

Adapted (not in the official docs): in this help text, the `cli` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud spanner cli - an interactive shell for Spanner

SYNOPSIS
    gcloud spanner cli (DATABASE : --instance=INSTANCE)
        [--database-role=DATABASE_ROLE] [--delimiter=DELIMITER; default=";"]
        [--directed-read=DIRECTED_READ] [--execute=EXECUTE]
        [--host=HOST; default="localhost"] [--html]
        [--idle-transaction-timeout=IDLE_TRANSACTION_TIMEOUT; default=60]
        [--init-command=INIT_COMMAND] [--init-command-add=INIT_COMMAND_ADD]
        [--port=PORT] [--prompt=PROMPT; default="spanner-cli> "]
        [--proto-descriptor-file=PROTO_DESCRIPTOR_FILE] [--skip-column-names]
        [--skip-system-command] [--source=SOURCE]
        [--system-command=SYSTEM_COMMAND; default="ON"] [--table] [--tee=TEE]
        [--xml] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    An interactive shell for Spanner.

EXAMPLES
    To start an interactive shell with your Spanner example database, run the
    following command:

        $ gcloud spanner cli example-database --instance=example-instance \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Database resource - The Cloud Spanner database to use within the
     interactive shell. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument database on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DATABASE
          ID of the database or fully qualified identifier for the database.

          To set the database attribute:
          + provide the argument database on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --instance=INSTANCE
          The Cloud Spanner instance for the database.

          To set the instance attribute:
          + provide the argument database on the command line with a fully
            specified name;
          + provide the argument --instance on the command line;
          + set the property spanner/instance.

FLAGS
     --database-role=DATABASE_ROLE
        Database role user used to access the database.

     --delimiter=DELIMITER; default=";"
        Set the statement delimiter.

     --directed-read=DIRECTED_READ
        Enables directed reads to provide the flexibility to route read-only
        transactions and single reads to a specific replica type or region
        (replica_location:replica_type). The replica_type is optional and can
        be either READ_ONLY or READ_WRITE.

     --execute=EXECUTE
        Execute the statement and then exits.

     --host=HOST; default="localhost"
        Host on which Spanner server is located.

     --html
        Show output in HTML format.

     --idle-transaction-timeout=IDLE_TRANSACTION_TIMEOUT; default=60
        Set the idle transaction timeout. The default timeout is 60 seconds.

     --init-command=INIT_COMMAND
        SQL statement to execute after startup.

     --init-command-add=INIT_COMMAND_ADD
        Additional SQL statement to execute after startup.

     --port=PORT
        Port number that gcloud uses to connect to Spanner.

     --prompt=PROMPT; default="spanner-cli> "
        Set the prompt to the specified format.

     --proto-descriptor-file=PROTO_DESCRIPTOR_FILE
        Path of a file that contains a protobuf-serialized
        google.protobuf.FileDescriptorSet message to use in this invocation.

     --skip-column-names
        Do not show column names in output.

     --skip-system-command
        Do not allow system command.

     --source=SOURCE
        Execute the statement from a file and then exits.

     --system-command=SYSTEM_COMMAND; default="ON"
        Enable or disable system commands. Default: ON. SYSTEM_COMMAND must be
        one of: ON, OFF.

     --table
        Show output in table format.

     --tee=TEE
        Append a copy of the output to a named file.

     --xml
        Show output in XML format.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha spanner cli
```

### gcloud alpha spanner cli

```text
NAME
    gcloud alpha spanner cli - an interactive shell for Spanner

SYNOPSIS
    gcloud alpha spanner cli (DATABASE : --instance=INSTANCE)
        [--database-role=DATABASE_ROLE] [--delimiter=DELIMITER; default=";"]
        [--directed-read=DIRECTED_READ] [--execute=EXECUTE]
        [--host=HOST; default="localhost"] [--html]
        [--idle-transaction-timeout=IDLE_TRANSACTION_TIMEOUT; default=60]
        [--init-command=INIT_COMMAND] [--init-command-add=INIT_COMMAND_ADD]
        [--port=PORT] [--prompt=PROMPT; default="spanner-cli> "]
        [--proto-descriptor-file=PROTO_DESCRIPTOR_FILE] [--skip-column-names]
        [--skip-system-command] [--source=SOURCE]
        [--system-command=SYSTEM_COMMAND; default="ON"] [--table] [--tee=TEE]
        [--xml] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud spanner cli` | `DATABASE` | POSITIONAL ARGUMENTS | ID of the database or fully qualified identifier for the database. |
| `gcloud spanner cli` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | The Cloud Spanner instance for the database. |
| `gcloud spanner cli` | `--database-role=DATABASE_ROLE` | FLAGS | Database role user used to access the database. |
| `gcloud spanner cli` | `--delimiter=DELIMITER` | FLAGS | Set the statement delimiter. Default: ";". |
| `gcloud spanner cli` | `--directed-read=DIRECTED_READ` | FLAGS | Enables directed reads to provide the flexibility to route read-only transactions and single reads to a specific replica type or region (replica\_location:replica\_type). |
| `gcloud spanner cli` | `--execute=EXECUTE` | FLAGS | Execute the statement and then exits. |
| `gcloud spanner cli` | `--host=HOST` | FLAGS | Host on which Spanner server is located. Default: "localhost". |
| `gcloud spanner cli` | `--html` | FLAGS | Show output in HTML format. |
| `gcloud spanner cli` | `--idle-transaction-timeout=IDLE_TRANSACTION_TIMEOUT` | FLAGS | Set the idle transaction timeout. Default: 60. |
| `gcloud spanner cli` | `--init-command=INIT_COMMAND` | FLAGS | SQL statement to execute after startup. |
| `gcloud spanner cli` | `--init-command-add=INIT_COMMAND_ADD` | FLAGS | Additional SQL statement to execute after startup. |
| `gcloud spanner cli` | `--port=PORT` | FLAGS | Port number that gcloud uses to connect to Spanner. |
| `gcloud spanner cli` | `--prompt=PROMPT` | FLAGS | Set the prompt to the specified format. Default: "spanner-cli\> ". |
| `gcloud spanner cli` | `--proto-descriptor-file=PROTO_DESCRIPTOR_FILE` | FLAGS | Path of a file that contains a protobuf-serialized google.protobuf.FileDescriptorSet message to use in this invocation. |
| `gcloud spanner cli` | `--skip-column-names` | FLAGS | Do not show column names in output. |
| `gcloud spanner cli` | `--skip-system-command` | FLAGS | Do not allow system command. |
| `gcloud spanner cli` | `--source=SOURCE` | FLAGS | Execute the statement from a file and then exits. |
| `gcloud spanner cli` | `--system-command=SYSTEM_COMMAND` | FLAGS | Enable or disable system commands. Default: "ON". |
| `gcloud spanner cli` | `--table` | FLAGS | Show output in table format. |
| `gcloud spanner cli` | `--tee=TEE` | FLAGS | Append a copy of the output to a named file. |
| `gcloud spanner cli` | `--xml` | FLAGS | Show output in XML format. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cli` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/spanner/cli (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
