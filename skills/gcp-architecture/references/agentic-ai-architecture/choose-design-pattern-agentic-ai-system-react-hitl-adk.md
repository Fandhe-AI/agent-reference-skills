---
source: https://docs.cloud.google.com/architecture/choose-design-pattern-agentic-ai-system
---

# Choose a design pattern for your agentic AI system: ReAct, human-in-the-loop and ADK orchestration

The ReAct pattern, the human-in-the-loop pattern, and the workflow types that ADK supports to implement the design patterns.

## Signature / Usage

### Reason and act (ReAct) pattern

- The model frames its thought processes and actions as a sequence of natural language interactions, in an iterative loop of thought, action and observation until an exit condition is met:
  - **Thought**: the model reasons about the task and decides what to do next, evaluating all information gathered to determine whether the request is fully answered.
  - **Action**: if the task isn't complete, it selects a tool and forms a query to gather more information; if complete, it formulates the final answer, which ends the loop.
  - **Observation**: the model receives the tool output and saves relevant information in its memory, so it can build on previous observations and avoid repeating itself or losing context.
- The loop ends when the agent finds a conclusive answer, reaches a preset maximum number of iterations, or encounters an error that prevents it from continuing. It lets the agent dynamically build a plan, gather evidence and adjust its approach.
- Use for complex, dynamic tasks requiring continuous planning and adaptation. Example: a robotics agent generating a path from an initial state to a goal state (thought optimizes for metrics like time or energy; action moves along a calculated path segment; observation saves the new position and environment changes), adhering to dynamic constraints such as avoiding new obstacles.
- A single ReAct agent can be simpler and more cost-effective to implement and maintain than a complex multi-agent system. Model thinking provides a transcript of the model's reasoning, which helps debugging.
- Trade-offs: the iterative multi-step loop can lead to higher end-to-end latency than a single query; effectiveness depends heavily on the quality of the model's reasoning, and "an error or a misleading result from a tool in one observation step can propagate and cause the final answer to be incorrect".

### Human-in-the-loop pattern

- Integrates points for human intervention directly into the agent's workflow. At a predefined checkpoint the agent system pauses and triggers a review request through an external messaging system, which forwards the proposed response to a human reviewer. The reviewer returns an evaluation through the messaging system: if approved, the agent system sends the response to the user; otherwise it follows a predefined process to generate a new response or incorporate the reviewer's corrections before continuing.
- Use for tasks that require human oversight, subjective judgment or final approval for critical actions, such as approving a large financial transaction, validating the summary of a sensitive document, or giving subjective feedback on generated creative content. Example: an agent anonymizing a patient dataset for research identifies and redacts all protected health information, then pauses at a final checkpoint for a human compliance officer to validate the dataset and approve its release, "which helps to ensure that no sensitive data is exposed".
- Improves safety and reliability by inserting human judgment at critical decision points. Trade-off: can add significant architectural complexity because you must build and maintain the external system for user interaction.

### Multi-agent orchestration with ADK

- ADK is an open-source framework for developing and orchestrating single-agent and multi-agent systems. To implement the patterns above, ADK lets you compose agents, tools and deterministic code functions into structured agent workflows.
- Workflow types:
  - **Graph-based workflows**: define application logic as a declarative graph of execution nodes and edges to build flexible execution paths that route data between AI agents, tools, deterministic code functions and nested workflows.
  - **Dynamic workflows**: define workflow logic imperatively with standard programming constructs (`if` and `else`, `while` and `for` loops, concurrent task execution); typed outputs pass directly between node calls while ADK automatically tracks and checkpoints each child node execution.
  - **Collaborative coordination workflows**: define the workflow as a multi-agent team; a coordinator agent uses an AI model to interpret the request, decompose the problem and dynamically delegate sub-tasks to specialized subagents. ADK automatically generates delegation tools for each declared subagent so the coordinator can route tasks at runtime.

## Options / Props

| Pattern | Loop / checkpoint | Use for | Main trade-off |
|---|---|---|---|
| ReAct | Thought, action, observation until answer, max iterations or error | Complex, dynamic tasks needing continuous planning | Higher end-to-end latency; tool errors can propagate to the final answer |
| Human-in-the-loop | Agent pauses at predefined checkpoint for human review | Approvals, subjective judgment, critical actions | External interaction system to build and maintain |

| ADK workflow type | Definition style | Notes |
|---|---|---|
| Graph-based | Declarative graph of nodes and edges | Flexible paths between agents, tools, code functions, nested workflows |
| Dynamic | Imperative code (`if`, loops, concurrency) | Typed outputs between nodes; automatic checkpointing of child node executions |
| Collaborative coordination | Multi-agent team with a model-based coordinator | Delegation tools generated automatically for declared subagents |

## Notes

- Source: https://docs.cloud.google.com/architecture/choose-design-pattern-agentic-ai-system (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- ADK usage and Cloud Run hosting of agents belong to the `gcp-agent-platform` and `gcp-run` skills.

## Related

- [choose-design-pattern-agentic-ai-system-multi-agent-patterns.md](./choose-design-pattern-agentic-ai-system-multi-agent-patterns.md)
- [choose-agentic-ai-architecture-components-memory-patterns-models.md](./choose-agentic-ai-architecture-components-memory-patterns-models.md)
- [multiagent-ai-system-architecture.md](./multiagent-ai-system-architecture.md)
