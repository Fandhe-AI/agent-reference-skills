---
source: https://docs.cloud.google.com/architecture/choose-design-pattern-agentic-ai-system
---

# Choose a design pattern for your agentic AI system: requirements, single-agent and multi-agent patterns

Guidance for choosing an agent design pattern: the requirements questions, the single-agent system, and the multi-agent patterns (sequential, parallel, loop, review and critique, iterative refinement, coordinator, hierarchical task decomposition, swarm). ReAct, human-in-the-loop and ADK orchestration are in the sibling page.

## Signature / Usage

### Background

- *Agent design patterns* are common architectural approaches to build agentic applications: a framework for organizing a system's components, integrating the model, and orchestrating a single agent or multiple agents to accomplish a workflow.
- AI agents are effective for open-ended problems that might require autonomous decision-making and complex multi-step workflow management; they excel at solving problems in real time using external data and at automating knowledge-intensive tasks. Use them when you need AI to complete goal-focused tasks with some autonomy; for other use cases you can use assistive and generative AI applications.
- Assumes foundational knowledge of agentic AI systems and how they differ from non-agentic ones (direct model reasoning or RAG).

### Define your requirements

Starting-point questions (not exhaustive):

- **Task characteristics**: Can the task be completed in predefined workflow steps or is it open-ended? Does it need an AI model to orchestrate the workflow?
- **Latency and performance**: Prioritize fast or interactive responses at the cost of accuracy, or tolerate delay for a more accurate or thorough result?
- **Cost**: What is your inference budget? Can you support patterns needing multiple model calls per request?
- **Human involvement**: Does the task involve high-stakes decisions, safety-critical operations, or subjective approvals requiring human judgment?

"If your workload is predictable or highly structured, or if it can be executed with a single call to an AI model, it can be more cost effective to explore non-agentic solutions for your task." For example, you might not need an agentic workflow for summarizing a document, translating text, or classifying customer feedback.

### Single-agent system

- Uses an AI model, a defined set of tools and a comprehensive system prompt to autonomously handle a request. The agent relies on the model's reasoning to interpret the request, plan a sequence of steps and decide which tools to use. The system prompt defines the core task, persona, operations, and the conditions for using each tool.
- Suitable for tasks that need multiple steps and access to external data (for example a customer support agent querying a database for order status, or a research assistant calling APIs to summarize news). A non-agentic system can't autonomously use tools or execute a multi-step plan.
- "If you're early in your agent development, we recommend that you start with a single agent": refine the core logic, prompt and tool definitions before adding architectural complexity.
- Performance can degrade with more tools and more complex tasks (increased latency, incorrect tool selection or use, failure to complete the task). Often mitigated by refining reasoning with techniques like the ReAct pattern; if the workflow needs several distinct responsibilities, consider a multi-agent system.

### Multi-agent systems

- Orchestrate multiple specialized agents to solve a problem a single agent can't reliably manage: decompose a large objective into sub-tasks, each assigned to a dedicated agent with a specific skill, interacting through collaborative or hierarchical workflows. The modular design can improve scalability, reliability and maintainability compared to a single agent with a monolithic prompt.
- Each agent needs specific context (documentation, historical preferences, links, conversational history, operational constraints). Managing this information flow is *context engineering*: isolating context for an agent, persisting information across steps, or compressing large amounts of data.
- Security: AI agents introduce unique and critical risks that conventional, deterministic practices might not mitigate adequately. Use Agent Gateway for ingress and egress traffic routing and security, Agent Identity for workload-bound authentication and least-privilege access control, and Agent Registry to help ensure that verified tools and subagents are used.
- Guidance is not exhaustive; see "Multi-agent AI system in Google Cloud" design considerations.

#### Sequential pattern

