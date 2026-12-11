---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/agent-identity/connectors
---

# gcloud agent-identity connectors

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha agent-identity connectors add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes) and name the existing resources with placeholders (`CONNECTOR_ID`), also in their descriptions; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha agent-identity connectors add-iam-policy-binding - add IAM
        policy binding to an Agent Identity connector

SYNOPSIS
    gcloud alpha agent-identity connectors add-iam-policy-binding
        (CONNECTOR : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To add an IAM policy binding for the role of 'ROLE_ID' for
    the user 'PRINCIPAL_EMAIL' with connector 'CONNECTOR_ID' and location
    'us-central1', run:

        $ gcloud alpha agent-identity connectors add-iam-policy-binding \
            CONNECTOR_ID --location='us-central1' \
            --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID' \
            --project=PROJECT_ID
```

### gcloud alpha agent-identity connectors authorizations delete

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha agent-identity connectors authorizations delete` example adds the arguments that the SYNOPSIS requires (`AUTHORIZATION --connector=CONNECTOR --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha agent-identity connectors authorizations delete - delete
        authorizations

SYNOPSIS
    gcloud alpha agent-identity connectors authorizations delete
        (AUTHORIZATION : --connector=CONNECTOR --location=LOCATION)
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete the authorization, run:

        $ gcloud alpha agent-identity connectors authorizations delete AUTHORIZATION --connector=CONNECTOR --location=LOCATION --project=PROJECT_ID
```

### gcloud alpha agent-identity connectors authorizations describe

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha agent-identity connectors authorizations describe` example adds the arguments that the SYNOPSIS requires (`AUTHORIZATION --connector=CONNECTOR --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha agent-identity connectors authorizations describe - describe
        authorizations

SYNOPSIS
    gcloud alpha agent-identity connectors authorizations describe
        (AUTHORIZATION : --connector=CONNECTOR --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the authorization, run:

        $ gcloud alpha agent-identity connectors authorizations describe AUTHORIZATION --connector=CONNECTOR --location=LOCATION --project=PROJECT_ID
```

### gcloud alpha agent-identity connectors authorizations list

```text
NAME
    gcloud alpha agent-identity connectors authorizations list - list
        authorizations

SYNOPSIS
    gcloud alpha agent-identity connectors authorizations list
        --connector=CONNECTOR --location=LOCATION [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list authorizations for a client user, run:

        $ gcloud alpha agent-identity connectors authorizations list \
          --connector=my-connector --location=us-central1 \
          --filter='client_user_id="my-user"' --project="my-project"
```

### gcloud alpha agent-identity connectors create

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha agent-identity connectors create` example adds the arguments that the SYNOPSIS requires (`CONNECTOR --location=LOCATION --flags-file=api-key-flags.yaml`), using the first alternative of each required choice (`--api-key=API_KEY`) with the API key read from a flags file and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha agent-identity connectors create - create connectors

SYNOPSIS
    gcloud alpha agent-identity connectors create
        (CONNECTOR : --location=LOCATION)
        (--api-key=API_KEY
          | --three-legged-oauth-authorization-url=THREE_LEGGED_OAUTH_AUTHORIZATION_URL --three-legged-oauth-client-id=THREE_LEGGED_OAUTH_CLIENT_ID --three-legged-oauth-client-secret=THREE_LEGGED_OAUTH_CLIENT_SECRET --three-legged-oauth-token-url=THREE_LEGGED_OAUTH_TOKEN_URL | --two-legged-oauth-client-id=TWO_LEGGED_OAUTH_CLIENT_ID --two-legged-oauth-client-secret=TWO_LEGGED_OAUTH_CLIENT_SECRET --two-legged-oauth-token-endpoint=TWO_LEGGED_OAUTH_TOKEN_ENDPOINT)
        [--allowed-scopes=[ALLOWED_SCOPES,...]]
        [--blocked-scopes=[BLOCKED_SCOPES,...]] [--description=DESCRIPTION]
        [--labels=[LABELS,...]] [--request-id=REQUEST_ID] [--state=STATE]
        [--workload-ids=[WORKLOAD_IDS,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create the connector, run:

        $ gcloud alpha agent-identity connectors create CONNECTOR --location=LOCATION --flags-file=api-key-flags.yaml --project=PROJECT_ID
```

### gcloud alpha agent-identity connectors delete

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha agent-identity connectors delete` example adds the arguments that the SYNOPSIS requires (`CONNECTOR --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha agent-identity connectors delete - delete connectors

SYNOPSIS
    gcloud alpha agent-identity connectors delete
        (CONNECTOR : --location=LOCATION) [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete the connector, run:

        $ gcloud alpha agent-identity connectors delete CONNECTOR --location=LOCATION --project=PROJECT_ID
```

### gcloud alpha agent-identity connectors describe

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha agent-identity connectors describe` example adds the arguments that the SYNOPSIS requires (`CONNECTOR --location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha agent-identity connectors describe - describe connectors

SYNOPSIS
    gcloud alpha agent-identity connectors describe
        (CONNECTOR : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe the connector, run:

        $ gcloud alpha agent-identity connectors describe CONNECTOR --location=LOCATION --project=PROJECT_ID
```

### gcloud alpha agent-identity connectors get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONNECTOR_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha agent-identity connectors get-iam-policy - get the IAM policy
        for an Agent Identity connector

SYNOPSIS
    gcloud alpha agent-identity connectors get-iam-policy
        (CONNECTOR : --location=LOCATION) [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To print the IAM policy for a given connector, run:

        $ gcloud alpha agent-identity connectors get-iam-policy \
            CONNECTOR_ID --location=LOCATION \
            --project=PROJECT_ID
```

### gcloud alpha agent-identity connectors list

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha agent-identity connectors list` example adds the arguments that the SYNOPSIS requires (`--location=LOCATION`) and the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha agent-identity connectors list - list connectors

SYNOPSIS
    gcloud alpha agent-identity connectors list --location=LOCATION
        [--show-deleted] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all connectors, run:

        $ gcloud alpha agent-identity connectors list --location=LOCATION --project=PROJECT_ID
```

### gcloud alpha agent-identity connectors query

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha agent-identity connectors query` example adds the arguments that the SYNOPSIS requires (`--location=LOCATION --workload-id=WORKLOAD_ID`) and the target project (`--project=PROJECT_ID`), and its description is changed to match those arguments; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha agent-identity connectors query - query connectors

SYNOPSIS
    gcloud alpha agent-identity connectors query --location=LOCATION
        --workload-id=WORKLOAD_ID [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To query connectors filtered by workload WORKLOAD_ID in location LOCATION, run:

        $ gcloud alpha agent-identity connectors query --location=LOCATION --workload-id=WORKLOAD_ID --project=PROJECT_ID
```

### gcloud alpha agent-identity connectors query-workloads

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha agent-identity connectors query-workloads` example adds the arguments that the SYNOPSIS requires (`CONNECTOR --location=LOCATION`) and the target project (`--project=PROJECT_ID`), and its description is changed to match those arguments; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha agent-identity connectors query-workloads - query connectors

SYNOPSIS
    gcloud alpha agent-identity connectors query-workloads
        (CONNECTOR : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To query connector CONNECTOR in location LOCATION, run:

        $ gcloud alpha agent-identity connectors query-workloads CONNECTOR --location=LOCATION --project=PROJECT_ID
```

### gcloud alpha agent-identity connectors remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`), use placeholders for principals on real email domains, use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes) and name the existing resources with placeholders (`CONNECTOR_ID`), also in their descriptions; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha agent-identity connectors remove-iam-policy-binding - remove
        IAM policy binding from an Agent Identity connector

SYNOPSIS
    gcloud alpha agent-identity connectors remove-iam-policy-binding
        (CONNECTOR : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To remove an IAM policy binding for the role of 'ROLE_ID'
    for the user 'PRINCIPAL_EMAIL' with connector 'CONNECTOR_ID' and
    location 'us-central1', run:

        $ gcloud alpha agent-identity connectors remove-iam-policy-binding \
            CONNECTOR_ID --location='us-central1' \
            --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID' \
            --project=PROJECT_ID
```

### gcloud alpha agent-identity connectors revoke-authorization

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha agent-identity connectors revoke-authorization` example adds the arguments that the SYNOPSIS requires (`CONNECTOR --location=LOCATION --user-id=USER_ID`) and the target project (`--project=PROJECT_ID`), and its description is changed to match those arguments; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha agent-identity connectors revoke-authorization - revoke
        connectors

SYNOPSIS
    gcloud alpha agent-identity connectors revoke-authorization
        (CONNECTOR : --location=LOCATION) --user-id=USER_ID
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To revoke the authorization of user USER_ID for connector CONNECTOR in location LOCATION, run:

        $ gcloud alpha agent-identity connectors revoke-authorization CONNECTOR --location=LOCATION --user-id=USER_ID --project=PROJECT_ID
```

### gcloud alpha agent-identity connectors set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha agent-identity connectors set-iam-policy - set the IAM policy
        for an Agent Identity connector

SYNOPSIS
    gcloud alpha agent-identity connectors set-iam-policy
        (CONNECTOR : --location=LOCATION) POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud alpha agent-identity connectors get-iam-policy CONNECTOR_ID \
    --location=us-central1 \
    --project=PROJECT_ID
```

### gcloud alpha agent-identity connectors test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha agent-identity connectors test-iam-permissions - test IAM
        permissions for an Agent Identity connector

SYNOPSIS
    gcloud alpha agent-identity connectors test-iam-permissions
        (CONNECTOR : --location=LOCATION) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To test if the caller has 'iamconnectors.connectors.get' permission on a
    connector, run:

        $ gcloud alpha agent-identity connectors test-iam-permissions \
            my-connector --location=us-central1 \
            --permissions=iamconnectors.connectors.get \
            --project=PROJECT_ID
```

### gcloud alpha agent-identity connectors undelete

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha agent-identity connectors undelete` example adds the arguments that the SYNOPSIS requires (`CONNECTOR --location=LOCATION`) and the target project (`--project=PROJECT_ID`), and its description is changed to match those arguments; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha agent-identity connectors undelete - undelete connectors

SYNOPSIS
    gcloud alpha agent-identity connectors undelete
        (CONNECTOR : --location=LOCATION) [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To undelete connector CONNECTOR in location LOCATION, run:

        $ gcloud alpha agent-identity connectors undelete CONNECTOR --location=LOCATION --project=PROJECT_ID
```

### gcloud alpha agent-identity connectors update

Adapted (not in the official docs): in the EXAMPLES of this help text, the `gcloud alpha agent-identity connectors update` example adds the arguments that the SYNOPSIS requires and a field to change (`CONNECTOR --location=LOCATION --description=DESCRIPTION`) and the target project (`--project=PROJECT_ID`), and its description is changed to match those arguments; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha agent-identity connectors update - update connectors

SYNOPSIS
    gcloud alpha agent-identity connectors update
        (CONNECTOR : --location=LOCATION) [--description=DESCRIPTION]
        [--request-id=REQUEST_ID] [--state=STATE]
        [--allowed-scopes=[ALLOWED_SCOPES,...]
          | --add-allowed-scopes=[ADD_ALLOWED_SCOPES,...]
          --clear-allowed-scopes
          | --remove-allowed-scopes=[REMOVE_ALLOWED_SCOPES,...]]
        [--blocked-scopes=[BLOCKED_SCOPES,...]
          | --add-blocked-scopes=[ADD_BLOCKED_SCOPES,...]
          --clear-blocked-scopes
          | --remove-blocked-scopes=[REMOVE_BLOCKED_SCOPES,...]]
        [--clear-connector-type-params --api-key=API_KEY
          | --three-legged-oauth-authorization-url=THREE_LEGGED_OAUTH_AUTHORIZATION_URL --three-legged-oauth-client-id=THREE_LEGGED_OAUTH_CLIENT_ID --three-legged-oauth-client-secret=THREE_LEGGED_OAUTH_CLIENT_SECRET --three-legged-oauth-token-url=THREE_LEGGED_OAUTH_TOKEN_URL | --two-legged-oauth-client-id=TWO_LEGGED_OAUTH_CLIENT_ID --two-legged-oauth-client-secret=TWO_LEGGED_OAUTH_CLIENT_SECRET --two-legged-oauth-token-endpoint=TWO_LEGGED_OAUTH_TOKEN_ENDPOINT]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS]
        [--workload-ids=[WORKLOAD_IDS,...]
          | --add-workload-ids=[ADD_WORKLOAD_IDS,...] --clear-workload-ids
          | --remove-workload-ids=[REMOVE_WORKLOAD_IDS,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the description of the connector, run:

        $ gcloud alpha agent-identity connectors update CONNECTOR --location=LOCATION --description=DESCRIPTION --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha agent-identity connectors add-iam-policy-binding` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud alpha agent-identity connectors add-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the connector resource. |
| `gcloud alpha agent-identity connectors add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud alpha agent-identity connectors add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud alpha agent-identity connectors authorizations delete` | `AUTHORIZATION` | POSITIONAL ARGUMENTS | ID of the authorization or fully qualified identifier for the authorization. |
| `gcloud alpha agent-identity connectors authorizations delete` | `--connector=CONNECTOR` | POSITIONAL ARGUMENTS | The connector id of the authorization resource. |
| `gcloud alpha agent-identity connectors authorizations delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the authorization resource. |
| `gcloud alpha agent-identity connectors authorizations delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud alpha agent-identity connectors authorizations describe` | `AUTHORIZATION` | POSITIONAL ARGUMENTS | ID of the authorization or fully qualified identifier for the authorization. |
| `gcloud alpha agent-identity connectors authorizations describe` | `--connector=CONNECTOR` | POSITIONAL ARGUMENTS | The connector id of the authorization resource. |
| `gcloud alpha agent-identity connectors authorizations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the authorization resource. |
| `gcloud alpha agent-identity connectors authorizations list` | `--connector=CONNECTOR` | REQUIRED FLAGS | The connector ID to list authorizations for. |
| `gcloud alpha agent-identity connectors authorizations list` | `--location=LOCATION` | REQUIRED FLAGS | Location of the connector. |
| `gcloud alpha agent-identity connectors authorizations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha agent-identity connectors authorizations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha agent-identity connectors authorizations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha agent-identity connectors authorizations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha agent-identity connectors authorizations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha agent-identity connectors create` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud alpha agent-identity connectors create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the connector resource. |
| `gcloud alpha agent-identity connectors create` | `--api-key=API_KEY` | REQUIRED FLAGS | The API key for this connector. |
| `gcloud alpha agent-identity connectors create` | `--three-legged-oauth-authorization-url=THREE_LEGGED_OAUTH_AUTHORIZATION_URL` | REQUIRED FLAGS | The authorization endpoint to send users to for consenting to delegate to the agent. eg. |
| `gcloud alpha agent-identity connectors create` | `--three-legged-oauth-client-id=THREE_LEGGED_OAUTH_CLIENT_ID` | REQUIRED FLAGS | The client ID of the OAuth client. |
| `gcloud alpha agent-identity connectors create` | `--three-legged-oauth-client-secret=THREE_LEGGED_OAUTH_CLIENT_SECRET` | REQUIRED FLAGS | The client secret of the OAuth client. |
| `gcloud alpha agent-identity connectors create` | `--three-legged-oauth-token-url=THREE_LEGGED_OAUTH_TOKEN_URL` | REQUIRED FLAGS | The token endpoint for requesting tokens on behalf of an end user. eg. |
| `gcloud alpha agent-identity connectors create` | `--two-legged-oauth-client-id=TWO_LEGGED_OAUTH_CLIENT_ID` | REQUIRED FLAGS | The client ID of the OAuth client. |
| `gcloud alpha agent-identity connectors create` | `--two-legged-oauth-client-secret=TWO_LEGGED_OAUTH_CLIENT_SECRET` | REQUIRED FLAGS | The client secret of the OAuth client. |
| `gcloud alpha agent-identity connectors create` | `--two-legged-oauth-token-endpoint=TWO_LEGGED_OAUTH_TOKEN_ENDPOINT` | REQUIRED FLAGS | The token endpoint of the OAuth client. |
| `gcloud alpha agent-identity connectors create` | `--allowed-scopes=[ALLOWED_SCOPES,...]` | OPTIONAL FLAGS | List of scopes that are allowed to be requested for this connector. |
| `gcloud alpha agent-identity connectors create` | `--blocked-scopes=[BLOCKED_SCOPES,...]` | OPTIONAL FLAGS | List of scopes that are blocked from being requested for this connector. |
| `gcloud alpha agent-identity connectors create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the resource. |
| `gcloud alpha agent-identity connectors create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | Labels as key value pairs. |
| `gcloud alpha agent-identity connectors create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional request ID to identify requests. |
| `gcloud alpha agent-identity connectors create` | `--state=STATE` | OPTIONAL FLAGS | The state of the connector. |
| `gcloud alpha agent-identity connectors create` | `--workload-ids=[WORKLOAD_IDS,...]` | OPTIONAL FLAGS | Workload identity (SPIFFE ID) of the agent. |
| `gcloud alpha agent-identity connectors delete` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud alpha agent-identity connectors delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the connector resource. |
| `gcloud alpha agent-identity connectors delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud alpha agent-identity connectors describe` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud alpha agent-identity connectors describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the connector resource. |
| `gcloud alpha agent-identity connectors get-iam-policy` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud alpha agent-identity connectors get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the connector resource. |
| `gcloud alpha agent-identity connectors get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha agent-identity connectors get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha agent-identity connectors get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha agent-identity connectors get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha agent-identity connectors list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha agent-identity connectors list` | `--show-deleted` | FLAGS | Deleted connectors will be kept with a soft-delete for 30 days before being purged. |
| `gcloud alpha agent-identity connectors list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha agent-identity connectors list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha agent-identity connectors list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha agent-identity connectors list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha agent-identity connectors list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha agent-identity connectors query` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha agent-identity connectors query` | `--workload-id=WORKLOAD_ID` | REQUIRED FLAGS | The workload identifier to filter by. |
| `gcloud alpha agent-identity connectors query-workloads` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud alpha agent-identity connectors query-workloads` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the connector resource. |
| `gcloud alpha agent-identity connectors remove-iam-policy-binding` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud alpha agent-identity connectors remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the connector resource. |
| `gcloud alpha agent-identity connectors remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud alpha agent-identity connectors remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |
| `gcloud alpha agent-identity connectors revoke-authorization` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud alpha agent-identity connectors revoke-authorization` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the connector resource. |
| `gcloud alpha agent-identity connectors revoke-authorization` | `--user-id=USER_ID` | REQUIRED FLAGS | The identity of the user to revoke authorization for. |
| `gcloud alpha agent-identity connectors set-iam-policy` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud alpha agent-identity connectors set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the connector resource. |
| `gcloud alpha agent-identity connectors set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud alpha agent-identity connectors test-iam-permissions` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud alpha agent-identity connectors test-iam-permissions` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the connector resource. |
| `gcloud alpha agent-identity connectors test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | The permissions to test. |
| `gcloud alpha agent-identity connectors undelete` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud alpha agent-identity connectors undelete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the connector resource. |
| `gcloud alpha agent-identity connectors undelete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud alpha agent-identity connectors update` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud alpha agent-identity connectors update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the connector resource. |
| `gcloud alpha agent-identity connectors update` | `--description=DESCRIPTION` | FLAGS | Description of the resource. |
| `gcloud alpha agent-identity connectors update` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud alpha agent-identity connectors update` | `--state=STATE` | FLAGS | The state of the connector. |
| `gcloud alpha agent-identity connectors update` | `--allowed-scopes=[ALLOWED_SCOPES,...]` | FLAGS | Set allowed\_scopes to new value. |
| `gcloud alpha agent-identity connectors update` | `--add-allowed-scopes=[ADD_ALLOWED_SCOPES,...]` | FLAGS | Add new value to allowed\_scopes list. |
| `gcloud alpha agent-identity connectors update` | `--clear-allowed-scopes` | FLAGS | Clear allowed\_scopes value and set to empty list. |
| `gcloud alpha agent-identity connectors update` | `--remove-allowed-scopes=[REMOVE_ALLOWED_SCOPES,...]` | FLAGS | Remove existing value from allowed\_scopes list. |
| `gcloud alpha agent-identity connectors update` | `--blocked-scopes=[BLOCKED_SCOPES,...]` | FLAGS | Set blocked\_scopes to new value. |
| `gcloud alpha agent-identity connectors update` | `--add-blocked-scopes=[ADD_BLOCKED_SCOPES,...]` | FLAGS | Add new value to blocked\_scopes list. |
| `gcloud alpha agent-identity connectors update` | `--clear-blocked-scopes` | FLAGS | Clear blocked\_scopes value and set to empty list. |
| `gcloud alpha agent-identity connectors update` | `--remove-blocked-scopes=[REMOVE_BLOCKED_SCOPES,...]` | FLAGS | Remove existing value from blocked\_scopes list. |
| `gcloud alpha agent-identity connectors update` | `--clear-connector-type-params` | FLAGS | Set connector.connectorTypeParams back to default value. |
| `gcloud alpha agent-identity connectors update` | `--api-key=API_KEY` | FLAGS | The API key for this connector. |
| `gcloud alpha agent-identity connectors update` | `--three-legged-oauth-authorization-url=THREE_LEGGED_OAUTH_AUTHORIZATION_URL` | FLAGS | The authorization endpoint to send users to for consenting to delegate to the agent. eg. |
| `gcloud alpha agent-identity connectors update` | `--three-legged-oauth-client-id=THREE_LEGGED_OAUTH_CLIENT_ID` | FLAGS | The client ID of the OAuth client. |
| `gcloud alpha agent-identity connectors update` | `--three-legged-oauth-client-secret=THREE_LEGGED_OAUTH_CLIENT_SECRET` | FLAGS | The client secret of the OAuth client. |
| `gcloud alpha agent-identity connectors update` | `--three-legged-oauth-token-url=THREE_LEGGED_OAUTH_TOKEN_URL` | FLAGS | The token endpoint for requesting tokens on behalf of an end user. eg. |
| `gcloud alpha agent-identity connectors update` | `--two-legged-oauth-client-id=TWO_LEGGED_OAUTH_CLIENT_ID` | FLAGS | The client ID of the OAuth client. |
| `gcloud alpha agent-identity connectors update` | `--two-legged-oauth-client-secret=TWO_LEGGED_OAUTH_CLIENT_SECRET` | FLAGS | The client secret of the OAuth client. |
| `gcloud alpha agent-identity connectors update` | `--two-legged-oauth-token-endpoint=TWO_LEGGED_OAUTH_TOKEN_ENDPOINT` | FLAGS | The token endpoint of the OAuth client. |
| `gcloud alpha agent-identity connectors update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud alpha agent-identity connectors update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud alpha agent-identity connectors update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud alpha agent-identity connectors update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |
| `gcloud alpha agent-identity connectors update` | `--workload-ids=[WORKLOAD_IDS,...]` | FLAGS | Set workload\_ids to new value. |
| `gcloud alpha agent-identity connectors update` | `--add-workload-ids=[ADD_WORKLOAD_IDS,...]` | FLAGS | Add new value to workload\_ids list. |
| `gcloud alpha agent-identity connectors update` | `--clear-workload-ids` | FLAGS | Clear workload\_ids value and set to empty list. |
| `gcloud alpha agent-identity connectors update` | `--remove-workload-ids=[REMOVE_WORKLOAD_IDS,...]` | FLAGS | Remove existing value from workload\_ids list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `add-iam-policy-binding` / `remove-iam-policy-binding` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name). Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`CONNECTOR_ID`), also in their descriptions.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Role ID: `gcloud help` writes `roles/iamconnectors.user` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` / `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the `gcloud alpha agent-identity connectors authorizations delete` example in `gcloud alpha agent-identity connectors authorizations delete --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`AUTHORIZATION --connector=CONNECTOR --location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs: the `gcloud alpha agent-identity connectors authorizations describe` example in `gcloud alpha agent-identity connectors authorizations describe --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`AUTHORIZATION --connector=CONNECTOR --location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs: the `gcloud alpha agent-identity connectors create` example in `gcloud alpha agent-identity connectors create --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`CONNECTOR --location=LOCATION --flags-file=api-key-flags.yaml`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Adapted from the official docs (required choice): the SYNOPSIS of `gcloud alpha agent-identity connectors create` requires one of 3 alternatives; the example uses the first one listed (`--api-key=API_KEY`). The other alternatives and their flags are in the SYNOPSIS and the flags on this page.
- Adapted from the official docs: the `gcloud alpha agent-identity connectors create` example passes the API key with `--flags-file=api-key-flags.yaml` (see `gcloud topic flags-file`), a YAML file that contains the line `--api-key: API_KEY`, instead of `--api-key=API_KEY` on the command line, where a real key stays in the shell history and is visible in the process list. The file holds the key in plain text: keep it where only you can read it, do not commit it to a repository, and delete it after use.
- Corrected from the official docs: the `gcloud alpha agent-identity connectors delete` example in `gcloud alpha agent-identity connectors delete --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`CONNECTOR --location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs: the `gcloud alpha agent-identity connectors describe` example in `gcloud alpha agent-identity connectors describe --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`CONNECTOR --location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs: the `gcloud alpha agent-identity connectors list` example in `gcloud alpha agent-identity connectors list --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`--location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs: the `gcloud alpha agent-identity connectors query` example in `gcloud alpha agent-identity connectors query --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`--location=LOCATION --workload-id=WORKLOAD_ID`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs (example description): the description of the `gcloud alpha agent-identity connectors query` example in `gcloud help` ("To query all connectors, run:") does not match the arguments that the example now passes; this page writes "To query connectors filtered by workload WORKLOAD_ID in location LOCATION, run:" (Adapted).
- Corrected from the official docs: the `gcloud alpha agent-identity connectors query-workloads` example in `gcloud alpha agent-identity connectors query-workloads --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`CONNECTOR --location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs (example description): the description of the `gcloud alpha agent-identity connectors query-workloads` example in `gcloud help` ("To query all connectors, run:") does not match the arguments that the example now passes; this page writes "To query connector CONNECTOR in location LOCATION, run:" (Adapted).
- Corrected from the official docs: the `gcloud alpha agent-identity connectors revoke-authorization` example in `gcloud alpha agent-identity connectors revoke-authorization --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`CONNECTOR --location=LOCATION --user-id=USER_ID`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs (example description): the description of the `gcloud alpha agent-identity connectors revoke-authorization` example in `gcloud help` ("To revoke all connectors, run:") does not match the arguments that the example now passes; this page writes "To revoke the authorization of user USER_ID for connector CONNECTOR in location LOCATION, run:" (Adapted).
- Corrected from the official docs: the `gcloud alpha agent-identity connectors undelete` example in `gcloud alpha agent-identity connectors undelete --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`CONNECTOR --location=LOCATION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs (example description): the description of the `gcloud alpha agent-identity connectors undelete` example in `gcloud help` ("To undelete all connectors, run:") does not match the arguments that the example now passes; this page writes "To undelete connector CONNECTOR in location LOCATION, run:" (Adapted).
- Corrected from the official docs: the `gcloud alpha agent-identity connectors update` example in `gcloud alpha agent-identity connectors update --help` gives only the command, without the arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`CONNECTOR --location=LOCATION --description=DESCRIPTION`), plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property, so replace them with your values.
- Corrected from the official docs (update example): the `gcloud alpha agent-identity connectors update` example names no field to change; the example here adds `--description=DESCRIPTION`, the first update flag in the SYNOPSIS that takes a single value, and its description says which field it changes. Use the update flags on this page for other fields.
- Corrected from the official docs (example description): the description of the `gcloud alpha agent-identity connectors update` example in `gcloud help` ("To update the connector, run:") does not match the arguments that the example now passes; this page writes "To update the description of the connector, run:" (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-26), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/agent-identity/connectors (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
