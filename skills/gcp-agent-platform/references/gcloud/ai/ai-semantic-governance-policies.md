---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/semantic-governance-policies
---

# gcloud ai semantic-governance-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ai semantic-governance-policies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AGENT`); the `--mcp-tools` syntax single-quotes the value, which has a `;` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai semantic-governance-policies create - create a new semantic
        governance policy

SYNOPSIS
    gcloud ai semantic-governance-policies create
        (POLICY : --location=LOCATION) --agent=AGENT
        --display-name=DISPLAY_NAME
        --natural-language-constraint=NATURAL_LANGUAGE_CONSTRAINT
        [--agent-response-denial-message=AGENT_RESPONSE_DENIAL_MESSAGE]
        [--async] [--description=DESCRIPTION] [--ignore-conflicts]
        [--mcp-tools=MCP_TOOLS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new semantic governance policy.

EXAMPLES
    To create a semantic governance policy my-policy in location us-central1,
    run:

        $ gcloud ai semantic-governance-policies create my-policy \
            --location=us-central1 --display-name="My Policy" \
            --natural-language-constraint="constraint" --agent=AGENT \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Policy resource - The semantic governance policy to create. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       POLICY
          ID of the policy or fully qualified identifier for the policy.

          To set the policy attribute:
          + provide the argument policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location to create the policy in.

          To set the location attribute:
          + provide the argument policy on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --agent=AGENT
        The name of the agent in Agent Registry that is affected by this
        policy.

     --display-name=DISPLAY_NAME
        The user-defined name of the semantic governance policy.

     --natural-language-constraint=NATURAL_LANGUAGE_CONSTRAINT
        The natural language constraint of the semantic governance policy.

OPTIONAL FLAGS
     --agent-response-denial-message=AGENT_RESPONSE_DENIAL_MESSAGE
        Sets agent_response_customization.denial_message on the policy: a
        custom message shown to the end user when the policy denies a request.
        Max 1000 characters.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        The description of the semantic governance policy.

     --ignore-conflicts
        Save the policy without checking it for conflicts with other policies
        on its agent. Without this flag, a policy that the check finds
        conflicting isn't saved, and the command shows the conflicts. Use it
        after reviewing the conflicts.

     --mcp-tools=MCP_TOOLS
        The MCP tools that are affected by this policy. Syntax:
        --mcp-tools='mcp-server=S1,tools=T1;T2'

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

        $ gcloud beta ai semantic-governance-policies create
```

### gcloud ai semantic-governance-policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai semantic-governance-policies delete - delete a semantic
        governance policy

SYNOPSIS
    gcloud ai semantic-governance-policies delete
        (POLICY : --location=LOCATION) [--async] [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a semantic governance policy.

EXAMPLES
    To delete a semantic governance policy POLICY_ID in location us-central1,
    run:

        $ gcloud ai semantic-governance-policies delete POLICY_ID \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Policy resource - The semantic governance policy to delete. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       POLICY
          ID of the policy or fully qualified identifier for the policy.

          To set the policy attribute:
          + provide the argument policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location containing the policy.

          To set the location attribute:
          + provide the argument policy on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --etag=ETAG
        The etag of the SemanticGovernancePolicy to delete.

        If an etag is provided and does not match the current etag of the
        SemanticGovernancePolicy, deletion will be blocked and an ABORTED error
        will be returned.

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

        $ gcloud beta ai semantic-governance-policies delete
```

### gcloud ai semantic-governance-policies describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`POLICY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai semantic-governance-policies describe - describe a semantic
        governance policy

SYNOPSIS
    gcloud ai semantic-governance-policies describe
        (POLICY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a semantic governance policy.

EXAMPLES
    To describe a semantic governance policy POLICY_ID in location us-central1,
    run:

        $ gcloud ai semantic-governance-policies describe POLICY_ID \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Policy resource - The semantic governance policy to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       POLICY
          ID of the policy or fully qualified identifier for the policy.

          To set the policy attribute:
          + provide the argument policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location containing the policy.

          To set the location attribute:
          + provide the argument policy on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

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

        $ gcloud beta ai semantic-governance-policies describe
```

### gcloud ai semantic-governance-policies list

```text
NAME
    gcloud ai semantic-governance-policies list - list semantic governance
        policies

SYNOPSIS
    gcloud ai semantic-governance-policies list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List semantic governance policies.

EXAMPLES
    To list semantic governance policies in location us-central1, run:

        $ gcloud ai semantic-governance-policies list --location=us-central1

REQUIRED FLAGS
     Location resource - The location of the policies to list. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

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

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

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

        $ gcloud beta ai semantic-governance-policies list
```

### gcloud ai semantic-governance-policies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`POLICY_ID`), also in its description; the `--mcp-tools` syntax single-quotes the value, which has a `;` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud ai semantic-governance-policies update - update a semantic
        governance policy

SYNOPSIS
    gcloud ai semantic-governance-policies update
        (POLICY : --location=LOCATION) [--agent=AGENT]
        [--agent-response-denial-message=AGENT_RESPONSE_DENIAL_MESSAGE]
        [--async] [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--etag=ETAG] [--ignore-conflicts] [--mcp-tools=MCP_TOOLS]
        [--natural-language-constraint=NATURAL_LANGUAGE_CONSTRAINT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a semantic governance policy.

EXAMPLES
    To update the display name of a semantic governance policy POLICY_ID in
    location us-central1, run:

        $ gcloud ai semantic-governance-policies update POLICY_ID \
            --location=us-central1 --display-name="New display name" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Policy resource - The semantic governance policy to update. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       POLICY
          ID of the policy or fully qualified identifier for the policy.

          To set the policy attribute:
          + provide the argument policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location to update the policy in.

          To set the location attribute:
          + provide the argument policy on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --agent=AGENT
        The name of the agent in Agent Registry that is affected by this
        policy.

     --agent-response-denial-message=AGENT_RESPONSE_DENIAL_MESSAGE
        Sets agent_response_customization.denial_message on the policy: a
        custom message shown to the end user when the policy denies a request.
        Max 1000 characters.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        The description of the semantic governance policy.

     --display-name=DISPLAY_NAME
        The user-defined name of the semantic governance policy.

     --etag=ETAG
        The etag of the semantic governance policy. If an etag is provided and
        does not match the current etag of the SemanticGovernancePolicy, update
        will be blocked and an ABORTED error will be returned.

     --ignore-conflicts
        Save the change without checking the policy for conflicts with other
        policies on its agent. Without this flag, the check runs when the
        update changes --natural-language-constraint=, --mcp-tools=, or
        --agent=, and a change that the check finds conflicting isn't saved.

     --mcp-tools=MCP_TOOLS
        The MCP tools that are affected by this policy. Syntax:
        --mcp-tools='mcp-server=S1,tools=T1;T2'

     --natural-language-constraint=NATURAL_LANGUAGE_CONSTRAINT
        The natural language constraint of the semantic governance policy.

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

        $ gcloud beta ai semantic-governance-policies update
```

### gcloud beta ai semantic-governance-policies create

```text
NAME
    gcloud beta ai semantic-governance-policies create - create a new semantic
        governance policy

SYNOPSIS
    gcloud beta ai semantic-governance-policies create
        (POLICY : --location=LOCATION) --agent=AGENT
        --display-name=DISPLAY_NAME
        --natural-language-constraint=NATURAL_LANGUAGE_CONSTRAINT
        [--agent-response-denial-message=AGENT_RESPONSE_DENIAL_MESSAGE]
        [--async] [--description=DESCRIPTION] [--mcp-tools=MCP_TOOLS]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai semantic-governance-policies delete

```text
NAME
    gcloud beta ai semantic-governance-policies delete - delete a semantic
        governance policy

SYNOPSIS
    gcloud beta ai semantic-governance-policies delete
        (POLICY : --location=LOCATION) [--async] [--etag=ETAG]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai semantic-governance-policies describe

```text
NAME
    gcloud beta ai semantic-governance-policies describe - describe a semantic
        governance policy

SYNOPSIS
    gcloud beta ai semantic-governance-policies describe
        (POLICY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai semantic-governance-policies list

```text
NAME
    gcloud beta ai semantic-governance-policies list - list semantic governance
        policies

SYNOPSIS
    gcloud beta ai semantic-governance-policies list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai semantic-governance-policies update

```text
NAME
    gcloud beta ai semantic-governance-policies update - update a semantic
        governance policy

SYNOPSIS
    gcloud beta ai semantic-governance-policies update
        (POLICY : --location=LOCATION) [--agent=AGENT]
        [--agent-response-denial-message=AGENT_RESPONSE_DENIAL_MESSAGE]
        [--async] [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--etag=ETAG] [--mcp-tools=MCP_TOOLS]
        [--natural-language-constraint=NATURAL_LANGUAGE_CONSTRAINT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ai semantic-governance-policies create` | `POLICY` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud ai semantic-governance-policies create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location to create the policy in. |
| `gcloud ai semantic-governance-policies create` | `--agent=AGENT` | REQUIRED FLAGS | The name of the agent in Agent Registry that is affected by this policy. |
| `gcloud ai semantic-governance-policies create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | The user-defined name of the semantic governance policy. |
| `gcloud ai semantic-governance-policies create` | `--natural-language-constraint=NATURAL_LANGUAGE_CONSTRAINT` | REQUIRED FLAGS | The natural language constraint of the semantic governance policy. |
| `gcloud ai semantic-governance-policies create` | `--agent-response-denial-message=AGENT_RESPONSE_DENIAL_MESSAGE` | OPTIONAL FLAGS | Sets agent\_response\_customization.denial\_message on the policy: a custom message shown to the end user when the policy denies a request. |
| `gcloud ai semantic-governance-policies create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud ai semantic-governance-policies create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The description of the semantic governance policy. |
| `gcloud ai semantic-governance-policies create` | `--ignore-conflicts` | OPTIONAL FLAGS | Save the policy without checking it for conflicts with other policies on its agent. |
| `gcloud ai semantic-governance-policies create` | `--mcp-tools=MCP_TOOLS` | OPTIONAL FLAGS | The MCP tools that are affected by this policy. |
| `gcloud ai semantic-governance-policies delete` | `POLICY` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud ai semantic-governance-policies delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location containing the policy. |
| `gcloud ai semantic-governance-policies delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud ai semantic-governance-policies delete` | `--etag=ETAG` | FLAGS | The etag of the SemanticGovernancePolicy to delete. |
| `gcloud ai semantic-governance-policies describe` | `POLICY` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud ai semantic-governance-policies describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location containing the policy. |
| `gcloud ai semantic-governance-policies list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud ai semantic-governance-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud ai semantic-governance-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud ai semantic-governance-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud ai semantic-governance-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud ai semantic-governance-policies update` | `POLICY` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud ai semantic-governance-policies update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location to update the policy in. |
| `gcloud ai semantic-governance-policies update` | `--agent=AGENT` | FLAGS | The name of the agent in Agent Registry that is affected by this policy. |
| `gcloud ai semantic-governance-policies update` | `--agent-response-denial-message=AGENT_RESPONSE_DENIAL_MESSAGE` | FLAGS | Sets agent\_response\_customization.denial\_message on the policy: a custom message shown to the end user when the policy denies a request. |
| `gcloud ai semantic-governance-policies update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud ai semantic-governance-policies update` | `--description=DESCRIPTION` | FLAGS | The description of the semantic governance policy. |
| `gcloud ai semantic-governance-policies update` | `--display-name=DISPLAY_NAME` | FLAGS | The user-defined name of the semantic governance policy. |
| `gcloud ai semantic-governance-policies update` | `--etag=ETAG` | FLAGS | The etag of the semantic governance policy. |
| `gcloud ai semantic-governance-policies update` | `--ignore-conflicts` | FLAGS | Save the change without checking the policy for conflicts with other policies on its agent. |
| `gcloud ai semantic-governance-policies update` | `--mcp-tools=MCP_TOOLS` | FLAGS | The MCP tools that are affected by this policy. |
| `gcloud ai semantic-governance-policies update` | `--natural-language-constraint=NATURAL_LANGUAGE_CONSTRAINT` | FLAGS | The natural language constraint of the semantic governance policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`), fixed names (such as `my-policy`; a name that the example creates is left as it is) or generic names (`agent-name`) are written as placeholders (`AGENT`, `POLICY_ID`), also in their descriptions.
- Corrected from the official docs: the `--mcp-tools` description of `create` and `update` gives the syntax `--mcp-tools=mcp-server=S1,tools=T1;T2` without quotes; a shell ends the command at `;`, so gcloud receives only `--mcp-tools=mcp-server=S1,tools=T1` and the shell then runs `T2` as a command (measured with `/bin/bash`). `mcp_tools_parser` in `command_lib/ai/semantic_governance_policies/util.py` of Google Cloud CLI 593.0.0 says "The 'tools' key is optional and should be a semi-colon separated list of tool names." and parses the quoted value `mcp-server=S1,tools=T1;T2` into `{'mcpServer': 'S1', 'tools': ['T1', 'T2']}` (measured; `create` and `update` with that value reach the authentication step). This page writes `--mcp-tools='mcp-server=S1,tools=T1;T2'` there; the help has no runnable form of it (Adapted).
- Launch stage: semantic governance is in Preview (the source: subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support), although Google Cloud CLI 593.0.0 has the commands in the GA track (`gcloud ai semantic-governance-policies`, `gcloud ai semantic-governance-policy-engine`) as well as in beta; the release track of a gcloud command is not the launch stage of the feature. See [semantic-governance-overview.md](../../agent-gateway-governance/semantic-governance-overview.md) of this skill. Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview (retrieved 2026-11-21).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai/semantic-governance-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
