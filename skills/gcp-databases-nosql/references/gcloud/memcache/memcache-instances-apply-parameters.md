---
source: https://docs.cloud.google.com/sdk/gcloud/reference/memcache/instances/apply-parameters
---

# gcloud memcache instances apply-parameters

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud memcache instances apply-parameters

Adapted (not in the official docs): in this help text, the `apply-parameters` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INSTANCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud memcache instances apply-parameters - apply parameter update to
        nodes in a Memorystore Memcached instance

SYNOPSIS
    gcloud memcache instances apply-parameters (INSTANCE : --region=REGION)
        (--apply-all | --node-ids=[NODE_IDS,...]) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Apply a parameter update to nodes in a Memcached instance from the current
    configuration parameters staged in the instance metadata.

    Applying a parameter update to a node causes a full cache flush on that
    node.

EXAMPLES
    To apply parameter update to nodes 'node-1' and 'node-2' of a Memcached
    instance named 'INSTANCE_ID' in region 'us-central1', run:

        $ gcloud memcache instances apply-parameters INSTANCE_ID \
            --node-ids=node-1,node-2 --region=us-central1 \
            --project=PROJECT_ID

    To apply parameter update to all nodes of a Memcached instance named
    'INSTANCE_ID' in region 'us-central1', run:

        $ gcloud memcache instances apply-parameters INSTANCE_ID \
            --apply-all --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - Arguments and flags that specify the Memcached
     instance on which to apply parameter update. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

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

       --region=REGION
          The name of the Memcached region of the instance. Overrides the
          default memcache/region property value for this command invocation.

          To set the region attribute:
          + provide the argument instance on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property memcache/region.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --apply-all
          Apply the parameter update onto all nodes.

       --node-ids=[NODE_IDS,...]
          Nodes on which to apply the parameter update.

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
    This command uses the memcache/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/memorystore/

NOTES
    These variants are also available:

        $ gcloud alpha memcache instances apply-parameters

        $ gcloud beta memcache instances apply-parameters
```

### gcloud beta memcache instances apply-parameters

```text
NAME
    gcloud beta memcache instances apply-parameters - apply parameter update to
        nodes in a Memorystore Memcached instance

SYNOPSIS
    gcloud beta memcache instances apply-parameters
        (INSTANCE : --region=REGION) (--apply-all | --node-ids=[NODE_IDS,...])
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha memcache instances apply-parameters

```text
NAME
    gcloud alpha memcache instances apply-parameters - apply parameter update
        to nodes in a Memorystore Memcached instance

SYNOPSIS
    gcloud alpha memcache instances apply-parameters
        (INSTANCE : --region=REGION) (--apply-all | --node-ids=[NODE_IDS,...])
        [--async] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud memcache instances apply-parameters` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud memcache instances apply-parameters` | `--region=REGION` | POSITIONAL ARGUMENTS | The name of the Memcached region of the instance. |
| `gcloud memcache instances apply-parameters` | `--apply-all` | REQUIRED FLAGS | Apply the parameter update onto all nodes. |
| `gcloud memcache instances apply-parameters` | `--node-ids=[NODE_IDS,...]` | REQUIRED FLAGS | Nodes on which to apply the parameter update. |
| `gcloud memcache instances apply-parameters` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `apply-parameters` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`INSTANCE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/memcache/instances/apply-parameters (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
