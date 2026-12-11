---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/storage/ftp
---

# gcloud storage ftp

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha storage ftp servers create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and replaces the allow-all range `0.0.0.0/0` with the `ALLOWED_CIDR_BLOCK` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha storage ftp servers create - create a new Cloud FTP server

SYNOPSIS
    gcloud alpha storage ftp servers create SERVER_ID --access-type=ACCESS_TYPE
        --location=LOCATION [--allowed-cidr-blocks=[CIDR_BLOCK,...]]
        [--consumer-accept-list=[PROJECT_ID=LIMIT,...]]
        [--consumer-reject-list=[PROJECT_ID,...]] [--display-name=DISPLAY_NAME]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create an EXTERNAL server my-server in us-west1, run:

        $ gcloud alpha storage ftp servers create my-server \
            --location=us-west1 --access-type=EXTERNAL \
            --allowed-cidr-blocks=ALLOWED_CIDR_BLOCK \
            --project=PROJECT_ID
```

### gcloud alpha storage ftp servers delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha storage ftp servers delete - delete a Cloud FTP server

SYNOPSIS
    gcloud alpha storage ftp servers delete SERVER_ID --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete server SERVER_ID in us-west1, run:

        $ gcloud alpha storage ftp servers delete SERVER_ID \
            --location=us-west1 \
            --project=PROJECT_ID
```

### gcloud alpha storage ftp servers describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVER_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha storage ftp servers describe - describe an existing Cloud FTP
        server

SYNOPSIS
    gcloud alpha storage ftp servers describe SERVER_ID --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe server SERVER_ID in us-west1, run:

        $ gcloud alpha storage ftp servers describe SERVER_ID \
            --location=us-west1 \
            --project=PROJECT_ID
```

### gcloud alpha storage ftp servers list

```text
NAME
    gcloud alpha storage ftp servers list - list Cloud FTP servers

SYNOPSIS
    gcloud alpha storage ftp servers list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list servers in us-west1, run:

        $ gcloud alpha storage ftp servers list --location=us-west1
```

### gcloud alpha storage ftp servers start

Adapted (not in the official docs): in this help text, the `start` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha storage ftp servers start - start a Cloud FTP server

SYNOPSIS
    gcloud alpha storage ftp servers start SERVER_ID --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To start server SERVER_ID in us-west1, run:

        $ gcloud alpha storage ftp servers start SERVER_ID \
            --location=us-west1 \
            --project=PROJECT_ID
```

### gcloud alpha storage ftp servers stop

Adapted (not in the official docs): in this help text, the `stop` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha storage ftp servers stop - stop a Cloud FTP server

SYNOPSIS
    gcloud alpha storage ftp servers stop SERVER_ID --location=LOCATION
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To stop server SERVER_ID in us-west1, run:

        $ gcloud alpha storage ftp servers stop SERVER_ID --location=us-west1 \
            --project=PROJECT_ID
```

### gcloud alpha storage ftp servers update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SERVER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha storage ftp servers update - update an existing Cloud FTP
        server

SYNOPSIS
    gcloud alpha storage ftp servers update SERVER_ID --location=LOCATION
        [--allowed-cidr-blocks=[CIDR_BLOCK,...]]
        [--consumer-accept-list=[PROJECT_ID=LIMIT,...]]
        [--consumer-reject-list=[PROJECT_ID,...]] [--display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update display name of server SERVER_ID in us-west1, run:

        $ gcloud alpha storage ftp servers update SERVER_ID \
            --location=us-west1 --display-name="New Name" \
            --project=PROJECT_ID
```

### gcloud alpha storage ftp users create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BUCKET`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha storage ftp users create - create a new Cloud FTP user

