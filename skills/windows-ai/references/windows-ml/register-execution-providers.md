# Register Windows ML execution providers

After a Windows ML execution provider (EP) is installed on the device, it must be registered with ONNX Runtime before it can be used to create inference sessions.

## Signature / Usage

```csharp
// Check registered EP devices
IReadOnlyList<OrtEpDevice> ortEpDevices = OrtEnv.Instance().GetEpDevices();
foreach (var d in ortEpDevices)
    Console.WriteLine($"{d.EpName} (DeviceType: {d.HardwareDevice.Type})");

// Register all installed EPs
var catalog = ExecutionProviderCatalog.GetDefault();
await catalog.RegisterCertifiedAsync();

// Register a single already-installed provider
var result = await installedProvider.EnsureReadyAsync();
if (result.Status == ExecutionProviderReadyResultState.Success)
{
    bool registered = installedProvider.TryRegister();
}
```

## Options / Props

| API | Description |
|------|-------------|
| `OrtEnv.Instance().GetEpDevices()` / `Ort::Env::GetEpDevices()` / `ort.get_ep_devices()` | Lists currently registered ONNX Runtime EP devices (before any Windows ML EP is registered, only `CPUExecutionProvider` and `DmlExecutionProvider` appear) |
| `ExecutionProviderCatalog.FindAllProviders()` | Discovers compatible providers, including ones that aren't installed; a catalog entry doesn't mean ONNX Runtime can use the provider yet |
| `ExecutionProviderCatalog.RegisterCertifiedAsync()` | Registers compatible certified EPs already installed on the machine; unlike `EnsureAndRegisterCertifiedAsync()`, it doesn't download missing providers |
| `ExecutionProvider.TryRegister()` | Registers a single EP (must call `EnsureReadyAsync()` first) with ONNX Runtime |
| `RegisterExecutionProviderLibrary(name, path)` | Low-level ONNX Runtime API used by the C API path and by "bring your own EP" registration |

## Notes

- **List of devices can dynamically change**: EP devices can appear or disappear at runtime as Windows ML EPs auto-update or drivers update. Code enumerating `GetEpDevices()` must be resilient to this.
- After `EnsureAndRegisterCertifiedAsync()` for the same initialization, don't repeat registration; proceed to [selecting EPs for a session](./select-execution-providers.md).
- `GetEpDevices()` and `FindAllProviders()` are different lists. An entry returned by `GetEpDevices()` doesn't prove that a particular inference session uses it.
- The C API has no single `RegisterCertifiedAsync()` call; enumerate providers, skip uncertified or `NotPresent` providers, and register the rest with `Ort::Env::RegisterExecutionProviderLibrary()`. Check `NotPresent` before calling `WinMLEpEnsureReady` so the register-only path doesn't download missing providers.
- Don't use `RegisterCertifiedAsync()` to initialize Python's ONNX Runtime environment (it doesn't register EPs with it); register EPs individually with `ort.register_execution_provider_library()`.
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/register-execution-providers (retrieved 2026-12-23; page updated 2026-12-14)

## Related

- [Install execution providers](./install-execution-providers.md)
- [Select execution providers (device policy)](./select-execution-providers.md)
- [ONNX Runtime inference APIs](./onnx-runtime-inference.md)
