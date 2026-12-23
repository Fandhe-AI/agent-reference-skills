---
source: https://firebase.google.com/docs/app-distribution/troubleshooting
---

# Troubleshooting and tester setup

Fix upload, invitation, and installation problems, and guide a tester through the first installation.

## Signature / Usage

Upload of an unusable IPA, as shown in the network response of the browser:

```text
{
"status": "IN_PROGRESS",
  "message": "There was an error processing your
distribution. Ensure you are uploading a valid IPA or APK and try again."
}
```

## Options / Props

| Problem while distributing | Action |
| --- | --- |
| Missing contact email | Set it on the App Distribution page of the console |
| Repeated 400, 409, or 500 while provisioning the app | Contact Firebase Support with the project number and app identifier |
| IPA is rejected | Keep the file below 2048 MiB; `CFBundleDisplayName` must not be an array |

| Problem of a tester | Action |
| --- | --- |
| Sees the wrong apps or builds, or has no access | Sign in with the account that accepted the invitation. To reset, delete the tester, invite again, and accept with the invited address |
| Gets no email | Check spam and filters, resubscribe with **Manage email settings** in an older email, or open [appdistribution.firebase.google.com](https://appdistribution.firebase.google.com) |
| `403` "Contact your admin for access" | The Google Workspace admin has to allow the service, or use another account |
| "Untrusted Enterprise Developer" | Trust the developer in **Settings > Profiles & Device Management** |
| "Developer Mode Required" (iOS 16+) | Turn on **Settings > Privacy & Security > Developer Mode** and restart |
| "Device registered, you're all set!" | The developer must add the UDID to the provisioning profile and distribute again |
| Repeated Google sign-in in the app | Enable the Firebase App Testers API, allow it for the API key, and do not clear `UserDefaults` on sign-out |

| Limit | Value |
| --- | --- |
| Invitation | Expires after 30 days; send it again to renew it |
| Release | Removed after 150 days |
| Releases per app | 1,000; the oldest are deleted automatically |
| Testers | 500 per project, 200 per group; a higher limit can be requested at no cost |

## Notes

- First installation on iOS: open the email in Safari, accept the invitation with a Google Account, tap **Register device**, and install the Firebase profile. The profile sends the UDID to the developer and adds a web clip with all test apps. For enterprise builds the profile is optional.
- An invitation can be accepted with a different Google Account than the invited one. That account then gets the access. **Restrict invitation acceptance to recipient's email** prevents this.
- A tester who has not accepted the first invitation gets no emails about later releases. Send the invitation again from the menu of the tester row.
- Installed builds continue to run after the release is removed. Download the binary before it expires if you need it later.
- To delete a tester account, use **Manage account > Delete account** on appdistribution.firebase.google.com. Revoking the Google permission alone does not delete the data.
- Source: https://firebase.google.com/docs/app-distribution/troubleshooting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/app-distribution/get-set-up-as-a-tester (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Add and remove testers](./add-remove-testers.md)
- [Register additional devices](./register-additional-devices.md)
- [Tester feedback](./collect-feedback-from-testers.md)
