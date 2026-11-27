---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/networks/peerings/cancel-request-delete
---

# gcloud compute networks peerings cancel-request-delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute networks peerings cancel-request-delete

Adapted (not in the official docs): in this help text, the `cancel-request-delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute networks peerings cancel-request-delete - cancel deletion
        request of a Compute Engine network peering

SYNOPSIS
    gcloud compute networks peerings cancel-request-delete NAME
        --network=NETWORK [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute networks peerings cancel-request-delete is used to cancel a
    pending request to delete a consensus peering between two networks.

EXAMPLES
    To cancel a request to delete a consensus peering with the name
    'peering-name' between the network 'local-network' and the network
    'peer-network', run:

        $ gcloud compute networks peerings cancel-request-delete \
          peering-name --network=local-network \
          --project=PROJECT_ID

        $ gcloud compute networks peerings cancel-request-delete \
          peering-name --network=peer-network \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        The name of the peering.

REQUIRED FLAGS
     --network=NETWORK
        The name of the network in the current project containing the peering.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute networks peerings cancel-request-delete

        $ gcloud beta compute networks peerings cancel-request-delete
```

### gcloud beta compute networks peerings cancel-request-delete

```text
NAME
    gcloud beta compute networks peerings cancel-request-delete - cancel
        deletion request of a Compute Engine network peering

SYNOPSIS
    gcloud beta compute networks peerings cancel-request-delete NAME
        --network=NETWORK [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute networks peerings cancel-request-delete

```text
NAME
    gcloud alpha compute networks peerings cancel-request-delete - cancel
        deletion request of a Compute Engine network peering

SYNOPSIS
    gcloud alpha compute networks peerings cancel-request-delete NAME
        --network=NETWORK [--async] [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel-request-delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/networks/peerings/cancel-request-delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
