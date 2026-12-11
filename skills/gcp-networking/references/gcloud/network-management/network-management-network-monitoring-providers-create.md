---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-management/network-monitoring-providers/create
---

# gcloud network-management network-monitoring-providers create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-management network-monitoring-providers create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-management network-monitoring-providers create - create a
        Network Monitoring Provider

SYNOPSIS
    gcloud network-management network-monitoring-providers create
        (NETWORK_MONITORING_PROVIDER : --location=LOCATION)
        --provider-type=PROVIDER_TYPE [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Network Monitoring Provider.

    To create this resource for the first time in a Google Cloud project, you
    must use the Cloud Console to accept the Broadcom Terms of Service (TOS).

    Note: The only supported location for these resources is global.

EXAMPLES
    To create a Network Monitoring Provider my-provider-id of type EXTERNAL,
    run:

        $ gcloud network-management network-monitoring-providers create \
            my-provider-id --location=global --provider-type=EXTERNAL \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NetworkMonitoringProvider resource - Identifier. Name of the resource.
     Format:
     projects/{project}/locations/{location}/networkMonitoringProviders/{network_monitoring_provider}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument network_monitoring_provider on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NETWORK_MONITORING_PROVIDER
          ID of the networkMonitoringProvider or fully qualified identifier for
          the networkMonitoringProvider.

          To set the network_monitoring_provider attribute:
          + provide the argument network_monitoring_provider on the command
            line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the networkMonitoringProvider resource.

          To set the location attribute:
          + provide the argument network_monitoring_provider on the command
            line with a fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --provider-type=PROVIDER_TYPE
        Type of the NetworkMonitoringProvider. PROVIDER_TYPE must be (only one
        value is supported):

         external
            External provider.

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
    This command uses the networkmanagement/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/

NOTES
    This variant is also available:

        $ gcloud alpha network-management network-monitoring-providers create
```

### gcloud alpha network-management network-monitoring-providers create

```text
NAME
    gcloud alpha network-management network-monitoring-providers create -
        create a Network Monitoring Provider

SYNOPSIS
    gcloud alpha network-management network-monitoring-providers create
        (NETWORK_MONITORING_PROVIDER : --location=LOCATION)
        --provider-type=PROVIDER_TYPE [--async] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-management network-monitoring-providers create` | `NETWORK_MONITORING_PROVIDER` | POSITIONAL ARGUMENTS | ID of the networkMonitoringProvider or fully qualified identifier for the networkMonitoringProvider. |
| `gcloud network-management network-monitoring-providers create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the networkMonitoringProvider resource. |
| `gcloud network-management network-monitoring-providers create` | `--provider-type=PROVIDER_TYPE` | REQUIRED FLAGS | Type of the NetworkMonitoringProvider. |
| `gcloud network-management network-monitoring-providers create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-management/network-monitoring-providers/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