SYNOPSIS
    gcloud alpha storage ftp users create USER_ID
        --customer-service-account=CUSTOMER_SERVICE_ACCOUNT --location=LOCATION
        --server=SERVER --storage-directory-mapping=[PROPERTY=VALUE,...]
        [--user-credentials-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a user my-user for server my-server in us-west1, run:

        $ gcloud alpha storage ftp users create my-user --server=my-server \
            --location=us-west1 \
            --customer-service-account=my-sa@my-project.iam.gserviceaccount.com --user-credentials-from-file=keys.json \
            --storage-directory-mapping=bucket=BUCKET,directory=/home/user,permission=READ_WRITE \
            --project=PROJECT_ID
```

### gcloud alpha storage ftp users delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`USER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha storage ftp users delete - delete a Cloud FTP user

SYNOPSIS
    gcloud alpha storage ftp users delete USER_ID --location=LOCATION
        --server=SERVER [--force] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete user USER_ID for server my-server in us-west1, run:

        $ gcloud alpha storage ftp users delete USER_ID --server=my-server \
            --location=us-west1 \
            --project=PROJECT_ID
```

### gcloud alpha storage ftp users describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`USER_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha storage ftp users describe - describe an existing Cloud FTP
        user

SYNOPSIS
    gcloud alpha storage ftp users describe USER_ID --location=LOCATION
        --server=SERVER [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe user USER_ID for server my-server in us-west1, run:

        $ gcloud alpha storage ftp users describe USER_ID \
            --server=my-server --location=us-west1 \
            --project=PROJECT_ID
```

### gcloud alpha storage ftp users list

```text
NAME
    gcloud alpha storage ftp users list - list Cloud FTP users

SYNOPSIS
    gcloud alpha storage ftp users list --location=LOCATION --server=SERVER
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list users for server my-server in us-west1, run:

        $ gcloud alpha storage ftp users list --server=my-server \
            --location=us-west1
```

### gcloud alpha storage ftp users update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`USER_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha storage ftp users update - update an existing Cloud FTP user

SYNOPSIS
    gcloud alpha storage ftp users update USER_ID --location=LOCATION
        --server=SERVER [--customer-service-account=CUSTOMER_SERVICE_ACCOUNT]
        [--storage-directory-mapping=[PROPERTY=VALUE,...]]
        [--user-credentials-from-file=PATH_TO_FILE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update service account of user USER_ID for server my-server in us-west1,
    run:

        $ gcloud alpha storage ftp users update USER_ID --server=my-server \
            --location=us-west1 \
            --customer-service-account=new-sa@my-project.iam.gserviceaccount.com \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha storage ftp servers create` | `SERVER_ID` | POSITIONAL ARGUMENTS | The ID of the FTP server to create. |
| `gcloud alpha storage ftp servers create` | `--access-type=ACCESS_TYPE` | REQUIRED FLAGS | The type of access for the server. |
| `gcloud alpha storage ftp servers create` | `--location=LOCATION` | REQUIRED FLAGS | The region where the server will be created. |
| `gcloud alpha storage ftp servers create` | `--allowed-cidr-blocks=[CIDR_BLOCK,...]` | OPTIONAL FLAGS | (Required for EXTERNAL servers) A comma-separated list of CIDR blocks allowed to connect. |
| `gcloud alpha storage ftp servers create` | `--consumer-accept-list=[PROJECT_ID=LIMIT,...]` | OPTIONAL FLAGS | (Required for INTERNAL servers) A comma-separated list of projects allowed to connect via PSC. |
| `gcloud alpha storage ftp servers create` | `--consumer-reject-list=[PROJECT_ID,...]` | OPTIONAL FLAGS | (For INTERNAL servers) A comma-separated list of projects denied connection via PSC. |
| `gcloud alpha storage ftp servers create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | An optional display name for the server. |
| `gcloud alpha storage ftp servers create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud alpha storage ftp servers delete` | `SERVER_ID` | POSITIONAL ARGUMENTS | The ID of the FTP server to delete. |
| `gcloud alpha storage ftp servers delete` | `--location=LOCATION` | REQUIRED FLAGS | The region where the server is located. |
| `gcloud alpha storage ftp servers describe` | `SERVER_ID` | POSITIONAL ARGUMENTS | The ID of the FTP server to describe. |
| `gcloud alpha storage ftp servers describe` | `--location=LOCATION` | REQUIRED FLAGS | The region of the server. |
| `gcloud alpha storage ftp servers list` | `--location=LOCATION` | REQUIRED FLAGS | The region to list servers from. |
| `gcloud alpha storage ftp servers list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha storage ftp servers list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha storage ftp servers list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha storage ftp servers list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha storage ftp servers list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha storage ftp servers start` | `SERVER_ID` | POSITIONAL ARGUMENTS | The ID of the FTP server to start. |
| `gcloud alpha storage ftp servers start` | `--location=LOCATION` | REQUIRED FLAGS | The region of the server. |
| `gcloud alpha storage ftp servers stop` | `SERVER_ID` | POSITIONAL ARGUMENTS | The ID of the FTP server to stop. |
| `gcloud alpha storage ftp servers stop` | `--location=LOCATION` | REQUIRED FLAGS | The region of the server. |
| `gcloud alpha storage ftp servers update` | `SERVER_ID` | POSITIONAL ARGUMENTS | The ID of the FTP server to update. |
| `gcloud alpha storage ftp servers update` | `--location=LOCATION` | REQUIRED FLAGS | The region of the server. |
| `gcloud alpha storage ftp servers update` | `--allowed-cidr-blocks=[CIDR_BLOCK,...]` | OPTIONAL FLAGS | Update the list of allowed CIDR blocks (overwrites existing). |
| `gcloud alpha storage ftp servers update` | `--consumer-accept-list=[PROJECT_ID=LIMIT,...]` | OPTIONAL FLAGS | Update the PSC allow list (overwrites existing). |
| `gcloud alpha storage ftp servers update` | `--consumer-reject-list=[PROJECT_ID,...]` | OPTIONAL FLAGS | Update the PSC reject list (overwrites existing). |
| `gcloud alpha storage ftp servers update` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Update the display name. |
| `gcloud alpha storage ftp users create` | `USER_ID` | POSITIONAL ARGUMENTS | The ID of the user to create. |
| `gcloud alpha storage ftp users create` | `--customer-service-account=CUSTOMER_SERVICE_ACCOUNT` | REQUIRED FLAGS | The service account email associated with this user. |
| `gcloud alpha storage ftp users create` | `--location=LOCATION` | REQUIRED FLAGS | The region of the server. |
| `gcloud alpha storage ftp users create` | `--server=SERVER` | REQUIRED FLAGS | The ID of the server. |
| `gcloud alpha storage ftp users create` | `--storage-directory-mapping=[PROPERTY=VALUE,...]` | REQUIRED FLAGS | Mapping of Google Cloud Storage bucket to virtual directory. |
| `gcloud alpha storage ftp users create` | `--user-credentials-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a JSON file containing user credentials. |
| `gcloud alpha storage ftp users delete` | `USER_ID` | POSITIONAL ARGUMENTS | The ID of the user to delete. |
| `gcloud alpha storage ftp users delete` | `--location=LOCATION` | REQUIRED FLAGS | The region of the server. |
| `gcloud alpha storage ftp users delete` | `--server=SERVER` | REQUIRED FLAGS | The ID of the server. |
| `gcloud alpha storage ftp users delete` | `--force` | OPTIONAL FLAGS | Force deletion without confirmation prompt. |
| `gcloud alpha storage ftp users describe` | `USER_ID` | POSITIONAL ARGUMENTS | The ID of the user to describe. |
| `gcloud alpha storage ftp users describe` | `--location=LOCATION` | REQUIRED FLAGS | The region of the server. |
| `gcloud alpha storage ftp users describe` | `--server=SERVER` | REQUIRED FLAGS | The ID of the server. |
| `gcloud alpha storage ftp users list` | `--location=LOCATION` | REQUIRED FLAGS | The region of the server. |
| `gcloud alpha storage ftp users list` | `--server=SERVER` | REQUIRED FLAGS | The ID of the server. |
| `gcloud alpha storage ftp users list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha storage ftp users list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha storage ftp users list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha storage ftp users list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha storage ftp users list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha storage ftp users update` | `USER_ID` | POSITIONAL ARGUMENTS | The ID of the user to update. |
| `gcloud alpha storage ftp users update` | `--location=LOCATION` | REQUIRED FLAGS | The region of the server. |
| `gcloud alpha storage ftp users update` | `--server=SERVER` | REQUIRED FLAGS | The ID of the server. |
| `gcloud alpha storage ftp users update` | `--customer-service-account=CUSTOMER_SERVICE_ACCOUNT` | OPTIONAL FLAGS | The service account email associated with this user. |
| `gcloud alpha storage ftp users update` | `--storage-directory-mapping=[PROPERTY=VALUE,...]` | OPTIONAL FLAGS | Mapping of Google Cloud Storage bucket to virtual directory. |
| `gcloud alpha storage ftp users update` | `--user-credentials-from-file=PATH_TO_FILE` | OPTIONAL FLAGS | Path to a JSON file containing user credentials. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `start` / `stop` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is), including the values of keys such as `name` and `network` in `--storage-directory-mapping=key=value,...` are written as placeholders (`BUCKET`, `SERVER_ID`, `USER_ID`), also in their descriptions. The `create` example in `gcloud help` passes `--allowed-cidr-blocks=0.0.0.0/0`, which allows every IPv4 address to connect to the EXTERNAL server; the example here uses the `ALLOWED_CIDR_BLOCK` placeholder: list only the CIDR blocks that must reach the server.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/storage/ftp (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
