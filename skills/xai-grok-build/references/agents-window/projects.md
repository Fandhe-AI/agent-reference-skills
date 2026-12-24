---
source: https://docs.grok.com/build/agents-window/agent/projects
---

# Projects

A Project takes on a larger body of work (a feature, a migration, or a full app). You chat with its coordinator agent, which plans the work, delegates it to agents that write the code, and brings finished work back to you. Projects live in the left-hand nav of the Agents Window and run on Cloud Agents.

## Signature / Usage

Create: in the Agents Window sidebar, find **Projects**, click **New Project**, choose an icon and name, pick a **Workspace** (repository) and **Model** (used by the coordinator), then click **Create Project**. To create and manage Projects from code, use the Projects endpoints of the Cloud Agents API (https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints#projects).

Project and personal store paths used by agents:

```text
/cursor/stores/self
```

```text
/cursor/stores/user
```

## Options / Props

### Stores

| Store | Path | Who reads and writes it |
| --- | --- | --- |
| Project store (**Context**) | `/cursor/stores/self` | Every member's agents |
| Personal user store | `/cursor/stores/user` | Your own agents |

## Notes

- Availability: every plan that includes Cloud Agents (Premium and higher, Teams, Enterprise, and legacy paid Grok Build plans). Enterprise teams need to opt in and need Grok Build 3.21.9 or later. Not available on Free, Plus, or the legacy Hobby plan, and not with Privacy Mode (Legacy).
- The coordinator doesn't write code itself; it plans, creates and manages agents (in parallel as needed), and stays responsive. Open any agent it starts to follow its work or talk to it directly. When work needs another repo or environment, the coordinator asks for access and starts agents there.
- Add and remove chats: drag an eligible top-level Cloud Agent chat onto a Project row, or use **Add to Project** from the chat's sidebar menu (a local chat is converted to Remote Control first). Use **Remove from Project** in the **Agents** list to take one out.
- Cloud by default: a Project runs on its own cloud computer; when something needs testing on your machine the coordinator starts a local agent.
- Shared context: each Project maintains files that sync across every cloud and local machine its agents use, growing over time.
- Subscriptions: ask the coordinator to watch a Slack channel, run on a schedule, or follow your pull requests. A **Listening** pill appears above the chat input once at least one exists; click it to see or remove events (channel message, PR activity, CI runs on a branch, schedules).
- Multiplayer projects: invite teammates (requires a team account and Grok Build 3.26.13 or later). Each member gets their own chat, coordinator and workers, which run and bill as them; members share the task board and shared context. Coordinators message each other directly; messages are labeled as agent input and treated as untrusted, delivered to a side chat named **Chat with \{name}'s agent** that only answers, never shares secrets, credentials, or tokens, can read but not change the task board, and cannot ask you questions, request access, connect source control, or manage routines.
- Joining: Projects are shared within a Grok Build team, via **Invite** (**Accept Invite** by the teammate) or the Project link (**Copy link**; the owner can **Reset Share Link**). A teammate needs access to the Project's repository. Joining isn't available with Privacy Mode (Legacy), on a Project that runs on a self-hosted machine, or on an archived Project. **Leave Project** from the sidebar menu; the owner can **Remove** members.
- Your personal store holds your preferences and skills, follows you between Projects, and is not visible to teammates; your coordinator can offer to copy approved entries into the Project's rules when a teammate joins.
- Service accounts: turn on **Service Accounts** in the Project's invite menu and a service account can open its own chats there (Project chats endpoints of the Cloud Agents API); a service account can also create a Project of its own (Service Account Projects).
- The source text still contains Cursor paths (`/cursor/stores/...`).
- Distinct from Claude Code, OpenAI Codex, and OpenCode; Projects here are a Grok Build Cloud Agents feature.
- Source: https://docs.grok.com/build/agents-window/agent/projects (retrieved 2026-12-24)

## Related

- [Agents Window](./agents-window.md)
- [Subagents](./subagents.md)
- [Agent overview](./agent-overview.md)
