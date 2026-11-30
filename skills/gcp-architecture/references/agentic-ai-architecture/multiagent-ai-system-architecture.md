---
source: https://docs.cloud.google.com/architecture/multiagent-ai-system
---

# Multi-agent AI system in Google Cloud: architecture, use cases and system design

Reference architecture for a multi-agent AI system: components, the example agentic flow, products and tools used, example use cases (financial advisor, research assistant, supply chain optimizer), design alternatives, system design recommendations, and deployment samples. Security, reliability, operations, cost and performance considerations are in the sibling page.

## Signature / Usage

### Purpose and audience

- A multi-agent AI system optimizes complex and dynamic processes by segmenting them into discrete tasks that multiple specialized AI agents collaboratively execute.
- Audience: architects, developers and administrators who build and manage AI infrastructure and applications in the cloud; assumes foundational understanding of AI agents and models. The document doesn't give specific guidance for designing and coding AI agents.

### Architecture components

- **Frontend**: users interact through a frontend such as a chat interface, running as a serverless Cloud Run service.
- **Agents**: a coordinator agent controls the system and invokes an appropriate subagent to trigger the agentic flow. Agents communicate using the Agent2Agent (A2A) protocol, which enables interoperability regardless of programming language and runtime. The example shows agents in a sequential pattern and an iterative refinement pattern.
- **Agents runtime**: agents can be deployed as serverless Cloud Run services, as containerized apps on Google Kubernetes Engine (GKE), or on Agent Runtime on Gemini Enterprise Agent Platform.
- **ADK**: Agent Development Kit provides tools and a framework to develop, test and deploy agents, abstracting the complexity of agent creation.
- **AI model and model runtimes**: agents use an AI model on Gemini Enterprise Agent Platform for inference serving; Cloud Run and GKE are shown as alternative runtimes for the model you choose.
- **Model Armor**: inspection and sanitization of inputs and responses for models deployed in Agent Platform and GKE; can also be used for agent and tool traffic routed through Agent Gateway.
- **MCP clients, servers and tools**: MCP standardizes the interaction between agents and tools. For each agent-tool pair an MCP client sends requests to an MCP server through which the agent accesses a tool such as a database, file system or API.

### Agentic flow

1. A user enters a prompt through a frontend (such as a chat interface) running as a serverless Cloud Run service.
2. The frontend forwards the prompt to a coordinator agent.
3. The coordinator agent starts one of these flows based on the prompt's intent:
   - **Sequential**: the task-A subagent performs a task, then invokes the task-A.1 subagent.
   - **Iterative refinement**: the task-B subagent performs a task; the quality evaluator subagent reviews its output; if unsatisfactory the quality evaluator invokes the prompt enhancer subagent to refine the prompt; the task-B subagent performs its task again with the enhanced prompt. The cycle continues until the output is satisfactory or the maximum number of iterations is reached.
   - The example includes a human-in-the-loop path so human users can intervene when necessary.
4. The task-A.1 subagent and the quality evaluator subagent independently invoke the response generator subagent.
5. The response generator subagent generates a response, performs validation and grounding checks, and sends the final response to the user through the coordinator agent.

### Use cases

Multi-agent systems suit complex use cases needing collaboration and coordination across specialized skill sets. Analyze business processes to identify tasks AI can augment; "focus on tangible business outcomes, like cost reduction and accelerated processing".

- **Financial advisor** (personalized stock trading recommendations and trade execution; sequential pattern): a data retriever agent retrieves real-time and historical stock prices, company financial reports and other data; a financial analyzer agent applies analytics and charting, identifies price movement patterns and makes predictions; a stock recommender agent generates personalized buy and sell recommendations based on the user's risk profile and goals; a trade executor agent buys and sells stocks on behalf of the user.
- **Research assistant** (main flow sequential, plus iterative refinement): a planner agent creates a detailed research plan; a researcher agent identifies internal and external data sources from the plan, gathers and analyzes data, and prepares a summary for an evaluator agent, repeating until the evaluator approves; a report composer agent creates the final report.
- **Supply chain optimizer** (sequential): a warehouse manager agent ensures optimal stock levels by creating re-stock orders based on inventory, demand forecasts and supplier lead times, interacting with the shipment tracker agent (tracks deliveries) and the supplier communicator agent (notifies suppliers about order changes); the shipment tracker agent ensures timely, efficient fulfillment by integrating with suppliers' logistics platforms and carrier systems; the supplier communicator agent communicates with external suppliers on behalf of the other agents.

