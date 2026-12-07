---
source: https://docs.grok.com/build/agents-window/guides/csharp
---

# C\#

Configuring Grok Build for C# development: .NET SDK, ReSharper or DotRush, running and debugging, and framework support.

## Signature / Usage

Check the .NET SDK installation:

```bash
dotnet --version
```

If Grok Build does not detect the .NET SDK, configure it in settings.json and restart:

```json
{
  "omnisharp.dotNetCliPaths": ["/path/to/.dotnet"],
  "dotnet.dotnetPath": "/path/to/.dotnet/dotnet"
}
```

Custom debug configuration in `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": ".NET Core Launch (web)",
      "type": "coreclr",
      "request": "launch",
      "preLaunchTask": "build",
      "program": "${workspaceFolder}/bin/Debug/net8.0/MyApp.dll",
      "args": [],
      "cwd": "${workspaceFolder}",
      "stopAtEntry": false,
      "env": {
        "ASPNETCORE_ENVIRONMENT": "Development"
      }
    }
  ]
}
```

## Notes

- Grok Build does not ship a C# compiler; install the .NET SDK (Windows: dotnet.microsoft.com installer; macOS: `brew install dotnet` or installer; Linux: package manager).
- Pick one language extension, either ReSharper or DotRush, then add the .NET Install Tool. Microsoft's official C# extension and C# Dev Kit are licensed for use only in VS Code, so they do not run in Grok Build.
- ReSharper: Solution Explorer, code analysis (C#, Razor, Blazor, XAML), unit testing (NUnit, xUnit.net, MSTest), refactorings; free for non-commercial use, 30-day commercial trial.
- DotRush: free, community, MIT; Roslyn IntelliSense, .NET Core debugger, unit testing; no Razor, XAML, or Blazor support.
- Run and debug: click Run above Main, or `dotnet run`; select ".NET Core Launch" in Run and Debug; `dotnet test`, `dotnet build`; Hot Reload via `dotnet watch`.
- Framework support listed: ASP.NET Core, Blazor, .NET MAUI, Entity Framework Core.
- Prefer JetBrains Rider: use ACP to connect the Grok Build agent to the editor (see the JetBrains integration page).
- The source describes a National Australia Bank migration of BizCalc (Silverlight/.NET to Java microservices with a React front end): pre-development scoped at two months finished in a week; full migration expected in two months instead of six.
- Extension links in the source use `cursor:extension/...` URIs verbatim.
- Distinct from Claude Code, OpenAI Codex, and OpenCode; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/guides/csharp (retrieved 2026-12-07)

## Related

- [JetBrains integration](../integrations/jetbrains.md)
- [Modernizing legacy code](./code-modernization.md)
