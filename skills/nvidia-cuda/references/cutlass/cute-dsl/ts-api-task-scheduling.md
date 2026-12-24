# Task Scheduling API: task_scheduling

Public API of `cutlass.experimental.task_scheduling` (experimental): captured-schedule helpers, work decorators, guard / cursor types, and the `pipeline` submodule re-exported at the package top level.

## Signature / Usage

```python
cutlass.experimental.task_scheduling.consumer_work(method=None, *, work_attrs=<WorkAttr.NONE: 0>, returns=None, verify_model=None)
cutlass.experimental.task_scheduling.producer_work(method=None, *, work_attrs=<WorkAttr.NONE: 0>)
cutlass.experimental.task_scheduling.schedule(fn=None, *, manual_state: bool = False)
cutlass.experimental.task_scheduling.domain_loop(*bounds, unroll: int | None = None) -> Iterator[DomainLoopProxy]
cutlass.experimental.task_scheduling.work_tile_loop(wq, *, skip_if=None) -> Iterator[WorkTileLoopProxy]
cutlass.experimental.task_scheduling.when_true(cond, *, key=None, verify_num_fires=None) -> Iterator[None]
cutlass.experimental.task_scheduling.when_false(cond, *, key=None, verify_num_fires=None) -> Iterator[None]
cutlass.experimental.task_scheduling.while_true_loop(*, init, advance, verify_num_iters: int | tuple[int, ...] | None = None) -> Iterator[WhileTrueLoopProxy]
cutlass.experimental.task_scheduling.PipelineStateRef(resource, role: StateRole, slot: int, offset: int, unique_id: int, builder_id: int, stage_index: int | None = None)
cutlass.experimental.task_scheduling.StateAdvance(*, state: PipelineStateRef, count: int = 1, unique_id: int, source_loc=None)
cutlass.experimental.task_scheduling.StateRole(value)  # Enum
cutlass.experimental.task_scheduling.Every(period: int, start: int = 0)
cutlass.experimental.task_scheduling.OpaqueCondition(key, negated=False, resource=None, method_label=None, result_name=None)
```

## Options / Props

| Name | Description |
| --- | --- |
| `schedule` | Decorator that traces a schedule function into a `Schedule`. |
| `domain_loop` | Context manager for the runtime domain (for-) loop over the work tile's iteration space. Bounds mirror `range`: `domain_loop(end)`, `(start, end)`, or `(start, end, step)`; omitted `start` defaults to `0`, `step` to `1`. Any bound may be a callable (a `Task` subclass method accessed on the class, e.g. `MyTask.get_domain`), called as `(self, work_tile_coord)`. `unroll`: loop unroll hint, `None` lets the compiler decide. |
| `work_tile_loop` | Opens the persistent work-tile (while) loop over `wq`. `skip_if` is an optional predicate `(work_queue, work_tile) -> Boolean`; when set, `skippable()` regions are omitted for skipped tiles while WorkQueue bookkeeping still runs. May be a plain callable or a method of `wq`. |
| `consumer_work` | Registers a method as a named consumer work function on a `MemoryResource` (reads data out of the resource). `work_attrs`: verification-visible attributes (`WorkAttr.AUXILIARY` for helper work with no data payload). `returns`: `TaskLocalVariable` output slot(s) updated by this consumer; field references must point at fields declared with `TaskLocalVariable.uninitialized()`. |
| `producer_work` | Registers a method as a named producer work function (writes data into the resource). Captured schedules pass consumer tokens into producer keyword parameters by name. |
| `when_true` / `when_false` | Open a block that runs when `cond` is true / false. `when_false` accepts opaque runtime conditions only; iteration predicates cannot be negated because their complement may not be contiguous in the lowered loop schedule. Iteration predicates are valid only inside `domain_loop()`; opaque conditions are work-call outputs backed by `TaskLocalVariable` slots, usable as sibling blocks or inside `skippable()`, and condition blocks are intentionally not nestable. |
| `while_true_loop(init=..., advance=..., verify_num_iters=None)` | Context manager for a dynamic while loop with explicit init / advance hooks. The loop exits as soon as any recorded `break_loop()` clause (a method of the yielded loop handle) holds; each clause is the conjunction of the opaque guards dominating that call, and later entries in the breaking iteration do not execute. `verify_num_iters` selects the modeled iteration counts (`None` defaults to `(1, 2)`). |
| `PipelineStateRef` | Trace-time reference to one explicit software-pipeline cursor, obtained through `producer_state()` / `consumer_state()` on a resource proxy inside `@schedule(manual_state=True)` (at most two slots per role); methods `advance(n=1)`, `previous()`, `at(stage_idx)` (selects a physical ring buffer; valid on work, not on barrier ops). |
| `StateAdvance` | Schedule node recording a logical advance of an explicit software-pipeline cursor (created by `PipelineStateRef.advance()`). |
| `StateRole` | Role of an explicit software-pipeline cursor: `Producer = "producer"`, `Consumer = "consumer"`. |
| `pipeline` | Submodule with the TS pipeline overloads `TSPipelineTmaAsync`, `TSPipelineUmmaUmma`, `TSPipelineAsyncUmma` (see [pipeline](./ts-api-pipeline.md)). |
| `Every(period, start=0)` | Periodic guard (subclass of `IterationPredicate`) firing on zero-based counts `start, start + period, start + 2 * period, ...`; method `fires(iter_idx, num_iters) -> bool`. |
| `IterationPredicate` | Loop guard decidable at trace time from the zero-based iteration count (subclass of `BlockGuard`). |
| `OpaqueCondition` | Loop guard backed by a runtime value enumerated under `key`; `negated` is `True` for `when_false()` blocks; runtime execution reads the stored value instead of re-invoking the producing method; integer-like values are false only when zero. |
| `WorkAttr` | `IntFlag` of verification-visible work attributes: `NONE = 0`, `AUXILIARY = 1`; methods `is_valid_combination`, `validate`, `is_auxiliary`. |

