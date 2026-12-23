# Occupancy

Functions to compute the grid/block configuration that maximizes active warps per compute unit for a given kernel.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Basic/occupancy/main.hip

```cpp
int min_grid_size = 0;
int block_size = 0;
HIP_CHECK(hipOccupancyMaxPotentialBlockSize(&min_grid_size, &block_size,
                                            pairwise_product_kernel, 0, 0));
```

## Options / Props

| Function | Description |
| --- | --- |
| `hipOccupancyMaxPotentialBlockSize(...)` | Determines the grid and block sizes that achieve maximum occupancy for a kernel |
| `hipModuleOccupancyMaxPotentialBlockSize(...)` | Module-based variant of the above, operating on a `hipFunction_t` |
| `hipOccupancyMaxActiveBlocksPerMultiprocessor(...)` | Returns how many blocks of a kernel can run concurrently on one compute unit |
| `hipModuleOccupancyMaxActiveBlocksPerMultiprocessor(...)` | Module-based variant |
| `hipOccupancyAvailableDynamicSMemPerBlock(...)` | Returns dynamic shared memory available per block when launching `numBlocks` blocks per compute unit |
| `hipOccupancyMaxActiveClusters(...)` | Determines how many kernel clusters can co-exist on a device at the same time |
| `hipOccupancyMaxPotentialClusterSize(...)` | Returns the maximum cluster size, in blocks, that can run on the device |

## Notes

- Launch size limits: the header requires `gridDim x blockDim < 2^32` in each dimension (x, y, z). The hardware features table is stricter and also limits the total number of threads per grid to 2^32-1, so stay within both. Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/reference/hardware_features.html
- Use these functions rather than hand-tuned block sizes when occupancy needs to adapt to the target GPU (see `performance-guidelines.md`).
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/reference/hip_runtime_api/modules/occupancy.html
- Source: https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/include/hip/hip_runtime_api.h

## Related

- [performance-guidelines.md](./performance-guidelines.md)
- [execution-control-launch.md](./execution-control-launch.md)
