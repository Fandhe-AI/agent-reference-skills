---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access
---

# Control Model Access with Organization Policy

Model Garden's organization policy centrally controls which models users can access and which actions they can take. By default, anyone with permissions to use Gemini Enterprise Agent Platform can use Model Garden to discover, customize, and deploy Google and third-party models. A policy can be defined at the organization, folder, or project level and applies to all principals; it is not a per-user policy.

## Signature / Usage

### Model and action format

Specify models in a custom policy with this format:

```text
publishers/PUBLISHER/models/MODEL_NAME:ACTION
```

For example, a rule on predictions against the Gemini 3.5 Flash model is `publishers/google/models/gemini-3.5-flash:predict`. The constraint for model actions is `vertexai.allowedModels`; set it in the Google Cloud console or with the gcloud CLI.

The YAML examples below are alternatives: examples with the same `name` set the same policy, so applying one replaces the other; to allow both `web_search` and `structured_outputs`, list both values, plus already allowed values under the same `condition` only, in one `allowedValues`. Because the whole policy is replaced, first read it at the target's level (`gcloud org-policies describe CONSTRAINT` with one of `--organization=ORGANIZATION_ID`, `--folder=FOLDER_ID`, `--project=PROJECT_ID`, gcloud 593.0.0 help) and keep its existing rules (add to an existing unconditional `values` rule, not a second one; on a `deniedValues`-only rule, `allowedValues` may make it an allow list that implicitly denies others (Notes); review the access change before replacing `allowAll` / `denyAll`), any `condition` on them, and `inheritFromParent`, plus any `dryRunSpec` and the `spec.etag` (and any top-level `etag`) you read, in the file you apply (start from the fetched policy) with that level's `name` (`folders/FOLDER_ID/policies/CONSTRAINT` or `projects/PROJECT_ID/policies/CONSTRAINT`); if the update fails with `ABORTED`, re-read the policy and merge your change. Not in the official docs: in a new policy, `spec.inheritFromParent: true` merges parent rules, so a parent allow still applies; unset or `false` makes this level its own list (`PolicySpec`: "If it is false, then no rules are inherited, and this policy becomes the new root for evaluation."); check `--effective` (review only) at that level before applying (a parent deny may apply now and is dropped without `true`) and after (with `true`, parent rules also apply; an explicit deny beats an allow, Notes). If the fetched `spec.reset` is `true`, rules can't be added (Notes): review the effective policy, choose the rules and `inheritFromParent`, then drop `reset`.

### Deny a set of models and allow all other models

Adapted (not in the official docs): `rules` is a list (`- values:`), as in the Organization Policy v2 schema (Notes).

```yaml
name: organizations/ORGANIZATION_ID/policies/vertexai.allowedModels
spec:
  rules:
  - values:
      deniedValues:
      - publishers/meta/models/llama3:deploy
      - publishers/google/models/gemini-3.5-flash:tune
      - publishers/hf-google/models/gemma-2b:deploy
```

### Allow a set of models and deny all other models

Adapted (not in the official docs): `rules` is a list (`- values:`), as in the Organization Policy v2 schema (Notes).

```yaml
name: organizations/ORGANIZATION_ID/policies/vertexai.allowedModels
spec:
  rules:
  - values:
      allowedValues:
      - publishers/meta/models/llama3:deploy
      - publishers/google/models/gemini-3.5-flash:tune
      - publishers/hf-google/models/gemma-2b:deploy
```

### Enable `web_search` for partner models

These examples create a new policy; to change an existing one, merge into it as described above.

Adapted (not in the official docs): `rules` is a list (`- values:`), as in the Organization Policy v2 schema; keeps one feature on one model (Notes).

```yaml
name: organizations/ORGANIZATION_ID/policies/vertexai.allowedPartnerModelFeatures
spec:
  rules:
  - values:
      allowedValues:
      # Allow web_search for this specific model
      - publishers/anthropic/models/MODEL_NAME:web_search
```

### Enable `structured_outputs` for partner models

Adapted (not in the official docs): `rules` is a list (`- values:`), as in the Organization Policy v2 schema; keeps one feature on one model (Notes).

```yaml
name: organizations/ORGANIZATION_ID/policies/vertexai.allowedPartnerModelFeatures
spec:
  rules:
  - values:
      allowedValues:
      # Allow structured_outputs for this specific model
      - publishers/anthropic/models/MODEL_NAME:structured_outputs
```

## Options / Props

