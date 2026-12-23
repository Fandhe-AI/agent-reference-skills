<!-- source: https://platform.claude.com/docs/en/about-claude/model-deprecations / last verified: 2026-12-23 -->

# Model deprecations

Which Claude models are active, deprecated, or retired, with retirement dates and recommended replacements for models and API parameters.

## Signature / Usage

Anthropic uses the following lifecycle terms:

- **Active:** fully supported and recommended for use.
- **Legacy:** no longer receives updates and may be deprecated in the future.
- **Deprecated:** still functional but no longer recommended; Anthropic provides a recommended replacement and a retirement date.
- **Retired:** no longer available; requests fail.

Dates on this page apply to Anthropic-operated platforms (Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed), Microsoft Foundry). Partner-operated platforms (Amazon Bedrock, Google Cloud) set their own retirement schedules and can differ. Anthropic notifies customers with active deployments at least 60 days before retirement for publicly released models.

### Model status

| API model name | Current state | Deprecated | Tentative retirement date |
| --- | --- | --- | --- |
| claude-fable-5-2 | Active | N/A | Not sooner than November 9, 2027 |
| claude-mythos-5-2 | Active | N/A | Not sooner than November 9, 2027 |
| claude-fable-5-1 | Active | N/A | Not sooner than September 1, 2027 |
| claude-mythos-5-1 | Active | N/A | Not sooner than September 1, 2027 |
| claude-fable-5 | Active | N/A | Not sooner than June 9, 2027 |
| claude-mythos-5 | Active | N/A | Not sooner than June 9, 2027 |
| claude-mythos-preview | Deprecated | June 9, 2026 | To be announced |
| claude-opus-5-6 | Active | N/A | Not sooner than December 21, 2027 |
| claude-opus-5-5 | Active | N/A | Not sooner than September 22, 2027 |
| claude-opus-5 | Active | N/A | Not sooner than July 24, 2027 |
| claude-opus-4-8 | Active | N/A | Not sooner than May 28, 2027 |
| claude-opus-4-7 | Active | N/A | Not sooner than April 16, 2027 |
| claude-opus-4-6 | Active | N/A | Not sooner than February 5, 2027 |
| claude-opus-4-5-20251101 | Deprecated | November 23, 2026 | January 22, 2027 |
| claude-opus-4-1-20250805 | Retired | June 5, 2026 | August 5, 2026 |
| claude-opus-4-20250514 | Retired | April 14, 2026 | June 15, 2026 |
| claude-sonnet-5-6 | Active | N/A | Not sooner than December 21, 2027 |
| claude-sonnet-5-5 | Active | N/A | Not sooner than September 28, 2027 |
| claude-sonnet-5 | Active | N/A | Not sooner than June 30, 2027 |
| claude-sonnet-4-6 | Active | N/A | Not sooner than February 17, 2027 |
| claude-sonnet-4-5-20250929 | Retired | September 30, 2026 | November 30, 2026 |
| claude-sonnet-4-20250514 | Retired | April 14, 2026 | June 15, 2026 |
| claude-3-7-sonnet-20250219 | Retired | October 28, 2025 | February 19, 2026 |
| claude-haiku-5-5 | Active | N/A | Not sooner than October 7, 2027 |
| claude-haiku-4-5-20251001 | Active | N/A | Not sooner than October 15, 2026 |
| claude-3-5-haiku-20241022 | Retired | December 19, 2025 | February 19, 2026 |
| claude-3-haiku-20240307 | Retired | February 19, 2026 | April 20, 2026 |

Claude Mythos Preview (`claude-mythos-preview`) is deprecated (June 9, 2026; retirement date to be announced); migrate to Claude Mythos 5 (`claude-mythos-5`) or its successor Claude Mythos 5.1 (`claude-mythos-5-1`).

The model cards list Claude Fable 5, Claude Opus 5, and Claude Sonnet 5 with the status "Active (legacy)": they remain Active in the table above while being superseded by newer models.

Example of switching off a deprecated model ID (see the history table below):

Adapted (not in the official docs): illustrative model ID swap based on the history table.

```python
# claude-sonnet-4-5-20250929 was retired on November 30, 2026
model = "claude-sonnet-5-6"
```

### Deprecation history (most recent first)

