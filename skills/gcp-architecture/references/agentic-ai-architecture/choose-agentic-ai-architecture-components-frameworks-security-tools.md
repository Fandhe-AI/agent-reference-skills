---
source: https://docs.cloud.google.com/architecture/choose-agentic-ai-architecture-components
---

# Choose agentic AI architecture components: overview, frameworks, security and tools

First part of the guide to choosing architectural components for agentic AI applications on Google Cloud: the component overview, agent development frameworks, frontend frameworks and protocols, agent security and governance, and agent tools (built-in, MCP, API management, custom function tools, tool bloat).

## Signature / Usage

### Agent architecture overview

- The design process is iterative: "Periodically reassess your architecture as your workload characteristics change, as your requirements evolve, or as new Google Cloud products and features become available."
- An agent is an application that achieves a goal by processing input, reasoning with available tools and acting on its decisions. An AI model is the core reasoning engine; tools let the model interact with external systems and data; a memory system can maintain context and learn from interactions. The goal is an autonomous system that understands user intent, creates a multi-step plan and executes it with the available tools.
- Components: agent development framework; frontend framework; agent security and governance; agent tools (databases, APIs, services, files and functions, used directly as functions or through a communication protocol); agent memory (short-term and long-term); agent design patterns; agent runtime; AI models; model runtime.
- Interactions in the source diagram:
  1. A user interacts with a frontend app built with a frontend framework.
  2. The frontend app communicates with the agent system, built with an agent development framework and hosted in an agent runtime.
  3. The agent system exchanges reasoning requests and responses with an AI model hosted in a model runtime.
  4. The agent system reads and writes context in the memory system and accesses tools through a communication protocol.
  5. Security and governance controls connect to the frontend app, agent runtime, model runtime and tools.

### Agent development frameworks

- To accelerate agent development in Google Cloud, "we recommend that you use Agent Development Kit (ADK)": an open-source, opinionated, modular framework with a high level of abstraction for workflows from simple tasks to complex multi-agent systems; optimized for Gemini models and Google Cloud but compatible with other frameworks, models and runtimes. It provides code samples across industries (many show conversational flows, but it also suits autonomous backend agents; for non-interactive use cases choose a pattern that handles a single self-contained request and implements structured error handling).
- To build a custom agent architecture you can use a general-purpose AI framework like Genkit, which gives fine-grained control over agent logic without ADK's high-level abstraction; a dedicated agent framework like ADK provides specialized tools for agentic applications.

### Frontend framework

- The frontend framework defines the backend requirements: a basic internal demo might need only a synchronous HTTP API; a production-grade application needs a backend with streaming protocols and persistent state management.
- **Prototyping and internal tool frameworks**: prioritize developer experience and velocity with a direct synchronous request-response model, which is suitable for prototyping and testing agent logic and tool integrations, but the synchronous model might not suit highly scalable, public-facing, real-time applications. Common options: the built-in ADK web interface and Gradio.
- **Production frameworks**: for scalable, responsive, feature-rich applications for external users, choose a framework that allows custom components. The backend should support streaming protocols, a stateless API design, and a persistent, externalized memory system to manage conversation state across sessions. Common: Streamlit, React, Flutter AI Toolkit.
- Open agent-frontend protocols: **AG-UI** (Agent-User Interaction), an open, event-based protocol that tells the frontend when to render the agent's response, update application state or trigger a client-side action; **A2UI** (Agent-to-UI), an open format and protocol for backend agents to stream declarative, structured UI components to the client.

### Agent security and governance

- AI agents introduce unique and critical security risks that conventional, deterministic practices might not mitigate adequately. Google recommends an approach for securing AI that "combines deterministic security controls with dynamic, reasoning-based defenses across every boundary of your architecture".
- **Agent Gateway**: secure, scalable connection of agents to external tools and services.
  - Client-to-Agent (ingress) mode: deploy in front of your agent runtime to authenticate callers, enforce authorization policies and inspect inbound prompts in real time.
  - Agent-to-Anywhere (egress) mode: route outbound agent-to-agent and agent-to-tool requests through it; enforcing default-deny access policies helps prevent data exfiltration, indirect prompt injection and tool misuse.
