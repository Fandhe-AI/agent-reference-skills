---
source: https://firebase.google.com/docs/app-distribution/register-additional-devices
---

# Register additional iOS devices

Add the device identifiers (UDIDs) of testers to the provisioning profile of an ad hoc iOS build.

## Signature / Usage

Export the UDIDs with fastlane:

```ruby
lane :download_udids do
    firebase_app_distribution_get_udids(
        app: "<your Firebase app ID>",
        output_file: "<path to output file>",
    )
end
```

## Options / Props

| Step | Action |
| --- | --- |
| 1 | Get the UDIDs: fastlane, **Testers & Groups > All testers > Export Apple UDIDs**, or the notification email |
| 2 | Register them in the Apple developer account (**Register Multiple Devices**) |
| 3 | Add the devices to the provisioning profile and download it |
| 4 | Rebuild without changing version or build number, then distribute again |

## Notes

- Builds signed with an Enterprise profile do not need this.
- Apple limits the number of devices that you can register per year.
- If version, build number, and code are unchanged, no new release is created, and only testers with newly registered devices are notified.
- Emails about new devices need the `firebase.projects.update` permission (Owner, Editor, Firebase Admin). Each member can turn them off for their own account.
- To forward device registrations to another service, use the `onNewTesterIosDevicePublished` trigger of `firebase-functions/alerts/appDistribution` (Blaze plan). Its payload contains the tester's name, email address, and UDID.
- UDIDs are personal data. Do not commit the exported file.
- Source: https://firebase.google.com/docs/app-distribution/register-additional-devices (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Add and remove testers](./add-remove-testers.md)
