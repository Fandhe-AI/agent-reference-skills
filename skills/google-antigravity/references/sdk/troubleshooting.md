---
source: https://antigravity.google/docs/sdk/observability
---

# Troubleshooting

Common SDK startup and configuration failures and their fixes.

## Signature / Usage

```python
LocalAgentConfig(env={"ANTIGRAVITY_HARNESS_PATH": "/abs/path/to/localharness"})
```

```python
os.path.abspath(os.path.expanduser("~/my-agent-data"))
```

```python
os.path.expanduser("~/.litert-lm/models/gemma4-26b/model.litertlm")
```

## Options / Props

| Symptom | Cause and fix |
| --- | --- |
| Missing runtime binary after cloning from GitHub | Cloning `antigravity-sdk-python` does not include the compiled `localharness` binary. Install a platform wheel from PyPI with `pip install google-antigravity` in your virtual environment. For custom deployments that stage the binary separately, set `ANTIGRAVITY_HARNESS_PATH` (in the environment or in `LocalAgentConfig(env={"ANTIGRAVITY_HARNESS_PATH": "/abs/path/to/localharness"})`). |
| `AntigravityValidationError: A Gemini API key is required` | Export `GEMINI_API_KEY` in `os.environ`, pass `LocalAgentConfig(api_key="...")`, enable Gemini Enterprise with `vertex=True`, or switch to `LiteRTAgentConfig` / `LocalOpenAIAgentConfig`. |
| Relative or `~` path rejected for `app_data_dir` | `app_data_dir` requires an already-expanded absolute path (`os.path.abspath(os.path.expanduser("~/my-agent-data"))`). Relative paths and raw `"~/..."` strings raise a validation error. |
| Unexpanded `~` in `LiteRTAgentConfig.model_path` | `model_path` is not tilde-expanded automatically. Wrap paths with `os.path.expanduser("~/.litert-lm/models/gemma4-26b/model.litertlm")`. (By contrast, `workspaces` and `from_file()` do expand `~`.) |
| Missing GPU warning or slow inference on `LiteRTAgentConfig` | The SDK checks for Metal (Apple Silicon) or CUDA (Linux/Windows) when `backend="gpu"`. If no supported GPU is detected and you intentionally want CPU fallback, set `backend=LiteRTBackend.CPU` (or `backend="cpu"`) or export `ANTIGRAVITY_ALLOW_CPU=1` to silence the warning. |
| Invalid `conversation_id` | Custom values must be at least 32 characters and match `^[a-zA-Z0-9-]+$` (letters, digits, and hyphens only; underscores raise a validation error). |
| `Write tools or MCP servers are enabled without a safety policy` | Avoid `policies=[]` unless you restrict `capabilities=CapabilitiesConfig(enabled_tools=BuiltinTools.read_only())` or attach a `PreToolCallDecideHook`. Use the default `confirm_run_command()` or an explicit policy list. |

## Notes

- Source: https://antigravity.google/docs/sdk/observability (retrieved 2026-12-07)

## Related

- [error-handling.md](./error-handling.md)
- [environment-variables.md](./environment-variables.md)
- [policy-defaults.md](./policy-defaults.md)
