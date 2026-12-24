# Hipify CUDA to HIP

Port a `.cu` CUDA source to portable HIP by mapping `cuda*` API names to their `hip*` equivalents, as `hipify-perl` does automatically.

The CUDA source that the official sample converts:

```cpp
#include <cuda_runtime.h>

#include <cstdlib>
#include <iostream>
#include <vector>

#define CHECK(cmd)                                                             \
  {                                                                            \
    cudaError_t error = cmd;                                                   \
    if (error != cudaSuccess) {                                                \
      std::cerr << "error: " << cudaGetErrorString(error) << " (" << error     \
                << ") at " << __FILE__ << ":" << __LINE__ << "\n";             \
      exit(EXIT_FAILURE);                                                      \
    }                                                                          \
  }

/// \brief Device function to square each element
/// in the array `in` and write to array `out`.
template <typename T>
__global__ void vector_square_kernel(T *out, T *in, const size_t size) {
  // Get the unique global thread ID
  const size_t offset = blockIdx.x * blockDim.x + threadIdx.x;
  // Each thread hops stride amount of elements to find the next
  // element to square
  const size_t stride = blockDim.x * gridDim.x;

  for (size_t i = offset; i < size; i += stride) {
    out[i] = in[i] * in[i];
  }
}

int main() {
  // Set the problem size
  constexpr size_t size = 1000000;
  constexpr size_t size_in_bytes = size * sizeof(float);

  cudaDeviceProp props;
  CHECK(cudaGetDeviceProperties(&props, 0 /*deviceID*/));
  std::cout << "info: running on device " << props.name << "\n";

  std::cout << "info: allocate host mem ("
            << 2 * size_in_bytes / 1024.0 / 1024.0 << " MB) " << "\n";

  // Declare the host side arrays
  std::vector<float> h_in(size);
  std::vector<float> h_out(size);

  // Initialize the host size input
  for (size_t i = 0; i < size; i++) {
    h_in[i] = 1.618f + i;
  }
  // Declare the device side arrays
  float *d_in, *d_out;
  std::cout << "info: allocate device mem ("
            << 2 * size_in_bytes / 1024.0 / 1024.0 << " MB) " << "\n";
  // Allocate the device side memory
  CHECK(cudaMalloc(&d_in, size_in_bytes));
  CHECK(cudaMalloc(&d_out, size_in_bytes));

  std::cout << "info: copy Host2Device" << "\n";
  // Copy the input from host to the GPU device
  CHECK(cudaMemcpy(d_in, h_in.data(), size_in_bytes, cudaMemcpyHostToDevice));

  // Set the number of blocks per kernel grid.
  constexpr unsigned int grid_size = 512;
  // Set the number of threads per kernel block.
  constexpr unsigned int threads_per_block = 256;

  std::cout << "info: launch 'vector_square_kernel' kernel" << "\n";
  vector_square_kernel<<<grid_size, threads_per_block>>>(d_out, d_in, size);

  std::cout << "info: copy Device2Host\n";
  CHECK(cudaMemcpy(h_out.data(), d_out, size_in_bytes, cudaMemcpyDeviceToHost));

  std::cout << "info: check result\n";
  for (size_t i = 0; i < size; i++) {
    if (h_out[i] != h_in[i] * h_in[i]) {
      std::cerr << "FAILED! h_out[" << i << "] = " << h_out[i]
                << ", expected:  " << h_in[i] * h_in[i] << '\n';
      exit(EXIT_FAILURE);
    }
  }
  std::cout << "PASSED!\n";
}
```

Converting the source and compiling the result:

```bash
hipify-perl main.cu > main.hip
hipcc main.hip -o hip_hipify
```

The calls after conversion:

Adapted (not in the official docs): the device allocation, copy, and launch from `main.cu` above, with the identifiers renamed by hand according to the HIPIFY tables.

```cpp
  // Declare the device side arrays
  float *d_in, *d_out;
  std::cout << "info: allocate device mem ("
            << 2 * size_in_bytes / 1024.0 / 1024.0 << " MB) " << "\n";
  // Allocate the device side memory
  CHECK(hipMalloc(&d_in, size_in_bytes));
  CHECK(hipMalloc(&d_out, size_in_bytes));

  std::cout << "info: copy Host2Device" << "\n";
  // Copy the input from host to the GPU device
  CHECK(hipMemcpy(d_in, h_in.data(), size_in_bytes, hipMemcpyHostToDevice));

  // Set the number of blocks per kernel grid.
  constexpr unsigned int grid_size = 512;
  // Set the number of threads per kernel block.
  constexpr unsigned int threads_per_block = 256;

  std::cout << "info: launch 'vector_square_kernel' kernel" << "\n";
  vector_square_kernel<<<grid_size, threads_per_block>>>(d_out, d_in, size);

  std::cout << "info: copy Device2Host\n";
  CHECK(hipMemcpy(h_out.data(), d_out, size_in_bytes, hipMemcpyDeviceToHost));
```

## Notes

- The renamed excerpt was not produced by running `hipify-perl`. The whole file with the same renames passes a syntax check against the HIP 7.17.0 headers; it was not run on a GPU.
- Identifiers used in this sample: `cudaError_t` to `hipError_t`, `cudaSuccess` to `hipSuccess`, `cudaGetErrorString` to `hipGetErrorString`, `cudaDeviceProp` to `hipDeviceProp_t`, `cudaGetDeviceProperties` to `hipGetDeviceProperties`, `cudaMalloc` to `hipMalloc`, `cudaMemcpy` to `hipMemcpy`, and `cudaMemcpyHostToDevice` / `cudaMemcpyDeviceToHost` to `hipMemcpyHostToDevice` / `hipMemcpyDeviceToHost`. The header `cuda_runtime.h` becomes `hip/hip_runtime.h`.
- Not every CUDA API has a HIP equivalent; check the HIPIFY tables of supported APIs.
- The `__global__` kernel and the `<<<grid, block>>>` launch in this sample need no change.
- The sample's README states that the converted file can be compiled with `hipcc` and run on AMD or NVIDIA GPUs.
- This is the HIP porting workflow for AMD GPUs; it has no counterpart page in the nvidia-cuda skill.
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Basic/hipify/main.cu> (MIT License)
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Basic/hipify/README.md> (MIT License)
- Source: <https://github.com/ROCm/HIPIFY/blob/therock-10.2/docs/reference/tables/CUDA_Runtime_API_functions_supported_by_HIP.md>
