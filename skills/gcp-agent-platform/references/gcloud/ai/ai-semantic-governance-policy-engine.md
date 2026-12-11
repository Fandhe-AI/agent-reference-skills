---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/semantic-governance-policy-engine
---

# gcloud ai semantic-governance-policy-engine

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ai semantic-governance-policy-engine deprovision

Adapted (not in the official docs): in this help text, the `deprovision` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai semantic-governance-policy-engine deprovision - deprovision the
        semantic governance policy engine

SYNOPSIS
    gcloud ai semantic-governance-policy-engine deprovision --location=LOCATION
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deprovision the semantic governance policy engine, tearing down the
    associated tenant project, GKE cluster, and PSC service attachments. This
    operation is irreversible.

EXAMPLES
    To deprovision the semantic governance policy engine in location
    us-central1, run:

        $ gcloud ai semantic-governance-policy-engine deprovision \
            --location=us-central1 \
            --project=PROJECT_ID

REQUIRED FLAGS
     Location resource - The semantic governance policy engine to deprovision.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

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
    This command uses the aiplatform/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/vertex-ai/

NOTES
    This variant is also available:

        $ gcloud beta ai semantic-governance-policy-engine deprovision
```

### gcloud ai semantic-governance-policy-engine describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai semantic-governance-policy-engine describe - describe the
        semantic governance policy engine config

SYNOPSIS
    gcloud ai semantic-governance-policy-engine describe --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe the semantic governance policy engine config.

EXAMPLES
    To describe the semantic governance policy engine config in location
    us-central1, run:

        $ gcloud ai semantic-governance-policy-engine describe \
            --location=us-central1 \
            --project=PROJECT_ID

REQUIRED FLAGS
     --location=LOCATION
        Cloud location of the semantic governance policy engine.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the aiplatform/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/vertex-ai/

NOTES
    This variant is also available:

        $ gcloud beta ai semantic-governance-policy-engine describe
```

### gcloud ai semantic-governance-policy-engine update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DNS_ZONE_NAME`, `GATEWAY_NAME`, `NETWORK`, `SUBNETWORK`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai semantic-governance-policy-engine update - update the semantic
        governance policy engine config

SYNOPSIS
    gcloud ai semantic-governance-policy-engine update --location=LOCATION
        [--async] [--gateway-config=GATEWAY_CONFIG] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the semantic governance policy engine config.

EXAMPLES
    To add or update a gateway config named GATEWAY_NAME on the semantic
    governance policy engine in location us-central1, run:

        $ gcloud ai semantic-governance-policy-engine update \
            --location=us-central1 \
            --gateway-config=name=GATEWAY_NAME,network=projects/PROJECT_ID/global/networks/NETWORK,subnetwork=projects/PROJECT_ID/regions/us-central1/subnetworks/SUBNETWORK,dns-zone-name=DNS_ZONE_NAME \
            --project=PROJECT_ID

REQUIRED FLAGS
     Location resource - The semantic governance policy engine config. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --gateway-config=GATEWAY_CONFIG
        Configuration for a single gateway. The value is a comma-separated list
        of key-value pairs. For example:
        name=mygateway,network=net,subnetwork=subnet,dns-zone-name=dns

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the aiplatform/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/vertex-ai/

NOTES
    This variant is also available:

        $ gcloud beta ai semantic-governance-policy-engine update
```

### gcloud beta ai semantic-governance-policy-engine deprovision

```text
NAME
    gcloud beta ai semantic-governance-policy-engine deprovision - deprovision
        the semantic governance policy engine

SYNOPSIS
    gcloud beta ai semantic-governance-policy-engine deprovision
        --location=LOCATION [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai semantic-governance-policy-engine describe

```text
NAME
    gcloud beta ai semantic-governance-policy-engine describe - describe the
        semantic governance policy engine config

SYNOPSIS
    gcloud beta ai semantic-governance-policy-engine describe
        --location=LOCATION [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai semantic-governance-policy-engine update

```text
NAME
    gcloud beta ai semantic-governance-policy-engine update - update the
        semantic governance policy engine config

SYNOPSIS
    gcloud beta ai semantic-governance-policy-engine update --location=LOCATION
        [--async] [--gateway-config=GATEWAY_CONFIG] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ai semantic-governance-policy-engine deprovision` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud ai semantic-governance-policy-engine deprovision` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud ai semantic-governance-policy-engine describe` | `--location=LOCATION` | REQUIRED FLAGS | Cloud location of the semantic governance policy engine. |
| `gcloud ai semantic-governance-policy-engine update` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud ai semantic-governance-policy-engine update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud ai semantic-governance-policy-engine update` | `--gateway-config=GATEWAY_CONFIG` | OPTIONAL FLAGS | Configuration for a single gateway. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `deprovision` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is), including the values of keys such as `name` and `network` in `--gateway-config=key=value,...` are written as placeholders (`DNS_ZONE_NAME`, `GATEWAY_NAME`, `NETWORK`, `SUBNETWORK`), also in their descriptions.
- Corrected from the official docs: the `update` example passes `dns-zone-name=my-zone.example.com.` in `--gateway-config`, a DNS name, but the Discovery document of `aiplatform` v1 describes `GoogleCloudAiplatformV1GatewayConfig.dnsZoneName` as "Name of the private Cloud DNS managed zone in which to create the gateway's A-record. This is the managed zone's own name, not its DNS name", so this page writes the placeholder `DNS_ZONE_NAME` for the name of the zone (Adapted). The same schema gives `network` and `subnetwork` as URIs ("Format: projects/{project}/global/networks/{network}" and "Format: projects/{project}/regions/{region}/subnetworks/{subnetwork}"), and `util.py` in `command_lib/ai/semantic_governance_policies` of Google Cloud CLI 593.0.0 passes the values of `--gateway-config` to the API as they are, so this page writes them in that form, with `PROJECT_ID`, the region of the example's `--location` (`us-central1`) and the placeholders `NETWORK` and `SUBNETWORK` (`network=projects/PROJECT_ID/global/networks/NETWORK`, `subnetwork=projects/PROJECT_ID/regions/us-central1/subnetworks/SUBNETWORK`) (Adapted).
- Launch stage: semantic governance is in Preview (the source: subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support), although Google Cloud CLI 593.0.0 has the commands in the GA track (`gcloud ai semantic-governance-policies`, `gcloud ai semantic-governance-policy-engine`) as well as in beta; the release track of a gcloud command is not the launch stage of the feature. See [semantic-governance-overview.md](../../agent-gateway-governance/semantic-governance-overview.md) of this skill. Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview (retrieved 2026-11-21).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/semantic-governance-policy-engine (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
