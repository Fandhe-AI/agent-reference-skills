# Python plugin SDK: Hook targets

## Signature / Usage

The first argument to `Hook` or `OutputHook` is the name in `provides_hooks`. The handler signature shows the event and the allowed results. `None` means no change.

```python
approval.requested: Hook[ApprovalRequested, None] = Hook('pre_approval_request', ApprovalRequested)
handler(ctx: HookContext, event: ApprovalRequested) -> None
```

## Options / Props

| Target | Manifest hook | Handler | Description |
| --- | --- | --- | --- |
| `approval.requested` | `pre_approval_request` | `(ctx, event: ApprovalRequested) -> None` | Fires before Hermes asks for an approval decision, including smart decisions made without a person. |
| `approval.resolved` | `post_approval_response` | `(ctx, event: ApprovalReported) -> None` | Fires after an approval is decided, times out, is withdrawn or cannot be delivered. |
| `command.before_dispatch` | `pre_command` | `(ctx, event: CommandSeen) -> None` | Fires before the handler of a recognized slash command runs. |
| `curator.finished` | `post_curator_run` | `(ctx, event: CuratorFinished) -> None` | Fires after a curator pass writes its report. |
| `gateway.admitted` | `post_gateway_admission` | `(ctx, event: Admitted) -> Handled \| None` | Fires once per authorized message before its agent turn. |
| `gateway.before_dispatch` | `pre_gateway_dispatch` | `(ctx, event: Inbound) -> Skip \| RewriteText \| Allow \| None` | Fires once per incoming message before it is admitted. |
| `gateway.platform_event` | `gateway_platform_event` | `(ctx, event: PlatformEvent) -> None` | Fires for an authorized platform event other than a message, such as a reaction or an edit. |
| `gateway.room.member_activity` | `on_room_member_activity` | `(ctx, event: RoomActivity) -> None` | Fires for tool, approval, text and error activity while a Group Chat member's turn runs. |
| `input.requested` | `on_human_input_request` | `(ctx, event: HumanWaitStarted) -> None` | Fires before Hermes blocks on a person: a sudo password, a clarify question or an approval. |
| `input.resolved` | `on_human_input_resolved` | `(ctx, event: HumanWaitEnded) -> None` | Fires once when that wait ends, with the same `request_id` and its `outcome`. |
| `kanban.dispatch.tick` | `on_kanban_dispatch_tick` | `(ctx, event: DispatchTick) -> None` | Fires once per dispatcher tick after the dispatch lock is released, including idle ticks. |
| `kanban.task.blocked` | `kanban_task_blocked` | `(ctx, event: TaskBlocked) -> None` | Fires after a task is committed as blocked. |
| `kanban.task.claimed` | `kanban_task_claimed` | `(ctx, event: TaskClaimed) -> None` | Fires in the dispatcher after a claim commits and before the worker starts. |
| `kanban.task.completed` | `kanban_task_completed` | `(ctx, event: TaskCompleted) -> None` | Fires after a task completes, usually in the worker process. |
| `kanban.task.updated` | `on_kanban_task_updated` | `(ctx, event: TaskUpdated) -> None` | Fires after a task field changes outside claim, complete and block. |
| `kanban.worker.claim_reclaimed` | `on_kanban_worker_stale_claim` | `(ctx, event: StaleClaim) -> None` | Fires after the dispatcher reclaims a task whose claim expired. |
| `kanban.worker.exited` | `on_kanban_worker_exited` | `(ctx, event: WorkerExited) -> None` | Fires after the dispatcher reclaims a task whose worker process is gone. |
| `kanban.worker.spawned` | `on_kanban_worker_spawned` | `(ctx, event: WorkerSpawned) -> None` | Fires after a worker starts and its process ID is saved. |
| `model.classify_error` | `transform_api_error_classification` | `(ctx, event: ClassifyFailure) -> Classification \| None` | Fires once per failed model call before Hermes classifies it. |
| `model.output` | `transform_llm_output` | `(ctx, event: ModelOutput) -> str \| None` | Fires once per turn with the final reply, before Hermes stores it. |
| `model.auxiliary.finished` | `post_auxiliary_call` | `(ctx, event: AuxFinished) -> None` | Fires when an auxiliary model attempt returns or raises. |
| `model.auxiliary.started` | `pre_auxiliary_call` | `(ctx, event: AuxSending) -> None` | Fires before each attempt of a side-task model call, such as titling, compression or vision. |
| `model.request.failed` | `api_request_error` | `(ctx, event: ApiFailed) -> None` | Fires when a provider attempt in the main turn fails. |
| `model.request.finished` | `post_api_request` | `(ctx, event: ApiReceived) -> None` | Fires after a provider response in the main turn is received and normalized. |
| `model.request.started` | `pre_api_request` | `(ctx, event: ApiSending) -> None` | Fires before each provider attempt in the main turn. |
| `review.before_start` | `pre_background_review` | `(ctx, event: BackgroundReview) -> SkipSkills \| None` | Fires before an automatic background review sends its first request. |
| `session.close` | `on_session_finalize` | `(ctx, event: SessionClosing) -> Notice \| None` | Fires when Hermes tears down a whole conversation. |
| `session.compacted` | `post_compaction` | `(ctx, event: Compacted) -> None` | Fires once after each committed compaction. |
| `session.deleted` | `on_session_delete` | `(ctx, event: SessionsDeleted) -> None` | Fires after a session is deleted or deliberately archived. |
| `session.opened` | `on_session_open` | `(ctx, event: SessionOpened) -> None` | Fires when a client creates a local session or reopens a stored one, before any turn. |
| `session.reset` | `on_session_reset` | `(ctx, event: SessionReset) -> None` | Fires when a chat switches to a new session, such as after `/new`. |
| `session.started` | `on_session_start` | `(ctx, event: SessionStarted) -> None` | Fires during the first turn of a new session, never when one is reopened. |
| `session.prompt.opened` | `on_session_prompt` | `(ctx, event: PromptOpened) -> None` | Fires when a session opens a prompt for its viewers, with the ID that answers it. |
| `session.prompt.settled` | `on_session_prompt_settled` | `(ctx, event: PromptSettled) -> None` | Fires once when that prompt is answered, times out or is withdrawn. |
| `skill.lifecycle` | `on_skill_lifecycle` | `(ctx, event: SkillChanged) -> None` | Fires after Hermes records a change in a skill's usage state. |
| `stream.delta` | `on_stream_delta` | `(ctx, event: StreamDelta) -> None` | Fires for each streamed piece of text. |
| `stream.ended` | `on_stream_end` | `(ctx, event: StreamEnded) -> None` | Fires when a streamed response finishes or fails, with its full text. |
| `stream.started` | `on_stream_start` | `(ctx, event: StreamStarted) -> None` | Fires when a streamed response begins. |
| `subagent.started` | `subagent_start` | `(ctx, event: ChildRequested) -> None` | Fires once per child after it is built and before it runs. |
| `subagent.stopped` | `subagent_stop` | `(ctx, event: ChildFinished) -> None` | Fires once per child after it finishes, with its summary and status. |
| `tool.observe_call` | `pre_tool_call` | `(ctx, event: ToolProposed) -> None` | Fires for each proposed tool call. |
| `tool.before_call` | `pre_tool_call` | `(ctx, event: ToolProposed) -> ToolBlock \| RequestApproval \| None` | Fires after argument edits and validation. |
| `tool.edit_args` | `pre_tool_call` | `(ctx, event: ToolProposed) -> ModifyArgs \| None` | Fires before validation. |
| `tool.finished` | `post_tool_call` | `(ctx, event: ToolFinished) -> None` | Fires after a tool call returns, fails or is blocked. |
| `tool.started` | `on_tool_start` | `(ctx, event: ToolStarted) -> None` | Fires after checks and approvals pass, immediately before the tool runs. |
| `tool.transform_result` | `transform_tool_result` | `(ctx, event: ToolResultReady) -> ReplaceResult \| None` | Fires before a tool result joins the conversation. |
| `transcription.before_start` | `pre_transcription` | `(ctx, event: Transcribing) -> TranscriptionOverrides \| None` | Fires after the speech provider is chosen and before it runs. |
| `turn.before_start` | `pre_llm_call` | `(ctx, event: TurnInput) -> BlockTurn \| AddContext \| None` | Fires once per turn before the first model request. |
| `turn.before_verify` | `pre_verify` | `(ctx, event: VerifyStop) -> ContinueTurn \| None` | Fires when a turn that edited code is about to finish. |
| `turn.end` | `on_session_end` | `(ctx, event: TurnEnded) -> None` | Fires when a turn ends, whatever the outcome. |
| `turn.interim_message` | `on_interim_message` | `(ctx, event: InterimMessage) -> None` | Fires when the assistant shows text mid-turn, before the final reply. |
| `turn.interrupted` | `agent_loop_stopped` | `(ctx, event: LoopStopped) -> None` | Fires when a running turn is interrupted by `/stop`, `/new` or a client's stop button. |
| `turn.reply_ready` | `post_llm_call` | `(ctx, event: TurnReply) -> None` | Fires after a successful turn has its final reply. |
| `turn.steer_drained` | `on_steer_drained` | `(ctx, event: SteerDrained) -> None` | Fires when the running turn takes in queued `/steer` text. |
| `terminal.transform_output` | `transform_terminal_output` | `(ctx, event: TerminalOutput) -> ReplaceOutput \| None` | Fires on captured command output before secret redaction and the final size limit. |

## Notes

- Beta: requires Hermes Agent v1.1.0 or later, and the API can still change while it is in beta.
- This page is condensed from a generated reference: it keeps one declaration as an example, then each target with its manifest hook, handler signature and the first sentence of its description. Read the source page for full descriptions.
- Source: https://hermesagent.com/docs/developer-guide/plugins/sdk/hooks (pinned to v1.1.1, retrieved 2026-12-26)

## Related

- [Write a Python plugin](./python-sdk-guide.md)
- [Hook events and results (1/2)](./python-sdk-hook-types-1.md)
- [Hook events and results (2/2)](./python-sdk-hook-types-2.md)
