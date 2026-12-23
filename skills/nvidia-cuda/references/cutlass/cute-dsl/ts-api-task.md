# Task Scheduling API: task

`cutlass.experimental.task_scheduling.task.Task`: a unit of warp-specialised work mapping a contiguous warp range to source/destination resource lists and a captured schedule.

## Signature / Usage

```python
class cutlass.experimental.task_scheduling.task.Task(
    src_resources: List[MemoryResource],
    dst_resources: List[MemoryResource],
    warp_idx: int,
    num_warps: int,
    *,
    schedule: Schedule,
    num_registers: int | None = None,
    name: str = '',
    debug_print: bool = False,
    iket_enable_profiling: bool = False,
    iket_profiling_stages: FrozenSet[ScheduleStage] | None = None,
    iket_profiling_resources: FrozenSet[str] | None = None,
    run_only_on_cta_id: int | range | tuple[int, ...] | None = None,
)
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `src_resources` | List[MemoryResource] | Resources from which the task reads (consumer side). |
| `dst_resources` | List[MemoryResource] | Resources to which the task writes (producer side). |
| `warp_idx` | int (`cutlass.Int32` attribute) | Index of the first warp assigned to the task. |
| `num_warps` | int | Number of consecutive warps assigned to the task. |
| `schedule` | Schedule | Captured schedule tree returned by a `@schedule` function; walked directly by the runtime. A non-`Schedule` value raises `ValueError`. |
| `num_registers` | int \| None | Per-task register budget; must be in `[8, 256]` and divisible by 8. `setmaxregister_increase/decrease` is emitted accordingly. |
| `name` | str | Human-readable label for debug prints, diagnostics and PTX comments. |
| `debug_print` | bool | Emit per-step debug prints (default `False`). |
| `iket_enable_profiling` | bool | Per-step IKET `range_start` / `range_end` markers around each selected `(resource, ScheduleStage)` entry; each unique pair consumes 1 of 31 IKET marker slots (default `False`). |
| `iket_profiling_stages` | FrozenSet[ScheduleStage] \| None | Restrict markers to these stages; `None` profiles all. |
| `iket_profiling_resources` | FrozenSet[str] \| None | Restrict markers to resources whose `name` is in the set; `None` profiles all. |
| `run_only_on_cta_id` | int \| range \| tuple[int, ...] \| None | Runs the whole task body only on those CTA ranks in the cluster. Requires every pipelined resource touched by the task to set the matching signaling side to `SignalingThreads.CtaLeader`; otherwise a `ValueError` is raised at trace time. |

Other members: properties `warp_start` / `warp_end`, attribute `resources`, and methods `init_variables(context=None)`, `is_selected()`, `run_body()`, `run()`.

## Notes

- Compile-time abstraction: `Task.run()` is traced by the DSL into a monolithic loop. The captured schedule list, loop guards, and domain computation resolve at trace time; a task whose resolved domain has zero iterations emits no loop-body work. The generated PTX is identical to a hand-coded bare-metal kernel with the same schedule.
- `TaskManager` executes every task: each warp enters `task.run()`, but only warps in `[warp_idx, warp_idx + num_warps)` execute that task's schedule body.
- The task walks the `Schedule` tree node by node; persistence is encoded as a work-tile loop node in that tree.
- A tile-dependent domain is given as a callable bound of `domain_loop()` (a `Task` subclass method accessed on the class, e.g. `MyTask.get_domain`); see [task_scheduling](./ts-api-task-scheduling.md).
- `run()` calls `init_variables()` and then `run_body()`; only the warps selected by `is_selected()` execute the body.
- Module path is `cutlass.experimental.task_scheduling` (experimental).
- Official page: [task](https://docs.nvidia.com/cutlass/latest/media/docs/pythonDSL/ts_api/task.html) (autodoc; the `.rst` only names the module, so it does not change when the source does).
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/python/CuTeDSL/cutlass/experimental/task_scheduling/task.py (tag v4.9.0, retrieved 2026-12-24)
- Signatures and member names follow the source at tag v4.9.0; descriptive prose carried over from the v4.8.0 page was not re-verified line by line.

## Related

- [Task Scheduling: Introduction](./ts-introduction.md)
- [Task Scheduling API: task_manager](./ts-api-task-manager.md)
- [Task Scheduling API: resources](./ts-api-resources.md)
- [Task Scheduling API: enums](./ts-api-enums.md)
