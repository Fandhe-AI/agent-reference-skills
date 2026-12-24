---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/workspace-key-access/configs
---

# gcloud workspace-key-access configs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta workspace-key-access configs create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUDIENCE`, `GUEST_AUDIENCE`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta workspace-key-access configs create - create a Workspace Key
        Access config

SYNOPSIS
    gcloud beta workspace-key-access configs create
        (CONFIG : --location=LOCATION) --admin-emails=[ADMIN_EMAILS,...]
        --customer-id=CUSTOMER_ID
        --idp-configs=[additionalAudiences=ADDITIONALAUDIENCES],
          [audience=AUDIENCE],
          [idpType=IDPTYPE],[issuer=ISSUER],[jwksUri=JWKSURI]
        --kacls-owner-domains=[KACLS_OWNER_DOMAINS,...]
        [--annotations=[ANNOTATIONS,...]] [--async] [--labels=[LABELS,...]]
        [--request-id=REQUEST_ID] [--tags=[TAGS,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create config my-config with only a Primary IdP, run:

        $ gcloud beta workspace-key-access configs create my-config \
            --location=us --customer-id=C0123abcd \
            --admin-emails=admin@example.com \
            --kacls-owner-domains=example.com \
            --idp-configs=issuer=https://idp.example.com,audience=AUDIENCE,jwksUri=https://idp.example.com/.well-known/jwks.json,idpType=PRIMARY_IDP \
            --project=PROJECT_ID

    To create config my-config with both a Primary IdP and a Guest IdP, run:

        $ gcloud beta workspace-key-access configs create my-config \
            --location=us --customer-id=C0123abcd \
            --admin-emails=admin@example.com \
            --kacls-owner-domains=example.com \
            --idp-configs=issuer=https://idp.example.com,audience=AUDIENCE,jwksUri=https://idp.example.com/.well-known/jwks.json,idpType=PRIMARY_IDP \
            --idp-configs=issuer=https://guest-idp.example.com,audience=GUEST_AUDIENCE,jwksUri=https://guest-idp.example.com/.well-known/jwks.json,idpType=GUEST_IDP \
            --project=PROJECT_ID
```

### gcloud beta workspace-key-access configs delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONFIG_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta workspace-key-access configs delete - delete a Workspace Key
        Access config

SYNOPSIS
    gcloud beta workspace-key-access configs delete
        (CONFIG : --location=LOCATION) [--async] [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete config CONFIG_ID, run:

        $ gcloud beta workspace-key-access configs delete CONFIG_ID \
            --location=us \
            --project=PROJECT_ID
```

### gcloud beta workspace-key-access configs describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONFIG_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta workspace-key-access configs describe - describe a Workspace
        Key Access config

SYNOPSIS
    gcloud beta workspace-key-access configs describe
        (CONFIG : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe config CONFIG_ID, run:

        $ gcloud beta workspace-key-access configs describe CONFIG_ID \
            --location=us \
            --project=PROJECT_ID
```

### gcloud beta workspace-key-access configs list

```text
NAME
    gcloud beta workspace-key-access configs list - list Workspace Key Access
        configs

SYNOPSIS
    gcloud beta workspace-key-access configs list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list configs, run:

        $ gcloud beta workspace-key-access configs list --location=us
```

### gcloud beta workspace-key-access configs update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUDIENCE`, `CONFIG_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta workspace-key-access configs update - update a Workspace Key
        Access config

SYNOPSIS
    gcloud beta workspace-key-access configs update
        (CONFIG : --location=LOCATION) [--admin-emails=[ADMIN_EMAILS,...]]
        [--async] [--kacls-owner-domains=[KACLS_OWNER_DOMAINS,...]]
        [--request-id=REQUEST_ID]
        [--annotations=[ANNOTATIONS,...]
          | --update-annotations=[UPDATE_ANNOTATIONS,...] --clear-annotations
          | --remove-annotations=REMOVE_ANNOTATIONS]
        [--idp-configs=[additionalAudiences=ADDITIONALAUDIENCES],
          [audience=AUDIENCE],
          [idpType=IDPTYPE],[issuer=ISSUER],[jwksUri=JWKSURI]
          | --add-idp-configs=[additionalAudiences=ADDITIONALAUDIENCES],
          [audience=AUDIENCE],
          [idpType=IDPTYPE],[issuer=ISSUER],[jwksUri=JWKSURI]
          --clear-idp-configs
          | --remove-idp-configs=[additionalAudiences=ADDITIONALAUDIENCES],
          [audience=AUDIENCE],
          [idpType=IDPTYPE],[issuer=ISSUER],[jwksUri=JWKSURI]]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS]
        [--tags=[TAGS,...] | --update-tags=[UPDATE_TAGS,...] --clear-tags
          | --remove-tags=REMOVE_TAGS] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update only the Primary IdP (or to remove an existing Guest IdP), run:

        $ gcloud beta workspace-key-access configs update CONFIG_ID \
            --location=us \
            --idp-configs=issuer=https://new-idp.example.com,audience=AUDIENCE,jwksUri=https://new-idp.example.com/.well-known/jwks.json,idpType=PRIMARY_IDP \
            --project=PROJECT_ID

    To update the IdP configurations when both a Primary IdP and a Guest IdP
    are configured, run:

        $ gcloud beta workspace-key-access configs update CONFIG_ID \
            --location=us \
            --idp-configs=issuer=https://idp.example.com,audience=new-primary-audience,jwksUri=https://idp.example.com/.well-known/jwks.json,idpType=PRIMARY_IDP \
            --idp-configs=issuer=https://guest-idp.example.com,audience=new-guest-audience,jwksUri=https://guest-idp.example.com/.well-known/jwks.json,idpType=GUEST_IDP \
            --project=PROJECT_ID

    To update settings such as admin emails or allowed KACLS owner domains
    without modifying IdP configurations, run:

        $ gcloud beta workspace-key-access configs update CONFIG_ID \
            --location=us \
            --admin-emails=admin1@example.com,admin2@example.com \
            --kacls-owner-domains=example.com,partner.example.com \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta workspace-key-access configs create` | `CONFIG` | POSITIONAL ARGUMENTS | ID of the config or fully qualified identifier for the config. |
| `gcloud beta workspace-key-access configs create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the config resource. |
| `gcloud beta workspace-key-access configs create` | `--admin-emails=[ADMIN_EMAILS,...]` | REQUIRED FLAGS | Email addresses of administrators for this Workspace Key Access config. |
| `gcloud beta workspace-key-access configs create` | `--customer-id=CUSTOMER_ID` | REQUIRED FLAGS | Customer ID. |
| `gcloud beta workspace-key-access configs create` | `--idp-configs=[additionalAudiences=ADDITIONALAUDIENCES],[audience=AUDIENCE],[idpType=IDPTYPE],[issuer=ISSUER],[jwksUri=JWKSURI]` | REQUIRED FLAGS | Required, The Identity Provider configurations. |
| `gcloud beta workspace-key-access configs create` | `--kacls-owner-domains=[KACLS_OWNER_DOMAINS,...]` | REQUIRED FLAGS | List of allowed Google Workspace customer domains where the KACLS is registered. |
| `gcloud beta workspace-key-access configs create` | `--annotations=[ANNOTATIONS,...]` | OPTIONAL FLAGS | Annotations as key-value pairs. |
| `gcloud beta workspace-key-access configs create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta workspace-key-access configs create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Labels as key-value pairs. |
| `gcloud beta workspace-key-access configs create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional request ID to identify requests. |
| `gcloud beta workspace-key-access configs create` | `--tags=[TAGS,...]` | OPTIONAL FLAGS | Tag bindings as key-value pairs. |
| `gcloud beta workspace-key-access configs delete` | `CONFIG` | POSITIONAL ARGUMENTS | ID of the config or fully qualified identifier for the config. |
| `gcloud beta workspace-key-access configs delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the config resource. |
| `gcloud beta workspace-key-access configs delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta workspace-key-access configs delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud beta workspace-key-access configs describe` | `CONFIG` | POSITIONAL ARGUMENTS | ID of the config or fully qualified identifier for the config. |
| `gcloud beta workspace-key-access configs describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the config resource. |
| `gcloud beta workspace-key-access configs list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta workspace-key-access configs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta workspace-key-access configs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta workspace-key-access configs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta workspace-key-access configs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta workspace-key-access configs list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta workspace-key-access configs update` | `CONFIG` | POSITIONAL ARGUMENTS | ID of the config or fully qualified identifier for the config. |
| `gcloud beta workspace-key-access configs update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the config resource. |
| `gcloud beta workspace-key-access configs update` | `--admin-emails=[ADMIN_EMAILS,...]` | FLAGS | Email addresses of administrators for this Workspace Key Access config. |
| `gcloud beta workspace-key-access configs update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta workspace-key-access configs update` | `--kacls-owner-domains=[KACLS_OWNER_DOMAINS,...]` | FLAGS | List of allowed Google Workspace customer domains where the KACLS is registered. |
| `gcloud beta workspace-key-access configs update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud beta workspace-key-access configs update` | `--annotations=[ANNOTATIONS,...]` | FLAGS | Set annotations to new value. |
| `gcloud beta workspace-key-access configs update` | `--update-annotations=[UPDATE_ANNOTATIONS,...]` | FLAGS | Update annotations value or add key value pair. |
| `gcloud beta workspace-key-access configs update` | `--clear-annotations` | FLAGS | Clear annotations value and set to empty map. |
| `gcloud beta workspace-key-access configs update` | `--remove-annotations=REMOVE_ANNOTATIONS` | FLAGS | Remove existing value from map annotations. |
| `gcloud beta workspace-key-access configs update` | `--idp-configs=[additionalAudiences=ADDITIONALAUDIENCES],[audience=AUDIENCE],[idpType=IDPTYPE],[issuer=ISSUER],[jwksUri=JWKSURI]` | FLAGS | Set idp\_configs to new value. |
| `gcloud beta workspace-key-access configs update` | `--add-idp-configs=[additionalAudiences=ADDITIONALAUDIENCES],[audience=AUDIENCE],[idpType=IDPTYPE],[issuer=ISSUER],[jwksUri=JWKSURI]` | FLAGS | Add new value to idp\_configs list. |
| `gcloud beta workspace-key-access configs update` | `--clear-idp-configs` | FLAGS | Clear idp\_configs value and set to empty list. |
| `gcloud beta workspace-key-access configs update` | `--remove-idp-configs=[additionalAudiences=ADDITIONALAUDIENCES],[audience=AUDIENCE],[idpType=IDPTYPE],[issuer=ISSUER],[jwksUri=JWKSURI]` | FLAGS | Remove existing value from idp\_configs list. |
| `gcloud beta workspace-key-access configs update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud beta workspace-key-access configs update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud beta workspace-key-access configs update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud beta workspace-key-access configs update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |
| `gcloud beta workspace-key-access configs update` | `--tags=[TAGS,...]` | FLAGS | Set tags to new value. |
| `gcloud beta workspace-key-access configs update` | `--update-tags=[UPDATE_TAGS,...]` | FLAGS | Update tags value or add key value pair. |
| `gcloud beta workspace-key-access configs update` | `--clear-tags` | FLAGS | Clear tags value and set to empty map. |
| `gcloud beta workspace-key-access configs update` | `--remove-tags=REMOVE_TAGS` | FLAGS | Remove existing value from map tags. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is), including the `audience` values in `--idp-configs` (except the new values `new-primary-audience` and `new-guest-audience` in the `update` example), are written as placeholders (`AUDIENCE`, `CONFIG_ID`, `GUEST_AUDIENCE`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/workspace-key-access/configs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
