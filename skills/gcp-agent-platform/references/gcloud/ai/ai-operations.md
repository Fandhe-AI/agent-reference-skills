---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/operations
---

# gcloud ai operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ai operations describe

Adapted (not in the official docs): in this help text, the NAME line drops "index" ("gets detailed information about the given operation id") (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai operations describe - gets detailed information about the
        given operation id

SYNOPSIS
    gcloud ai operations describe (OPERATION : --region=REGION) [--index=INDEX]
        [--index-endpoint=INDEX_ENDPOINT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe an operation 123 of project example in region us-central1, run:

        $ gcloud ai operations describe 123 --project=example \
            --region=us-central1

    To describe an operation 123 belongs to parent index resource 456 of
    project example in region us-central1, run:

        $ gcloud ai operations describe 123 --index=456 --project=example \
            --region=us-central1

    To describe an operation 123 belongs to parent index endpoint resource 456
    of project example in region us-central1, run:

        $ gcloud ai operations describe 123 --index-endpoint=456 \
            --project=example --region=us-central1

POSITIONAL ARGUMENTS
     Operation resource - The ID of the operation. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument operation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       OPERATION
          ID of the operation or fully qualified identifier for the operation.

          To set the name attribute:
          + provide the argument operation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the operation.

          To set the region attribute:
          + provide the argument operation on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property ai/region;
          + choose one from the prompted list of available regions.

FLAGS
     --index=INDEX
        ID of the index. Applies to operations belongs to an index resource. Do
        not set otherwise.

     --index-endpoint=INDEX_ENDPOINT
        ID of the index endpoint. Applies to operations belongs to an index
        endpoint resource. Do not set otherwise.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai operations describe

        $ gcloud beta ai operations describe
```

### gcloud beta ai operations describe

Adapted (not in the official docs): in this help text, the NAME line drops "index" ("gets detailed information about the given operation id") (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta ai operations describe - gets detailed information about
        the given operation id

SYNOPSIS
    gcloud beta ai operations describe (OPERATION : --region=REGION)
        [--index=INDEX] [--index-endpoint=INDEX_ENDPOINT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai operations describe

Adapted (not in the official docs): in this help text, the NAME line drops "index" ("gets detailed information about the given operation id") (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha ai operations describe - gets detailed information about
        the given operation id

SYNOPSIS
    gcloud alpha ai operations describe (OPERATION : --region=REGION)
        [--index=INDEX] [--index-endpoint=INDEX_ENDPOINT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ai operations describe` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud ai operations describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the operation. |
| `gcloud ai operations describe` | `--index=INDEX` | FLAGS | ID of the index. |
| `gcloud ai operations describe` | `--index-endpoint=INDEX_ENDPOINT` | FLAGS | ID of the index endpoint. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: the NAME line of `gcloud ai operations describe` (GA, beta and alpha) says that it "gets detailed index information about the given operation id", the summary of `gcloud ai indexes describe` ("gets detailed index information about the given index id"; `surface/ai/operations/describe.py` of Google Cloud CLI 593.0.0 has the same docstring). The command describes the operation that `OPERATION` names: POSITIONAL ARGUMENTS gives "Operation resource - The ID of the operation." and `OPERATION` is the "ID of the operation or fully qualified identifier for the operation."; `--index` ("ID of the index. Applies to operations belongs to an index resource. Do not set otherwise.") and `--index-endpoint` ("ID of the index endpoint. Applies to operations belongs to an index endpoint resource. Do not set otherwise.") only name the parent resource of that operation. This page drops "index" from the NAME line: "gets detailed information about the given operation id" (Adapted).
- Text taken verbatim (except the examples, flag descriptions and NAME lines marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
