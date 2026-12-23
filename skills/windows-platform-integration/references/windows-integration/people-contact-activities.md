# Record contact activities

Record user interactions with a contact as lightweight signals that help Windows understand how users engage with contacts. [Contribute the contacts](./people-contribute-contacts.md) first.

## Signature / Usage

```csharp
long nowUnix = DateTimeOffset.UtcNow.ToUnixTimeSeconds();

var payload = new
{
    ActivityType = "message",
    ActivityTimestampUnix = nowUnix
};

var annotation = new ContactAnnotation
{
    ContactId = contact.Id,
    RemoteId = contact.RemoteId,
    SupportedOperations = ContactAnnotationOperations.Activity
};

annotation.ProviderProperties["ActivityPayload"] =
    JsonSerializer.Serialize(payload);

bool saved = await this.contactAnnotationList.TrySaveAnnotationAsync(annotation);
if (!saved)
{
    // The annotation wasn't saved, so Windows didn't receive this activity.
    // Log the failure or retry later. Don't treat the interaction as recorded.
    System.Diagnostics.Debug.WriteLine(
        $"Failed to save contact activity for contact {contact.RemoteId}.");
}
```

## Options / Props

Payload properties of `ProviderProperties["ActivityPayload"]` (a JSON string):

| Name | Type | Description |
|------|------|-------------|
| `ActivityType` | string | Type of interaction. |
| `ActivityTimestampUnix` | number | UTC Unix time of the interaction, in seconds. |

Supported `ActivityType` values:

| Name | Description |
|------|-------------|
| `message` | Sending or receiving a message. |
| `call` | Starting or answering an audio or video call. |
| `email` | Sending or receiving an email. |
| `meeting` | Joining or scheduling a meeting involving the contact. |
| `share` | Sharing content with the contact. |
| `social` | Interacting through social experiences. |
| `profileInteraction` | Opening or interacting with the contact's profile. |

## Notes

- Set `SupportedOperations` to `ContactAnnotationOperations.Activity`. Record each interaction separately; call `TrySaveAnnotationAsync` once per event (a loop isn't a batch API).
- The API reference doesn't currently list a Windows or SDK version for the `Activity` value, and the guide doesn't state which experiences use contact activities today. The latest documented value is `Share` (Windows 10 version 1703, SDK 15063); check the reference before depending on `Activity` when targeting older SDKs.
- Activities are write-only: apps can't retrieve or explicitly delete them. Keep your own history if you need it.
- Activities are removed when the contact or its `RemoteId` is deleted, the app is uninstalled, or its `UserDataAccount` is removed. Retention, expiration, and aggregation are managed by Windows.
- Submit only genuine user interactions, not signals meant to influence ranking or visibility.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/windows-integration/people-contact-activities (ms.date 2026-10-19; fetched 2026-12-23).

## Related

- [Windows People](./cross-device-people-api.md)
- [Contribute contacts to Windows](./people-contribute-contacts.md)
