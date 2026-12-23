# linalg

`mlx.core.linalg` provides matrix decompositions, solvers, and norms operating on MLX arrays.

## Signature / Usage

```python
import mlx.core as mx
from mlx.core import linalg as la

a = mx.arange(9) - 4
b = a.reshape((3,3))
la.norm(a)
la.norm(b, 'fro')

A = mx.array([[2., 3.], [1., 2.]])
Q, R = mx.linalg.qr(A, stream=mx.cpu)

A = mx.array([[1., -2.], [-2., 1.]])
w, v = mx.linalg.eigh(A, stream=mx.cpu)

A = mx.array([[1., 2.], [3., 4.]])
sign, logabsdet = mx.linalg.slogdet(A, stream=mx.cpu)
```

## Options / Props

| Function | Description |
| --- | --- |
| `inv`, `tri_inv` | Matrix inverse / triangular-matrix inverse |
| `det`, `slogdet` | Determinant / sign-and-log-determinant |
| `norm` | Vector or matrix norm |
| `vector_norm(x, /, *, axis=None, keepdims=False, ord=2, stream=None)` | Vector norm along `axis`; over all values when `axis` is `None` (0.33.0) |
| `matrix_norm(x, /, *, keepdims=False, ord='fro', stream=None)` | Matrix norm over the last two axes; `ord` `2`, `-2` and `"nuc"` use SVD and require a CPU stream (0.33.0) |
| `diagonal(a, /, *, offset=0, stream=None)` | Diagonals over the last two axes (0.33.0) |
| `trace(a, /, *, offset=0, dtype=None, stream=None)` | Sum of the diagonal over the last two axes (0.33.0) |
| `qr` | QR factorization |
| `svd` | Singular Value Decomposition |
| `lu` | LU factorization |
| `lu_factor` | Compact representation of the LU factorization; returns `(LU, pivots)` |
| `cholesky`, `cholesky_inv` | Cholesky decomposition (and its inverse) for symmetric PSD matrices |
| `eig`, `eigh` | Eigenvalues + eigenvectors (general / Hermitian-symmetric) |
| `eigvals`, `eigvalsh` | Eigenvalues only (general / Hermitian-symmetric) |
| `solve`, `solve_triangular` | Solve `AX = B` (general / triangular `A`) |
| `pinv` | Moore-Penrose pseudo-inverse |
| `cross` | Vector cross product |

## Notes

- `eigh`/`eigvalsh`/`cholesky` require symmetric (real) or Hermitian (complex) input; use the plain `eig`/`eigvals` variants for general matrices.
- These are standard dense linear-algebra routines exposed as ordinary MLX ops — they participate in the same lazy graph and can be wrapped in `mx.grad`/`mx.compile` like any other operation, subject to each primitive having a defined gradient/vmap rule.
- Many routines do not run on the GPU and raise `ValueError` on the default GPU stream; pass `stream=mx.cpu`. With mlx 0.33.0 on Apple silicon these are `inv`, `tri_inv`, `det`, `slogdet`, `qr`, `svd`, `lu`, `lu_factor`, `cholesky`, `cholesky_inv`, `eig`, `eigh`, `eigvals`, `eigvalsh`, `solve`, `solve_triangular`, `pinv`, and matrix norms from `norm` / `matrix_norm` with `ord` `2`, `-2` or `"nuc"`.
- `mlx.core.linalg.diagonal` and `mlx.core.linalg.trace` always use the last two axes; `mlx.core.diagonal` and `mlx.core.trace` use the first two axes by default.
- `mlx.core.linalg` also exposes `matrix_transpose`, `outer`, `matmul`, `tensordot` and `vecdot` as aliases of the `mlx.core` functions (same objects, not listed in `linalg.rst`). Separately, the top-level `mx.matrix_norm` is bound to `mx.linalg.norm`, not to `mx.linalg.matrix_norm`.
- The `norm` lines and the `qr`, `eigh`, `slogdet` lines above are the docstring examples in `linalg.cpp`.
- Source: https://ml-explore.github.io/mlx/build/html/python/linalg.html (pinned sources: https://github.com/ml-explore/mlx/blob/v0.33.0/docs/src/python/linalg.rst, https://github.com/ml-explore/mlx/blob/v0.33.0/python/src/linalg.cpp, https://github.com/ml-explore/mlx/blob/v0.33.0/mlx/linalg.cpp, MLX v0.33.0, retrieved 2026-12-23)

## Related

- [array](./array.md)
- [Function Transforms](./function-transforms.md)
