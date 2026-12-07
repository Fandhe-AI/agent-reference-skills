---
source: https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks-python.html
---

# Lambda SnapStart runtime hooks for Python

## Signature / Usage

You can use runtime hooks to implement code before Lambda creates a snapshot or after Lambda resumes a function from a snapshot. Python runtime hooks are available as part of the open-source [Snapshot Restore for Python library](https://pypi.org/project/snapshot-restore-py/), which is included in Python managed runtimes. This library provides two decorators that you can use to define your runtime hooks:
- `@register_before_snapshot`: For functions you want to run before Lambda creates a snapshot.
- `@register_after_restore`: For functions you want to run when Lambda resumes a function from a snapshot.

Alternatively, you can use the following methods to register callables for runtime hooks:
- `register_before_snapshot(func, *args, **kwargs)`
- `register_after_restore(func, *args, **kwargs)`

### Runtime hook registration and execution

The order that Lambda executes your runtime hooks is determined by the order of registration:
- Before snapshot: Executed in the reverse order of registration
- After snapshot: Executed in the order of registration

The order of runtime hook registration depends on how you define the hooks. When using decorators (`@register_before_snapshot` and `@register_after_restore`), the registration order follows the order of import, definition, or execution in your code. If you need more control over the registration order, use the `register_before_snapshot()` and `register_after_restore()` methods instead of decorators.

Make sure that all registered hooks are properly imported and included in your function's code. If you register runtime hooks in a separate file or module, you must ensure that the module is imported, either directly or as part of a larger package, in your function's handler file. If the file or module is not imported in the function handler, Lambda ignores the runtime hooks.

> [!NOTE]
> When Lambda creates a snapshot, your initialization code can run for up to 15 minutes. The time limit is 130 seconds or the [configured function timeout](https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.html) (maximum 900 seconds, even if the function timeout is longer), whichever is higher. Your `@register_before_snapshot` runtime hooks count towards the initialization code time limit. When Lambda restores a snapshot, the runtime must load and `@register_after_restore` runtime hooks must complete within the timeout limit (10 seconds). Otherwise, you'll get a SnapStartTimeoutException.

### Example

The following example handler shows how to run code before checkpointing (`@register_before_snapshot`) and after restoring (`@register_after_restore`).

Adapted (not in the official docs): added `pass` so the empty function bodies are valid Python.

```python
from snapshot_restore_py import register_before_snapshot, register_after_restore

def lambda_handler(event, context):
    # Handler code
    pass

@register_before_snapshot
def before_checkpoint():
    # Logic to be executed before taking snapshots
    pass

@register_after_restore
def after_restore():
    # Logic to be executed after restore
    pass
```

For more examples, see [Snapshot Restore for Python](https://github.com/aws/snapshot-restore-py/tree/main/examples) in the AWS GitHub repository.

### Implement code before or after Lambda Event Function snapshots

You can use runtime hooks to implement code before Lambda creates a snapshot or after Lambda resumes a function from a snapshot. Runtime hooks are useful for a variety of purposes, such as:
- **Cleanup and initialization:** Before a snapshot is created, you can use a runtime hook to perform cleanup or resource release operations. After a snapshot is restored, you can use a runtime hook to re-initialize any resources or state that were not captured in the snapshot.
- **Dynamic configuration:** You can use runtime hooks to dynamically update configuration or other metadata before a snapshot is created or after it is restored. This can be useful if your function needs to adapt to changes in the runtime environment.
- **External integrations:** You can use runtime hooks to integrate with external services or systems, such as sending notifications or updating external state, as part of the checkpointing and restoration process.
- **Performance tuning:** You can use runtime hooks to fine-tune your function's startup sequence, such as by preloading dependencies. For more information, see [Performance tuning](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-best-practices.html#snapstart-tuning).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks-python.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks-python.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted from the official docs: the example's function bodies were comment-only (a Python syntax error), so `pass` was added to each.
- Source: https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Implement code before or after Lambda Event Function snapshots" (decision 2026-12-02).

## Related

- [README](./README.md)
- [Implementing SnapStart hooks for container images](./snapstart-runtime-hooks-custom.md)
- [Handling uniqueness with Lambda SnapStart](./snapstart-uniqueness.md)
