# Age signals (User.GetUserAgeRangeAsync / GetAgeVerificationStatusAsync)

Privacy-preserving Windows Age APIs on `Windows.System.User` that return a coarse age group and an adult-verification status so apps can adapt content, features, or access controls.

## Signature / Usage

Get the age range for the user running the current process (from the [GetUserAgeRangeAsync](https://learn.microsoft.com/en-us/uwp/api/windows.system.user.getuseragerangeasync) reference):

```csharp
User user = User.GetDefault();
UserAgeRange range = await user.GetUserAgeRangeAsync();

if (range != null)
{
    int lower = range.Lower;
    int upper = range.Upper;

    // Use the inclusive age bucket.
}
else
{
    // Use the app's fallback experience.
}
```

Get the adult-verification status (from the [GetAgeVerificationStatusAsync](https://learn.microsoft.com/en-us/uwp/api/windows.system.user.getageverificationstatusasync) reference):

```csharp
User user = User.GetDefault();
UserAgeVerificationStatus status =
    await user.GetAgeVerificationStatusAsync();

switch (status)
{
    case UserAgeVerificationStatus.Verified:
        break;
    case UserAgeVerificationStatus.Unverified:
        break;
    case UserAgeVerificationStatus.OptedOut:
        break;
    case UserAgeVerificationStatus.TemporarilyUnavailable:
        break;
    case UserAgeVerificationStatus.NotApplicable:
        break;
}
```

A UWP app declares the capability in its package manifest:

```xml
<uap:Capability Name="userAccountInformation" />
```

## Options / Props

`GetUserAgeRangeAsync` return values:

| Age group | Return values |
|-----------|---------------|
| Under 10 | {0, 9} |
| 10-12 | {10, 12} |
| 13-15 | {13, 15} |
| 16-17 | {16, 17} |
| 18+ | {18, `INT32_MAX`} |
| Unknown | `null` |

`UserAgeVerificationStatus` values:

| Name | Description |
|------|-------------|
| Verified | The user has verified adult status. |
| Unverified | The user doesn't have verified adult status. This doesn't establish that the user is a minor. |
| OptedOut | The user has opted out of adult verification. |
| TemporarilyUnavailable | The status cannot currently be determined. |
| NotApplicable | Verification does not apply, no signal is available, or the feature is unavailable or disabled. |

Platform requirements:

| Requirement | Details |
|-------------|---------|
| Minimum OS version | Windows 11 |
| Supported retail builds (generally available) | Windows 11 24H2 build 26100.9550 or later; 25H2 build 26200.9550 or later |
| Windows SDK | 10.0.26100.9169 or later |
| API surface | Windows Runtime methods on `Windows.System.User` |
| User context | Calls apply only to the user running the current process |
| App capability | Package must declare `userAccountInformation` |

## Notes

- A `null` age range means unknown or unavailable; do not interpret it as a specific age group. Provide fallback behavior.
- Handle every `UserAgeVerificationStatus` value; `NotApplicable` and `TemporarilyUnavailable` do not establish whether the user has verified adult status. An age-range result of 18 or older does not by itself establish verified adult status.
- Age verification checks whether a user who claims to be an adult is an adult. It does not establish a verified age or verify other age groups.
- Access is also subject to the user's consent for account information in Windows privacy settings; otherwise the call can fail with `E_ACCESSDENIED`. The `User` object must represent the user running the current process.
- When the Age APIs are unavailable or disabled, `GetUserAgeRangeAsync` returns `null` and `GetAgeVerificationStatusAsync` returns `NotApplicable`. Administrators can configure a default age group or verification status through Group Policy or MDM; the APIs then return the policy-defined value. A policy-defined `Verified` value is an administrative default, not evidence that the user completed the adult-verification flow. Check method availability before calling.
- Identity-provider age signals are currently retrieved only for Microsoft accounts; for other account types without an administrative default, the unavailable values above apply.
- No exact age or date of birth is ever returned. The APIs return an age bucket and an adult-verification status; age groups are generic and communicate common groups for use cases such as gaming or regional law.
- Typical uses: user-generated content, social/communication features, in-app purchases or virtual currencies, media with maturity ratings.
- A change to the Microsoft account birth date, or a birthday, is reflected within 24 hours after the last age-signal fetch. Forced refresh isn't supported.
- Avoid unnecessarily persisting age signals; retrieve them when needed, because age group, verification status, account state, or administrative policy can change.
- Check for API availability before calling, because an API can be absent on an older or unserviced system. Treat a valid signal, an unavailable or indeterminate signal, and an access-denied error as distinct states.
- The API reference describes `Verified` as "The user's age has been verified"; the overview and FAQ describe verified **adult** status. This page follows the latter.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/security/age-signals/ (ms.date 2026-10-29; fetched 2026-12-23).
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/security/age-signals/faq (ms.date 2026-11-03; fetched 2026-12-23).

## Related

- [App capabilities](./app-capabilities.md)
- [Official docs: Age Signals FAQ](https://learn.microsoft.com/en-us/windows/apps/develop/security/age-signals/faq)
- [Official docs: Age signals](https://learn.microsoft.com/en-us/windows/apps/develop/security/age-signals/)
