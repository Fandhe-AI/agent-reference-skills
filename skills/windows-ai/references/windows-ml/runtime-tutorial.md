# Run a model with the Windows ML Runtime API

The standard Runtime API sequence: create runtime, load model, build a one-stage pipeline, bind an input tensor, run, and read the output under a lock.

## Signature / Usage

```cpp
// Copyright (C) Microsoft Corporation. All rights reserved.

#include <Windows.h>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
#include <winrt/base.h>

#include <WinMLRuntime.h>

#pragma comment(lib, "windowsapp.lib")

void RunModel(std::wstring const& modelPath)
{
    winrt::com_ptr<IWinMLRuntime> runtime;
    winrt::check_hresult(WinMLCreateRuntime(
        __uuidof(IWinMLRuntime),
        runtime.put_void()));

    winrt::com_ptr<IWinMLModel> model;
    winrt::check_hresult(runtime->LoadModelFromFile(
        modelPath.c_str(),
        nullptr,
        nullptr,
        model.put()));

    winrt::com_ptr<IWinMLExecutionTarget> target;
    winrt::check_hresult(runtime->CreateCpuExecutionTarget(target.put()));

    winrt::com_ptr<IWinMLPipelineBuilder> builder;
    winrt::check_hresult(runtime->CreatePipelineBuilder(builder.put()));

    winrt::com_ptr<IWinMLStage> stage;
    winrt::check_hresult(builder->AddModelStage(
        model.get(),
        target.get(),
        L"model",
        stage.put()));

    winrt::com_ptr<IWinMLPipeline> pipeline;
    winrt::check_hresult(builder->Build(pipeline.put()));

    winrt::com_ptr<IWinMLModelSchema> schema;
    winrt::check_hresult(model->QueryInterface(
        __uuidof(IWinMLModelSchema),
        schema.put_void()));

    WINML_TENSOR_SCHEMA_DESC inputSchema = {};
    winrt::check_hresult(schema->GetInputTensorDesc(0, &inputSchema));

    if (inputSchema.dataType != WINML_TENSOR_DATA_TYPE_FLOAT32 ||
        (inputSchema.dimensionCount > 0 &&
         inputSchema.dimensions == nullptr))
    {
        winrt::throw_hresult(E_INVALIDARG);
    }

    UINT64 elementCount = 1;
    for (UINT32 i = 0; i < inputSchema.dimensionCount; ++i)
    {
        const UINT64 dimension = inputSchema.dimensions[i];
        if (dimension == 0 ||
            dimension == UINT64_MAX ||
            elementCount > UINT64_MAX / dimension)
        {
            winrt::throw_hresult(E_INVALIDARG);
        }

        elementCount *= dimension;
    }

    if (elementCount > SIZE_MAX)
    {
        winrt::throw_hresult(E_BOUNDS);
    }

    std::vector<float> inputData(
        static_cast<size_t>(elementCount),
        0.5f);

    WINML_TENSOR_DESC inputDesc = {};
    inputDesc.dataType = inputSchema.dataType;
    inputDesc.dimensionCount = inputSchema.dimensionCount;
    inputDesc.dimensions = inputSchema.dimensions;

    winrt::com_ptr<IWinMLRawTensorFactory> tensorFactory;
    winrt::check_hresult(target->QueryInterface(
        __uuidof(IWinMLRawTensorFactory),
        tensorFactory.put_void()));

    winrt::com_ptr<IWinMLTensor> inputTensor;
    winrt::check_hresult(tensorFactory->CreateTensor(
        &inputDesc,
        inputData.data(),
        inputData.size() * sizeof(float),
        inputTensor.put()));

    winrt::check_hresult(stage->BindInput(0, inputTensor.get()));
    winrt::check_hresult(pipeline->Run());

    winrt::com_ptr<IWinMLTensor> outputTensor;
    winrt::check_hresult(stage->GetOutput(0, outputTensor.put()));

    winrt::com_ptr<IWinMLTensorDataLock> outputLock;
    winrt::check_hresult(outputTensor->Lock(
        WINML_TENSOR_LOCK_MODE_READ,
        WINML_TENSOR_LOCK_FLAG_NONE,
        outputLock.put()));

    BYTE* outputBytes = nullptr;
    UINT64 outputSizeInBytes = 0;
    winrt::check_hresult(outputLock->GetData(
        &outputBytes,
        &outputSizeInBytes));

    (void)outputBytes;
    std::wcout << L"Output bytes: " << outputSizeInBytes << L'\n';
}
```

Build and run:

```powershell
.\x64\Release\RuntimeApp.exe C:\models\model.onnx
```

## Notes

- Experimental and **not supported** for production use.
- Official pages differ on the `LoadModelFromFile` arity: this tutorial and the get-started page pass 4 arguments (path, nullptr, nullptr, out model), while the concepts, speech-recognition and text-generation pages pass 3 (path, nullptr, out model). Check the header of the installed experimental package.
- Prerequisite: complete the project setup page (C++ shown here). You need an ONNX model whose input contract you understand.
- The model can be anywhere the app can read; pass an absolute or relative path to `LoadModelFromFile`.
- The helper assumes one fixed-shape `FLOAT32` input (not a product limitation). For free dimensions, bind concrete tensor dimensions per run; for other data types, create matching input storage. The helper rejects dimension 0, `UINT64_MAX`, and overflow, and throws `E_INVALIDARG` / `E_BOUNDS`.
- Pass the same execution target to both `AddModelStage` and the tensor factory to keep model preparation and tensor placement on one target.
- `Lock` establishes a CPU-access window; the pointer from `GetData` stays valid only while `outputLock` is alive.
- Interpret the output tensor per the model's output schema; labels, sampling, and preprocessing belong in the app.
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/runtime/tutorial (retrieved 2026-12-10; page updated 2026-11-18)

## Related

- [Set up a project for the Windows ML Runtime API](./runtime-get-started.md)
- [Windows ML Runtime API concepts](./runtime-concepts.md)
- [Windows ML Runtime API overview](./runtime-overview.md)
