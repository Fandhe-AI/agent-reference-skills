# Rank contacts for Windows Share

Provide ranks for an app's top contacts with contact annotations so Windows can show them in the Share Sheet suggestions row. [Contribute the contacts](./people-contribute-contacts.md) first.

## Signature / Usage

Create an annotation list for the `UserDataAccount`:

```csharp
ContactAnnotationStore annotationStore = await
    ContactManager.RequestAnnotationStoreAsync(ContactAnnotationStoreAccessType.AppAnnotationsReadWrite);
this.contactAnnotationList = await annotationStore.CreateAnnotationListAsync(uda.Id);
```

Store a rank per contact, with `SupportedOperations` set to `Share`:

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

To update ranks, delete the annotation list, then create a new one and store the ranks again:

```csharp
await this.contactAnnotationList.DeleteAsync();
```

Rank by recency and frequency:

```csharp
// lastInteraction and interactionCount come from your app's own interaction
// telemetry. The Windows Contact class does not expose interaction history.
private int CalculateScore(DateTime lastInteraction, int interactionCount)
{
    TimeSpan daysSinceLastInteraction = DateTime.Now - lastInteraction;
    int frequencyScore = interactionCount * 10; // Max ~100
    int recencyScore = Math.Max(0, 100 - (daysSinceLastInteraction.Days * 3));

    return (recencyScore + frequencyScore) / 2;
}

// A higher score means a more relevant contact, so it gets a lower rank value.
// Assign unique ranks 1, 2, 3, ... in descending score order.
var rankedContacts = this.AllTrackedContacts
    .OrderByDescending(c => CalculateScore(c.LastInteractionDate, c.InteractionCount))
    .Select((c, index) => (Contact: c, Rank: index + 1));
```

Exclude stale contacts:

```csharp
// Exclude stale contacts when you rebuild the ranked list. Don't save a rank of 0
// for them: lower values take precedence, so 0 is the highest priority.
var staleCutoff = DateTime.Now.AddDays(-30);
var activeContacts = this.AllTrackedContacts
    .Where(c => c.LastInteractionDate >= staleCutoff);
```

Refresh ranks when the app is activated or on a timer:

```csharp
// Example: Update ranks when the app comes to foreground or on a timer
private async void UpdateRanksOnAppActivated()
{
    var topContacts = GetTopContactsByRecentActivity(50);
    await UpdateAnnotationRanksAsync(topContacts);
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `ProviderProperties["Rank"]` | non-negative integer | Lower values take precedence within your app's list. A rank of 0 isn't "ignore". |
| `SupportedOperations` | `ContactAnnotationOperations` | Set to `Share` on each annotation. |
| Uniqueness | guidance | Assign a unique rank to each contact; behavior for duplicates isn't specified. |
| Scope | guidance | Ranks express priority within your own list only; Windows uses its own usage-based logic to order contacts across apps. |

## Notes

- `list` (the contact list) and `rank` are assumed to be defined by the surrounding code in the annotation loop.
- Adapted: in the annotation loop, `topAppContact` was renamed to `appContact` so that the loop body refers to the loop variable, and a null check was added after the lookup. `appContact.RemoteID` is a property of your app's own model, not `Contact.RemoteId`.
- Contacts the user hasn't interacted with in 30+ days should be removed from the ranked list; don't save a rank of 0 for them.
- Update cadence is up to the app, for example daily for messaging, weekly for email, or monthly for calendar apps.
- The suggestions row path currently supports People contacts.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/windows-integration/people-rank-contacts (ms.date 2026-10-19; fetched 2026-12-23).

## Related

- [Windows People](./cross-device-people-api.md)
- [Appear in Share Sheet suggestions row](./share-sheet-contacts.md)
- [Contribute contacts to Windows](./people-contribute-contacts.md)
- [Share content from your app (Send)](./share-sheet-send.md)
