---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/org-security-policies/update
---

# gcloud compute org-security-policies update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute org-security-policies update

Adapted (not in the official docs): in this help text, the `update` example names the existing resources with placeholders (`SECURITY_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute org-security-policies update - update a Compute Engine
        organization security policy

SYNOPSIS
    gcloud compute org-security-policies update SECURITY_POLICY
        [--description=DESCRIPTION]
        [--json-custom-content-types=[CONTENT_TYPE,...]]
        [--json-parsing=JSON_PARSING] [--log-level=LOG_LEVEL]
        [--organization=ORGANIZATION]
        [--user-ip-request-headers=[USER_IP_REQUEST_HEADER,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute org-security-policies update is used to update organization
    security policies. An organization security policy is a set of rules that
    controls access to various resources.

EXAMPLES
    To update an organization security policy with ID SECURITY_POLICY_ID to change the
    description to New description, run:

        $ gcloud compute org-security-policies update SECURITY_POLICY_ID \
            --description='New description'

POSITIONAL ARGUMENTS
     SECURITY_POLICY
        Short name or system-generated numeric ID of the organization security
        policy to update. This value must be a single identifier (for example,
        my-org-policy, which requires --organization, or 1234567890).

FLAGS
     --description=DESCRIPTION
        An optional, textual description for the organization security policy.

     --json-custom-content-types=[CONTENT_TYPE,...]
        Comma-separated list of user-defined HTTP Content-Type header values
        that trigger JSON parsing for preconfigured Web Application Firewall
        (WAF) rules. This flag is only applicable when JSON parsing is enabled
        on the policy, such as when using --json-parsing=STANDARD. When
        formatting each header value, specify only the exact MIME type and
        subtype (for example, application/vnd.api+json), and explicitly exclude
        any trailing HTTP parameters such as charset or boundaries.

     --json-parsing=JSON_PARSING
        The JSON parsing behavior for this rule. Must be one of the following
        values: [DISABLED, STANDARD, STANDARD_WITH_GRAPHQL]. JSON_PARSING must
        be one of: DISABLED, STANDARD, STANDARD_WITH_GRAPHQL.

     --log-level=LOG_LEVEL
        The level of detail to display for WAF logging. LOG_LEVEL must be one
        of: NORMAL, VERBOSE.

     --organization=ORGANIZATION
        Organization in which the organization security policy is to be
        updated. Must be set if SECURITY_POLICY is the short name.

     --user-ip-request-headers=[USER_IP_REQUEST_HEADER,...]
        A comma-separated list of request header names to use for resolving the
        caller's user IP address.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute org-security-policies update

        $ gcloud beta compute org-security-policies update
```

### gcloud beta compute org-security-policies update

```text
NAME
    gcloud beta compute org-security-policies update - update a Compute Engine
        organization security policy

SYNOPSIS
    gcloud beta compute org-security-policies update SECURITY_POLICY
        [--description=DESCRIPTION]
        [--json-custom-content-types=[CONTENT_TYPE,...]]
        [--json-parsing=JSON_PARSING] [--log-level=LOG_LEVEL]
        [--organization=ORGANIZATION]
        [--user-ip-request-headers=[USER_IP_REQUEST_HEADER,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute org-security-policies update

```text
NAME
    gcloud alpha compute org-security-policies update - update a Compute Engine
        organization security policy

SYNOPSIS
    gcloud alpha compute org-security-policies update SECURITY_POLICY
        [--description=DESCRIPTION]
        [--json-custom-content-types=[CONTENT_TYPE,...]]
        [--json-parsing=JSON_PARSING] [--log-level=LOG_LEVEL]
        [--organization=ORGANIZATION]
        [--user-ip-request-headers=[USER_IP_REQUEST_HEADER,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute org-security-policies update` | `SECURITY_POLICY` | POSITIONAL ARGUMENTS | Short name or system-generated numeric ID of the organization security policy to update. |
| `gcloud compute org-security-policies update` | `--description=DESCRIPTION` | FLAGS | An optional, textual description for the organization security policy. |
| `gcloud compute org-security-policies update` | `--json-custom-content-types=[CONTENT_TYPE,...]` | FLAGS | Comma-separated list of user-defined HTTP Content-Type header values that trigger JSON parsing for preconfigured Web Application Firewall (WAF) rules. |
| `gcloud compute org-security-policies update` | `--json-parsing=JSON_PARSING` | FLAGS | The JSON parsing behavior for this rule. |
| `gcloud compute org-security-policies update` | `--log-level=LOG_LEVEL` | FLAGS | The level of detail to display for WAF logging. |
| `gcloud compute org-security-policies update` | `--organization=ORGANIZATION` | FLAGS | Organization in which the organization security policy is to be updated. |
| `gcloud compute org-security-policies update` | `--user-ip-request-headers=[USER_IP_REQUEST_HEADER,...]` | FLAGS | A comma-separated list of request header names to use for resolving the caller's user IP address. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`SECURITY_POLICY_ID`), also in their descriptions; replace them with your values, and check the target first with `gcloud compute org-security-policies describe`, with the same policy ID and organization as the change. The command is scoped by the policy ID or `--organization`, not by `--project`, so no `--project` is added.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/org-security-policies/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