## Notes

- Typical declarations from the official page:

  ```python
  item: TaskLocalVariable = TaskLocalVariable.uninitialized()

  @consumer_work(returns=item)
  @cute.jit
  def load(self, stage_info):
      return self.tensor[stage_info.loop_offset]

  @producer_work
  @cute.jit
  def store(self, stage_info, *, item):
      self.tensor[stage_info.loop_offset] = item
  ```

- The decorated `@schedule` function receives `ResourceProxy` wrappers for each `MemoryResource`; method calls on the proxies record schedule entries and routing edges; `with work_tile_loop(wq):` and `with domain_loop(start, end, step):` mark the structural boundaries; plain Python control flow executes at trace time.
- With a raw schedule list and multiple named work methods the label is the final tuple element, e.g. `(smem, ScheduleStage.ConsumerWork, "build_desc_a")`.
- The prose guide (schedules page) states the `domain_loop` `unroll` default as `1`; this API page renders the signature default as `None`.
- Module path is `cutlass.experimental.task_scheduling` (experimental).
- Official page: [task_scheduling](https://docs.nvidia.com/cutlass/latest/media/docs/pythonDSL/ts_api/ts.html) (autodoc; the `.rst` only names the module, so it does not change when the source does).
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/python/CuTeDSL/cutlass/experimental/task_scheduling/__init__.py (tag v4.9.0, retrieved 2026-12-24)
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/python/CuTeDSL/cutlass/experimental/task_scheduling/schedule_builder.py (tag v4.9.0, retrieved 2026-12-24)
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/python/CuTeDSL/cutlass/experimental/task_scheduling/resources.py (tag v4.9.0, retrieved 2026-12-24)
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/python/CuTeDSL/cutlass/experimental/task_scheduling/enums.py (tag v4.9.0, retrieved 2026-12-24)
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/python/CuTeDSL/cutlass/experimental/task_scheduling/pipeline.py (tag v4.9.0, retrieved 2026-12-24)
- Signatures and member names follow the source at tag v4.9.0; descriptive prose carried over from the v4.8.0 page was not re-verified line by line.

## Related

- [Task Scheduling: Schedules](./ts-schedules.md)
- [Task Scheduling API: schedule_builder](./ts-api-schedule-builder.md)
- [Task Scheduling API: resources](./ts-api-resources.md)
- [Task Scheduling API: enums](./ts-api-enums.md)
- [Task Scheduling API: pipeline](./ts-api-pipeline.md)