- **Agent Identity**: managed identities for agents, used to authenticate agent calls to Google Cloud APIs, tools and other agents. For external tools or third-party APIs, use the Agent Identity auth manager to centrally control OAuth tokens and API keys instead of embedding credentials in agent code or prompts.
- **Agent Registry**: centralized inventory and catalog of AI agents, MCP servers, agent skills and tools that helps ensure only verified tools and subagents are used. Registering MCP servers and A2A agents and combining with Agent Gateway restricts agents to discovering and connecting only to approved endpoints instead of unmanaged or public URLs.
- **IAM access policies and Identity-Aware Proxy (IAP)**: fine-grained, least-privilege authorization across agents, tools and resources; grant each agent identity only the permissions needed to perform its tasks and invoke registered MCP servers or A2A subagents. To further isolate each agent and limit breach impact, bind Principal Access Boundary (PAB) policies to the agent identity.
- **Model Armor**: protects generative and agentic AI resources against prompt injection, sensitive data leaks and harmful content. Use it for direct model API calls and attach it to Agent Gateway to enforce policies consistently across inbound and outbound agent traffic.

### Agent tools

- *Agent tools* are functions or APIs available to the AI model (the component overview also lists databases, services and files); they turn the agent from a standalone text generator into a system that can automate complex multi-step tasks.
- Evaluate tools on functional capabilities and operational reliability. Prioritize tools that are observable, straightforward to debug and built with structured error handling, so you can trace actions and resolve failures efficiently; also evaluate the agent's ability to select the right tool.

#### Built-in tools

- ADK provides built-in tools integrated into the agent's runtime, callable as functions without configuring external communication protocols: real-time web information, code execution in a secure environment, retrieval from private enterprise data for RAG, and interaction with structured data in cloud databases. They work alongside custom tools.

#### MCP

- MCP is an open protocol providing a standardized interface for agents to access tools, data and other services; it decouples the agent's reasoning logic from the tools' implementation.
- Benefits: simplifies tool integration with prebuilt connectors (when more tools are added to an MCP server the agent discovers them without extra configuration); consistent way to build custom integrations; flexibility and interoperability across models and tools.
- Ways to implement MCP servers:
  - **Google Cloud MCP servers**: remote MCP servers fully managed by Google for Google and Google Cloud services; stateless scaling and integration with IAM and Cloud Audit Logs.
  - **Remote MCP servers**: hosted and managed by a third party, for external APIs.
  - **Self-hosted MCP servers**: for your own agent logic and custom tools, with full control over how proprietary or third-party APIs are exposed; deploy as a containerized application on Cloud Run or GKE.

#### API management platform

- A centralized system to secure, monitor and control internal or external services through APIs: a catalog of the organization's APIs, simpler data exposure, observability through usage monitoring. At enterprise scale combine:
  - **Catalog and discovery**: Apigee API hub catalogs and governs APIs, MCP servers and agentic skills; exposes an MCP server for discovery and synchronizes MCP metadata with Agent Registry.
  - **Runtime policy enforcement**: Apigee or Agent Gateway as an API and AI gateway for authentication, fine-grained authorization, token and rate limiting, semantic caching and monitoring for API endpoints and MCP servers.
  - **Prebuilt data and enterprise connectors**: Application Integration and Integration Connectors, or MCP Toolbox for Databases, to connect agents to enterprise applications and Google Cloud data sources without custom integration pipelines.
- A communication protocol (MCP) standardizes the interaction format between agent and tool (reusable, swappable components); an API management platform governs the lifecycle and security of the API endpoint (authentication, rate limiting, monitoring). They are complementary: an agent uses MCP to talk to a tool that is a secure API endpoint cataloged by API hub and managed by Apigee or Agent Gateway.

#### Custom function tool

