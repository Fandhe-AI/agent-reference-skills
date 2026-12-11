---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/network-interfaces/delete
---

# gcloud compute instances network-interfaces delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances network-interfaces delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute instances network-interfaces delete - delete a Dynamic
        Network Interface from a Compute Engine instance

SYNOPSIS
    gcloud compute instances network-interfaces delete INSTANCE_NAME
        --network-interface=NETWORK_INTERFACE [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instances network-interfaces delete deletes a Dynamic
    Network Interface from a Compute Engine instance.

EXAMPLES
    To delete a Dynamic Network Interface from a Compute Engine instance, run:

        $ gcloud compute instances network-interfaces delete instance-name \
            --network-interface=nic1.2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE_NAME
        Name of the instance to operate on. For details on valid instance
        names, refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

REQUIRED FLAGS
     --network-interface=NETWORK_INTERFACE
        The name of the network interface to delete, e.g. nic1.2

OPTIONAL FLAGS
     --zone=ZONE
        Zone of the instance to operate on. If not specified, you might be
        prompted to select a zone (interactive mode only). gcloud attempts to
        identify the appropriate zone by searching for resources in your
        currently active project. If the zone cannot be determined, gcloud
        prompts you for a selection with all available Google Cloud Platform
        zones.

        To avoid prompting when this flag is omitted, the user can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute instances network-interfaces delete

        $ gcloud beta compute instances network-interfaces delete
```

### gcloud beta compute instances network-interfaces delete

```text
NAME
    gcloud beta compute instances network-interfaces delete - delete a Dynamic
        Network Interface from a Compute Engine instance

SYNOPSIS
    gcloud beta compute instances network-interfaces delete INSTANCE_NAME
        --network-interface=NETWORK_INTERFACE [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances network-interfaces delete

```text
NAME
    gcloud alpha compute instances network-interfaces delete - delete a Dynamic
        Network Interface from a Compute Engine instance

SYNOPSIS
    gcloud alpha compute instances network-interfaces delete INSTANCE_NAME
        --network-interface=NETWORK_INTERFACE [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instances network-interfaces delete` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to operate on. |
| `gcloud compute instances network-interfaces delete` | `--network-interface=NETWORK_INTERFACE` | REQUIRED FLAGS | The name of the network interface to delete, e.g. nic1.2 |
| `gcloud compute instances network-interfaces delete` | `--zone=ZONE` | OPTIONAL FLAGS | Zone of the instance to operate on. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: the help puts the `gcloud compute instances network-interfaces delete` example on the same line as the sentence before it ("... run:        $ gcloud compute instances network-interfaces delete ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/network-interfaces/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
