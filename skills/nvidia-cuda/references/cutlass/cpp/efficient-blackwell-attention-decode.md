# Efficient Blackwell Attention: Decode Phase

How a decode-phase attention kernel diverges from a prefill kernel on Blackwell (`tcgen05.mma`, TMEM, warp specialization), and the three techniques that raise GB200 memory throughput at `q_seqlen = 1` from 60% to ~94% of peak HBM bandwidth (4.8 TB/s to 7.5 TB/s against a ~8.0 TB/s peak).

## Signature / Usage

Tensor shapes (S = context length, `H_Q % H_KV == 0` under GQA):

```text
Prefill:
Q: (S, H_Q,  D_QK)
K: (S, H_KV, D_QK)
V: (S, H_KV, D_V)

Decode (q_seqlen = 1, or a few tokens with speculative decoding or MTP):
Q: (1, H_Q,  D_QK)
K: (S, H_KV, D_QK)
V: (S, H_KV, D_V)
```

Load order after 1-K peeling (replaces the prefill pattern `Q, K_0, V_0, K_1, V_1, ...`):

```text
Q, K_0, K_1, V_0, K_2, V_1, K_3, V_2, ..., K_N, V_{N-1}, V_N
```

Swap-AB (small `q_rows` axis lands on the MMA N dimension, whose minimum tile is 8):

```text
BMM1 with Pack GQA only:   S    = Q · K^T     M = q_rows ,  N = BLOCK_N,  K = D
BMM1 + swap-AB:            S^T  = K · Q^T     M = BLOCK_N,  N = q_rows ,  K = D
BMM2 with Pack GQA only:   O    = P · V       M = q_rows,  N = D,       K = BLOCK_N
BMM2 + swap-AB:            O^T  = V^T · P^T   M = D,       N = q_rows,  K = BLOCK_N
```

Full decode inner loop with all three techniques:

```text
Per KV iteration n (steady state):

  Load warp     : K[n+1] and V[n] -> SMEM
  MMA warp      : BMM2: O^T += V[n-1]^T · P^T[n-1]   (previous iter)
                  BMM1: S^T[n+1] <- K[n+1] · Q^T     (peel: next iter)
  Softmax WG    : S^T[n] -> RMEM ; m_new = wg_max ; alpha = exp2(m - m_new)
                  P^T[n] = exp2(S^T[n] - m_new) -> SMEM ; L_t <- alpha*L_t + sum_t(P^T[n])
  Correction WG : O^T -> RMEM ; O^T <- alpha * O^T ; store O^T -> TMEM

  (m_new needs a 128-thread combine every step; L_t stays thread-local)

Epilogue:
  Softmax WG    : L = combine(L_t) over the warpgroup   (butterfly + SMEM, once)
  Correction WG : O^T <- O^T / L  ->  SMEM (transpose on write)
  Epilogue warp : TMA store SMEM -> GMEM
```

## Options / Props

Prefill kernel warp specialization (16 warps per CTA, 15 used; each CTA owns two Q blocks of `tile_m = 128`):

| Role | Count | Description | Key PTX instructions |
| --- | --- | --- | --- |
| Load warp | 1 warp | TMA loads of `Q`, `K`, `V` from GMEM into SMEM | `cp.async.bulk.tensor` |
| MMA warp | 1 warp | Issues BMM1 (`S = Q · K^T`) and BMM2 (`O += P · V`); results to TMEM | `tcgen05.mma` |
| Epilogue warp | 1 warp | TMA store SMEM to GMEM | `cp.async.bulk.tensor` |
| Softmax WGs | 2 WGs (8 warps) | One WG per Q block; per KV step update row max `m`, `alpha = exp2(m_old - m_new)`, `P = exp2(S - m_new)`, row sum `L` | `tcgen05.ld`, `max.f32`, `fma.rn.f32x2`, `ex2.approx.f32`, `add.f32x2`, `cvt.rn.f16x2.f32`, `tcgen05.st` |
| Correction WG | 1 WG (4 warps) | Per KV step `O <- alpha * O`; end of KV loop `O <- O / L`, stored into SMEM | `tcgen05.ld`, `mul.f32x2`, `tcgen05.st`, `st.shared` |

