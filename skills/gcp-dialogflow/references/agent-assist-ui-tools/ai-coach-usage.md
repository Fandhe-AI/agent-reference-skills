---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/ai-coach-usage
---

# Create and Configure AI Coach Generators

Walkthrough for creating and configuring AI coach generators in the Agent Assist console: core settings, overarching guidance, instructions, suggestion quality practices and testing with the simulator. A generator is composed of one or more instructions, each defining a scenario and the corresponding guidance for the agent.

## Signature / Usage

### Create a generator

1. Sign in to the Agent Assist console (https://agentassist.cloud.google.com) and select **AI coach** under the **Features** sidebar.
2. Click **Create** to open the configuration pane.

### Overarching guidance examples

Glossary (define business-specific terms):

```text
Account authentication is considered completed if the PIN matches.
```

Style and tone:

```text
Always be empathetic and avoid jargon.
```

Reasoning process:

```text
Prioritize security-related instructions over upselling.
```

### Suggestion quality examples

Concrete examples in the **Agent Action** ("For example" sections):

```text
For Galaxy phones, recommend Galaxy Watch.
```

Message templates in actions (control the exact wording):

```text
Since we've been talking about [Topic], I'd like to recommend [Product] because [Reason].
```

## Options / Props

### Instruction components

| Component | Description | Requirement or format |
|---|---|---|
| **Display title** | A name used to manage multiple instructions. | Not visible to the LLM. |
| **Display details** | Static content shown to the agent. | Supports Markdown for links and rich text. |
| **Instruction trigger** | When this specific instruction triggers. | Overrides generator-level triggers. |
| **Condition** | When the instruction is applicable. | Visible to the model (for example, "Customer asks about pricing"). |
| **Agent action** | What the agent should do or say. | Visible to the model; supports step-by-step logic. |
| **Tools** | Automated system actions. | Format: `${tool:tool_name/action}` |

## Notes

- Caution: We recommend using the companion agent for new implementations. The companion agent includes all AI coach capabilities, plus CX Agent Studio tools, and an interactive assistant for agents. CX Agent Studio is covered by `gcp-gemini-enterprise-cx`.
- Core settings: **Generator name** is a unique, descriptive identifier (for example, `upsell-pixel-watch`); **Version selection**: choose the most recent stable version; **Generator-level trigger** defines the default event for the model to evaluate the conversation (for example, **On customer messages**).
- Version lifecycle tooltips: **Preview**: Allowlist only; not yet generally available. **Legacy**: Pending deprecation; update soon to avoid service disruption. **Deprecated**: No longer supported; update immediately.
- Suggestion deduplication: enable **Suggestion deduping** in the generator configuration to prevent showing duplicate or highly similar suggestions to the agent repeatedly; the **Similarity threshold** (default `0.8`) controls sensitivity.
- Use **Overarching Guidance** for global rules that apply across all instructions in the generator; the source points to the AI coach best-practices page (overarching guidance, instructions, suggestion deduplication) for details and protobuf fields.
- Test with the simulator before deploying a generator to a conversation profile: type messages as a **Customer** or **Agent** to see real-time prompts and triggers, upload JSON conversation files (up to 300 messages) for multi-turn flows, and verify that **Entity extraction** identifies parameters (such as addresses or account numbers) and passes them to the `inputParameters` of your tools.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/ai-coach-usage (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [tools.md](./tools.md)
- [tools-data-store.md](./tools-data-store.md)
