---
source: https://docs.grok.com/build/agents-window/bugbot
---

# Bugbot repository config file

Configure Bugbot per repository with `.cursor/config/bugbot.yaml` and trigger a review through the API.

## Signature / Usage

```yaml
# .cursor/config/bugbot.yaml
version: 1

triggers:
  drafts: false
  frequency: everyPush # everyPush | oncePerPr

review:
  effort: default # low | default | high | smart
  smartPrompt: ""
  incremental: true

prSummary:
  mode: comment # disabled | description | comment
  riskScore: true

autofix:
  mode: disabled # disabled | newBranch | existingBranch
```

Queue a review (Enterprise, `admin:*` scope):

```bash
curl --request POST \
  --url https://api.cursor.com/bugbot/review \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "prUrl": "https://github.com/your-org/your-repo/pull/42",
    "dryRun": true
  }'
```

## Notes

- All fields are optional; missing or invalid fields fall back to the next setting. Files larger than 64 KB are ignored.
- Bugbot reads the file from the PR's base branch, so a PR cannot change how Bugbot reviews itself.
- Precedence: the PR author's personal overrides, then `.cursor/config/bugbot.yaml`, then team and organization dashboard settings. `autofix.mode` can lower but not raise the dashboard mode.
- `dryRun: true` runs the analysis without posting to the SCM, still persists findings, and is billed like a normal review. The trigger endpoint is limited to 30 requests per minute per team (dry runs 10).
- Bugbot is a Grok Build code-review product, separate from Claude Code review and OpenAI Codex review.
- Source: https://docs.grok.com/build/agents-window/bugbot (retrieved 2026-12-07)

## Related

- [Bugbot rules files](./bugbot-rules-files.md)
- [bugbot-configuration reference](../references/code-review/bugbot-configuration.md)
- [bugbot-api reference](../references/code-review/bugbot-api.md)
