---
source: https://docs.cloud.google.com/sdk/gcloud/reference/memorystore/instances/start-migration
---

# gcloud memorystore instances start-migration

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud memorystore instances start-migration

Adapted (not in the official docs): in this help text, the `start-migration` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`, `NETWORK_ATTACHMENT_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud memorystore instances start-migration - start migration for a
        Memorystore instance

SYNOPSIS
    gcloud memorystore instances start-migration
        (INSTANCE : --location=LOCATION)
        --self-managed-source-ip-address=SELF_MANAGED_SOURCE_IP_ADDRESS
        --self-managed-source-network-attachment=SELF_MANAGED_SOURCE_NETWORK_ATTACHMENT
        --self-managed-source-port=SELF_MANAGED_SOURCE_PORT [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Start migration for a Memorystore instance.

EXAMPLES
    To start migration of a source instance running at IP address 10.0.0.1 and
    port 6379 to a Memorystore instance named INSTANCE_ID in region
    us-central1, run:

        $ gcloud memorystore instances start-migration INSTANCE_ID \
            --project=PROJECT_ID --location=us-central1 \
            --self-managed-source-ip-address=10.0.0.1 \
            --self-managed-source-port=6379 \
            --self-managed-source-network-attachment=projects/PROJECT_ID/regions/us-central1/networkAttachments/NETWORK_ATTACHMENT_ID

POSITIONAL ARGUMENTS
     Instance resource - The resource name of the instance to start migration
     on. Format: projects/{project}/locations/{location}/instances/{instance}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the instance resource.

          To set the location attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --self-managed-source-ip-address=SELF_MANAGED_SOURCE_IP_ADDRESS
        The IP address of the source instance. This IP address should be a
        stable IP address that can be accessed by the Memorystore instance
        throughout the migration process.

     --self-managed-source-network-attachment=SELF_MANAGED_SOURCE_NETWORK_ATTACHMENT
        The resource name of the Private Service Connect Network Attachment
        used to establish connectivity to the source instance. This network
        attachment has the following requirements: 1. It must be in the same
        project as the Memorystore instance. 2. It must be in the same region
        as the Memorystore instance. 3. The subnet attached to the network
        attachment must be in the same VPC network as the source instance
        nodes.

        Format:
        projects/{project}/regions/{region}/networkAttachments/{network_attachment}

     --self-managed-source-port=SELF_MANAGED_SOURCE_PORT
        The port of the source instance. This port should be a stable port that
        can be accessed by the Memorystore instance throughout the migration
        process.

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

API REFERENCE
    This command uses the memorystore/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/memorystore/

NOTES
    These variants are also available:

        $ gcloud alpha memorystore instances start-migration

        $ gcloud beta memorystore instances start-migration
```

### gcloud beta memorystore instances start-migration

```text
NAME
    gcloud beta memorystore instances start-migration - start migration for a
        Memorystore instance

SYNOPSIS
    gcloud beta memorystore instances start-migration
        (INSTANCE : --location=LOCATION)
        --self-managed-source-ip-address=SELF_MANAGED_SOURCE_IP_ADDRESS
        --self-managed-source-network-attachment=SELF_MANAGED_SOURCE_NETWORK_ATTACHMENT
        --self-managed-source-port=SELF_MANAGED_SOURCE_PORT [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha memorystore instances start-migration

```text
NAME
    gcloud alpha memorystore instances start-migration - start migration for a
        Memorystore instance

SYNOPSIS
    gcloud alpha memorystore instances start-migration
        (INSTANCE : --location=LOCATION)
        --self-managed-source-ip-address=SELF_MANAGED_SOURCE_IP_ADDRESS
        --self-managed-source-network-attachment=SELF_MANAGED_SOURCE_NETWORK_ATTACHMENT
        --self-managed-source-port=SELF_MANAGED_SOURCE_PORT [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud memorystore instances start-migration` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud memorystore instances start-migration` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the instance resource. |
| `gcloud memorystore instances start-migration` | `--self-managed-source-ip-address=SELF_MANAGED_SOURCE_IP_ADDRESS` | REQUIRED FLAGS | The IP address of the source instance. |
| `gcloud memorystore instances start-migration` | `--self-managed-source-network-attachment=SELF_MANAGED_SOURCE_NETWORK_ATTACHMENT` | REQUIRED FLAGS | The resource name of the Private Service Connect Network Attachment used to establish connectivity to the source instance. |
| `gcloud memorystore instances start-migration` | `--self-managed-source-port=SELF_MANAGED_SOURCE_PORT` | REQUIRED FLAGS | The port of the source instance. |
| `gcloud memorystore instances start-migration` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `start-migration` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`, `NETWORK_ATTACHMENT_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/memorystore/instances/start-migration (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
