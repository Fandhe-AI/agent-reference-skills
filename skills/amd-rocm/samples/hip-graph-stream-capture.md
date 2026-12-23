# HIP Graph Stream Capture

Record a sequence of asynchronous operations on a stream into a `hipGraph_t` with `hipStreamBeginCapture`/`hipStreamEndCapture`, then instantiate and replay it with `hipGraphLaunch`.

The complete sample:

Adapted (not in the official docs): `HIP_CHECK` exits on an error instead of continuing.

```cpp
#include <hip/hip_runtime.h>

#include <cstddef>
#include <cstdlib>
#include <iostream>
#include <vector>

#define HIP_CHECK(expression)                                                  \
  {                                                                            \
    const hipError_t status = expression;                                      \
    if (status != hipSuccess) {                                                \
      std::cerr << "HIP error " << status << ": " << hipGetErrorString(status) \
                << " at " << __FILE__ << ":" << __LINE__ << std::endl;         \
      std::exit(EXIT_FAILURE);                                                 \
    }                                                                          \
  }

__global__ void kernelA(double *arrayA, std::size_t size) {
  const std::size_t x = threadIdx.x + blockDim.x * blockIdx.x;
  if (x < size) {
    arrayA[x] *= 2.0;
  }
}

__global__ void kernelB(int *arrayB, std::size_t size) {
  const std::size_t x = threadIdx.x + blockDim.x * blockIdx.x;
  if (x < size) {
    arrayB[x] = 3;
  }
}

__global__ void kernelC(double *arrayA, const int *arrayB, std::size_t size) {
  const std::size_t x = threadIdx.x + blockDim.x * blockIdx.x;
  if (x < size) {
    arrayA[x] += arrayB[x];
  }
}

struct set_vector_args {
  std::vector<double> &h_array;
  double value;
};

void set_vector(void *args) {
  set_vector_args h_args{*(reinterpret_cast<set_vector_args *>(args))};

  std::vector<double> &vec{h_args.h_array};
  vec.assign(vec.size(), h_args.value);
}

int main() {
  constexpr int numOfBlocks = 1024;
  constexpr int threadsPerBlock = 1024;
  constexpr std::size_t arraySize = 1U << 20;

  // This example assumes that kernelA operates on data that needs to be
  // initialized on and copied from the host, while kernelB initializes the
  // array that is passed to it. Both arrays are then used as input to kernelC,
  // where arrayA is also used as
  //  output, that is copied back to the host, while arrayB is only read from
  //  and not modified.

  double *d_arrayA;
  int *d_arrayB;
  std::vector<double> h_array(arraySize);
  constexpr double initValue = 2.0;

  hipStream_t captureStream;
  HIP_CHECK(hipStreamCreate(&captureStream));

  // Start capturing the operations assigned to the stream
  HIP_CHECK(hipStreamBeginCapture(captureStream, hipStreamCaptureModeGlobal));

  // hipMallocAsync and hipMemcpyAsync are needed, to be able to assign it to a
  // stream
  HIP_CHECK(hipMallocAsync(reinterpret_cast<void **>(&d_arrayA),
                           arraySize * sizeof(double), captureStream));
  HIP_CHECK(hipMallocAsync(reinterpret_cast<void **>(&d_arrayB),
                           arraySize * sizeof(int), captureStream));

  // Assign host function to the stream
  // Needs a custom struct to pass the arguments
  set_vector_args args{h_array, initValue};
  HIP_CHECK(hipLaunchHostFunc(captureStream, set_vector, &args));

  HIP_CHECK(hipMemcpyAsync(d_arrayA, h_array.data(), arraySize * sizeof(double),
                           hipMemcpyHostToDevice, captureStream));

  kernelA<<<numOfBlocks, threadsPerBlock, 0, captureStream>>>(d_arrayA,
                                                              arraySize);
  kernelB<<<numOfBlocks, threadsPerBlock, 0, captureStream>>>(d_arrayB,
                                                              arraySize);
  kernelC<<<numOfBlocks, threadsPerBlock, 0, captureStream>>>(
      d_arrayA, d_arrayB, arraySize);

  HIP_CHECK(hipMemcpyAsync(h_array.data(), d_arrayA,
                           arraySize * sizeof(*d_arrayA), hipMemcpyDeviceToHost,
                           captureStream));

  HIP_CHECK(hipFreeAsync(d_arrayA, captureStream));
  HIP_CHECK(hipFreeAsync(d_arrayB, captureStream));

  // Stop capturing
  hipGraph_t graph;
  HIP_CHECK(hipStreamEndCapture(captureStream, &graph));

  // Create an executable graph from the captured graph
  hipGraphExec_t graphExec;
  HIP_CHECK(hipGraphInstantiate(&graphExec, graph, nullptr, nullptr, 0));

  // The graph template can be deleted after the instantiation if it's not
  // needed for later use
  HIP_CHECK(hipGraphDestroy(graph));

  // Actually launch the graph. The stream does not have
  // to be the same as the one used for capturing.
  HIP_CHECK(hipGraphLaunch(graphExec, captureStream));

  HIP_CHECK(hipStreamSynchronize(captureStream));

  // Verify results
  constexpr double expected = initValue * 2.0 + 3;
  bool passed = true;
  for (std::size_t i = 0; i < arraySize; ++i) {
    if (h_array[i] != expected) {
      passed = false;
      std::cerr << "Validation failed! Expected " << expected << " got "
                << h_array[0] << std::endl;
      break;
    }
  }

  if (passed) {
    std::cerr << "Validation passed." << std::endl;
  }

  // Free graph and stream resources after usage
  HIP_CHECK(hipGraphExecDestroy(graphExec));
  HIP_CHECK(hipStreamDestroy(captureStream));

  return EXIT_SUCCESS;
}
```

## Notes

- Operations assigned to the capturing stream are not executed during capture; they become nodes that run when the instantiated graph is launched.
- Synchronous calls that are implicitly assigned to the default stream, such as `hipMalloc`, `hipMemcpy`, and `hipFree`, are not permitted during capture and return an error. Use the asynchronous versions.
- Host code is executed immediately and not captured unless it is assigned to the stream with `hipLaunchHostFunc`.
- Launching a graph takes a single call, and most of the initialization is done beforehand, which reduces the overhead of launching the same work repeatedly.
- Adapted: the official macro prints the error and continues, so a failed call would leave later statements working on uninitialized pointers or handles. The added `std::exit(EXIT_FAILURE);` is the line that the official `HIP_CHECK` has in the multi-GPU sample <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Doc/Programming-Guide/Using-HIP-Runtime-API/Multi-Device-Management/p2p_memory_access/main.hip>.
- This is the HIP API for AMD GPUs, not the CUDA API of the same shape; the CUDA equivalent is covered by the separate nvidia-cuda skill's `cuda-graph-stream-capture.md`.
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Doc/Programming-Guide/Using-HIP-Runtime-API/HIP-Graphs/graph_capture/main.hip> (MIT License)
- Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/how-to/hip_runtime_api/hipgraph.rst>
