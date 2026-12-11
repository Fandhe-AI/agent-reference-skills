---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/zone-management/identity-providers
---

# gcloud zone-management identity-providers

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha zone-management identity-providers create

```text
NAME
    gcloud alpha zone-management identity-providers create - creates an
        identity provider for a Google Destributed Cloud zone

SYNOPSIS
    gcloud alpha zone-management identity-providers create
        (IDENTITY_PROVIDER : --location=LOCATION --organization=ORGANIZATION)
        --zone=ZONE (--oidc-config=OIDC_CONFIG | --saml-config=SAML_CONFIG)
        [--async] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create an OIDC identity provider called sample-identity-provider in
    organization sample-org, location us-central1 with the contents of
    test-config.json on zone us-central1-edge-sample-zone:

        $ gcloud alpha zone-management identity-providers create \
            sample-identity-provider --location=us-central1 \
            --organization=sample-org --oidc-config=test-config.json \
            --zone=us-central1-edge-sample-zone
```

### gcloud alpha zone-management identity-providers delete

Adapted (not in the official docs): in this help text, the `delete` example drops the duplicated `delete` before the positional argument (see Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha zone-management identity-providers delete - delete an identity
        provider on a Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha zone-management identity-providers delete
        (IDENTITY_PROVIDER : --location=LOCATION --organization=ORGANIZATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an identity provider called sample-identity-provider in
    organization sample-org, location us-central1:

        $ gcloud alpha zone-management identity-providers delete \
            sample-identity-provider --location=us-central1 \
            --organization=sample-org
```

### gcloud alpha zone-management identity-providers describe

```text
NAME
    gcloud alpha zone-management identity-providers describe - describes an
        identity provider on a Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha zone-management identity-providers describe
        (IDENTITY_PROVIDER : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe an identity provider called sample-identity-provider in
    organization sample-org, location us-central1:

        $ gcloud alpha zone-management identity-providers describe \
            sample-identity-provider --location=us-central1 \
            --organization=sample-org
```

### gcloud alpha zone-management identity-providers list

```text
NAME
    gcloud alpha zone-management identity-providers list - list identity
        providers created on Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha zone-management identity-providers list
        (--location=LOCATION : --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list identity providers in organization sample-org, location
    us-central1, run:

        $ gcloud alpha zone-management identity-providers list \
            --location=us-central1 --organization=sample-org
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha zone-management identity-providers create` | `IDENTITY_PROVIDER` | POSITIONAL ARGUMENTS | ID of the identityProvider or fully qualified identifier for the identityProvider. |
| `gcloud alpha zone-management identity-providers create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud alpha zone-management identity-providers create` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization name. |
| `gcloud alpha zone-management identity-providers create` | `--zone=ZONE` | REQUIRED FLAGS | Google Distributed Cloud zone name. |
| `gcloud alpha zone-management identity-providers create` | `--oidc-config=OIDC_CONFIG` | REQUIRED FLAGS | OIDC Identity Provider configuration file. |
| `gcloud alpha zone-management identity-providers create` | `--saml-config=SAML_CONFIG` | REQUIRED FLAGS | SAML Identity Provider configuration file. |
| `gcloud alpha zone-management identity-providers create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha zone-management identity-providers delete` | `IDENTITY_PROVIDER` | POSITIONAL ARGUMENTS | ID of the identityProvider or fully qualified identifier for the identityProvider. |
| `gcloud alpha zone-management identity-providers delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud alpha zone-management identity-providers delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization name. |
| `gcloud alpha zone-management identity-providers delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha zone-management identity-providers describe` | `IDENTITY_PROVIDER` | POSITIONAL ARGUMENTS | ID of the identityProvider or fully qualified identifier for the identityProvider. |
| `gcloud alpha zone-management identity-providers describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud alpha zone-management identity-providers describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization name. |
| `gcloud alpha zone-management identity-providers list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha zone-management identity-providers list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The organization name. |
| `gcloud alpha zone-management identity-providers list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha zone-management identity-providers list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha zone-management identity-providers list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha zone-management identity-providers list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha zone-management identity-providers list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: the `gcloud alpha zone-management identity-providers delete` example in `gcloud help` (alpha, retrieved 2026-12-01) repeats `delete` (`... identity-providers delete delete sample-identity-provider ...`), which passes `delete` as a second positional argument; the SYNOPSIS takes a single `IDENTITY_PROVIDER`, so the example here has one `delete`.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/zone-management/identity-providers (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
