---
source: https://docs.expo.dev/submit/ios/
---

# Submit to the Apple App Store with Expo Submit

Expo Submit is the recommended way to upload your iOS app to the Apple App Store. It works on macOS, Linux, and Windows, so a Mac is not needed.

## Signature / Usage

```sh
# Build a production .ipa, then submit it
eas build --platform ios --profile production
eas submit --platform ios

# Or build and submit in one step
eas build --platform ios --auto-submit
```

Submit profile in `eas.json`:

```json
{
  "submit": {
    "production": {
      "ios": {
        "ascAppId": "your-app-store-connect-app-id"
      }
    }
  }
}
```

Bundle identifier in app config:

```json
{
  "ios": {
    "bundleIdentifier": "com.yourcompany.yourapp"
  }
}
```

Automate with Expo Workflows (`.eas/workflows/submit-ios.yml`):

```yaml
name: Submit iOS

on:
  push:
    branches: ['main']

jobs:
  build_ios:
    name: Build iOS app
    type: build
    params:
      platform: ios
      profile: production

  submit_ios:
    name: Submit to TestFlight
    needs: [build_ios]
    type: testflight
    params:
      build_id: ${{ needs.build_ios.outputs.build_id }}
```

## Notes

- A paid Apple Developer account is required. The first `eas submit` run prompts for your Apple ID and uploads the binary to App Store Connect; the build appears in TestFlight after processing (usually 10-15 minutes). Release to production by submitting the build for App Review in App Store Connect.
- Finding `ascAppId`: App Store Connect > Apps > your app > App Store tab > General > App Information; it is the **Apple ID** under General Information.
- For Expo Workflows, configure an App Store Connect API key: run `eas credentials --platform ios`, select the `production` build profile, log in, choose "App Store Connect: Manage your API Key" > "Set up your project to use an API Key for Expo Submit".
- Bring your own credentials: App Store Connect API key via `ascApiKeyPath`, `ascApiKeyIssuerId`, and `ascApiKeyId` in `eas.json` (for an individual key, see below); or an app-specific password via the `EXPO_APPLE_APP_SPECIFIC_PASSWORD` environment variable plus the `appleId` field in `eas.json`.
- Other CI/CD: set `EXPO_TOKEN` (personal access token) and run `eas submit --platform ios --profile production`. With `--non-interactive`, `eas submit` and `eas build --auto-submit` use the key assigned to the app; if none, they fail with `App Store Connect API Keys cannot be set up in --non-interactive mode.` The submit profile also needs `ascAppId` in non-interactive mode.
- Choose an API key type: App Store Connect has team keys and individual keys. When EAS CLI generates a key for you, it creates a team key. Only an Account Holder or Admin can create a team key; a user with the **Generate Individual API Keys** permission can create an individual key (App Store Connect Help: https://developer.apple.com/help/app-store-connect/get-started/app-store-connect-api/). An individual key belongs to one App Store Connect user and has that user's access and roles; use it only when you cannot create a team key.
- An individual key works only with Expo Submit and Expo Metadata. It cannot manage certificates, provisioning profiles, or devices, and cannot be used for the App Store Connect connection of your project.
- In Expo Workflows, a `submit` or `testflight` job that uses an individual key needs an image for SDK 56 or later. When the job does not set `image` and the workflow does not set `defaults.image`, Expo Workflows selects the image from the project's SDK version or React Native version. Images for SDK 55 and earlier have a fastlane version that does not support individual keys, so for a project on SDK 55 or earlier (or React Native 0.84 or earlier) set `image` on the job or `defaults.image` on the workflow to `sdk-56` or a later SDK image.
- To use an individual key, upload your own **.p8** file. When `eas credentials` asks for the key type, select **Individual key (submissions only)**; in the Expo dashboard, select **Individual key** under **Key type**. With your own credentials, set `ascApiKeyPath` and `ascApiKeyId` in `eas.json` and leave out `ascApiKeyIssuerId`.
- Manual fallback: upload from a Mac with Xcode (see the official "Manually submit an iOS app with Xcode" page, not included here).
- Source modificationDate: November 30, 2026 (fetched 2026-12-10).
- Source: https://docs.expo.dev/submit/ios/ (docs/pages/submit/ios.mdx at main commit baaa7e6 (retrieved 2026-12-10)).

## Related

- [Distribute an iOS app with TestFlight](./testflight.md)
- [Configure Expo Submit with eas.json](./submit-eas-json.md)
- [Submit to the Google Play Store with Expo Submit](./submit-android.md)
- [Pre-packaged jobs in Expo Workflows](./workflows-pre-packaged-jobs.md)
