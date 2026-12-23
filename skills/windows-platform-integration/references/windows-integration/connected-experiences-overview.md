# Connected Experiences on Windows

Overview/hub page for the Windows platform contracts that let an app participate in three high-value moments: sharing content, being reached as a person, and continuing an activity on another device. By publishing structured intent — a share target, a contact, or an activity context — an app appears in the Share Sheet, the People Widget, Windows Search, and the taskbar Resume badge, without building any of that UI itself.

## Signature / Usage

The overview page has no code. Snippet taken from https://learn.microsoft.com/en-us/windows/apps/develop/windows-integration/people-contribute-contacts (the Windows People pillar: create the user data account).

```csharp
UserDataAccountStore udas =
    await UserDataAccountManager.RequestStoreAsync(UserDataAccountStoreAccessType.AppAccountsReadWrite);
UserDataAccount uda = await udas.CreateAccountAsync("com.microsoft.peoplecontract");
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| Windows Share | contract | Integrate with the Share Sheet and Drop Tray. Send content via `DataTransferManager`/`IDataTransferManagerInterop`; receive content by registering as a Share Target. |
| Windows People | contract | Donate app contacts via `UserDataAccount`/`ContactStore` so they surface as Share Sheet suggestions (currently supported for People contacts) and in the People Widget. |
| Windows Resume | contract | Publish activity context via WNS raw notifications so a task can be resumed on the user's Windows PC through the taskbar Resume badge; a Limited Access Feature requiring Microsoft approval. |

## Notes

- This overview covers all three Connected Experiences pillars (Share, People, Resume), not Share alone.
- This page is intentionally thin — it is the TOC parent/hub for [share-sheet-send](./share-sheet-send.md), [share-sheet-receive](./share-sheet-receive.md), [Windows People](./cross-device-people-api.md), and [cross-device-resume-overview](./cross-device-resume-overview.md), which carry the actual implementation detail.

- The current Windows apps develop toc also lists Phone Link notifications as a Connected Experiences entry next to Windows Share, People and Resume; see [phone-link-notifications](./phone-link-notifications.md). The Android-only "Resume with promoted install" guide is covered in [cross-device-resume-promoted-install](./cross-device-resume-promoted-install.md).
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/windows-integration/connected-experiences-overview (ms.date 2026-10-19; fetched 2026-11-14). The Share Sheet section hub (`integrate-sharesheet-overview`, same date) only routes to Send / Receive / suggestions-row / Windows People / DataFormat pages and adds no API detail beyond them.

## Related

- [Phone Link notifications](./phone-link-notifications.md)
- [Resume with promoted install](./cross-device-resume-promoted-install.md)
- [Share content from your app (Send)](./share-sheet-send.md)
- [Receive content in your app (Share Target)](./share-sheet-receive.md)
- [Windows People](./cross-device-people-api.md)
- [Windows Resume (cross-device task continuity)](./cross-device-resume-overview.md)