Bottleneck by phase:

| Phase | Batch x H_KV | Q_seqlen | KV_seqlen | Bottleneck |
| --- | --- | --- | --- | --- |
| Prefill | High | Long | Long | Compute bound |
| Prefill | Low | Long | Long | Compute bound |
| Decode | High | Small | Small | DRAM bound |
| Decode | High | Small | Long | DRAM bound |
| Decode | Low | Small | Small | Latency bound |
| Decode | Low | Small | Long | DRAM bound (with split-KV) |

Decode kernel changes relative to prefill:

| Step | Change | Effect |
| --- | --- | --- |
| One Q tile instead of two | `q_seqlen = 1` leaves only one valid query row, so the second Q block would be padding | M utilization improves 2x, but the prefill pipeline's overlap no longer works |
| 1-K peeling | MMA issues BMM1 for the next KV step while softmax runs on the current step; `S` / `P` are double-buffered | MMAs and softmax overlap again |
| Pack GQA | The `group_size = H_Q / H_KV` query heads sharing a KV head are stacked along M | MMA M utilization `1/MMA_M` becomes `group_size/MMA_M`; each KV head is loaded once per group (lower L2 traffic) |
| Swap-AB | `S^T = K · Q^T`, `O^T = V^T · P^T`; for `kind::f16`, CTA Group 1, dense, the smallest M tile is 64 while N starts at 8 in steps of 8 | Both MMA tile dimensions are full (for `group_size = 8`, N = 8) |
| Softmax cross-thread sync | After swap-AB each row of `S` is spread across 128 threads (`BLOCK_N = 128`); row max uses `redux.sync.max.f32` per warp then an SMEM combine each KV step | Row sum stays a per-thread partial `L_t` and is combined once in the epilogue (5 rounds of `shfl.sync.bfly.b32` + `add.f32`, then SMEM) |
| `P` relocation | `P^T` is the B operand and B must come from SMEM, so softmax stores `P^T` with `st.shared` instead of TMEM | `P^T` never enters TMEM; `O^T` stays in TMEM through every iteration |

## Notes

- The document assumes familiarity with the FlashAttention algorithm; it covers only the DRAM-bound decode configurations (high `Batch x H_KV`). Latency-bound scenarios additionally need split-KV, an optimized post-reduction (PDL or a single-kernel DSMEM reduction) and an optimized prologue, which are listed but not covered.
- The 60% baseline refers to FlashAttention-4 at `q_seqlen = 1` on GB200 (about 4.8 TB/s of a ~8.0 TB/s peak); the ~94% figure is the document's own measurement for the specialized kernel.
- Footnotes of the source: the 2-CTA `tcgen05.mma` variant (M=256) is not covered; GB300 adds a TMEM load variant that fuses the row-max reduction, also not covered.
- Distinct from `blackwell-sm100-gemm.md` (GEMM kernel construction); this page is about attention kernel design using the same Blackwell instructions. The matching PTX instruction semantics are in the `ptx-isa` category of this skill.
- Source: https://github.com/NVIDIA/cutlass/blob/v4.9.0/media/docs/cpp/efficient_blackwell_attention_decode.md (tag v4.9.0, retrieved 2026-12-10). The source's figures (`attn_decode_*.svg`) are not reproduced.

## Related

- [Blackwell](./blackwell.md)
- [Blackwell SM100 GEMM](./blackwell-sm100-gemm.md)
- [Blackwell Cluster Launch Control](./blackwell-cluster-launch-control.md)
- [Dependent Kernel Launch](./dependent-kernel-launch.md)
