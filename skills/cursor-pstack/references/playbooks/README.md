# playbooks

| Name | Description | Path |
| --- | --- | --- |
| Authoring or modifying a skill | You own the skill's voice. | [authoring-a-skill.md](./authoring-a-skill.md) |
| Autonomous run | You own the exit condition. Define done, then drive to it without stopping. | [autonomous-run.md](./autonomous-run.md) |
| Autopilot-full | You own the verdicts, never the PRs. One owner carries each PR from build to merge, and nothing merges until your swarm, which never wrote the code, has proven the code that lands. | [autopilot-full.md](./autopilot-full.md) |
| Autopilot-stack | Run the Autopilot-full playbook, but do not merge. | [autopilot-stack.md](./autopilot-stack.md) |
| Babysit | You own the merge frontier. Declare a mode, clear one PR at a time, stop where the human's call begins. | [babysit.md](./babysit.md) |
| Bug fix | You own this task. Plan, review, verify. | [bug-fix.md](./bug-fix.md) |
| Eval | You own the experiment design. Plan, blind, run, synthesize. | [eval.md](./eval.md) |
| Feature | You own the design. Plan, review, verify. | [feature.md](./feature.md) |
| Hillclimb | You own the metric and the experiment's integrity. Supervise and review. Delegate the attempts. | [hillclimb.md](./hillclimb.md) |
| Investigation | You own the answer. Plan, route, write. | [investigation.md](./investigation.md) |
| Multi-phase or multi-PR plan | You own the plan, not the code. The plan is a checklist an owner runs box by box and the operator audits from the evidence. | [multi-phase-plan.md](./multi-phase-plan.md) |
| Opening a PR | Invoked at the end of every other playbook. | [opening-a-pr.md](./opening-a-pr.md) |
| Pause safely | You own a clean stop. Leave a checkpoint a cold-start agent can resume from. | [pause-safely.md](./pause-safely.md) |
| Perf issue | You own the measurement story. Plan, review, verify the numbers. | [perf-issue.md](./perf-issue.md) |
| Prototype | You own the design decision, not the code. The prototype is a throwaway instrument. The real build follows Feature. | [prototype.md](./prototype.md) |
| Refactoring | You own the contract. The structure changes. The behavior does not. | [refactoring.md](./refactoring.md) |
| Runtime forensics | You own the diagnosis. Instrument the live process, don't theorize from source. | [runtime-forensics.md](./runtime-forensics.md) |
| Session pickup | You own the resume point. Read the prior trail, don't redo it. | [session-pickup.md](./session-pickup.md) |
| Shipping | You own what lands. Verify each PR independently, land only the verified run from the root, then keep your hands off the stack. | [shipping.md](./shipping.md) |
| Trace forensics | You own the diagnosis from the artifact. | [trace-forensics.md](./trace-forensics.md) |
| Visual parity | You own pixel-exact equivalence. The baseline is the spec. You do not touch it. | [visual-parity.md](./visual-parity.md) |
| Worktree and simulator cleanup | Audit, then prune merged worktrees and simulator data with a snapshot and user cross-check. | [worktree-cleanup.md](./worktree-cleanup.md) |
