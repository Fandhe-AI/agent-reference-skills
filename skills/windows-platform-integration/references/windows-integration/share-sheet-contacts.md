# Appear in Share Sheet suggestions row

Make an app's contacts appear in the suggestions row at the top of the Windows Share Sheet, sourced from Windows People. Requires package identity.

## Signature / Usage

Before running any of the code below, get the user's explicit consent to store contacts; see [Contribute contacts to Windows](./people-contribute-contacts.md).

The how-to page has no code. Snippet taken from https://learn.microsoft.com/en-us/windows/apps/develop/windows-integration/people-contribute-contacts (steps 1 and 2: account and contacts).

```csharp
UserDataAccountStore udas =
    await UserDataAccountManager.RequestStoreAsync(UserDataAccountStoreAccessType.AppAccountsReadWrite);
UserDataAccount uda = await udas.CreateAccountAsync("com.microsoft.peoplecontract");
```

Grant Windows experiences read access; without it, `OtherAppReadAccess = None` below also keeps the contacts from Windows:

```csharp
uda.ExplictReadAccessPackageFamilyNames.Add("com.microsoft.windows.system");
await uda.SaveAsync();
```

```csharp
ContactStore store = await ContactManager.RequestStoreAsync(ContactStoreAccessType.AppContactsReadWrite);
this.contactList = await store.CreateContactListAsync(contactListsName, uda.Id);
contactList.OtherAppReadAccess = ContactListOtherAppReadAccess.None;
await contactList.SaveAsync();
```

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

Snippet taken from https://learn.microsoft.com/en-us/windows/apps/develop/windows-integration/people-rank-contacts (step 3: annotation with `Share` and `Rank`).

```csharp
ContactAnnotationStore annotationStore = await
    ContactManager.RequestAnnotationStoreAsync(ContactAnnotationStoreAccessType.AppAnnotationsReadWrite);
this.contactAnnotationList = await annotationStore.CreateAnnotationListAsync(uda.Id);
```

Adapted (not in the official docs): the loop body referred to `topAppContact`; renamed to the loop variable `appContact`. A null check skips contacts that aren't found in the list.

```csharp
foreach (var appContact in topAppContacts)
{
  Contact contact = await list.GetContactFromRemoteIdAsync(appContact.RemoteID);
  if (contact is null) continue; // not stored, or already removed

  var annotation = new ContactAnnotation
  {
    ContactId = contact.Id,
    SupportedOperations = ContactAnnotationOperations.Share
  };
  annotation.ProviderProperties.Add("Rank", rank);
  await this.contactAnnotationList.TrySaveAnnotationAsync(annotation);
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| Suggestions row | UI element | Top of the Share Sheet; contacts the user is most likely to want to share with, aggregated from your app and other apps through Windows People. |
| Package identity | requirement | Required for an app's contacts to appear. |
| `ContactAnnotation.SupportedOperations` | property | Set to `Share` for each top contact. |
| `Rank` provider property | non-negative integer | Lower values take precedence within your app's list; assign a unique rank to each contact. |

## Notes

- Steps: create a `UserDataAccount` for the People contract, grant Windows read access, store contacts in the `ContactStore`, then add a `ContactAnnotation` with `Share` and `Rank` for each top contact.
- Adapted: in the annotation loop, `topAppContact` was renamed to `appContact` and a null check was added after the lookup; `appContact.RemoteID` is a property of your app's own model; `list` and `rank` are assumed to be defined by the surrounding code.
- Storing contacts only makes them eligible as suggested share targets; it does not send or receive share content (see [share-sheet-send](./share-sheet-send.md) / [share-sheet-receive](./share-sheet-receive.md)). Distinct from Apple's share sheet and Android's Sharesheet APIs.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/windows-integration/integrate-sharesheet-contacts (ms.date 2026-10-19; fetched 2026-12-23).

## Related

- [Windows People](./cross-device-people-api.md)
- [Contribute contacts to Windows](./people-contribute-contacts.md)
- [Rank contacts for Windows Share](./people-rank-contacts.md)
- [Share content from your app (Send)](./share-sheet-send.md)
- [DataTransferManager](./data-transfer-manager.md)
