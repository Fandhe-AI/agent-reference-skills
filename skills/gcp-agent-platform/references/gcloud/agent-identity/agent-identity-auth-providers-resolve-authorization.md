---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/agent-identity/auth-providers/resolve-authorization
---

# gcloud agent-identity auth-providers resolve-authorization

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta agent-identity auth-providers resolve-authorization

```text
NAME
    gcloud beta agent-identity auth-providers resolve-authorization - resolve
        authorization for a user on an auth provider

SYNOPSIS
    gcloud beta agent-identity auth-providers resolve-authorization
        (AUTH_PROVIDER : --location=LOCATION) --client-user-id=CLIENT_USER_ID
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To resolve authorization for client user 'my-user' on auth provider
    'my-auth-provider' in location 'us-central1' and project 'my-project', run:

        $ gcloud beta agent-identity auth-providers resolve-authorization \
            my-auth-provider --client-user-id=my-user \
            --location=us-central1 --project=my-project
```

### gcloud alpha agent-identity auth-providers resolve-authorization

```text
NAME
    gcloud alpha agent-identity auth-providers resolve-authorization - resolve
        authorization for a user on an auth provider

SYNOPSIS
    gcloud alpha agent-identity auth-providers resolve-authorization
        (AUTH_PROVIDER : --location=LOCATION) --client-user-id=CLIENT_USER_ID
        [GCLOUD_WIDE_FLAG ...]
```

## Notes

- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-26), like the rest of the help text.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/agent-identity/auth-providers/resolve-authorization (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
