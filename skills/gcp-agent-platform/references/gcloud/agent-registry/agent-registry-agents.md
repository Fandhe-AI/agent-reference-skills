---
source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-registry/agents
---

# gcloud agent-registry agents

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud agent-registry agents describe

```text
NAME
    gcloud agent-registry agents describe - get details of an agent

SYNOPSIS
    gcloud agent-registry agents describe (AGENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieve metadata and properties of a specific agent.

EXAMPLES
    To describe agent 'my-agent' in location 'us-central1', run:

        $ gcloud agent-registry agents describe my-agent \
            --location=us-central1

POSITIONAL ARGUMENTS
     Agent resource - Name of the resource The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument agent on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AGENT
          ID of the agent or fully qualified identifier for the agent.

          To set the agent attribute:
          + provide the argument agent on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the agent resource.

          To set the location attribute:
          + provide the argument agent on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the agentregistry/v1 API. The full documentation for this
    API can be found at: https://docs.cloud.google.com/agent-registry/overview

NOTES
    This variant is also available:

        $ gcloud alpha agent-registry agents describe
```

### gcloud agent-registry agents list

```text
NAME
    gcloud agent-registry agents list - list accessible agents

SYNOPSIS
    gcloud agent-registry agents list --location=LOCATION [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all agents accessible by the caller in a given project and location.

EXAMPLES
    To list agents in location 'us-central1', run:

        $ gcloud agent-registry agents list --location=us-central1

REQUIRED FLAGS
     Location resource - Parent value for ListAgentsRequest This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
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

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the agentregistry/v1 API. The full documentation for this
    API can be found at: https://docs.cloud.google.com/agent-registry/overview

NOTES
    This variant is also available:

        $ gcloud alpha agent-registry agents list
```

### gcloud agent-registry agents search

```text
NAME
    gcloud agent-registry agents search - search for agents matching a query

SYNOPSIS
    gcloud agent-registry agents search --location=LOCATION
        [--page-size=PAGE_SIZE] [--page-token=PAGE_TOKEN]
        [--search-string=SEARCH_STRING] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Search across all accessible agents matching specific filter expressions.

EXAMPLES
    To search agents in location 'us-central1' matching query
    'displayName:Gemini Enterprise Core Assistant', run:

        $ gcloud agent-registry agents search --location=us-central1 \
            --search-string="displayName:Gemini Enterprise Core Assistant"

REQUIRED FLAGS
     Location resource - Parent value for SearchAgentsRequest. Format:
     projects/{project}/locations/{location}. This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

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
     --page-size=PAGE_SIZE
        The maximum number of agents to return. The service may return fewer
        than this value. If unspecified, at most 20 agents will be returned.
        The maximum value is 100; values above 100 will be coerced to 100.

     --page-token=PAGE_TOKEN
        A page token, received from a previous SearchAgents call.

     --search-string=SEARCH_STRING
        Search criteria used to select the Agents to return. If no search
        criteria is specified then all accessible Agents will be returned.

        Search expressions can be used to restrict results based upon
        searchable fields, where the operators can be used along with the
        suffix wildcard symbol *. See instructions
        (https://docs.cloud.google.com/agent-registry/search-agents-and-tools)
        for more details.

        Allowed operators: =, :, NOT, AND, OR, and ().

        Examples:

        * agentId="urn:agent:projects-123:projects:123:locations:us-central1:reasoningEngines:1234"
          to find the agent with the specified agent ID.
        * name:important to find agents whose name contains important as a
          word.
        * displayName:works* to find agents whose display name contains words
          that start with works.
        * skills.tags:test to find agents whose skills tags contain test.
        * planner OR booking to find agents whose metadata contains the words
          planner or booking.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the agentregistry/v1 API. The full documentation for this
    API can be found at: https://docs.cloud.google.com/agent-registry/overview

NOTES
    This variant is also available:

        $ gcloud alpha agent-registry agents search
```

### gcloud alpha agent-registry agents describe

```text
NAME
    gcloud alpha agent-registry agents describe - get details of an agent

SYNOPSIS
    gcloud alpha agent-registry agents describe (AGENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-registry agents list

```text
NAME
    gcloud alpha agent-registry agents list - list agents

SYNOPSIS
    gcloud alpha agent-registry agents list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-registry agents search

```text
NAME
    gcloud alpha agent-registry agents search - search for agents matching a
        query

SYNOPSIS
    gcloud alpha agent-registry agents search --location=LOCATION
        [--page-size=PAGE_SIZE] [--page-token=PAGE_TOKEN]
        [--search-string=SEARCH_STRING] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud agent-registry agents describe` | `AGENT` | POSITIONAL ARGUMENTS | ID of the agent or fully qualified identifier for the agent. |
| `gcloud agent-registry agents describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the agent resource. |
| `gcloud agent-registry agents list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud agent-registry agents list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud agent-registry agents list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud agent-registry agents list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud agent-registry agents list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud agent-registry agents list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud agent-registry agents search` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud agent-registry agents search` | `--page-size=PAGE_SIZE` | OPTIONAL FLAGS | The maximum number of agents to return. |
| `gcloud agent-registry agents search` | `--page-token=PAGE_TOKEN` | OPTIONAL FLAGS | A page token, received from a previous SearchAgents call. |
| `gcloud agent-registry agents search` | `--search-string=SEARCH_STRING` | OPTIONAL FLAGS | Search criteria used to select the Agents to return. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Source inconsistency: the `--search-string` description of `gcloud agent-registry agents search` gives the example `agentId="urn:agent:projects-123:projects:123:locations:us-central1:reasoningEngines:1234"`, without the `aiplatform:` segment, while the Agent Registry identifiers page gives the Agent Runtime format `urn:agent:projects-PROJECT_NUMBER:projects:PROJECT_NUMBER:locations:REGION:aiplatform:reasoningEngines:AGENT_ID` (https://docs.cloud.google.com/agent-registry/identity-and-identifiers, retrieved 2026-11-26) and the `searchString` field of `SearchAgentsRequest` in the Agent Registry API Discovery document gives `agentId="urn:agent:projects-123:projects:123:locations:us-central1:aiplatform:reasoningEngines:1234"` (https://agentregistry.googleapis.com/$discovery/rest?version=v1, retrieved 2026-11-14). The help text above is left verbatim. The search guide says that `agentId` "also supports exact matches with `=`" (https://docs.cloud.google.com/agent-registry/search-agents-and-tools, retrieved 2026-11-21), so a value copied from the help example does not match the documented identifier format: use the `agentId` of the registered agent exactly as `gcloud agent-registry agents list --location=LOCATION` or `gcloud agent-registry agents describe AGENT --location=LOCATION` prints it.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-registry/agents (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
