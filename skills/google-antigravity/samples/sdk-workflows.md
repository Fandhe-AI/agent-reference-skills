---
source: https://antigravity.google/docs/sdk/workflows
---

# SDK Dynamic Workflows

Orchestrate parallel fan-out and a lead synthesizer in Python with `@workflows.define` and `agent.beta.run_workflow()`.

## Signature / Usage

```python
import asyncio
import os
from google.antigravity import Agent, LocalAgentConfig, types
from google.antigravity.beta import workflows


@workflows.define
async def security_audit() -> None:
    """Reads target files, audits them in parallel, and synthesizes findings."""
    workflows.phase("Read and audit files")

    async def audit_file(path: str):
        content = await workflows.call_tool("read_file", Path=path)
        return await workflows.agent(
            f"Identify the primary security issue in `{path}` in one sentence:\n{content}",
            schema={"type": "string"},
            role=f"Audit {path.rsplit('/', 1)[-1]}",
            type_name="file_auditor",
        )

    findings = await workflows.parallel(workflows.args["paths"], audit_file)

    workflows.phase("Synthesize report")
    combined = "\n".join(str(item).strip() for item in findings)
    lead = workflows.agent(
        "You are the lead security reviewer.",
        role="Lead Reviewer",
        type_name="lead_synthesizer",
    )
    summary = await lead(
        f"Summarize these findings:\n{combined}",
        schema={
            "type": "object",
            "properties": {
                "total_issues": {"type": "integer"},
                "highest_severity": {"type": "string"},
                "summary": {"type": "string"},
            },
            "required": ["total_issues", "highest_severity", "summary"],
        },
    )
    remediation = await lead(
        "Propose a one-sentence fix for the highest-severity issue.",
        schema={"type": "string"},
    )
    workflows.log(
        f"{summary['total_issues']} issues "
        f"(highest={summary['highest_severity']}): {summary['summary']}"
    )
    workflows.log(f"Fix: {remediation}")


async def main() -> None:
    file_auditor = types.SubagentConfig(
        name="file_auditor",
        description="Audits a single code snippet for vulnerabilities.",
        system_instructions="Report the key vulnerability in one concise sentence.",
        capabilities=types.SubagentCapabilities(enabled_tools=[]),
    )
    lead_synthesizer = types.SubagentConfig(
        name="lead_synthesizer",
        description="Combines security findings across multiple turns.",
        system_instructions="Synthesize findings and match each turn's JSON schema.",
        capabilities=types.SubagentCapabilities(enabled_tools=[]),
    )

    config = LocalAgentConfig(
        workspaces=["./project"],
        subagents=[file_auditor, lead_synthesizer],
    )

    async with Agent(config) as agent:
        result = await agent.beta.run_workflow(
            security_audit,
            args={
                "paths": [
                    os.path.abspath("./project/auth.py"),
                    os.path.abspath("./project/db.py"),
                ]
            },
        )
        print(result.output)


if __name__ == "__main__":
    asyncio.run(main())
```

## Notes

- Workflows are a preview `google.antigravity.beta` API and may change between minor releases.
- Primitives such as `workflows.phase()` and `workflows.agent()` are compile-time stubs; calling them in the host process raises `RuntimeError`. Always run through `agent.beta.run_workflow(...)`.
- The compiled script runs in an isolated subprocess: host globals are not in scope, so pass inputs through `args={...}`.
- Requires `enable_subagents=True` and `BuiltinTools.RUN_WORKFLOW` (both default on) and policies that allow `run_workflow`.
- Source: https://antigravity.google/docs/sdk/workflows (retrieved 2026-12-07)

## Related

- [Workflows authoring](../references/sdk/workflows-authoring.md)
- [Workflow primitives](../references/sdk/workflow-primitives.md)
- [Workflow validation and results](../references/sdk/workflow-validation-and-results.md)
