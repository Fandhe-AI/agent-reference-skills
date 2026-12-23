# Task Scheduling API: schedule_builder

`cutlass.experimental.task_scheduling.schedule_builder.schedule` is the decorator that traces a schedule function into a `Schedule`.

## Signature / Usage

```python
cutlass.experimental.task_scheduling.schedule_builder.schedule(
    fn: Callable[..., None] | None = None,
    *,
    manual_state: bool = False,
) -> Callable[..., Schedule] | Callable[[Callable[..., None]], Callable[..., Schedule]]
```

## Options / Props

| Name | Description |
| --- | --- |
| `fn` | Function whose arguments are `MemoryResource` instances and whose body records resource calls through schedule-builder context managers. |
| `manual_state` | Keyword-only; default `False`. A task whose schedule sets it cannot use resources with `advance_on_acquire` / `advance_on_wait`. |
| Returns | Wrapper that accepts concrete resources and returns the captured `Schedule` (`Callable[..., Schedule]`). |

## Notes

- The decorated function receives `ResourceProxy` wrappers for each `MemoryResource`. Method calls on the proxies record schedule entries and routing edges. `with work_tile_loop(wq):` and `with domain_loop(start, end, step):` mark the structural boundaries. Plain Python control flow inside the function executes at trace time.
- The same decorator is re-exported as `cutlass.experimental.task_scheduling.schedule`.
- Module path is `cutlass.experimental.task_scheduling` (experimental).
- Official page: [schedule_builder](https://docs.nvidia.com/cutlass/latest/media/docs/pythonDSL/ts_api/schedule_builder.html) (autodoc; the `.rst` only names the module, so it does not change when the source does).
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/python/CuTeDSL/cutlass/experimental/task_scheduling/schedule_builder.py (tag v4.9.0, retrieved 2026-12-24)
- Signatures and member names follow the source at tag v4.9.0; descriptive prose carried over from the v4.8.0 page was not re-verified line by line.

## Related

- [Task Scheduling: Schedules](./ts-schedules.md)
- [Task Scheduling API: task_scheduling](./ts-api-task-scheduling.md)
- [Task Scheduling API: task](./ts-api-task.md)
