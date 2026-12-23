# Contribute contacts to Windows

Store an app's contacts in Windows so they can appear as suggestions in the People Widget, Windows Search, and the Share Sheet. Requires package identity.

## Signature / Usage

Create a `UserDataAccount` for the People contract:

```csharp
UserDataAccountStore udas =
    await UserDataAccountManager.RequestStoreAsync(UserDataAccountStoreAccessType.AppAccountsReadWrite);
UserDataAccount uda = await udas.CreateAccountAsync("com.microsoft.peoplecontract");
```

Grant Windows experiences restricted read access:

```csharp
uda.ExplictReadAccessPackageFamilyNames.Add("com.microsoft.windows.system");
await uda.SaveAsync();
```

Create a contact list for the account in the `ContactStore`:

```csharp
ContactStore store = await ContactManager.RequestStoreAsync(ContactStoreAccessType.AppContactsReadWrite);
this.contactList = await store.CreateContactListAsync(contactListsName, uda.Id);
contactList.OtherAppReadAccess = ContactListOtherAppReadAccess.None;
await contactList.SaveAsync();
```

Store contacts:

```csharp
foreach (var appContact in AppContacts)
{
  var cont = new Contact
  {
    FirstName = appContact.FirstName,
    LastName = appContact.LastName,
    RemoteId = appContact.Id,
    SourceDisplayPicture = RandomAccessStreamReference.CreateFromUri(new Uri(appContact.ProfilePicPath)),
    Phones = { new ContactPhone { Number = appContact.Phone } }
  };

  await this.contactList.SaveContactAsync(cont);
}
```

Ask for permission before storing contacts:

```csharp
private async Task<bool> RequestContactStoreAccessAsync()
{
    // Requesting a writable ContactStore prompts the user for consent.
    // Your app must declare the contacts capability in its manifest.
    ContactStore store = await ContactManager.RequestStoreAsync(
        ContactStoreAccessType.AppContactsReadWrite);
    return store != null;
}
```

Honor the user's sync setting, and clear contacts when it is off:

```csharp
// Provide a setting to disable sync
if (this.ShouldSyncContactsWithWindows)
{
    await SyncContactsAsync();
}
else
{
    // Clear contacts if the user disables sync
    await ClearWindowsContactsAsync();
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `UserDataAccount` user display name | `String` | Third-party apps are required to create the account with `"com.microsoft.peoplecontract"`. |
| `ExplictReadAccessPackageFamilyNames` | property | Add `"com.microsoft.windows.system"` to give Windows experiences restricted access. The misspelling is the actual API name. |
| `ContactList.OtherAppReadAccess` | `ContactListOtherAppReadAccess` | Keep the default or set `None` to prevent other apps from accessing the contacts. |
| `FirstName`, `RemoteId`, `DisplayPicture` | `Contact` fields | Required. |
| `LastName`, `Phones`, `Emails` | `Contact` fields | Optional. |

## Notes

- `DisplayName` of the `Contact` is constructed from `FirstName` and `LastName`; without a last name it equals the first name.
- The official page lists `DisplayPicture` as a required field, while its snippet sets `SourceDisplayPicture`. It also writes `UserDisplayName` for the account name, while the ranking checklist writes `DisplayName`. Both are kept as published.
- Contribute only contacts the user explicitly added or authorized. Never upload the entire address book, auto-sync without consent, or share corporate directory contacts without explicit permission.
- Let users choose which contacts to share, opt out of Windows People, and delete their contacts from Windows at any time. The app must declare the contacts capability in its manifest.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/windows-integration/people-contribute-contacts (ms.date 2026-10-19; fetched 2026-12-23).

## Related

- [Windows People](./cross-device-people-api.md)
- [Rank contacts for Windows Share](./people-rank-contacts.md)
- [Enable communication actions for contacts](./people-communication-actions.md)
- [Record contact activities](./people-contact-activities.md)
