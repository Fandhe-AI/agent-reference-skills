# HIPRTC Runtime Compilation

Compile a kernel from source text at runtime with `hiprtcCreateProgram`/`hiprtcCompileProgram`, targeting the current device's architecture, then load the resulting code into a module and launch it.

The kernel source, stored as a string:

```cpp
// SAXPY kernel stored as a string
static constexpr auto saxpy_kernel{
    // MSVC 19.16 does not properly handle R-strings in its preprocessor when
    // they are on a separate line,
    // if the /E flag is passed (as NVCC does).
    "#include \"test_header.h\"\n"
    "#include \"test_header1.h\"\n"
    // MSVC 19.16 does not properly preprocess extern "C" when it's not on the
    // same line as the
    // function declaration if the /E flag is passed (as NVCC does).
    R"(
extern "C" __global__ void saxpy_kernel(const real a, const realptr d_x, realptr d_y, const unsigned int size)
{
    const unsigned int global_idx = blockIdx.x * blockDim.x + threadIdx.x;
    if(global_idx < size)
    {
        d_y[global_idx] = a * d_x[global_idx] + d_y[global_idx];
    }
}
)"};
```

Creating and compiling the program, then fetching the code object:

```cpp
  // Create program.
  hiprtcCreateProgram(&prog, saxpy_kernel, "saxpy_kernel.cu",
                      header_sources.size(), header_sources.data(),
                      header_names.data());

  // Get device properties from the first device available.
  hipDeviceProp_t props;
  constexpr unsigned int device_id = 0;
  HIP_CHECK(hipGetDeviceProperties(&props, device_id));

  std::vector<const char *> options;

  // Obtain architecture's name from device properties and initialize array of
  // compile options. When in CUDA we omit this option.
#ifdef __HIP_PLATFORM_AMD__
  std::string arch_option;
  if (props.gcnArchName[0]) {
    arch_option = std::string("--gpu-architecture=") + props.gcnArchName;
    options.push_back(arch_option.c_str());
  }
#endif

  // Compile program in runtime. Parameters are the program, number of options
  // and array with options.
  const hiprtcResult compile_result{
      hiprtcCompileProgram(prog, options.size(), options.data())};

  // Get the size of the log (possibly) generated during the compilation.
  size_t log_size;
  hiprtcGetProgramLogSize(prog, &log_size);

  // If the compilation generated a log, print it.
  if (log_size) {
    std::string log(log_size, '\0');
    hiprtcGetProgramLog(prog, &log[0]);
    std::cout << log << std::endl;
  }

  // If the compilation failed, say so and exit.
  if (compile_result != HIPRTC_SUCCESS) {
    std::cout << "Error: compilation failed." << std::endl;
    return EXIT_FAILURE;
  }

  // Get the size (in number of characters) of the binary compiled from the
  // program.
  size_t code_size;
  hiprtcGetCodeSize(prog, &code_size);

  // Store compiled binary as a vector of characters.
  std::vector<char> code(code_size);
  hiprtcGetCode(prog, code.data());

  // Destroy program object.
  hiprtcDestroyProgram(&prog);
```

Loading the module, packing the kernel arguments, and launching:

```cpp
  // Load the HIP module corresponding to the compiled binary into the current
  // context.
  hipModule_t module;
  HIP_CHECK(hipModuleLoadData(&module, code.data()));

  // Extract SAXPY kernel from module into a function object.
  hipFunction_t kernel;
  HIP_CHECK(hipModuleGetFunction(&kernel, module, "saxpy_kernel"));

  // Create and fill array with kernel arguments.
  size_t offset = 0;
  char args[256] = {};

  *(reinterpret_cast<float *>(&args[offset])) = a;
  offset += sizeof(a);
  offset += 4; // aligning fix for CUDA executions
  *(reinterpret_cast<float **>(&args[offset])) = d_x;
  offset += sizeof(d_x);
  *(reinterpret_cast<float **>(&args[offset])) = d_y;
  offset += sizeof(d_y);
  *(reinterpret_cast<unsigned int *>(&args[offset])) = size;
  offset += sizeof(size);

  // Create array with kernel arguments and its size.
  void *config[] = {HIP_LAUNCH_PARAM_BUFFER_POINTER, args,
                    HIP_LAUNCH_PARAM_BUFFER_SIZE, &offset,
                    HIP_LAUNCH_PARAM_END};

  std::cout << "Calculating y[i] = a * x[i] + y[i] over " << size
            << " elements." << std::endl;

  // Launch the kernel on the NULL stream and with the above configuration.
  HIP_CHECK(hipModuleLaunchKernel(kernel, grid_size, 1, 1, block_size, 1, 1, 0,
                                  nullptr, nullptr, (void **)&config));

  // Check if the kernel launch was successful.
  HIP_CHECK(hipGetLastError())

  // Copy results from device to host.
  HIP_CHECK(hipMemcpy(y.data(), d_y, size_bytes, hipMemcpyDeviceToHost));
```

Unloading the module after the device memory is freed:

```cpp
  // Unload module.
  HIP_CHECK(hipModuleUnload(module));
```

## Notes

- The excerpts are verbatim. The full file also defines `test_header.h` / `test_header1.h` as strings (the `real` and `realptr` types), the problem size, and the `d_x` / `d_y` buffers; `HIP_CHECK` comes from the repository's `Common/` directory. The excerpts do not compile on their own.
- `extern "C"` keeps the kernel name unmangled, so `hipModuleGetFunction` can find it as `saxpy_kernel`.
- `--gpu-architecture` is equivalent to `--offload-arch`. It is compulsory only when compiling on a system without AMD GPUs supported by the HIP runtime; otherwise HIPRTC uses the architecture of the current device.
- The arguments are packed by hand: `offset += 4` pads the 4-byte float so that the following pointer is 8-byte aligned.
- The sample returns without calling `hiprtcDestroyProgram` when compilation fails.
- This is the HIP API (`hiprtcCreateProgram`, `hipModuleLoadData`) for AMD GPUs, not the CUDA API of the same shape; the CUDA equivalent (`nvrtcCreateProgram`) has no dedicated samples page in the nvidia-cuda skill.
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Basic/runtime_compilation/main.hip> (MIT License)
- Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/how-to/hip_rtc.rst>
