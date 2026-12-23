# Enable communication actions for contacts

Declare the communication actions an app supports for a contact (profile, messaging, calling) and handle protocol activation from Windows. [Contribute the contacts](./people-contribute-contacts.md) first.

## Signature / Usage

```csharp
var annotation = new ContactAnnotation
{
    ContactId = contact.Id,
    RemoteId = contact.RemoteId,
    SupportedOperations =
        ContactAnnotationOperations.ContactProfile |
        ContactAnnotationOperations.Message |
        ContactAnnotationOperations.AudioCall |
        ContactAnnotationOperations.VideoCall |
        ContactAnnotationOperations.SocialFeeds
};

await this.contactAnnotationList.TrySaveAnnotationAsync(annotation);
```

Windows activates the app with a URI such as:

```text
ms-voip-video:<RemoteId>
```

Declare each URI scheme in the package manifest:

```xml
<Extensions>
  <uap:Extension Category="windows.protocol">
    <uap:Protocol Name="ms-contact-profile">
      <uap:DisplayName>TestProfileApp</uap:DisplayName>
    </uap:Protocol>
  </uap:Extension>

  <uap:Extension Category="windows.protocol">
    <uap:Protocol Name="ms-ipmessaging">
      <uap:DisplayName>TestMsgApp</uap:DisplayName>
    </uap:Protocol>
  </uap:Extension>

  <uap:Extension Category="windows.protocol">
    <uap:Protocol Name="ms-voip-video">
      <uap:DisplayName>TestVideoApp</uap:DisplayName>
    </uap:Protocol>
  </uap:Extension>

  <uap:Extension Category="windows.protocol">
    <uap:Protocol Name="ms-voip-call">
      <uap:DisplayName>TestCallApp</uap:DisplayName>
    </uap:Protocol>
  </uap:Extension>
</Extensions>
```

## Options / Props

| Operation | URI scheme | `SupportedOperations` flag |
|------|------|-------------|
| Call | `ms-voip-call:` | `AudioCall` |
| Video | `ms-voip-video:` | `VideoCall` |
| Message | `ms-ipmessaging:` | `Message` |
| Profile | `ms-contact-profile:` | `ContactProfile` |

## Notes

- `ContactAnnotationOperations` is a flags enumeration; combine supported operations with `|`. Set only operations the app actually supports.
- The official example also sets `SocialFeeds` (access to social feed updates), but the page lists no URI scheme for it.
- `<RemoteId>` is the `RemoteId` stored on the `ContactAnnotation`; use it to locate the user or conversation.
- Register URI schemes only for operations the app supports. Windows surfaces an action only when the matching protocol registration is available.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/windows-integration/people-communication-actions (ms.date 2026-10-19; fetched 2026-12-23).

## Related

- [Windows People](./cross-device-people-api.md)
- [Protocol and FileTypeAssociation](./protocol-file-association.md)
- [Protocol activation](./protocol-activation.md)
