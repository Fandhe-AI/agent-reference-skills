---
source: https://docs.cloud.google.com/sdk/gcloud/reference/services/peered-dns-domains
---

# gcloud services peered-dns-domains

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud services peered-dns-domains create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud services peered-dns-domains create - create a peered DNS domain for
        a private service connection

SYNOPSIS
    gcloud services peered-dns-domains create NAME --dns-suffix=DNS_SUFFIX
        --network=NETWORK [--async]
        [--service=SERVICE; default="servicenetworking.googleapis.com"]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command creates a peered DNS domain for a private service connection
    which sends requests for records in a given namespace originating in the
    service producer VPC network to the consumer VPC network to be resolved.

EXAMPLES
    To create a peered DNS domain called example-com which forwards DNS
    requests for the domain suffix example.com. for a private service
    connection between service peering-service and the consumer network
    my-network in the current project, run:

        $ gcloud services peered-dns-domains create example-com \
            --network=my-network --service=peering-service \
            --dns-suffix=example.com. \
            --project=PROJECT_ID

    To run the same command asynchronously (non-blocking), run:

        $ gcloud services peered-dns-domains create example-com \
            --network=my-network --service=peering-service \
            --dns-suffix=example.com. --async \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        The name of the peered DNS domain to create.

REQUIRED FLAGS
     --dns-suffix=DNS_SUFFIX
        The DNS domain name suffix of the peered DNS domain.

     --network=NETWORK
        The network in the consumer project peered with the service.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --service=SERVICE; default="servicenetworking.googleapis.com"
        The name of the service to create a peered DNS domain for.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha services peered-dns-domains create

        $ gcloud beta services peered-dns-domains create
```

### gcloud services peered-dns-domains delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud services peered-dns-domains delete - delete a peered DNS domain for
        a private service connection

SYNOPSIS
    gcloud services peered-dns-domains delete NAME --network=NETWORK [--async]
        [--service=SERVICE; default="servicenetworking.googleapis.com"]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command deletes a peered DNS domain from a private service connection.

EXAMPLES
    To delete a peered DNS domain called example-com from a private service
    connection between service peering-service and the consumer network
    my-network in the current project, run:

        $ gcloud services peered-dns-domains delete example-com \
            --network=my-network --service=peering-service \
            --project=PROJECT_ID

    To run the same command asynchronously (non-blocking), run:

        $ gcloud services peered-dns-domains delete example-com \
            --network=my-network --service=peering-service --async \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        The name of the peered DNS domain to delete.

REQUIRED FLAGS
     --network=NETWORK
        The network in the consumer project peered with the service.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --service=SERVICE; default="servicenetworking.googleapis.com"
        The name of the service to delete a peered DNS domain for.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha services peered-dns-domains delete

        $ gcloud beta services peered-dns-domains delete
```

### gcloud services peered-dns-domains list

```text
NAME
    gcloud services peered-dns-domains list - list the peered DNS domains for a
        private service connection

SYNOPSIS
    gcloud services peered-dns-domains list --network=NETWORK
        [--service=SERVICE; default="servicenetworking.googleapis.com"]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command lists the peered DNS domains for a private service connection.

EXAMPLES
    To list the peered DNS domains for a private service connection between
    service peering-service and the consumer network my-network in the current
    project, run:

        $ gcloud services peered-dns-domains list --network=my-network \
            --service=peering-service

REQUIRED FLAGS
     --network=NETWORK
        Network in the consumer project peered with the service.

OPTIONAL FLAGS
     --service=SERVICE; default="servicenetworking.googleapis.com"
        Name of the service to list the peered DNS domains for.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha services peered-dns-domains list

        $ gcloud beta services peered-dns-domains list
```

### gcloud beta services peered-dns-domains create

```text
NAME
    gcloud beta services peered-dns-domains create - create a peered DNS domain
        for a private service connection

SYNOPSIS
    gcloud beta services peered-dns-domains create NAME --dns-suffix=DNS_SUFFIX
        --network=NETWORK [--async]
        [--service=SERVICE; default="servicenetworking.googleapis.com"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta services peered-dns-domains delete

```text
NAME
    gcloud beta services peered-dns-domains delete - delete a peered DNS domain
        for a private service connection

SYNOPSIS
    gcloud beta services peered-dns-domains delete NAME --network=NETWORK
        [--async]
        [--service=SERVICE; default="servicenetworking.googleapis.com"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta services peered-dns-domains list

```text
NAME
    gcloud beta services peered-dns-domains list - list the peered DNS domains
        for a private service connection

SYNOPSIS
    gcloud beta services peered-dns-domains list --network=NETWORK
        [--service=SERVICE; default="servicenetworking.googleapis.com"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha services peered-dns-domains create

```text
NAME
    gcloud alpha services peered-dns-domains create - create a peered DNS
        domain for a private service connection

SYNOPSIS
    gcloud alpha services peered-dns-domains create NAME
        --dns-suffix=DNS_SUFFIX --network=NETWORK [--async]
        [--service=SERVICE; default="servicenetworking.googleapis.com"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha services peered-dns-domains delete

```text
NAME
    gcloud alpha services peered-dns-domains delete - delete a peered DNS
        domain for a private service connection

SYNOPSIS
    gcloud alpha services peered-dns-domains delete NAME --network=NETWORK
        [--async]
        [--service=SERVICE; default="servicenetworking.googleapis.com"]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha services peered-dns-domains list

```text
NAME
    gcloud alpha services peered-dns-domains list - list the peered DNS domains
        for a private service connection

SYNOPSIS
    gcloud alpha services peered-dns-domains list --network=NETWORK
        [--service=SERVICE; default="servicenetworking.googleapis.com"]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud services peered-dns-domains create` | `NAME` | POSITIONAL ARGUMENTS | The name of the peered DNS domain to create. |
| `gcloud services peered-dns-domains create` | `--dns-suffix=DNS_SUFFIX` | REQUIRED FLAGS | The DNS domain name suffix of the peered DNS domain. |
| `gcloud services peered-dns-domains create` | `--network=NETWORK` | REQUIRED FLAGS | The network in the consumer project peered with the service. |
| `gcloud services peered-dns-domains create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud services peered-dns-domains create` | `--service=SERVICE` | OPTIONAL FLAGS | The name of the service to create a peered DNS domain for. Default: "servicenetworking.googleapis.com". |
| `gcloud services peered-dns-domains delete` | `NAME` | POSITIONAL ARGUMENTS | The name of the peered DNS domain to delete. |
| `gcloud services peered-dns-domains delete` | `--network=NETWORK` | REQUIRED FLAGS | The network in the consumer project peered with the service. |
| `gcloud services peered-dns-domains delete` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud services peered-dns-domains delete` | `--service=SERVICE` | OPTIONAL FLAGS | The name of the service to delete a peered DNS domain for. Default: "servicenetworking.googleapis.com". |
| `gcloud services peered-dns-domains list` | `--network=NETWORK` | REQUIRED FLAGS | Network in the consumer project peered with the service. |
| `gcloud services peered-dns-domains list` | `--service=SERVICE` | OPTIONAL FLAGS | Name of the service to list the peered DNS domains for. Default: "servicenetworking.googleapis.com". |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/services/peered-dns-domains (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
