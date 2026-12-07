---
source: https://antigravity.google/docs/sdk/workflows
---

# Workflows: authoring (beta)

Orchestrate multi-agent fan-out, staged pipelines, programmatic tool calls, and multi-turn specialist conversations in Python using `google.antigravity.beta.workflows` and `await agent.beta.run_workflow(...)`.

## Signature / Usage

```python
from google.antigravity import Agent, LocalAgentConfig, beta
from google.antigravity.beta import workflows

assert beta.is_beta(workflows)
assert beta.is_beta(beta.WorkflowResult)
```

### Decorated function (`@workflows.define`)

```python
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
```

### External script (`script_path`)

```python
# workflows/release_checklist.py
phase("Sequential verification")
checks = args.get("checks", ["unit_tests", "type_check", "lint"])

results = await pipeline(
    checks,
    lambda item: agent(
        f"Verify the '{item}' release gate and report status in one sentence.",
        schema={"type": "string"},
        role=f"Verify {item}",
    ),
)

for name, outcome in zip(checks, results):
    log(f"{name}: {str(outcome).strip()}")
```

```python
from google.antigravity import Agent, LocalAgentConfig

async with Agent(LocalAgentConfig(workspaces=["./project"])) as agent:
    result = await agent.beta.run_workflow(
        script_path="workflows/release_checklist.py",
        description="Run the sequential release verification checklist",
        args={"checks": ["unit_tests", "docs_links"]},
    )
    print(result.output)
```

## Notes

- Beta API: `google.antigravity.beta` (`beta.workflows`, `agent.beta.run_workflow()`, `beta.WorkflowResult`, `beta.WorkflowProgress`) may change between minor releases. Use `beta.is_beta(obj)` to check.
- Requirements: `enable_subagents=True` and `BuiltinTools.RUN_WORKFLOW` active (both default). `agent.beta.run_workflow()` raises `ValueError` if either is disabled, and a custom `enabled_tools` allowlist must include `RUN_WORKFLOW`. Active policies must allow `run_workflow` plus any tools used by spawned workflow agents. The default `policy.confirm_run_command()` allows `run_workflow` and file tools while blocking `run_command`.
- `@workflows.define` decorates a zero-argument `async def` (or `def`) function. At decoration time the SDK extracts the AST body, strips the leading docstring, rewrites `workflows.<primitive>` references, validates syntax rules, and returns a frozen `workflows.WorkflowDefinition` dataclass (`name`, `description`, `source`, `fn`).
- Primitives are compile-time stubs: calling them directly in your host process raises `RuntimeError`. Because the compiled script runs in an isolated subprocess, host module globals and closures are not in scope (`NameError`; pass inputs via `args={...}`), and every `workflows.agent(...)` turn or `workflows.call_tool(...)` coroutine must be awaited.
- In standalone `.py` scripts the runtime injects `phase`, `log`, `agent`, `call_tool`, `parallel`, `pipeline`, `args`, and `ToolError` as top-level globals (no import) and enables top-level `await`. Relative `script_path` values are checked against each directory in `config.workspaces` first, then the current working directory; the file is validated with `workflows.validate_workflow_source()` before the turn (`FileNotFoundError` if missing, `workflows.WorkflowError` if invalid).
- Sample: `workflows.py` in the SDK repository. These workflows are Antigravity SDK Python workflows, unrelated to GitHub Actions workflows or Cloudflare Workflows.
- Source: https://antigravity.google/docs/sdk/workflows (retrieved 2026-12-07)

## Related

- [workflow-primitives.md](./workflow-primitives.md)
- [workflow-validation-and-results.md](./workflow-validation-and-results.md)
- [static-subagents.md](./static-subagents.md)
