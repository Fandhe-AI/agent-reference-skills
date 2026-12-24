---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank
---

# Agent Platform Memory Bank overview

Agent Platform Memory Bank dynamically generates long-term memories from conversations between the user and your agent. Memories are personalized information that persists across multiple sessions, so the agent can adapt and personalize responses for context and continuity. Memory Bank is a generative AI feature, subject to the Generative AI Service Specific Terms (https://cloud.google.com/terms/service-terms).

## Signature / Usage

### Memory shape

Memory Bank keeps an isolated collection of memories for each scope. Each memory is an independent, self-contained piece of information. The source shows this example (elided names, so shown as text). Not in the official docs: its `name` is the Agent Runtime form, for memories of the Memory Bank of an Agent Runtime instance (Discovery `Memory.name`: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/memories/{memory}`); memories of a standalone Memory Bank, as created in api-quickstart.md, are `projects/{project}/locations/{location}/memoryBanks/{memory_bank}/memories/{memory}` (Discovery `aiplatform.v1beta1` `memoryBanks.memories.get`).

```text
{
  "name": "projects/.../locations/.../reasoningEngines/.../memories/...",
  "scope": {
    "agent_name": "My agent",
    "user": "my user ID"
  },
  "fact": "I use Memory Bank to manage my memories."
}
```

### Typical flow with Sessions

- Step 1: (Sessions) `CreateSession`: Create a new session at the start of each conversation. All sessions must have a user ID; memories extracted for the session are mapped to this user.
- Step 2: (Sessions) `AppendEvent`: Upload events (user messages, agent responses, tool actions) to persist conversation history.
- Step 3: (Sessions) `ListEvents`: The agent retrieves the conversation history.
- Step 4a: (Memory Bank) `GenerateMemories`: At a chosen interval (end of every session or turn), extract facts about the user from conversation history.
- Step 4b: (Memory Bank) `CreateMemory`: The agent writes memories directly (memory-as-a-tool) when it wants more control over the stored facts.
- Step 5: (Memory Bank) `RetrieveMemories`: Retrieve all memories (simple retrieval) or only the most relevant ones (similarity search retrieval) and insert them into the prompt. Not in the official docs: in google-cloud-agentplatform 2.10.0 `memories.retrieve(...).page` is only the first page and the next page fails, so to get every memory iterate `client.memory_banks.memories.list` with the `scope` filter over all pages (Notes).

### Retrieve memories by scope

`client` and `memory_bank` are created in api-quickstart.md. Build `SCOPE` per request from `AUTHENTICATED_USER_ID`, the user ID your server took from the caller's authentication (not in the official docs: an internal ID assigned to exactly one authenticated principal and never reused (e.g. a user-table primary key), looked up from the verified token; store, compare and build `SCOPE` with it), never from request input (as in generate-memories.md). Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/api-quickstart.

Adapted (not in the official docs): the scope is the authenticated caller's `SCOPE` instead of the literal user ID; an empty ID stops the example (Notes).

```python
if not AUTHENTICATED_USER_ID:
    raise PermissionError("no authenticated user")
SCOPE = {"user_id": AUTHENTICATED_USER_ID}
# Retrieve memories for the caller's scope.
retrieved_memories = client.memory_banks.memories.retrieve(
    name=memory_bank.name,
    scope=SCOPE
).page
```

## Notes

- Features:
  - Memory extraction: Extract only the most meaningful information from source data.
  - Memory consolidation: Consolidate newly extracted information, or pre-extracted memories, with existing memories.
  - Asynchronous generation: Generate memories in the background so the agent does not wait.
  - Continuous event ingestion: Stream events with event ingestion, which triggers memory generation based on batching rules you configure.
  - Customizable extraction: Configure what is meaningful with topics and few-shot examples.
  - Multimodal understanding: Process multimodal information to generate and persist textual insights.
  - Data isolation across identities: Consolidation and retrieval are isolated to a specific identity (scope).
  - Persistent and accessible storage: Memories are accessible from Agent Runtime, your local environment or other deployment options.
  - Similarity search: Retrieve memories by similarity search scoped to a specific identity.
  - Automatic expiration: Set a time to live (TTL) on memories; configure the Memory Bank instance so a TTL is applied to inserted or generated memories.
  - Memory revisions: Automatically created and maintained, to inspect how memories transform as new information is ingested.
  - Restrictive permissions: Use IAM conditions to restrict which principals can read or write specific scopes' memories.
  - ADK integration: Built-in ADK tools and `VertexAiMemoryBankService` read from and write to Memory Bank.
  - Other frameworks: Wrap your Memory Bank code in tools and callbacks.
- Governance:
  - Memory poisoning: False information stored in Memory Bank can be acted on in future sessions. Mitigate with Model Armor on prompts sent to or from Memory Bank, adversarial testing (red teaming), and sandboxed execution with strict access control and human review for agents that act on external or critical systems.
  - Data residency: Choose a regional or multi-regional location (such as `eu` or `us`) when creating the instance so data at rest stays in that boundary. ML processing location depends on regional availability of the underlying model; if no regional endpoint exists for the model or location (for example Gemini 3 models or Asia single regions), global Gemini endpoints are used.
  - Cross-border contamination: Use dedicated regional agent identities or service accounts (for example `agent-us@PROJECT_ID.iam.gserviceaccount.com`, `agent-eu@PROJECT_ID.iam.gserviceaccount.com`) with roles only on instances in the same jurisdiction, least-privilege roles (`roles/aiplatform.memoryViewer` for read-only retrieval, `roles/aiplatform.memoryEditor` for write and generation), and the `gcp.resourceLocations` organization policy constraint.
  - CMEK (the source's text): Specify `encryption_spec` (`kms_key_name`) when creating the parent Agent Runtime instance. Not usable with `global` (`location="global"`); a deployed agent on the same instance requires a single-region location (no `us` / `eu` multi-region); the key cannot be changed after creation. Multi-regional standalone instances use a `us` key for `us` or a `europe` key for `eu`.
  - Not in the official docs: the parent-instance key covers the Memory Bank of an Agent Runtime instance (`ReasoningEngine.encryptionSpec`: "this ReasoningEngine and all sub-resources"). For the standalone `memoryBanks` resource of api-quickstart.md, Discovery `aiplatform.v1beta1` has `MemoryBank.encryptionSpec` ("Optional. Customer-managed encryption key spec for a MemoryBank. If set, this MemoryBank and all sub-resources of this MemoryBank will be secured by this key."); this page does not say how to set it with `client.memory_banks.create()`.
  - VPC Service Controls: Add the Agent Platform API (`aiplatform.googleapis.com`) to the service perimeter and add your project to the perimeter before creating the Memory Bank instance.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Memory Bank is for stateful, personalized agents; unlike RAG, whose knowledge base is static and external, its memories evolve with context provided by the agent. Typical uses: long-term personalization, LLM-driven knowledge extraction, dynamic and evolving context.
- Prompt injection and memory poisoning: see the governance bullets in these Notes; this is the agent builder's responsibility in addition to Agent Platform shared responsibility.
- The memory example under Memory shape is the only code on this source page; its `...` elisions are the source's. The retrieval example under Retrieve memories by scope is taken from the API quickstart page (https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/api-quickstart), as its lead says.
- The source links a quickstart (ADK), setup, event ingestion, fetch memories, revisions, IAM conditions and Memory Bank ADK usage; those pages are not in this category.
- Adapted from the official docs: the retrieve example used `scope={"user_id": "123"}` and the comment `# Retrieve memories for User ID 123.`; it builds `SCOPE` from `AUTHENTICATED_USER_ID` instead.
- Not in the official docs: `.page` is only the first page ("at most 3 memories" by default); to enumerate a scope, iterate `client.memory_banks.memories.list` with the `scope` filter (api-quickstart.md Notes).
- Distinct from Claude Code memory (CLAUDE.md, auto-memory) and from Anthropic or OpenAI agent memory features: this is the Google Agent Platform managed memory service for agents built with ADK or Agent Runtime.
- `roles/aiplatform.user`, `editor`, `viewer`, `expressUser` and `expressAdmin` no longer include Memory Bank permissions (2026-12-07 release note); user accounts and custom service accounts need a dedicated Memory Bank role or a custom role (access-control.md in security-iam-vpc-sc-cmek).

## Related

- [api-quickstart.md](./api-quickstart.md)
- [generate-memories.md](./generate-memories.md)
- [sessions.md](./sessions.md)
