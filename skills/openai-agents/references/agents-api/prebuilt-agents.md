# Prebuilt Agents

OpenAI publishes agents for code review, CI diagnosis, and security review that you start with `agent_id`; each comes with a model, instructions, and read-only GitHub access, and runs without a sandbox by default.

## Signature / Usage

Code review:

```python
from openai import OpenAI

client = OpenAI()

session = client.beta.agents.sessions.create(
    agent_id="openai-code-review-v1",
    environment={"type": "none"},
    vault_ids=["vault_123"],
    input=(
        "Review https://github.com/OWNER/REPO/pull/123.\n"
        "merge_base=MERGE_BASE_SHA, base_tip=BASE_TIP_SHA,\n"
        "head=HEAD_SHA, changed_files=1"
    ),
)
print(session.id)
```

CI diagnosis:

```python
from openai import OpenAI

client = OpenAI()

session = client.beta.agents.sessions.create(
    agent_id="openai-ci-v1",
    environment={"type": "none"},
    vault_ids=["vault_123"],
    input=(
        "Diagnose GitHub Actions run ID 123456789 in OWNER/REPO."
        " Compare the failures with earlier runs of the same workflow."
    ),
)
print(session.id)
```

Security review:

```python
from openai import OpenAI

client = OpenAI()

session = client.beta.agents.sessions.create(
    agent_id="openai-security-v1",
    environment={"type": "none"},
    vault_ids=["vault_123"],
    input=(
        "Review OWNER/REPO PR #123 for security regressions.\n"
        "merge_base=MERGE_BASE_SHA, head=HEAD_SHA."
    ),
)
print(session.id)
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `openai-code-review-v1` | `agent_id` | GitHub token read access: Contents, Pull requests. In `input`: PR URL, `merge_base`, `base_tip`, `head` (full SHAs), `changed_files` (all files in the PR) |
| `openai-ci-v1` | `agent_id` | GitHub token read access: Contents, Actions. In `input`: `OWNER/REPO` and the completed run ID |
| `openai-security-v1` | `agent_id` | GitHub token read access: Contents. In `input`: repository, PR number, full merge-base and head commit IDs. For a complete review, also supply the diff and the paths the agent may read, in `input` or a follow-up message (its `get_file_contents` tool cannot fetch the PR diff; the example above does not include them) |

## Notes

- Store a fine-grained GitHub token in a vault (`static_bearer` credential for `https://api.githubcopilot.com/mcp/readonly`) and pass the vault ID in `vault_ids`. Keep the token out of prompts and source code.
- Read the result by polling `GET /v1/agents/sessions/{session_id}/turns` until the turn completes, fails, or is cancelled, then list the session items; the report is the final assistant message.
- Code review stops if the base tip, head, or file count changes during the review. CI diagnosis rechecks the run attempt and commit SHA; start a new diagnosis if either changes. It cannot retry jobs or change code.
- A security report with no findings covers only the changes and paths the agent inspected.
- Override settings for one session by passing `agent` next to `agent_id` with only the changed fields; the published agent is unchanged. `agent.instructions` replaces the prebuilt instructions and `agent.tools` replaces the whole tool list, including the GitHub tools.
- To split work, set `agent.multi_agent.enabled` to `true` with `max_concurrent_subagents` (official examples use `2`).
- Source: https://developers.openai.com/api/docs/guides/agents-api/prebuilt-agents/code-review , https://developers.openai.com/api/docs/guides/agents-api/prebuilt-agents/ci-diagnosis , https://developers.openai.com/api/docs/guides/agents-api/prebuilt-agents/security-review (fetched 2026-12-23).

## Related

- [Configuring Agents](./configuration.md)
- [Vaults](./vaults.md)
- [Multi-agent (Agents API)](./multi-agent.md)
