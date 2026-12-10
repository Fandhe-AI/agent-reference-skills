---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/memcache/instances/apply-software-update
---

# gcloud memcache instances apply-software-update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta memcache instances apply-software-update

Adapted (not in the official docs): in this help text, the `apply-software-update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta memcache instances apply-software-update - apply software
        update to nodes in a Memorystore Memcached instance

SYNOPSIS
    gcloud beta memcache instances apply-software-update
        (INSTANCE : --region=REGION) (--apply-all | --node-ids=[NODE_IDS,...])
        [--async] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To apply software update to nodes 'node-1' and 'node-2' of a Memcached
    instance named 'INSTANCE_ID' in region 'us-central1', run:

        $ gcloud beta memcache instances apply-software-update \
            INSTANCE_ID --node-ids=node-1,node-2 \
            --region=us-central1 \
            --project=PROJECT_ID

    To apply software update to all nodes of a Memcached instance named
    'INSTANCE_ID' in region 'us-central1', run:

        $ gcloud beta memcache instances apply-software-update \
            INSTANCE_ID --apply-all --region=us-central1 \
            --project=PROJECT_ID
```

### gcloud alpha memcache instances apply-software-update

```text
NAME
    gcloud alpha memcache instances apply-software-update - apply software
        update to nodes in a Memorystore Memcached instance

SYNOPSIS
    gcloud alpha memcache instances apply-software-update
        (INSTANCE : --region=REGION) (--apply-all | --node-ids=[NODE_IDS,...])
        [--async] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta memcache instances apply-software-update` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud beta memcache instances apply-software-update` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Memcached region of the instance. |
| `gcloud beta memcache instances apply-software-update` | `--apply-all` | REQUIRED FLAGS | Apply the software update onto all nodes. |
| `gcloud beta memcache instances apply-software-update` | `--node-ids=[NODE_IDS,...]` | REQUIRED FLAGS | Nodes on which to apply the software update. |
| `gcloud beta memcache instances apply-software-update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `apply-software-update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`), also in their descriptions.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/memcache/instances/apply-software-update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
