---
source: https://docs.cloud.google.com/sdk/gcloud/reference/cloud-shell/scp
---

# gcloud cloud-shell scp

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud cloud-shell scp

Adapted (not in the official docs): in this help text, the `scp` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud cloud-shell scp - copies files between Cloud Shell and the local
        machine

SYNOPSIS
    gcloud cloud-shell scp (cloudshell|localhost):SRC
        [(cloudshell|localhost):SRC ...] (cloudshell|localhost):DEST
        [--dry-run] [--force-key-file-overwrite] [--recurse]
        [--scp-flag=SCP_FLAG] [--ssh-key-file] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud cloud-shell scp copies files between your Cloud Shell instance and
    your local machine using the scp command.

EXAMPLES
    To denote a file in Cloud Shell, prefix the file name with the string
    "cloudshell:" (e.g. cloudshell:~/FILE). To denote a local file, prefix the
    file name with the string "localhost:" (e.g. localhost:~/FILE). For
    example, to copy a remote directory to your local machine, run:

        $ gcloud cloud-shell scp cloudshell:~/REMOTE-DIR \
          localhost:~/LOCAL-DIR \
          --project=PROJECT_ID

    In the above example, ~/REMOTE-DIR from your Cloud Shell instance is copied
    into the ~/LOCAL-DIR directory.

    Conversely, files from your local computer can be copied into Cloud Shell:

        $ gcloud cloud-shell scp localhost:~/LOCAL-FILE-1 \
          localhost:~/LOCAL-FILE-2 cloudshell:~/REMOTE-DIR \
          --project=PROJECT_ID

    Under the covers, scp(1) or pscp (on Windows) is used to facilitate the
    transfer.

POSITIONAL ARGUMENTS
     (cloudshell|localhost):SRC [(cloudshell|localhost):SRC ...]
        Specifies the files to copy.

     (cloudshell|localhost):DEST
        Specifies a destination for the source files.

FLAGS
     --dry-run
        If provided, prints the command that would be run to standard out
        instead of executing it.

     --force-key-file-overwrite
        If enabled gcloud will regenerate and overwrite the files associated
        with a broken SSH key without asking for confirmation in both
        interactive and non-interactive environment.

        If disabled gcloud will not attempt to regenerate the files associated
        with a broken SSH key and fail in both interactive and non-interactive
        environment.

     --recurse
        Upload directories recursively.

     --scp-flag=SCP_FLAG
        Extra flag to be sent to scp. This flag may be repeated.

     --ssh-key-file
        The path to the SSH key file. By default, this is
        ~/.ssh/google_compute_engine.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha cloud-shell scp

        $ gcloud beta cloud-shell scp
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud cloud-shell scp \
    --recurse cloudshell:~/REMOTE-DIR localhost:~/LOCAL-DIR \
    --project=PROJECT_ID
```

### gcloud beta cloud-shell scp

```text
NAME
    gcloud beta cloud-shell scp - copies files between Cloud Shell and the
        local machine

SYNOPSIS
    gcloud beta cloud-shell scp (cloudshell|localhost):SRC
        [(cloudshell|localhost):SRC ...] (cloudshell|localhost):DEST
        [--dry-run] [--force-key-file-overwrite] [--recurse]
        [--scp-flag=SCP_FLAG] [--ssh-key-file] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha cloud-shell scp

```text
NAME
    gcloud alpha cloud-shell scp - copies files between Cloud Shell and the
        local machine

SYNOPSIS
    gcloud alpha cloud-shell scp (cloudshell|localhost):SRC
        [(cloudshell|localhost):SRC ...] (cloudshell|localhost):DEST
        [--dry-run] [--force-key-file-overwrite] [--recurse]
        [--scp-flag=SCP_FLAG] [--ssh-key-file] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud cloud-shell scp` | `(cloudshell\|localhost):SRC [(cloudshell\|localhost):SRC ...]` | POSITIONAL ARGUMENTS | Specifies the files to copy. |
| `gcloud cloud-shell scp` | `(cloudshell\|localhost):DEST` | POSITIONAL ARGUMENTS | Specifies a destination for the source files. |
| `gcloud cloud-shell scp` | `--dry-run` | FLAGS | If provided, prints the command that would be run to standard out instead of executing it. |
| `gcloud cloud-shell scp` | `--force-key-file-overwrite` | FLAGS | If enabled gcloud will regenerate and overwrite the files associated with a broken SSH key without asking for confirmation in both interactive and non-interactive environment. |
| `gcloud cloud-shell scp` | `--recurse` | FLAGS | Upload directories recursively. |
| `gcloud cloud-shell scp` | `--scp-flag=SCP_FLAG` | FLAGS | Extra flag to be sent to scp. |
| `gcloud cloud-shell scp` | `--ssh-key-file` | FLAGS | The path to the SSH key file. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `scp` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above is verbatim except for the examples marked Adapted (see the Corrected lines above)): the example copies the directory `~/REMOTE-DIR`, which `gcloud cloud-shell scp` copies only with `--recurse` ("Upload directories recursively"); the runnable form adds `--recurse`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/cloud-shell/scp (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
