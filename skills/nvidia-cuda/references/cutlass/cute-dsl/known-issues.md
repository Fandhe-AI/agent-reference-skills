# Known Issues

Behaviors of the CuTe DSL that differ from what a user might expect, with the release in which the behavior changed and a workaround. Entries are removed once the underlying issue is fixed. Unsupported features are in [limitations](./limitations.md); common questions in [faqs](./faqs.md).

## Signature / Usage

```python
compiled = cute.compile[cute.DisableCuteExtCompile](launch_fn, *args)
```

```bash
CUTE_DSL_USE_EXTENSION_COMPILER=0 python your_program.py
```

## Options / Props

| Issue | Affects | Workaround |
| --- | --- | --- |
| `tile_to_shape` stride of a dynamic extent that folds to 1 differs between host and device | `cute.tile_to_shape` and layout algebra using the same static re-inference, when a dynamic target extent folds to a single tile inside `@cute.kernel` | Do not rely on the stride of a mode whose extent may fold to 1; opt out of the CuTe extension compiler per compile or per process (above) |
| `tcgen05.Cp4x256bOp` does not copy to the TMEM lanes the instruction writes | SMEM to TMEM copies with `tcgen05.Cp4x256bOp` (`tcgen05.cp.4x256b`) via `tcgen05.make_s2t_copy` and `tcgen05.get_s2t_smem_desc_tensor` | Copy with `tcgen05.Cp128x256bOp` or `tcgen05.Cp128x128bOp`, which write all 128 lanes, until fixed |

### tile_to_shape stride of a dynamic extent that folds to 1

```python
atom = cute.make_layout(((32, 4), (16, 4)), stride=((16, 4), (0, 1)))
layout = cute.tile_to_shape(
    atom, (128, cutlass.Int32(256), cutlass.Int32(1)), order=(2, 1, 3)
)
```

The batch rest mode has shape `1` and a dynamic stride whose value depends on where the layout is built:

| Where the layout is built | Batch stride |
| --- | --- |
| Host (`@cute.jit`), any compile route | `2048` |
| Device (`@cute.kernel`), CuTe extension compiler (default since 4.9) | `0` |
| Device (`@cute.kernel`), plain CuTe pipeline | `2048` |

Both describe the same mapping (a size-1 mode is only indexed at coordinate 0), but the difference shows when comparing layouts for equality, printing, or deriving other strides; `cute.testing.assert_(layout == expected)` that passes on the host can fail on the device or vice versa. History: up to 4.8 the CuTe extension compiler was an opt-in preview and kernels on the default pipeline observed `2048` on host and device; since 4.9 it is the default route for `@cute.kernel` code.

### tcgen05.Cp4x256bOp lane mapping

One `tcgen05.cp.4x256b` copies 4 SMEM rows of 256 bits to TMEM lanes `L`, `L+32`, `L+64`, `L+96`, but the Copy Atom maps the 4 rows to 4 consecutive lanes. With a TMEM layout placing rows at the lanes the instruction writes, `get_s2t_smem_desc_tensor` rejects the partition at trace time (8 and 16-bit elements) or compilation fails with `Not a canonical UMMA_K Layout` (32-bit elements). With a consecutive-lane TMEM layout the kernel compiles and runs but data lands in lanes other than the layout describes.

## Notes

- Operations that require the CuTe extension compiler (`cute_ext` APIs) are unavailable on the plain pipeline, so prefer the per-compile option and apply it only to the compilations that need it.
- The CUTLASS 4.9.0 CHANGELOG additionally lists toolkit-bug known issues (packed FP8 `sub.rn.e4m3x4` / `sub.rn.e5m2x4` inline PTX; some CUTLASS Primitives packed mixed-input ops on Rubin sm107a/sm107f such as `mul_packed_bf16x2_f32x2_f32x2` and `mul_packed_bf16x2_bf16x2_f16x2` with a compile-time constant first operand), which are not on the official Known Issues page.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/pythonDSL/known_issues.rst (tag v4.9.0, retrieved 2026-12-10); CHANGELOG: https://github.com/NVIDIA/cutlass/blob/v4.9.0/CHANGELOG.md

## Related

- [Limitations](./limitations.md)
- [FAQs](./faqs.md)
- [Rubin Feature Support](./rubin-support.md)
- [Deprecation Policy](./deprecation-policy.md)
