---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beyondcorp/security-gateways/delete
---

# gcloud beyondcorp security-gateways delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beyondcorp security-gateways delete

Adapted (not in the official docs): in this help text, the `gcloud beyondcorp security-gateways delete` example adds the arguments that the SYNOPSIS requires (`SECURITY_GATEWAY --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beyondcorp security-gateways delete - delete securityGateways

SYNOPSIS
    gcloud beyondcorp security-gateways delete
        (SECURITY_GATEWAY : --location=LOCATION) [--async]
        [--request-id=REQUEST_ID] [--validate-only] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a securityGateway

EXAMPLES
    To delete the securityGateway, run:

        $ gcloud beyondcorp security-gateways delete SECURITY_GATEWAY --location=LOCATION --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SecurityGateway resource - BeyondCorp SecurityGateway name using the form:
     projects/{project_id}/locations/{location_id}/securityGateways/{security_gateway_id}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument security_gateway on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SECURITY_GATEWAY
          ID of the securityGateway or fully qualified identifier for the
          securityGateway.

          To set the security_gateway attribute:
          + provide the argument security_gateway on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the securityGateway resource. We support only
          global location.

          To set the location attribute:
          + provide the argument security_gateway on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes after the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

     --validate-only
        If set, validates request by executing a dry-run which would not alter
        the resource in any way.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the beyondcorp/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/

NOTES
    This variant is also available:

        $ gcloud beta beyondcorp security-gateways delete
```

### gcloud beta beyondcorp security-gateways delete

```text
NAME
    gcloud beta beyondcorp security-gateways delete - delete securityGateways

SYNOPSIS
    gcloud beta beyondcorp security-gateways delete
        (SECURITY_GATEWAY : --location=LOCATION) [--async]
        [--request-id=REQUEST_ID] [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beyondcorp security-gateways delete` | `SECURITY_GATEWAY` | POSITIONAL ARGUMENTS | ID of the securityGateway or fully qualified identifier for the securityGateway. |
| `gcloud beyondcorp security-gateways delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the securityGateway resource. |
| `gcloud beyondcorp security-gateways delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beyondcorp security-gateways delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud beyondcorp security-gateways delete` | `--validate-only` | FLAGS | If set, validates request by executing a dry-run which would not alter the resource in any way. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples that give only the command): the example of `gcloud beyondcorp security-gateways delete` (added: `SECURITY_GATEWAY --location=LOCATION`) in `gcloud help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Incomplete example: the example gives only the command; gcloud 593.0.0 fails with "argument (SECURITY_GATEWAY : --location=LOCATION): Must be specified.". Add the required arguments (see SYNOPSIS and FLAGS on this page).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beyondcorp/security-gateways/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
