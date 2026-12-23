# Windows People

Lets WinUI, UWP, and other apps with [package identity](https://learn.microsoft.com/en-us/windows/apps/desktop/modernize/package-identity-overview) store contacts that can appear as suggestions in the People Widget, Windows Search, Universal Composer, and the Share panel. The URL and file name keep the former name, "cross-device People".

## Signature / Usage

The overview page has no code. Snippet taken from https://learn.microsoft.com/en-us/windows/apps/develop/windows-integration/people-contribute-contacts (create the user data account every other task builds on).

```csharp
UserDataAccountStore udas =
    await UserDataAccountManager.RequestStoreAsync(UserDataAccountStoreAccessType.AppAccountsReadWrite);
UserDataAccount uda = await udas.CreateAccountAsync("com.microsoft.peoplecontract");
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| Contribute contacts | task | Create a user data account, store contacts, and configure access. Start here; see [Contribute contacts](./people-contribute-contacts.md). |
| Share ranking | task | Provide ranks so top contacts appear in the Share Sheet suggestions row; see [Rank contacts](./people-rank-contacts.md). |
| Communication actions | task | Declare supported actions (messaging, calling) and handle activation; see [Communication actions](./people-communication-actions.md). |
| Contact activities | task | Record interaction signals Windows uses to identify relevant contacts; see [Contact activities](./people-contact-activities.md). |

## Notes

- Namespaces: `Windows.ApplicationModel.UserDataAccounts` and `Windows.ApplicationModel.Contacts` (WinRT). Requires package identity.
- Contribute only contacts the user has explicitly added or authorized, and let users opt out and delete them.
- Storing contacts does not by itself send or receive share content; see [DataTransferManager](./data-transfer-manager.md).
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/windows-integration/cross-device-people-api (ms.date 2026-10-19; fetched 2026-12-23).

## Related

- [Contribute contacts to Windows](./people-contribute-contacts.md)
- [Rank contacts for Windows Share](./people-rank-contacts.md)
- [Enable communication actions for contacts](./people-communication-actions.md)
- [Record contact activities](./people-contact-activities.md)
- [Appear in Share Sheet suggestions row](./share-sheet-contacts.md)
