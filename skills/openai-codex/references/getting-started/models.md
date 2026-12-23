# Models

Meet the AI models that power ChatGPT Work and Codex, and how to choose between them across the desktop app, ChatGPT Work on the web, Codex CLI, and the IDE extension.

## Signature / Usage

```bash
# Choose a model / reasoning effort for a CLI run
codex --model gpt-6.2-sol
codex exec -m gpt-6.2-sol "Review the current changes"
```

GPT-6.1 Terra requires Codex CLI 0.159.0 or later. To use it, run `codex -m gpt-6.1-terra`.

In an interactive CLI session, use `/model` to switch models or adjust reasoning effort. If GPT-6.3 Astra appears in the list, you can start a session with `codex -m gpt-6.3-astra`. In the desktop app, ChatGPT Work on the web, and the IDE extension, use the model and reasoning control beneath the composer.

To set a default model for the desktop app, CLI, and IDE extension (they share one `config.toml`):

```toml
model = "gpt-6.2-sol"
```

When sharing the configuration with the IDE extension, pick a model available in every client you use, such as `gpt-6.1-sol`.

## Options / Props

Recommended models. Capability and Speed are out of 5 (the number of icons on the official model cards).

| Name | Capability | Speed | Desktop app | Web | CLI | IDE extension | Credits | API |
|------|-----------|-------|-------------|-----|-----|----------------|---------|-----|
| `gpt-6.3-astra` (demanding work across code, apps, or research) | — | — | Yes | Yes (ChatGPT; web, mobile, desktop) | Yes | — | — | — |
| `gpt-6.2-astra` (an earlier Astra model for complex coding and research tasks) | — | — | Yes (Work and Codex) | Yes (ChatGPT Work; web, mobile, desktop) | Yes | — | — | — |
| `gpt-6.2-sol` (everyday coding, writing, and work across several sources; fewer credits per token than Astra at Standard speed) | — | — | Yes (Work and Codex) | Yes (ChatGPT Work; web, mobile, desktop) | Yes | — | — | — |
| `gpt-6-astra` (most capable model for complex work across code, apps, and research) | 5 | 2 | Yes | Yes | Yes | Yes | Yes | Yes |
| `gpt-6.1-sol` (near-Astra performance at a lower cost; repeated, long-running work) | 5 | 3 | Yes (Work and Codex) | Yes (ChatGPT Work) | Yes | Yes | Yes | Yes |
| `gpt-6.1-terra` (fast, efficient; clear writing, visual understanding, and computer use) | 5 | 4 | Yes (Work and Codex) | Yes (ChatGPT Work) | Yes | No | Yes | Yes |
| `gpt-6-luna` (most efficient; focused, high-volume tasks) | 3 | 4 | Yes (Work and Codex) | Yes (ChatGPT Work) | Yes | Yes | Yes | Yes |

Retired / deprecated models:

| Name | Status | Replacement |
|------|--------|-------------|
| `gpt-5.6-sol` | Removed from the Codex model picker for most users on 2026-12-02; Codex switches models automatically the next time you send a message in an affected thread starting 2026-12-23 | `gpt-6.2-sol` |
| `gpt-5.6-terra` | Same schedule as `gpt-5.6-sol` | `gpt-6.1-terra` |
| `gpt-5.5` | Retires from Codex with ChatGPT sign-in on 2026-10-14, noon PDT (19:00 UTC) | Paid plans: `gpt-6.1-sol`; Free and Go: `gpt-6-luna` |
| `gpt-5.4` | Retired 2026-08-31 | `gpt-6-sol` |
| `gpt-5.4-mini` | Retired 2026-08-31 | `gpt-6-luna` |
| `gpt-5.3-codex-spark` | Retired 2026-09-14 | An available model |
| `gpt-5.2`, `gpt-5.3-codex` | Already deprecated (ChatGPT sign-in) | An available model |

## Notes

