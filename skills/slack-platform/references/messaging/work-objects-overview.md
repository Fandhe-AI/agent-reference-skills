---
source: https://docs.slack.dev/messaging/work-objects-overview
---

# Work Objects overview

Typed previews of external entities: an unfurl card in the message plus a flexpane with details.

## Signature / Usage

Bolt for JavaScript:

```js
await client.chat.unfurl({
    channel: event.channel,
    ts: event.message_ts,
    metadata: { entities: [entity_metadata] }
});
```

```js
await client.entity.presentDetails({
  trigger_id: event.trigger_id,
  metadata: entity_metadata
});
```

Posting without a link:

```js
await client.chat.postMessage({
  channel: channel_id,
  text: 'Check out this entity:',
  metadata: { entities: [entity_metadata] }
});
```

## Options / Props

| SDK (Bolt) | Unfurl / details | Post parameter | Edit view callback ID |
| --- | --- | --- | --- |
| JavaScript | `client.chat.unfurl`, `client.entity.presentDetails` | `metadata` | `work-object-edit` |
| Python | `client.chat_unfurl`, `client.entity_presentDetails` | `metadata` | `work-object-edit` |
| Java | `chatUnfurl`, `entityPresentDetails` | `eventAndEntityMetadata` | `work-object-edit` |

## Notes

- Entities cover data other than Slack conversations, such as files, tasks and incidents.
- Unfurl content is visible to everyone in the conversation; keep sensitive data for the flexpane, which can require authentication and also lists related conversations.
- Enterprise Search results and AI answer citations require subscribing to `entity_details_requested` and configuring entity types under Work Object Previews.
- Marketplace apps that already unfurl links and hold all required scopes need no workspace re-authorization for Work Object unfurls, but the new event subscription needs a new submission.
- Never change `external_ref` formats or IDs for an object; related conversation tracking depends on them. Tell the Marketplace team if several apps send the same object.
- Source inconsistency: the edit callback ID is given as `work-object-edit`, while the sample `view_submission` payload in the implementation guide has an empty `callback_id`.

## Related

- [Implementing Work Objects](./work-objects-implementation.md)
- [Entity schema and types](./work-objects-schema.md)
- [Editing and actions](./work-objects-editing-actions.md)
- [Comments](./work-objects-comments.md)
- [Embeds](./work-objects-embeds.md)
