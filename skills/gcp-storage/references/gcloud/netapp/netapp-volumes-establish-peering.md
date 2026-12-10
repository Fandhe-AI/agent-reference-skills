---
source: https://docs.cloud.google.com/sdk/gcloud/reference/netapp/volumes/establish-peering
---

# gcloud netapp volumes establish-peering

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud netapp volumes establish-peering

Adapted (not in the official docs): in this help text, the `establish-peering` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud netapp volumes establish-peering - establish peering for Cache
        Volumes

SYNOPSIS
    gcloud netapp volumes establish-peering (VOLUME : --location=LOCATION)
        --peer-cluster-name=PEER_CLUSTER_NAME --peer-svm-name=PEER_SVM_NAME
        --peer-volume-name=PEER_VOLUME_NAME [--async]
        [--peer-ip-addresses=PEER_IP_ADDRESS,[...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Establish peering for Cache Volumes.

EXAMPLES
    The following command establishes peering for Cache Volume named NAME using
    the arguments specified:

        $ gcloud netapp volumes establish-peering NAME \
          --location=us-central1 --peer-cluster-name=peer-cluster-name1 \
          --peer-svm-name=peer-svm-name1 \
          --peer-volume-name=peer-volume-name1 \
          --peer-ip-addresses=1.1.1.1,2.2.2.2 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Volume resource - The Cache Volume to establish peering for. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument volume on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       VOLUME
          ID of the volume or fully qualified identifier for the volume.

          To set the volume attribute:
          + provide the argument volume on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the volume.

          To set the location attribute:
          + provide the argument volume on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property netapp/location.

REQUIRED FLAGS
     --peer-cluster-name=PEER_CLUSTER_NAME
        Name of the destination cluster to be peered with the source cluster.

     --peer-svm-name=PEER_SVM_NAME
        Name of the local source vserver svm to be peered with the destination
        cluster.

     --peer-volume-name=PEER_VOLUME_NAME
        Name of the source volume to be peered with the destination volume.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --peer-ip-addresses=PEER_IP_ADDRESS,[...]
        List of ip addresses to be used for peering. This is required for
        cluster peering, not required for svm peering.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha netapp volumes establish-peering

        $ gcloud beta netapp volumes establish-peering
```

### gcloud beta netapp volumes establish-peering

```text
NAME
    gcloud beta netapp volumes establish-peering - establish peering for Cache
        Volumes

SYNOPSIS
    gcloud beta netapp volumes establish-peering (VOLUME : --location=LOCATION)
        --peer-cluster-name=PEER_CLUSTER_NAME --peer-svm-name=PEER_SVM_NAME
        --peer-volume-name=PEER_VOLUME_NAME [--async]
        [--peer-ip-addresses=PEER_IP_ADDRESS,[...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha netapp volumes establish-peering

```text
NAME
    gcloud alpha netapp volumes establish-peering - establish peering for Cache
        Volumes

SYNOPSIS
    gcloud alpha netapp volumes establish-peering
        (VOLUME : --location=LOCATION) --peer-cluster-name=PEER_CLUSTER_NAME
        --peer-svm-name=PEER_SVM_NAME --peer-volume-name=PEER_VOLUME_NAME
        [--async] [--peer-ip-addresses=PEER_IP_ADDRESS,[...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud netapp volumes establish-peering` | `VOLUME` | POSITIONAL ARGUMENTS | ID of the volume or fully qualified identifier for the volume. |
| `gcloud netapp volumes establish-peering` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the volume. |
| `gcloud netapp volumes establish-peering` | `--peer-cluster-name=PEER_CLUSTER_NAME` | REQUIRED FLAGS | Name of the destination cluster to be peered with the source cluster. |
| `gcloud netapp volumes establish-peering` | `--peer-svm-name=PEER_SVM_NAME` | REQUIRED FLAGS | Name of the local source vserver svm to be peered with the destination cluster. |
| `gcloud netapp volumes establish-peering` | `--peer-volume-name=PEER_VOLUME_NAME` | REQUIRED FLAGS | Name of the source volume to be peered with the destination volume. |
| `gcloud netapp volumes establish-peering` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud netapp volumes establish-peering` | `--peer-ip-addresses=PEER_IP_ADDRESS,[...]` | OPTIONAL FLAGS | List of ip addresses to be used for peering. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `establish-peering` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/netapp/volumes/establish-peering (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