- Recommended: GPT-6.3 Astra (if it appears in your model picker) for demanding work across code, apps, or research; GPT-6.2 Sol for everyday coding, writing, and work across several sources (it costs fewer credits per token than GPT-6.2 Astra at Standard speed). The official page now lists GPT-6.2 Astra among its additional models rather than its recommended ones (this table keeps it for reference). The older entries follow: Astra suits the most demanding workflows; GPT-6.1 Sol offers near-Astra performance at a lower cost; GPT-6.1 Terra is a fast, efficient choice for writing, visual understanding, and computer use; Luna suits focused, repeatable tasks.
- Recommendations apply to ChatGPT Work and Codex. For Chat, see "models in ChatGPT" in the OpenAI Help Center.
- `gpt-6-sol` has no model card on the page; it appears only as the replacement for `gpt-5.4`.
- GPT-6.1 Terra: the card lists the desktop app (Work and Codex), ChatGPT Work on the web, Codex CLI, credits, and API access; it does not list the IDE extension. Requires Codex CLI 0.159.0 or later.
- In the desktop app and ChatGPT Work on the web, start with the default Power setting; move toward **Smarter** for deeper reasoning or **Faster** for faster, lower-cost work. Open **Advanced** to choose a specific model, reasoning effort, or speed (e.g. to try GPT-6.1 Terra, choose it from the model list).
- The six Power presets shown: Luna High, GPT-6 Sol Light, GPT-6 Sol Medium, Astra Light, Astra Medium, Astra Extra High (some paid plans omit Astra Extra High). Available options and defaults vary by plan, client, workspace settings, and rollout.
- GPT-6.1 Sol uses a default context window of 500,000 tokens in Codex and ChatGPT Work.
- Default context window in Codex: 272,000 tokens (GPT-6.3 Astra, GPT-6.2 Astra), 500,000 tokens (GPT-6.2 Sol). To raise it for GPT-6.3 Astra or GPT-6.2 Sol, set `model_context_window` in `config.toml` (up to 872,000 tokens for either). The 2026-12-23 page no longer carries the earlier statement that both GPT-6.2 models support up to 1 million tokens, and states no raised limit for GPT-6.2 Astra.
- GPT-6.3 Astra (2026-12-11): understands audio and video directly; [Persistent mode](../extend/long-running-work.md) lets it keep working on one request. It became the default in the bundled model catalog in CLI 0.177.3, and from CLI 0.178.0 new chats default to it for eligible consumer and business accounts with no model configured (**Try in this thread** switches without changing the saved default). It is also available on Amazon Bedrock and Google Vertex AI (Persistent reasoning options hidden there; Fast mode hidden on Vertex AI). Sources: https://learn.chatgpt.com/docs/whats-new/gpt-63-astra, https://github.com/openai/codex/releases/tag/rust-v0.177.3, https://github.com/openai/codex/releases/tag/rust-v0.178.0
- GPT-6.2: in ChatGPT Work, new chats default to Sol at **Light** reasoning effort on supported consumer plans and **Medium** in Enterprise workspaces with the model enabled; Enterprise and Edu admins must first enable the models in workspace settings. The `gpt-6.3-astra` row (card retrieved 2026-12-23; it lists ChatGPT on web, mobile, and desktop, Codex app and CLI, and the default context) and the `gpt-6.2-*` rows (cards retrieved 2026-12-10) are marked `—` where the cards give no Capability, Speed, IDE extension, Credits, or API value.
- The 2026-12-10 retrieval lists the IDE extension only on the older `gpt-6-astra`, `gpt-6.1-sol`, and `gpt-6-luna` cards; whether the GPT-6.2 models are available in the IDE extension is not stated on the page (official source unconfirmed).
- GPT-5.6 retirement exceptions (Daybreak Blue and workspaces with UAE inference residency) are listed in the Model Release Notes: https://help.openai.com/en/articles/9624314-model-release-notes
- GPT-5.5 retirement: the OpenAI API and Codex sessions authenticated with an API key aren't affected. Replace `gpt-5.5` in workspace defaults, saved model settings, managed configurations, custom agents, scheduled tasks, and scripts that select a model.
- `gpt-5.4` / `gpt-5.4-mini`: in Enterprise and Edu, an administrator must enable Luna first. The OpenAI API and Codex authenticated with your own API key aren't affected.
- Custom model provider or gateway: use a compatible Responses API endpoint. Current Codex releases don't support `wire_api = "chat"` or a Chat Completions-only endpoint.
- With API-key authentication, model availability follows your API organization and project; GPT-5.5 remains available through the OpenAI API and in API-key Codex sessions.
- Source: https://learn.chatgpt.com/docs/whats-new/gpt-62-astra-sol (GPT-6.2 launch, 2026-11-17, retrieved 2026-12-10).
- Source: https://learn.chatgpt.com/docs/models (retrieved 2026-12-23).

### Reasoning effort

- For GPT-6.2 Astra or GPT-6.2 Sol, start with the effort your client selects and adjust it based on the task. Start with **High** for Luna. For GPT-6 Astra, start with **Light** (`low` in configuration).
- **Light** (desktop app, ChatGPT Work on the web, IDE extension) or **Low** (CLI) suits quick, well-scoped tasks. **Medium** balances speed and depth. **High** and **Extra High** suit difficult work with multiple steps, sources, or tradeoffs.
- Reasoning efforts don't map exactly between model generations.
- **Max** gives the selected model more time to reason about a single task. **Ultra** uses subagents to handle separate parts of a complex task in parallel. Most tasks do not need Max or Ultra.
- GPT-6 Luna supports reasoning efforts up to **Max**, but not **Ultra**.
- In the CLI, use `/model`, choose a model, then select **More reasoning…** to see its supported Max or Ultra options.
- If a model supports Ultra but it doesn't appear in the desktop app's model slider, go to **Settings** > **Configuration**, then turn on **Ultra in model picker slider**.

## Related

- [cli.md](./cli.md)
- [ide.md](./ide.md)
- [cloud.md](./cloud.md)
- [best-practices.md](./best-practices.md)
