# Responsible AI and safety for App Actions on Windows

Responsible AI and content-age-rating guidance for App Action providers.

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| contentAgeRating | string | Action definition JSON property; a member of `UserAgeConsentGroup`: `"Child"`, `"Minor"`, `"Adult"`. No value = accessible to all ages. |

## Notes

- Action authors are responsible for content moderation and abuse monitoring of entities returned to users when building AI-backed actions, per Microsoft Responsible AI principles.
- Authorize and control actions: when an agent invokes your action, treat its inputs and any retrieved content as untrusted. Validate arguments and enforce the caller's authorization in your app or back-end service for every operation; a model's instructions, generated text, or a successful content-moderation result aren't permission to access data or perform an action.
- Use least-privilege access. Before consequential operations (deleting data, sharing sensitive information), show the affected resources and proposed changes to an authorized person and obtain approval for that specific operation; don't infer approval from agent discovery, registration, or an earlier grant of resource access.
- Provide cancellation and failure handling. For operations with side effects, use an idempotency key or equivalent deduplication enforced atomically with the side effect, and reuse the key when retrying the same operation (a completion check alone isn't sufficient because a timed-out attempt might still finish). If the outcome is uncertain and atomic deduplication isn't available, don't retry automatically. Make clear when cancellation can no longer prevent a change; cancellation doesn't automatically undo completed work.
- For shared guidance on agent identity, external permission enforcement, audit records, incident response, and independently enforceable intervention, see "Keep agents under human control" and "Manage AI risks" in https://learn.microsoft.com/en-us/windows/ai/rai. These are application-design recommendations, not guarantees that App Actions implements these controls for you.
- Source: https://learn.microsoft.com/en-us/windows/ai/app-actions/actions-rai-safety (retrieved 2026-12-10; page updated 2026-12-08)

## Related

- [Action definition JSON schema](./actions-json.md)
- [App Actions on Windows Overview](./app-actions-overview.md)
- [Security and consent model](./security-consent-model.md)
