# principles

| Name | Description | Path |
| --- | --- | --- |
| principle-attack-the-premise | Apply when two or more fixes that share one premise have failed the same gate. | [principle-attack-the-premise.md](./principle-attack-the-premise.md) |
| principle-boundary-discipline | Apply when wiring validation, error handling, or framework adapters. | [principle-boundary-discipline.md](./principle-boundary-discipline.md) |
| principle-build-the-lever | Apply to any non-trivial work, not just bulk work: edits, migrations, analyses, checks. | [principle-build-the-lever.md](./principle-build-the-lever.md) |
| principle-encode-lessons-in-structure | Apply when you catch yourself writing the same instruction a second time, or notice a recurring correction. | [principle-encode-lessons-in-structure.md](./principle-encode-lessons-in-structure.md) |
| principle-exhaust-the-design-space | Apply when facing a novel UI interaction or architectural decision with no precedent in the codebase. | [principle-exhaust-the-design-space.md](./principle-exhaust-the-design-space.md) |
| principle-experience-first | Apply when product, UX, or feature-scope tradeoffs come up. | [principle-experience-first.md](./principle-experience-first.md) |
| principle-explain-the-number | Apply before you measure, and before you trust, report, or act on a number you measured: a speedup, a regression, a throughput, a latency, or an eval result. | [principle-explain-the-number.md](./principle-explain-the-number.md) |
| principle-fix-root-causes | Apply when debugging. | [principle-fix-root-causes.md](./principle-fix-root-causes.md) |
| principle-foundational-thinking | Apply before writing logic: choosing core types and data structures, sequencing scaffold-vs-feature work, asking what concurrent actors share. | [principle-foundational-thinking.md](./principle-foundational-thinking.md) |
| principle-guard-the-context-window | Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. | [principle-guard-the-context-window.md](./principle-guard-the-context-window.md) |
| principle-laziness-protocol | Apply when refactoring, evaluating diff size, or tempted to add abstractions, layers, or signal threading. | [principle-laziness-protocol.md](./principle-laziness-protocol.md) |
| principle-make-operations-idempotent | Apply when designing commands, lifecycle steps, or processing loops that run amid crashes, restarts, and retries. | [principle-make-operations-idempotent.md](./principle-make-operations-idempotent.md) |
| principle-migrate-callers-then-delete-legacy-apis | Apply when introducing a new internal API while old callers still exist. | [principle-migrate-callers-then-delete-legacy-apis.md](./principle-migrate-callers-then-delete-legacy-apis.md) |
| principle-minimize-reader-load | Apply when reviewing or shaping code that's hard to trace. | [principle-minimize-reader-load.md](./principle-minimize-reader-load.md) |
| principle-model-the-domain | Apply when writing stateful logic, or when code branches a lot or repeats a shape assumption across files. | [principle-model-the-domain.md](./principle-model-the-domain.md) |
| principle-never-block-on-the-human | Apply when tempted to ask 'should I do X?' on reversible work. | [principle-never-block-on-the-human.md](./principle-never-block-on-the-human.md) |
| principle-outcome-oriented-execution | Apply during planned rewrites and migrations with explicit phase boundaries. | [principle-outcome-oriented-execution.md](./principle-outcome-oriented-execution.md) |
| principle-prove-it-works | Apply after completing a task, before declaring done. | [principle-prove-it-works.md](./principle-prove-it-works.md) |
| principle-redesign-from-first-principles | Apply when integrating a new requirement into an existing design. | [principle-redesign-from-first-principles.md](./principle-redesign-from-first-principles.md) |
| principle-separate-before-serializing-shared-state | Apply when concurrent actors might write to the same file, branch, key, or state object. | [principle-separate-before-serializing-shared-state.md](./principle-separate-before-serializing-shared-state.md) |
| principle-sequence-verifiable-units | Apply to multi-step work (sweeps, migrations, runs of similar edits) and to how you stack commits and PRs. | [principle-sequence-verifiable-units.md](./principle-sequence-verifiable-units.md) |
| principle-subtract-before-you-add | Apply when sequencing an addition, refactor, or rewrite. | [principle-subtract-before-you-add.md](./principle-subtract-before-you-add.md) |
| principle-test-behavior-not-implementation | Apply when you write, change, or keep a test. | [principle-test-behavior-not-implementation.md](./principle-test-behavior-not-implementation.md) |
| principle-type-system-discipline | Apply when designing types, reviewing a function signature, or writing code in any statically-typed language. | [principle-type-system-discipline.md](./principle-type-system-discipline.md) |