### Design alternatives

Depending on manageability, control and flexibility requirements, choose from a range of runtime options in Google Cloud for the AI agents and model; see "Choose your agentic AI architecture components".

### System design considerations

#### Region selection

Consider: availability of Google Cloud services in each region; end-user latency requirements; cost of Google Cloud resources; regulatory requirements. Tools: Google Cloud Region Picker (interactive tool based on factors such as carbon footprint, cost and latency); Cloud Location Finder API (public API to find deployment locations in Google Cloud, Google Distributed Cloud and other cloud providers).

#### Agent design

General recommendations (detailed guidance on writing agent code and logic is out of scope):

- **Agent definition and design**: clearly define the business goal of the system and each agent's task; choose an agent design pattern that best meets your requirements; use ADK to create, deploy and manage the architecture.
- **Agent interactions**: design human-facing agents to support natural language interactions; ensure each agent clearly communicates its actions and status to dependent clients; design agents to detect and handle ambiguous queries and nuanced interactions.
- **Context, tools and data**: ensure agents have sufficient context to track multi-turn interactions and session parameters; clearly describe the purpose, arguments and usage of each tool; ground responses in reliable data sources to reduce hallucinations; implement logic to handle no-match situations such as an off-topic prompt.

### Deployment

The sample code is described as "fully functional starting points for learning and experimentation"; for production "you must customize the code based on your specific business and technical requirements".

| Sample | Purpose | URL |
|---|---|---|
| Course creator (Gemini and Gemma models) | Build structured educational courses | https://codelabs.developers.google.com/next26/multi-agent-system#0 |
| Course creator (Gemini model) | Build structured educational courses | https://codelabs.developers.google.com/codelabs/production-ready-ai-roadshow/1-building-a-multi-agent-system/building-a-multi-agent-system#0 |
| Financial advisor | Analyze stock market data, create trading strategies, define execution plans, evaluate risks | https://github.com/google/adk-recipes/tree/main/contrib/python/financial-advisor |
| Research assistant | Plan and conduct research, evaluate findings, compose a report | https://github.com/google/adk-recipes/tree/main/core/python/deep-search |
| Search optimizer | Find search keywords, analyze web pages, suggest search optimizations | https://github.com/google/adk-recipes/tree/main/contrib/python/brand-search-optimization |
| Airbnb planner (with A2A and MCP) | For a location and time, find Airbnb listings and get weather information | https://github.com/a2aproject/a2a-samples/tree/main/samples/python/agents/airbnb_planner_multiagent |

## Options / Props

### Products and tools used

| Product | Role |
|---|---|
| Cloud Run | Serverless containers (frontend, optionally agents and models) |
| Gemini Enterprise Agent Platform | Build, scale, govern and optimize enterprise-grade AI agents |
| Google Kubernetes Engine (GKE) | Operate containerized applications at scale |
| Model Armor | Protection against prompt injection, sensitive data leaks and harmful content |
| Agent Development Kit (ADK) | Tools and libraries to develop, test and deploy agents |
| Agent2Agent (A2A) protocol | Agent communication and interoperability regardless of language and runtime |
| Model Context Protocol (MCP) | Open standard for connecting AI applications to external systems |

### Example use cases

| Use case | Pattern | Agents |
|---|---|---|
| Financial advisor | Sequential | data retriever, financial analyzer, stock recommender, trade executor |
| Research assistant | Sequential main flow with iterative refinement | planner, researcher, evaluator, report composer |
| Supply chain optimizer | Sequential | warehouse manager, shipment tracker, supplier communicator |

## Notes

- Source: https://docs.cloud.google.com/architecture/multiagent-ai-system (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- The "Deployment" table lists the source's sample list in table form.
- Product setup belongs to `gcp-agent-platform`, `gcp-run`, `gcp-gke` and `gcp-security`.

## Related

- [multiagent-ai-system-design-considerations.md](./multiagent-ai-system-design-considerations.md)
- [choose-design-pattern-agentic-ai-system-multi-agent-patterns.md](./choose-design-pattern-agentic-ai-system-multi-agent-patterns.md)
- [choose-agentic-ai-architecture-components-agent-runtime.md](./choose-agentic-ai-architecture-components-agent-runtime.md)
- [multi-tenant-agentic-ai-system-architecture.md](./multi-tenant-agentic-ai-system-architecture.md)
