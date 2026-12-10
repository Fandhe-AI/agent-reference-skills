---
source: https://docs.cloud.google.com/sdk/gcloud/reference/app-topology/resources-graph
---

# gcloud app-topology resources-graph

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud app-topology resources-graph generate

Adapted (not in the official docs): in this help text, the `generate` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud app-topology resources-graph generate - generate a resource topology
        graph

SYNOPSIS
    gcloud app-topology resources-graph generate --domains=[DOMAINS,...]
        [--location=LOCATION] [--pattern=PATTERN | --pattern-file=PATTERN_FILE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Queries the App Topology service to construct and return a directed graph
    of discovered cloud resources and their relationships across the specified
    domains.

EXAMPLES
    To generate a resource topology graph for the SRE domain:

        $ gcloud app-topology resources-graph generate --domains=SRE \
            --project=PROJECT_ID

    To generate a topology graph with an inline pattern filter:

        $ gcloud app-topology resources-graph generate \
            --domains=SRE,DEVOPS \
            --pattern='{"starting_node": {"label_matcher_expr": "AppHub"}' \
            --project=PROJECT_ID

    To generate a topology graph using a pattern filter from a file:

        $ gcloud app-topology resources-graph generate --domains=SRE \
            --pattern-file=path/to/pattern.yaml \
            --project=PROJECT_ID

REQUIRED FLAGS
     --domains=[DOMAINS,...]
        List of App Topology domains to include in the topology query (e.g.,
        SRE, DEVOPS, SECURITY).

OPTIONAL FLAGS
     Location resource - The location to query topology in. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * App Topology currently supports global location by default with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * App Topology currently supports global location by default.

     Graph pattern filter options.

     At most one of these can be specified:

       --pattern=PATTERN
          A GraphPattern query filter definition in proto3 YAML/JSON string
          format.

       --pattern-file=PATTERN_FILE
          Path to a YAML or JSON file (or "-" for standard input) containing
          the GraphPattern query filter definition.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha app-topology resources-graph generate

        $ gcloud beta app-topology resources-graph generate
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud app-topology resources-graph generate \
    --domains=SRE,DEVOPS \
    --pattern='{"starting_node": {"label_matcher_expr": "AppHub"}}' \
    --project=PROJECT_ID
```

### gcloud beta app-topology resources-graph generate

```text
NAME
    gcloud beta app-topology resources-graph generate - generate a resource
        topology graph

SYNOPSIS
    gcloud beta app-topology resources-graph generate --domains=[DOMAINS,...]
        [--location=LOCATION] [--pattern=PATTERN | --pattern-file=PATTERN_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha app-topology resources-graph generate

```text
NAME
    gcloud alpha app-topology resources-graph generate - generate a resource
        topology graph

SYNOPSIS
    gcloud alpha app-topology resources-graph generate --domains=[DOMAINS,...]
        [--location=LOCATION] [--pattern=PATTERN | --pattern-file=PATTERN_FILE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud app-topology resources-graph generate` | `--domains=[DOMAINS,...]` | REQUIRED FLAGS | List of App Topology domains to include in the topology query (e.g., SRE, DEVOPS, SECURITY). |
| `gcloud app-topology resources-graph generate` | `--location=LOCATION` | OPTIONAL FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud app-topology resources-graph generate` | `--pattern=PATTERN` | OPTIONAL FLAGS | A GraphPattern query filter definition in proto3 YAML/JSON string format. |
| `gcloud app-topology resources-graph generate` | `--pattern-file=PATTERN_FILE` | OPTIONAL FLAGS | Path to a YAML or JSON file (or "-" for standard input) containing the GraphPattern query filter definition. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `generate` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the inline `--pattern` value `{"starting_node": {"label_matcher_expr": "AppHub"}` opens two JSON objects and closes one, so it is not valid JSON; the runnable form adds the closing `}`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/app-topology/resources-graph (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
