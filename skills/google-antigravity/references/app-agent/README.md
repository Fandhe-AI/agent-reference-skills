# app-agent

| Name | Description | Path |
| --- | --- | --- |
| Agent settings | Configure how the agent runs terminal commands, edits files, and uses the terminal sandbox | [agent-settings.md](./agent-settings.md) |
| Artifacts | Structured deliverables the agent creates: plans, code diffs, diagrams, images, browser recordings | [artifacts.md](./artifacts.md) |
| Artifact review | Plan Review Policy (Always Ask / Always Proceed) for approving plans before changes in Planning mode | [artifact-review.md](./artifact-review.md) |
| Implementation plan | Implementation plan artifact used to architect changes; review it before the agent edits code | [implementation-plan.md](./implementation-plan.md) |
| Walkthrough | Walkthrough artifact summarizing the changes the agent made when it finishes implementation | [walkthrough.md](./walkthrough.md) |
| Plan (/plan) | Structured planning, codebase exploration, and requirements discovery before code execution | [plan.md](./plan.md) |
| Mentions and quoting | Use `@` to point the agent at files, folders, rules, or past conversations, and quote selected text | [at-mentions.md](./at-mentions.md) |
| Browser use | The browser subagent opens pages, interacts with your app, inspects console and network errors, and verifies fixes | [browser-use.md](./browser-use.md) |
| Built-in browser: manual use and settings | Manual use of the built-in browser for previewing local servers and sending page context to the agent | [browser-built-in-manual.md](./browser-built-in-manual.md) |
| Browser permissions and safety guardrails | Browser subagent permissions combined with site, upload, download, and page-isolation protections | [browser-safety.md](./browser-safety.md) |
| Screenshots | Browser subagent screenshots of the visible page or a single element | [screenshots.md](./screenshots.md) |
| Review changes | Review agent diffs file by file, send line feedback, and commit to Git from the App | [review-changes.md](./review-changes.md) |
| Side panel and Overview panel | Side panel tabs for artifacts, files, diffs, terminals, and subagent conversations, plus the Overview panel | [side-panel.md](./side-panel.md) |
| Search and command palette | Command palette full-text conversation search; in the CLI, `/resume` (`/codesearch` removed) | [search.md](./search.md) |
| Voice mode | Talk with the agent out loud via Gemini Live, steer work, and answer permission prompts | [voice-mode.md](./voice-mode.md) |
| Voice mode controls, settings, and troubleshooting | Voice mode controls, keyboard shortcuts, settings, and troubleshooting for the App and CLI | [voice-mode-controls-settings.md](./voice-mode-controls-settings.md) |
| Fork conversations | Branch a conversation into an independent copy via App Fork or CLI `/fork` | [fork.md](./fork.md) |
| Boost deep reasoning (/boost) | On-demand multi-agent deep reasoning pipeline for hard engineering tasks such as complex bugs | [boost.md](./boost.md) |
| Swarm (/swarm) | Named agents split a task, work in parallel, and coordinate on a shared message board | [swarm.md](./swarm.md) |
| Swarm board and monitoring | Monitor a running swarm via the App Swarm pane or the CLI status row and live board | [swarm-board.md](./swarm-board.md) |
| Teamwork agent teams (/teamwork) | Collaborative multi-agent team for large projects and multi-day research tasks | [teamwork.md](./teamwork.md) |
| Dynamic Workflows (/run-workflow) | The agent writes and runs a Python script that coordinates many agents with scripted control flow | [dynamic-workflows.md](./dynamic-workflows.md) |
| Dynamic Workflows: script building blocks | Building blocks of workflow scripts (such as `parallel()`) and the agent options you can request | [dynamic-workflow-scripts.md](./dynamic-workflow-scripts.md) |
| Projects | Organize multi-folder workspaces, isolated agent settings, and conversation histories | [projects.md](./projects.md) |
| Sidecars | Background processes that Antigravity launches and restarts automatically via `sidecar.json` | [sidecars.md](./sidecars.md) |
| Sidecars: schedule builtin, Automations, and agentapi | The `schedule` builtin, Automations as scheduled sidecars, and `agentapi` for programmatic access | [sidecars-automations-agentapi.md](./sidecars-automations-agentapi.md) |
| Remote Agents: getting started and resources | Run sessions and tools in a Google-managed cloud environment so long tasks continue after you disconnect | [remote-agents.md](./remote-agents.md) |
| Remote Agents: environment, rules and skills, source control, plugins | Setup scripts, credentials, customizations, source control, previews, and plugins in a Remote Agents environment | [remote-agents-environment.md](./remote-agents-environment.md) |
| Remote Agents: permissions, limitations, and troubleshooting | Remote Agents' own permission settings and CLI features not yet available in remote sessions | [remote-agents-permissions-limits.md](./remote-agents-permissions-limits.md) |
| Remote Control | Securely connect to and drive desktop sessions and CLI instances on your machines from a web browser | [remote-control.md](./remote-control.md) |
| Remote Control headless daemon | Register an always-on headless CLI instance that starts in the background when the machine boots | [remote-control-daemon.md](./remote-control-daemon.md) |
| Connect over SSH | Connect the App to a remote Linux machine over SSH, with the remote server set up automatically | [ssh.md](./ssh.md) |
| Jupyter notebooks | View `.ipynb` notebooks alongside the conversation, comment on cells, and work with the agent on them | [jupyter-notebooks.md](./jupyter-notebooks.md) |
| Antigravity Mobile overview | Supported devices and plans, Remote Agents and Remote Control from mobile | [mobile-overview.md](./mobile-overview.md) |
| Get started with Antigravity Mobile | Install the Android or iOS app, start runs, pair a computer, notifications | [mobile-getting-started.md](./mobile-getting-started.md) |
| Mobile workflows and UI | Core mobile workflows, approvals, diffs, plugins, and troubleshooting | [mobile-workflows.md](./mobile-workflows.md) |