- Executes specialized agents in a predefined, linear order; the output of one agent is the direct input of the next.
- Use for highly structured, repeatable processes where the sequence doesn't change. Example: a data processing pipeline with a data extraction agent, then a data cleaning agent, then a data loading agent.
- Can reduce latency and operational costs compared with a pattern that uses an AI model to orchestrate. Trade-off: the rigid structure makes it hard to adapt to dynamic conditions or skip unnecessary steps, causing inefficient processing or higher cumulative latency if an unneeded step is slow.

#### Parallel pattern

- Also called the concurrent pattern. Multiple specialized subagents perform a task or sub-tasks independently at the same time; their outputs are synthesized into the final response. It operates on predefined logic without consulting an AI model for orchestration.
- Use when sub-tasks can run concurrently to reduce latency or gather diverse perspectives (disparate sources, evaluating several options). Example: fan out a feedback entry to sentiment analysis, keyword extraction, categorization and urgency detection agents, then a final agent gathers the four outputs.
- Reduces latency compared with sequential. Trade-offs: higher immediate resource utilization and token consumption (higher operational cost); the gather step needs complex logic to synthesize potentially conflicting results.

#### Loop pattern

- Repeatedly executes a predefined sequence of specialized subagents until a termination condition is met. After all subagents finish, the loop agent evaluates the exit condition (a maximum number of iterations or a custom state); the exit condition can be evaluated at any point in the flow.
- Use for iterative refinement or self-correction, such as generating content and having a critic agent review it until it meets a quality standard.
- Primary trade-off: risk of an infinite loop if the termination condition isn't correctly defined or subagents fail to produce the required state, leading to excessive operational cost, high resource consumption and systems that stop responding.

#### Review and critique pattern

- Also called the generator and critic pattern; an implementation of the loop pattern. A generator agent creates an initial output (such as code or a summary); a critic agent evaluates it against predefined criteria (factual accuracy, formatting rules, safety guidelines) and can approve, reject, or return it with feedback for revision.
- Suitable where outputs must be highly accurate or conform to strict constraints before being presented or used downstream. Example: a critic agent acting as a security auditor checks generated code for vulnerabilities or verifies it passes all unit tests.
- Improves quality, accuracy and reliability with a dedicated verification step, at the cost of latency and operational expense: at least one additional model call, and with revision loops both latency and cost accumulate per iteration.

#### Iterative refinement pattern

- An implementation of the loop pattern. One or more agents work in a loop to modify a result stored in the session state each iteration, until the output meets a predefined quality threshold or a maximum number of iterations is reached (which prevents infinite loops).
- Example from the source: a generator loop agent sends its output to a quality evaluator subagent. If the quality score meets requirements, the generator sends the approved response to the user; if not, the quality evaluator passes the result to a prompt enhancer subagent, which sends an updated prompt back to the generator for the next cycle.
- Suitable for complex generation where output is hard to achieve in one step: writing and debugging code, a detailed multi-part plan, drafting and revising a long-form document (for example generate a blog draft, critique flow and tone, rewrite).
- Can produce highly complex or polished outputs; the loop increases latency and cost each cycle and adds architectural complexity, requiring carefully designed exit conditions such as a quality evaluation or a maximum iteration limit.

#### Coordinator pattern

- A central coordinator agent analyzes and decomposes the request into sub-tasks and dispatches each to a specialized agent (an expert in a function such as querying a database or calling an API).
- Distinction: it uses an AI model to orchestrate and dynamically route tasks; by contrast the parallel pattern relies on a hardcoded workflow.
- Use for structured business processes needing adaptive routing. Example: a customer service coordinator determines whether a request is order status, product return or refund, and routes to the appropriate specialized agent.
- Offers flexibility compared with rigid workflows (handles a wider variety of inputs, adapts at runtime). Trade-off: because the coordinator and each specialized agent rely on a model for reasoning, there are more model calls than a single-agent system; it can give higher-quality reasoning but increases token throughput, operational cost and overall latency.

#### Hierarchical task decomposition pattern