- A function tool gives an agent new capabilities (an external API or a proprietary business system); it is the most common pattern for extending an agent beyond built-in tools.
- Write a function in your preferred language and give a clear natural-language description of its purpose, parameters and return values; the model uses this to reason about when to use the tool, what inputs to provide and how to interpret the output.
- An agent-as-a-tool function exposes one agent as a callable function that another agent can invoke, enabling multi-agent systems where an agent coordinates and delegates specialized tasks.

#### Tool bloat

- *Tool bloat*: too many tool definitions in the system prompt; the model can be overwhelmed by too many tools, complex parameters or detailed descriptions.
- Effects: **decreased accuracy** (irrelevant tokens dilute attention, making it hard to distinguish the correct tool); **increased costs and latency** (more hidden reasoning loops and tool executions per request).
- Mitigations (not mutually exclusive; combine by architecture and workload):
  - **Limit tool complexity**: use primitive data types instead of complex nested objects; limit tools to fewer than five parameters; constrain the decision path using `enums` instead of free-text strings.
  - **Provide granular toolsets**: unbundle monolithic servers into focused toolsets based on user journeys (for example a large Cloud SQL MCP server split into an administrator toolset for DevOps agents and a data toolset for app agents).
  - **Implement progressive disclosure**: dynamically unlock context and capabilities only when needed: a search tool pattern (one search tool loads only the relevant tool schema); Agent Skills (open standard for progressive discovery of instructions, scripts and resources; define skills in ADK or discover governed enterprise skills from Skill Registry); multi-agent delegation (a coordinator delegates to a specialized subagent so only relevant tools load and the coordinator's context stays concise).

## Options / Props

### Frontend framework categories

| Category | Model | Examples named | Fit |
|---|---|---|---|
| Prototyping and internal tools | Synchronous request-response | ADK web interface, Gradio | Quick tests, demos, proofs of concept; not highly scalable public real-time apps |
| Production | Streaming protocols, stateless API, externalized memory | Streamlit, React, Flutter AI Toolkit | Scalable, responsive, feature-rich external applications |

### Security and governance products

| Product | Role |
|---|---|
| Agent Gateway | Ingress (client-to-agent) and egress (agent-to-anywhere) enforcement, prompt inspection, default-deny |
| Agent Identity (and auth manager) | Agent identities; central control of OAuth tokens and API keys |
| Agent Registry | Inventory of agents, MCP servers, skills, tools; approved endpoints only |
| IAM access policies, IAP, PAB policies | Least-privilege authorization and isolation per agent identity |
| Model Armor | Prompt injection, sensitive data leak and harmful content protection |

### Tool use patterns

| Use case | Tool use pattern |
| --- | --- |
| You need to perform a common task like completing a web search, running a calculation, or executing code, and you want to accelerate initial development. | Built-in tools |
| You want to build a modular or multi-agent system that requires interoperable and reusable tools. | Model Context Protocol (MCP) |
| You need to manage, secure, and monitor a large number of API-based tools at an enterprise scale. | API management platform |
| You need to integrate with a specific internal or third-party API that doesn't have an MCP server. | Custom function tools |

## Notes

- Source: https://docs.cloud.google.com/architecture/choose-agentic-ai-architecture-components (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- The tables in Options / Props other than the "Use case" tables summarize the source's prose; the source has no such tables.
- Product setup of Agent Gateway, Agent Identity, Agent Registry and ADK belongs to the `gcp-agent-platform` skill; Model Armor, IAP and PAB to `gcp-security` / `gcp-security-compliance`; Apigee to `gcp-apigee` and API Gateway to `gcp-api-management`.

## Related

- [choose-agentic-ai-architecture-components-memory-patterns-models.md](./choose-agentic-ai-architecture-components-memory-patterns-models.md)
- [choose-agentic-ai-architecture-components-agent-runtime.md](./choose-agentic-ai-architecture-components-agent-runtime.md)
- [choose-design-pattern-agentic-ai-system-multi-agent-patterns.md](./choose-design-pattern-agentic-ai-system-multi-agent-patterns.md)