| Announced | Retirement date | Deprecated model | Recommended replacement |
| --- | --- | --- | --- |
| 2026-11-23 | January 22, 2027 | `claude-opus-4-5-20251101` (also the undated `claude-opus-4-5`) | `claude-opus-5-6` or `claude-opus-5-5` |
| 2026-09-30 | November 30, 2026 | `claude-sonnet-4-5-20250929` | `claude-sonnet-5-6` |
| 2026-06-05 | August 5, 2026 | `claude-opus-4-1-20250805` | `claude-opus-4-8` |
| 2026-04-14 | June 15, 2026 | `claude-sonnet-4-20250514` | `claude-sonnet-5-5` |
| 2026-04-14 | June 15, 2026 | `claude-opus-4-20250514` | `claude-opus-4-8` |
| 2026-02-19 | April 20, 2026 | `claude-3-haiku-20240307` | `claude-haiku-4-5-20251001` |
| 2025-12-19 | February 19, 2026 | `claude-3-5-haiku-20241022` | `claude-haiku-4-5-20251001` |
| 2025-10-28 | February 19, 2026 | `claude-3-7-sonnet-20250219` | `claude-sonnet-5-5` |
| 2025-08-13 | October 28, 2025 | `claude-3-5-sonnet-20240620` | `claude-sonnet-5-5` |
| 2025-08-13 | October 28, 2025 | `claude-3-5-sonnet-20241022` | `claude-sonnet-5-5` |
| 2025-06-30 | January 5, 2026 | `claude-3-opus-20240229` | `claude-opus-4-8` |
| 2025-01-21 | July 21, 2025 | `claude-2.0` | `claude-opus-4-8` |
| 2025-01-21 | July 21, 2025 | `claude-2.1` | `claude-opus-4-8` |
| 2025-01-21 | July 21, 2025 | `claude-3-sonnet-20240229` | `claude-sonnet-5-5` |
| 2024-09-04 | November 6, 2024 | `claude-1.0` / `claude-1.1` / `claude-1.2` / `claude-1.3` | `claude-haiku-4-5-20251001` |
| 2024-09-04 | November 6, 2024 | `claude-instant-1.0` / `claude-instant-1.1` / `claude-instant-1.2` | `claude-haiku-4-5-20251001` |

### API parameter deprecations

| Parameter | Status | Behavior | Recommended replacement |
| --- | --- | --- | --- |
| `temperature`, `top_p`, `top_k` | Removed in API version `2026-10-21` | Returns a 400 error. Earlier API versions return it when set to a non-default value on Claude 4.7 and later models and Claude Mythos Preview. | Omit and use prompting to guide model behavior |

A new API version can remove a deprecated parameter for every model (see `https://platform.claude.com/docs/en/api/migration-2026-10-21#sampling-parameters`). Most SDKs keep deprecated parameters in their request types so existing code continues to type-check. The Python SDK (v1.0 and later) removes `temperature`, `top_p`, and `top_k`, so passing them raises a `TypeError`.

## Notes

- Claude Opus 4.5 (`claude-opus-4-5-20251101`, also the undated `claude-opus-4-5`) was announced as deprecated on 2026-11-23 with retirement on January 22, 2027 on the Claude API. Move to Claude Opus 5.6; if your organization can't meet that model's data retention requirement, move to Claude Opus 5.5 instead. See the Claude Opus 5.6 migration guide (`../models/migration-opus-5-6.md`).
- Claude Sonnet 4.5 (`claude-sonnet-4-5-20250929`, also the undated `claude-sonnet-4-5`) was retired on Anthropic-operated platforms on November 30, 2026; it remains available as a deprecated model on Amazon Bedrock (`bedrock-runtime`). On the Claude API a retired model returns 404 `not_found_error`.
- Source: https://platform.claude.com/docs/en/about-claude/model-deprecations (retrieved 2026-12-23).
- The `python` example above is not from the official page.
- Auditing usage: Claude Console Usage page > Export > review the CSV, broken down by API key and model, to find deprecated-model usage.
- Anthropic deprecates/retires models to ensure capacity for new releases, which has downsides (forced migration, lost access for comparative research, model-welfare risk); Anthropic has committed to long-term preservation of model weights (see "Commitments on Model Deprecation and Preservation").
- Deprecated models are likely less reliable than active models; move workloads to active models for the highest level of support.

## Related

- [Models overview](../models/overview.md)
- [Migration guide](../models/migration-guide.md)
- [Pricing](./pricing.md)
