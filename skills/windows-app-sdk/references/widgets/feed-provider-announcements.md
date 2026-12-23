# Feed provider announcements

A feed provider can request a lightweight, glanceable announcement on the Windows taskbar for related feed content by creating a `FeedAnnouncement` and calling `FeedManager.TryShowAnnouncement`. The Widgets Board may or may not show it, based on policies.

## Signature / Usage

```csharp
using Microsoft.Windows.Widgets.Feeds.Providers;
using Microsoft.Windows.Widgets.Notifications;

void RequestFeedAnnouncement(
    string feedProviderDefinitionId,
    string feedDefinitionId,
    string announcementId)
{
    var announcement = new FeedAnnouncement(
        announcementId,
        "Breaking update",
        "Open Widgets to learn more",
        new Uri("ms-appx:///Assets/AnnouncementLight.png"),
        new Uri("ms-appx:///Assets/AnnouncementDark.png"));

    announcement.CustomAccessibilityText = "Breaking update. Open Widgets to learn more.";

    FeedManager.GetDefault().TryShowAnnouncement(
        feedProviderDefinitionId,
        feedDefinitionId,
        announcement);
}
```

Implement `IFeedAnnouncementInvokedTarget` on the same class that implements `IFeedProvider` to receive callbacks:

```csharp
using Microsoft.Windows.Widgets.Feeds.Providers;
using Microsoft.Windows.Widgets.Notifications;

public sealed class FeedProvider : IFeedProvider, IFeedAnnouncementInvokedTarget
{
    public void OnAnnouncementInvoked(FeedAnnouncementInvokedArgs args)
    {
        if (args.ActionKind == AnnouncementActionKind.Engaged)
        {
            // Use the provider, feed, and announcement IDs in args to identify
            // the associated content and update the dashboard as needed.
        }
    }

    // Implement the IFeedProvider methods.
}
```

## Options / Props

| Name | Description |
|------|-------------|
| `FeedAnnouncement(id, primaryText, secondaryText, lightModeIcon, darkModeIcon)` | Announcement data: a unique ID, primary and secondary text, and light and dark mode icon URIs. |
| `CustomAccessibilityText` | Optional screen reader description. |
| `PrimaryTextColor`, `SecondaryTextColor`, `IsSecondaryTextSubtle`, `Duration`, `ExpirationTime` | Optional presentation and lifetime settings. |
| `ShowBadgeIfUserNotEngaged` | Whether a badge should be displayed if the user has not engaged with the announcement. Default `false`. |
| `IFeedAnnouncementInvokedTarget.OnAnnouncementInvoked(FeedAnnouncementInvokedArgs)` | Called by the feed host when an announcement is initially displayed or the user engages with it. |
| `FeedAnnouncementInvokedArgs.ActionKind` | `AnnouncementActionKind.Shown` or `AnnouncementActionKind.Engaged`. |
| `FeedAnnouncementInvokedArgs` identifiers | `AnnouncementId`, `FeedDefinitionId`, `FeedProviderDefinitionId`. |

## Notes

- Package: `Microsoft.Windows.Widgets.Notifications` and `Microsoft.Windows.Widgets.Feeds.Providers` (Windows App SDK).
- The announcement APIs were introduced in Windows App SDK 1.5.2. The official article still states that some information relates to pre-released product, which may be substantially modified before release.
- Only packaged apps can register as feed providers, and the app must already implement a feed provider. Feed providers are a preview feature available only to users in the European Economic Area (EEA).
- The Widgets Board applies daily limits to announcements and badges. Don't assume an announcement or badge is shown, and keep the content reachable through the normal dashboard.
- When the user engages with the announcement, the Widgets Board opens the dashboard of that feed provider.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/feeds/feed-provider-announcements (docs commit 9faccce, page ms.date 08/28/2026; fetched 2026-12-23)
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/feeds/feed-providers (page updated_at 2026-06-25; fetched 2026-12-23)
- Source: https://learn.microsoft.com/en-us/windows/windows-app-sdk/api/winrt/microsoft.windows.widgets.notifications (winapps-winrt-api commit a554305; fetched 2026-12-23)

## Related

- [FeedManager](./feedmanager.md)
- [IFeedProvider](./ifeedprovider.md)
- [Implement a feed provider](./implement-feed-provider.md)