- An implementation of the coordinator pattern: a top-level root agent decomposes a complex task into sub-tasks and delegates each to a specialized subagent at a lower level; this can repeat through multiple layers until a worker agent at the lowest level can execute directly.
- Use for ambiguous, open-ended problems needing multi-step reasoning (research, planning, synthesis). Example: decompose a research project into gathering information, analyzing findings and synthesizing the report, delegated to data gathering, analysis and report writing agents.
- Suitable for highly complex and ambiguous problems and can give more comprehensive, higher-quality results than simpler patterns. Trade-offs: considerable architectural complexity (harder to design, debug and maintain) and a high number of model calls, which significantly increases latency and operational cost compared with other patterns.

#### Swarm pattern

- A collaborative, all-to-all communication approach: multiple specialized agents iteratively refine a solution to a complex problem. A dispatcher agent interprets the request and routes it to the agent best suited to begin; each agent can communicate with every other agent to share findings, critique proposals and build on each other's work; any agent can hand off to a better-suited agent or communicate the final response to the user through the dispatcher agent.
- A swarm typically lacks a central supervisor or coordinator; the dispatcher doesn't orchestrate the workflow (unlike the coordinator pattern) but facilitates communication between the swarm subagents and the user. "To ensure that the swarm eventually stops and returns a result, you must define an explicit exit condition", often a maximum number of iterations, a time limit, or achievement of a goal such as consensus.
- Use for ambiguous or highly complex problems that benefit from debate and iterative refinement. Example: designing a new product with market researcher, engineering and financial modeling agents converging on a specification.
- Can produce high-quality and creative solutions, but is the most complex and costly multi-agent pattern. With no model-based orchestrator there is a risk of unproductive loops or failure to converge; you must design sophisticated logic for inter-agent communication, the iterative workflow, and the cost and latency of a dynamic multi-turn conversation.

## Options / Props

| Pattern | Orchestration | Use for | Main trade-off |
|---|---|---|---|
| Single agent | One model, tools, system prompt | Multi-step tasks needing external data; recommended starting point | Degrades with many tools and complex tasks |
| Sequential | Predefined linear order | Structured, repeatable processes | Rigid; cumulative latency |
| Parallel (concurrent) | Predefined logic, no AI orchestration | Independent sub-tasks, diverse perspectives | Higher cost and token use; complex gather logic |
| Loop | Predefined sequence repeated until exit condition | Iterative refinement, self-correction | Infinite-loop risk |
| Review and critique (generator and critic) | Loop with generator then critic | Outputs needing high accuracy or strict constraints | Extra model call per review; cost accumulates per iteration |
| Iterative refinement | Loop modifying result in session state | Complex generation not achievable in one step | Latency and cost each cycle; needs exit conditions |
| Coordinator | AI model routes tasks dynamically | Structured processes needing adaptive routing | More model calls; higher token throughput, cost and latency |
| Hierarchical task decomposition | Multi-level coordinators (root agent to workers) | Ambiguous, open-ended multi-step problems | Complexity; high model-call count, latency and cost |
| Swarm | Dispatcher plus all-to-all collaboration, no central supervisor | Ambiguous, highly complex problems benefiting from debate | Most complex and costly; may not converge; explicit exit condition required |

## Notes

- Source: https://docs.cloud.google.com/architecture/choose-design-pattern-agentic-ai-system (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Product-level setup of Agent Gateway, Agent Identity, Agent Registry and ADK belongs to the `gcp-agent-platform` skill.

## Related

- [choose-design-pattern-agentic-ai-system-react-hitl-adk.md](./choose-design-pattern-agentic-ai-system-react-hitl-adk.md)
- [choose-agentic-ai-architecture-components-memory-patterns-models.md](./choose-agentic-ai-architecture-components-memory-patterns-models.md)
- [multiagent-ai-system-architecture.md](./multiagent-ai-system-architecture.md)
