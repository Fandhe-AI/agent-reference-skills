# samples

| Name | Description | Path |
| --- | --- | --- |
| Headless and CI run | Run one prompt to completion with muse exec from a script or CI job, then resume and audit the session | [headless-ci-exec.md](./headless-ci-exec.md) |
| Custom agents with --agents | Define a lower-cost subagent in one JSON object and pass it with --agents | [custom-agents-json.md](./custom-agents-json.md) |
| Replace the default subagent | Override the built-in general-purpose and workflow-subagent so children run on a lower-cost model | [replace-default-subagent.md](./replace-default-subagent.md) |
| Agent definition as a Markdown file | Keep a reusable agent definition as a Markdown file with YAML frontmatter | [agent-definition-file.md](./agent-definition-file.md) |
| Workflow requests | Ask Muse Code to run a multi-agent workflow, read-only or with isolated worktrees for writers | [workflow-requests.md](./workflow-requests.md) |
| Save and run a reusable workflow | Have Muse Code author a JavaScript workflow, save it at project scope, and run it by name | [save-reusable-workflow.md](./save-reusable-workflow.md) |
| Add an MCP server | Declare a stdio MCP server in mcp_servers and sign in to remote servers with OAuth | [mcp-server-setup.md](./mcp-server-setup.md) |
| Approval mode and permission posture | Tighten or relax approvals at launch and understand staged shell review | [permission-profile-and-approval.md](./permission-profile-and-approval.md) |
| Session messaging between peers | Run two named live sessions and send a review request from one to the other | [session-messaging-peers.md](./session-messaging-peers.md) |
| Manage skills | List, validate, install, and import Agent Skills with muse skills | [skills-management.md](./skills-management.md) |
| Audit and resume agent sessions | Export a Muse Code session as a self-contained JSON audit document, then resume an interrupted run from its append-only log | [audit-agent-sessions.md](./audit-agent-sessions.md) |
| Deterministic replay in CI | Replay recorded Muse Code events offline with muse trace inspect and gate a merge on a golden fixture's projection diff count | [deterministic-replay.md](./deterministic-replay.md) |
| Staged approvals | Run a compound shell command in a trusted workspace, reject the dangerous stage, and read the staged review back from the event log | [staged-approvals.md](./staged-approvals.md) |
| Contained execution | Run commands behind the OS sandbox and test the write, protected-path and network boundaries | [contained-execution.md](./contained-execution.md) |
| Immutable guardrails | Show that a mediated write to .agents/AGENTS.md stops for review while an ordinary edit applies and a shell write is blocked by the sandbox | [immutable-guardrails.md](./immutable-guardrails.md) |
| Subagent fanout | Fan one job out to parallel write-capable subagents, each in its own isolated git worktree, and steer or stop them from the lead session | [subagent-fanout.md](./subagent-fanout.md) |
| Goal tracking | Pin an objective once with /goal so Muse Code keeps working toward it and audits completion against acceptance checks | [goal-tracking.md](./goal-tracking.md) |
| Bundled skills | Drive the built-in /plan, /grilling, /grill-with-docs and /taste skills on a sample project | [bundled-skills.md](./bundled-skills.md) |
| Loop and cron | Schedule recurring or one-time work in natural language with /loop, then list and cancel it from the same chat | [loop-and-cron.md](./loop-and-cron.md) |
| Side chats | Branch off the main thread with /side for a multi-turn conversation that never enters the main history | [side-chats.md](./side-chats.md) |
| Organize a photo library with parallel subagents | Run 16 parallel subagents from one Muse Code prompt, with Muse Ember as both the main agent and the workers | [organize-photos-with-subagents.md](./organize-photos-with-subagents.md) |
| Port Python to Rust with one long-running agent | Launch one unattended Muse Ember agent and take it through four gated prompts, with the earlier planner and workers setup as an option | [port-python-to-rust.md](./port-python-to-rust.md) |
| Build a site with the image and video tools | Have Muse Code build a one-page site with its own generated images and a looping hero video, from one prompt | [image-video-site.md](./image-video-site.md) |
