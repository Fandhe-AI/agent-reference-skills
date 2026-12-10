---
source: https://docs.cloud.google.com/sdk/gcloud/reference/init
---

# gcloud init

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud init

Adapted (not in the official docs): in this help text, the `init` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud init - initialize or reinitialize gcloud

SYNOPSIS
    gcloud init [--no-browser] [--console-only, --no-launch-browser]
        [--skip-diagnostics] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud init launches an interactive Getting Started workflow for the gcloud
    command-line tool. It performs the following setup steps:

      o Authorizes gcloud and other SDK tools to access Google Cloud using
        your user account credentials, or from an account of your choosing
        whose credentials are already available.
      o Sets up a new or existing configuration.
      o Sets properties in that configuration, including the current project
        and optionally, the default Google Compute Engine region and zone you'd
        like to use.

    gcloud init can be used for initial setup of gcloud and to create new or
    reinitialize gcloud configurations. More information about configurations
    can be found by running gcloud topic configurations.

    Properties set by gcloud init are local and persistent, and are not
    affected by remote changes to the project. For example, the default Compute
    Engine zone in your configuration remains stable, even if you or another
    user changes the project-level default zone in the Cloud Platform Console.

    To sync the configuration, re-run gcloud init.

EXAMPLES
    To launch an interactive Getting Started workflow, run:

        $ gcloud init \
            --project=PROJECT_ID

    To launch an interactive Getting Started workflow without diagnostics, run:

        $ gcloud init --skip-diagnostics \
            --project=PROJECT_ID

FLAGS
     --no-browser
        Prevent the command from launching a browser for authorization. Use
        this flag if you are on a machine that does not have a browser but you
        can install the gcloud CLI on another machine with a browser.

     --console-only, --no-launch-browser
        Prevent the command from launching a browser for authorization. Use
        this flag if you are on a machine that does not have a browser and you
        cannot install the gcloud CLI on another machine with a browser.

     --skip-diagnostics
        Do not run diagnostics.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha init

        $ gcloud beta init
```

### gcloud beta init

```text
NAME
    gcloud beta init - initialize or reinitialize gcloud

SYNOPSIS
    gcloud beta init [--no-browser] [--console-only, --no-launch-browser]
        [--skip-diagnostics] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha init

```text
NAME
    gcloud alpha init - initialize or reinitialize gcloud

SYNOPSIS
    gcloud alpha init [--no-browser] [--console-only, --no-launch-browser]
        [--skip-diagnostics] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud init` | `--no-browser` | FLAGS | Prevent the command from launching a browser for authorization. |
| `gcloud init` | `--console-only, --no-launch-browser` | FLAGS | Prevent the command from launching a browser for authorization. |
| `gcloud init` | `--skip-diagnostics` | FLAGS | Do not run diagnostics. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `init` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/init (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
