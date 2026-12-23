# First Windows AI API Call

Check model readiness with `GetReadyState`, install it with `EnsureReadyAsync`, then create a `LanguageModel` and generate a response.

```csharp
using Microsoft.Windows.AI;
using Microsoft.Windows.AI.Text;

public sealed partial class MainWindow : Window
{
    public MainWindow()
    {
        this.InitializeComponent();
        InitAI();
    }

    private async void InitAI()
    {
        OutputText.Text = "Loading..";

        try
        {
            var readyState = LanguageModel.GetReadyState();
            if (readyState == AIFeatureReadyState.NotReady)
            {
                var ensureResult = await LanguageModel.EnsureReadyAsync();
                if (ensureResult.Status != AIFeatureReadyResultState.Success)
                {
                    throw ensureResult.ExtendedError;
                }

                readyState = LanguageModel.GetReadyState();
            }

            if (readyState != AIFeatureReadyState.Ready)
            {
                throw new Exception($"LanguageModel is unavailable: {readyState}");
            }

            using LanguageModel languageModel = 
               await LanguageModel.CreateAsync();

            string prompt = "Provide the molecular formula of glucose.";
            var result = await languageModel.GenerateResponseAsync(prompt);
            OutputText.Text = result.Text;
        }
        catch (Exception ex)
        {
            OutputText.Text = $"AI unavailable: {ex.Message}";
        }
    }
}
```

## Notes

- Deviation from the get-started page: the official snippet throws inside `async void`, which becomes an unhandled UI-thread exception; this sample wraps the body in `try`/`catch` and shows the failure in `OutputText` instead.
- Limited Access Feature: for token-free `LanguageModel` (Phi Silica) access use Windows App SDK 2.6.4 or later, which needs no LAF token and no unlock. For earlier Windows App SDK versions it is a Limited Access Feature and the get-started snippet omits the unlock; before `GetReadyState`, call `LimitedAccessFeatures.TryUnlockFeature("com.microsoft.windows.ai.languagemodel", token, attestation)` and proceed only when the status is `Available` or `AvailableWithoutToken` (see the Phi Silica WinUI tutorial in references). Aion Instruct, which replaces Phi Silica, needs no LAF token. Source: https://learn.microsoft.com/en-us/windows/ai/apis/phi-silica
- Prerequisite in `Package.appxmanifest`: declare `xmlns:systemai="http://schemas.microsoft.com/appx/manifest/systemai/windows10"` as an attribute of the `<Package>` element and add only the prefix `systemai` to `IgnorableNamespaces` (for example `IgnorableNamespaces="uap rescap systemai"`). Add `<systemai:Capability Name="systemAIModels"/>` under `<Capabilities>`. Set `TargetDeviceFamily` to `MinVersion="10.0.26100.0"` or later and `MaxVersionTested="10.0.26226.0"` or later; with a `MinVersion` lower than 10.0.26100.0, `systemai:Capability` is ignored and `GetReadyState()` fails with "Not declared by app". Also set `AppxOSMinVersionReplaceManifestVersion` and `AppxOSMaxVersionTestedReplaceManifestVersion` to `false` so Visual Studio does not overwrite these values. For the full configuration see the get-started page (`ai-apis/get-started.md` in references).
- `GetReadyState` must be called before any call to the model. Do not call `EnsureReadyAsync` when the state is `NotSupportedOnCurrentSystem`; hide the feature or fall back instead.
- Use a Windows App SDK version meeting the get-started page requirement (stable 2.6.4 or later for token-free Phi Silica access, which isn't a minimum for every Windows AI API or channel; Phi Silica on GPU needs 2.2.2-experimental9 or later).
- The XAML side is `<TextBlock x:Name="OutputText" HorizontalAlignment="Center" VerticalAlignment="Center" />`. Windows AI APIs (Phi Silica, `Microsoft.Windows.AI.*`) are distinct from Foundry Local and Windows ML samples in this directory.
- Source: https://learn.microsoft.com/en-us/windows/ai/apis/get-started (retrieved 2026-12-23; page updated 2026-12-14)
