---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/firewall-endpoints/create
---

# gcloud network-security firewall-endpoints create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-security firewall-endpoints create

Adapted (not in the official docs): in this help text, the `create` example names the existing resources with placeholders (`ORGANIZATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security firewall-endpoints create - create a Firewall Plus
        endpoint

SYNOPSIS
    gcloud network-security firewall-endpoints create
        (FIREWALL_ENDPOINT : --organization=ORGANIZATION --zone=ZONE) [--async]
        [--billing-project=BILLING_PROJECT] [--block-partial-http]
        [--content-cloud-region=CONTENT_CLOUD_REGION]
        [--description=DESCRIPTION] [--enable-jumbo-frames] [--enable-wildfire]
        [--enable-wildfire-analysis-logging] [--labels=[KEY=VALUE,...]]
        [--location=LOCATION] [--max-wait=MAX_WAIT; default="60m"]
        [--wildfire-analysis-action=WILDFIRE_ANALYSIS_ACTION]
        [--wildfire-analysis-timeout=WILDFIRE_ANALYSIS_TIMEOUT]
        [--wildfire-lookup-action=WILDFIRE_LOOKUP_ACTION]
        [--wildfire-lookup-timeout=WILDFIRE_LOOKUP_TIMEOUT]
        [--wildfire-region=WILDFIRE_REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a firewall endpoint. Successful creation of an endpoint results in
    an endpoint in READY state. Check the progress of endpoint creation by
    using gcloud network-security firewall-endpoints list.

    For more examples, refer to the EXAMPLES section below.

EXAMPLES
    To create a firewall endpoint called my-endpoint, in zone us-central1-a and
    organization ID ORGANIZATION_ID, run:

        $ gcloud network-security firewall-endpoints create my-endpoint \
            --zone=us-central1-a --organization=ORGANIZATION_ID

POSITIONAL ARGUMENTS
     Firewall endpoint resource - Firewall Plus. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument FIREWALL_ENDPOINT on the command line with a
        fully specified name;
      * set the property core/project. This resource can be one of the
        following types:
        [networksecurity.organizations.locations.firewallEndpoints,
        networksecurity.projects.locations.firewallEndpoints].

     This must be specified.

       FIREWALL_ENDPOINT
          ID of the firewall endpoint or fully qualified identifier for the
          firewall endpoint.

          To set the endpoint-name attribute:
          + provide the argument FIREWALL_ENDPOINT on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --organization=ORGANIZATION
          Organization ID of the firewall endpoint.

          To set the organization attribute:
          + provide the argument FIREWALL_ENDPOINT on the command line with a
            fully specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [networksecurity.organizations.locations.firewallEndpoints].

       --zone=ZONE
          Zone of the firewall endpoint.

          To set the zone attribute:
          + provide the argument FIREWALL_ENDPOINT on the command line with a
            fully specified name;
          + provide the argument --zone on the command line;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --billing-project=BILLING_PROJECT
        The Google Cloud project ID to use for API enablement check, quota, and
        endpoint uptime billing. Overrides the default billing/quota_project
        property value for this command invocation.

     --block-partial-http
        Block HTTP partial responses. Defaults to false. Use
        --block-partial-http to enable. To disable, use
        --no-block-partial-http.

     --content-cloud-region=CONTENT_CLOUD_REGION
        The content cloud region the endpoint will use. Defaults to the nearest
        available region.

     --description=DESCRIPTION
        Description of the endpoint

     --enable-jumbo-frames
        Enable jumbo frames for the firewall endpoint. To disable jumbo frames,
        use --no-enable-jumbo-frames.

     --enable-wildfire
        Enable WildFire functionality on the endpoint. Use --enable-wildfire to
        enable. To disable, use --no-enable-wildfire.

     --enable-wildfire-analysis-logging
        Enable WildFire inline cloud analysis submission timeout logging. This
        is enabled by default. Use --no-enable-wildfire-analysis-logging to
        disable.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --location=LOCATION
        Location of the endpoint

     --max-wait=MAX_WAIT; default="60m"
        Time to synchronously wait for the operation to complete, after which
        the operation continues asynchronously. Ignored if --no-async isn't
        specified. See $ gcloud topic datetimes for information on time
        formats.

     --wildfire-analysis-action=WILDFIRE_ANALYSIS_ACTION
        The action to take on WildFire inline cloud analysis timeout.
        WILDFIRE_ANALYSIS_ACTION must be one of: ALLOW, DENY.

     --wildfire-analysis-timeout=WILDFIRE_ANALYSIS_TIMEOUT
        The timeout (in milliseconds) on a file being held while WildFire
        inline cloud analysis is performed.

     --wildfire-lookup-action=WILDFIRE_LOOKUP_ACTION
        The action to take on WildFire real time signature lookup timeout.
        WILDFIRE_LOOKUP_ACTION must be one of: ALLOW, DENY.

     --wildfire-lookup-timeout=WILDFIRE_LOOKUP_TIMEOUT
        The timeout (in milliseconds) to hold a file while the WildFire real
        time signature cloud performs a signature lookup.

     --wildfire-region=WILDFIRE_REGION
        The region WildFire submissions from this endpoint will be sent to for
        analysis by WildFire. Defaults to the nearest available region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha network-security firewall-endpoints create

        $ gcloud beta network-security firewall-endpoints create
```

### gcloud beta network-security firewall-endpoints create

```text
NAME
    gcloud beta network-security firewall-endpoints create - create a Firewall
        Plus endpoint

SYNOPSIS
    gcloud beta network-security firewall-endpoints create
        (FIREWALL_ENDPOINT : --organization=ORGANIZATION --zone=ZONE) [--async]
        [--billing-project=BILLING_PROJECT] [--block-partial-http]
        [--content-cloud-region=CONTENT_CLOUD_REGION]
        [--description=DESCRIPTION] [--enable-jumbo-frames] [--enable-wildfire]
        [--enable-wildfire-analysis-logging] [--labels=[KEY=VALUE,...]]
        [--location=LOCATION] [--max-wait=MAX_WAIT; default="60m"]
        [--wildfire-analysis-action=WILDFIRE_ANALYSIS_ACTION]
        [--wildfire-analysis-timeout=WILDFIRE_ANALYSIS_TIMEOUT]
        [--wildfire-lookup-action=WILDFIRE_LOOKUP_ACTION]
        [--wildfire-lookup-timeout=WILDFIRE_LOOKUP_TIMEOUT]
        [--wildfire-region=WILDFIRE_REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security firewall-endpoints create

```text
NAME
    gcloud alpha network-security firewall-endpoints create - create a Firewall
        Plus endpoint

SYNOPSIS
    gcloud alpha network-security firewall-endpoints create
        (FIREWALL_ENDPOINT : --organization=ORGANIZATION --zone=ZONE) [--async]
        [--billing-project=BILLING_PROJECT] [--block-partial-http]
        [--content-cloud-region=CONTENT_CLOUD_REGION]
        [--description=DESCRIPTION] [--enable-jumbo-frames] [--enable-wildfire]
        [--enable-wildfire-analysis-logging] [--labels=[KEY=VALUE,...]]
        [--location=LOCATION] [--max-wait=MAX_WAIT; default="60m"]
        [--target-firewall-attachment=TARGET_FIREWALL_ATTACHMENT]
        [--wildfire-analysis-action=WILDFIRE_ANALYSIS_ACTION]
        [--wildfire-analysis-timeout=WILDFIRE_ANALYSIS_TIMEOUT]
        [--wildfire-lookup-action=WILDFIRE_LOOKUP_ACTION]
        [--wildfire-lookup-timeout=WILDFIRE_LOOKUP_TIMEOUT]
        [--wildfire-region=WILDFIRE_REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-security firewall-endpoints create` | `FIREWALL_ENDPOINT` | POSITIONAL ARGUMENTS | ID of the firewall endpoint or fully qualified identifier for the firewall endpoint. |
| `gcloud network-security firewall-endpoints create` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID of the firewall endpoint. |
| `gcloud network-security firewall-endpoints create` | `--zone=ZONE` | POSITIONAL ARGUMENTS | Zone of the firewall endpoint. |
| `gcloud network-security firewall-endpoints create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security firewall-endpoints create` | `--billing-project=BILLING_PROJECT` | FLAGS | The Google Cloud project ID to use for API enablement check, quota, and endpoint uptime billing. |
| `gcloud network-security firewall-endpoints create` | `--block-partial-http` | FLAGS | Block HTTP partial responses. |
| `gcloud network-security firewall-endpoints create` | `--content-cloud-region=CONTENT_CLOUD_REGION` | FLAGS | The content cloud region the endpoint will use. |
| `gcloud network-security firewall-endpoints create` | `--description=DESCRIPTION` | FLAGS | Description of the endpoint |
| `gcloud network-security firewall-endpoints create` | `--enable-jumbo-frames` | FLAGS | Enable jumbo frames for the firewall endpoint. |
| `gcloud network-security firewall-endpoints create` | `--enable-wildfire` | FLAGS | Enable WildFire functionality on the endpoint. |
| `gcloud network-security firewall-endpoints create` | `--enable-wildfire-analysis-logging` | FLAGS | Enable WildFire inline cloud analysis submission timeout logging. |
| `gcloud network-security firewall-endpoints create` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud network-security firewall-endpoints create` | `--location=LOCATION` | FLAGS | Location of the endpoint |
| `gcloud network-security firewall-endpoints create` | `--max-wait=MAX_WAIT` | FLAGS | Time to synchronously wait for the operation to complete, after which the operation continues asynchronously. Default: "60m". |
| `gcloud network-security firewall-endpoints create` | `--wildfire-analysis-action=WILDFIRE_ANALYSIS_ACTION` | FLAGS | The action to take on WildFire inline cloud analysis timeout. |
| `gcloud network-security firewall-endpoints create` | `--wildfire-analysis-timeout=WILDFIRE_ANALYSIS_TIMEOUT` | FLAGS | The timeout (in milliseconds) on a file being held while WildFire inline cloud analysis is performed. |
| `gcloud network-security firewall-endpoints create` | `--wildfire-lookup-action=WILDFIRE_LOOKUP_ACTION` | FLAGS | The action to take on WildFire real time signature lookup timeout. |
| `gcloud network-security firewall-endpoints create` | `--wildfire-lookup-timeout=WILDFIRE_LOOKUP_TIMEOUT` | FLAGS | The timeout (in milliseconds) to hold a file while the WildFire real time signature cloud performs a signature lookup. |
| `gcloud network-security firewall-endpoints create` | `--wildfire-region=WILDFIRE_REGION` | FLAGS | The region WildFire submissions from this endpoint will be sent to for analysis by WildFire. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`ORGANIZATION_ID`), also in their descriptions; replace them with your values.
- Text taken verbatim (except the IAM policy examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the IAM policy examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/firewall-endpoints/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
