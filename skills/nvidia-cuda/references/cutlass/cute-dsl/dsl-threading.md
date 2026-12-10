# Multithreading and Free-Threaded Python

## Signature / Usage

```python
jit_executor = cute.compile(my_kernel, arg1, arg2)
jit_executor(arg1, arg2)
```

## Options / Props

| Item | Detail |
| --- | --- |
| Status | Experimental, work in progress; support is partial and focused on correctness rather than performance |
| Interpreter | Free-threaded CPython (PEP 703, `python3.14t`) |
| Supported | Importing `cutlass` / `cutlass.cute` without re-enabling the GIL; calling `@cute.jit` functions, `cute.compile` and compiled functions from multiple threads (compiling different functions or the same function concurrently, launching one compiled function from several threads on separate CUDA streams); launches of `cute.compile` results run in parallel and do not block on a compilation in another thread |
| Compilation lock | Python code inside a `@cute.jit` or `@cute.kernel` body runs while the internal compilation lock is held; it must not wait on another thread that also compiles DSL code, or both threads deadlock |
| Tensors | A read-only `cute.Tensor` (or a framework tensor such as `torch.Tensor`) can be passed to compiled functions from several threads at once; do not modify a `cute.Tensor` (for example with `mark_layout_dynamic`) while another thread may launch with it — finish modifications before sharing or create tensors per thread |
| Compiled functions | Can be shared between threads; use a separate CUDA stream per thread for overlap |
| Unloading | Do not unload a compiled function's module while any thread may still call it, and do not call it afterwards; the DSL does not check for in-flight calls (as with `cuLibraryUnload`). Already enqueued kernels keep running |

## Notes

- Known limitations: compilation is serialized by a coarse-grained lock, so compiling on several threads is not faster than serially. Calling a `@cute.jit` function directly takes that lock even when the result is cached (the call re-traces the body to look up the cache); to launch in parallel call the object returned by `cute.compile`.
- During a compile the DSL temporarily captures `sys.stdout` and `sys.stderr` to group compiler output; output printed by unrelated threads in that window is captured too and appears when the compile finishes.
- Only the compile and launch entry points have been made safe; autotuning, profiling and AOT export have not been reviewed for concurrent use.
- Snippet taken from https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/pythonDSL/cute_dsl_general/dsl_jit_caching.rst (the threading page itself has no code block); launching the object returned by `cute.compile` is the parallel path. Check `sys._is_gil_enabled()` (should return `False` after importing `cutlass`) per the prose.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/pythonDSL/cute_dsl_general/dsl_threading.rst (tag v4.9.0, retrieved 2026-12-10)

## Related

- [Quick Start](./quick-start.md)
- [Limitations](./limitations.md)
- [DSL JIT Caching](./dsl-jit-caching.md)
