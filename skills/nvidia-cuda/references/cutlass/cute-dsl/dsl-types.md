# DSL Types

## Signature / Usage

Adapted (not in the official docs): illustrative usage written from the v4.9.0 source.

```python
# Ratio: rational-number representation
r = cute.Ratio(3, 4)
r.is_integral()   # numerator divides denominator evenly?
r.reduced()       # lowest-terms form
r.to(float)       # convert to Ratio / float / int

# struct/union decorators
@cute.struct
class MyStruct:
    a: cutlass.Int32
    arr: cute.struct.MemRange[cutlass.Float32, 4]
```

## Options / Props

| Type | Description |
| --- | --- |
| `IntValue` | Internal representation for constrained integers with divisibility tracking; emits `cute.get_scalars` in the IR; supports standard arithmetic |
| `Ratio` | Rational number as an integer pair; `is_integral()`, `reduced()`, `to(dtype)` |
| `ScaledBasis` | Scaled basis element (scale value + mode identifier), used in layout strides / coordinate mapping |
| `Swizzle` | Permutes layout elements for better memory access patterns; defined by `MBase`, `BBits`, `SShift` |
| `Layout` | Maps a logical coordinate space to an index space; has `shape`, `stride`, `max_alignment` |
| `ComposedLayout` | Composition of an inner transformation, an offset, and an outer layout |
| `Pointer` | Memory address with `dtype`, memory space (`gmem`/`smem`/`rmem`), and alignment; supports arithmetic and composition with layouts |
| `@struct` / `@union` | Decorators for C-like structures: scalar elements, arrays (`struct.MemRange`), nested structures, alignment control (`struct.Align`); `__sizeof__()` / `__alignof__()` static queries |

## Notes

- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/python/CuTeDSL/cutlass/cute/core.py (tag v4.9.0, retrieved 2026-12-24)

## Related

- [Struct-like JIT Arguments](./dsl-struct-types.md)
- [CuTe DSL API: cute](./api-cute.md)