### Model actions (constraint `vertexai.allowedModels`)

| Action | Description |
|---|---|
| `predict` | Whether users can make online and batch predictions against a model with a managed API (model as a service). |
| `deploy` | For models without a managed API, whether users can deploy models on Google Cloud (for example one-click deployments in the console). |
| `tune` | Whether users can tune models. |

### Partner model features (constraint `vertexai.allowedPartnerModelFeatures`)

| Feature | Description |
|---|---|
| `web_search` | Whether users can use web search for partner models. For projects that belong to an organization, denied by default and must be explicitly allowed. |
| `structured_outputs` | Whether users can use structured outputs for partner models. For projects that belong to an organization, denied by default and must be explicitly allowed. |

### Allowed value scopes for partner model features

| Scope | Example |
|---|---|
| All features for all models of a publisher | `publishers/anthropic` |
| One feature for all models of a publisher | `publishers/anthropic:web_search` |
| One feature for all models of a publisher | `publishers/anthropic:structured_outputs` |
| All features for a specific model | `publishers/anthropic/models/MODEL_NAME` |
| One feature for a specific model | `publishers/anthropic/models/MODEL_NAME:web_search` |
| One feature for a specific model | `publishers/anthropic/models/MODEL_NAME:structured_outputs` |

## Notes

- Policy details: when you set a policy, you define one of the following actions: allow all models; deny all models; or set a custom policy rule to allow or deny a specific list of models. By default, if no policy is set or inherited, all models and actions are allowed. A custom deny policy explicitly denies a list of models and implicitly allows all other models; a custom allow policy explicitly allows a list of models and implicitly denies all other models.
- Evaluation: all policies that contribute to a resource are reviewed, applicable ones merged, and any explicit deny takes precedence over any explicit allow. A folder policy that denies a model beats a project policy that allows it, unless the project policy is set to override all parent policies.
- The policy applies only to models in Model Garden; it does not apply to models registered in Model Registry.
- An organization policy can't exceed 500 allowed and denied values.
- For a custom policy, each model must be specified individually; groups such as "all third-party models" or "predict for only Google models" cannot be expressed.
- The fully qualified ID `publishers/PUBLISHER/models/MODEL_NAME` is the model ID; find it on the model card.
- Some endpoints use a dedicated publisher model ID with no visible model card. For example, counting tokens for Anthropic Claude models: if you configure an allowlist with `vertexai.allowedModels`, add `publishers/anthropic/models/count-tokens:predict` to your allowed values in addition to the target Claude model.
- `vertexai.allowedPartnerModelFeatures` supports only `allowedValues`, `allowAll`, and `denyAll` (no `deniedValues`). Setting or updating an organization policy requires the Organization Policy Administrator role (`roles/orgpolicy.policyAdmin`). When a feature is disallowed, only requests that invoke it fail with `HTTP 400 FAILED_PRECONDITION`; standard inference requests and projects outside an organization are not affected.
- Permissive forms: `publishers/anthropic` (or a bare model path) allows all features of that publisher / model. The source says to include only the minimum level of access that you want to grant.
- Adapted from the official docs: the source's two YAML examples list all four supported formats together, so as written they would also allow every feature of every Anthropic model. The examples keep one feature on one model; the other formats are in the scope table.
- Corrected from the official docs: the source's four YAML examples write `values:` directly under `rules:`. The Organization Policy v2 Discovery document (revision 20261119, https://orgpolicy.googleapis.com/$discovery/rest?version=v2) types `spec.rules` as an array, and the official constraints guide writes `rules:` followed by `- values:` (https://docs.cloud.google.com/resource-manager/docs/organization-policy/using-constraints, retrieved 2026-11-24).
- Policy changes affect all principals in the scope; test in a non-production folder or project first.
- For `policies.patch`, the Organization Policy v2 Discovery document (revision 20261119) says "the supplied policy will perform a full overwrite of all fields". The source's own examples list several values in one `allowedValues`. `PolicySpec.etag` "indicates the version of the current policySpec to use when executing a read-modify-write loop"; `policies.patch` returns `google.rpc.Code.ABORTED` "if the ETag supplied in the request doesn't match the persisted ETag of the policy". `PolicySpec.reset` "Ignores policies set above this resource"; "If set, `rules` must be empty and `inherit_from_parent` must be set to false."
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [explore-models.md](./explore-models.md)
- [use-partner-models.md](./use-partner-models.md)
- [grant-access-open-models.md](./grant-access-open-models.md)
