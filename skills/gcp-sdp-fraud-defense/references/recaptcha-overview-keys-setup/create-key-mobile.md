---
source: https://docs.cloud.google.com/recaptcha/docs/create-key-mobile
---

# Create reCAPTCHA keys for mobile applications

Create score-based keys for Android and iOS applications. Only score-based keys can be created for mobile applications.

## Signature / Usage

Prerequisites: prepare the environment and hold `roles/recaptchaenterprise.admin`. Recommendations: one key per mobile application; for Android, separate keys for packages available only on Google Play and only on other app stores; separate keys for staging and production.

### gcloud (iOS)

`BUNDLE_IDs` is a comma-separated list of allowed iOS bundle IDs.

```bash
gcloud recaptcha keys create \
--display-name=DISPLAY_NAME  \
--ios --bundle-ids=BUNDLE_IDs
```

### gcloud (Android)

`PACKAGE_NAMES` is a comma-separated list of allowed Android package names.

```bash
gcloud recaptcha keys create \
--display-name=DISPLAY_NAME  \
--android --package-names=PACKAGE_NAMES
```

### REST (iOS)

`POST https://recaptchaenterprise.googleapis.com/v1/projects/PROJECT_ID/keys`

Adapted (not in the official docs): `allowedBundleIds` is an array of strings in the v1 API, so the string `"BUNDLE_IDs"` is wrapped in an array (`["BUNDLE_IDs"]`, one string per bundle ID).

```json
{
  "displayName": "DISPLAY_NAME",
  "iosSettings": {
   "allowedBundleIds":["BUNDLE_IDs"]

  }
}
```

### REST (Android)

`POST https://recaptchaenterprise.googleapis.com/v1/projects/PROJECT_ID/keys`

Adapted (not in the official docs): `allowedPackageNames` is an array of strings in the v1 API, so the string `"PACKAGE_NAMES"` is wrapped in an array (`["PACKAGE_NAMES"]`, one string per package name).

```json
{
  "displayName": "DISPLAY_NAME",
  "androidSettings": {
  "allowedPackageNames":["PACKAGE_NAMES"]
  }
}
```

Save the body as `request.json` and run:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://recaptchaenterprise.googleapis.com/v1/projects/PROJECT_ID/keys"
```

### Console settings

In the console (**Google Cloud Fraud Defense** page, **Keys** tab, **Create key**), select the **Application type**:

- iOS: add bundle IDs in the **iOS bundle ID list** section and keep the **Disable bundle ID verification** toggle turned off to protect the key; if you disable bundle ID verification, you must verify the `tokenProperties.iosBundleId` field in the assessments you create. Optional (recommended, for more accurate risk scores): **Apple Developer settings**: **Private key (.p8)** generated in the Apple Developer Center under Certificates, Identifiers & Profiles; **Key identifier** (10-character string); **Team ID** (10-character string) owning the provisioning profile that is used to build your application.
- Android: add packages in the **Android package list** section and turn off the **Disable package name verification** toggle to enforce that the key is only used within your app; if you disable package name verification, you must verify the `tokenProperties.androidPackageName` field in the assessments you create. Turn on **Support applications distributed outside of the Google Play Store** for apps also available on other app stores.
- Both: for a non-production environment, **Next Step (optional)**, **Are you creating this key for testing purposes only?**, and the **Set score** slider (0 to 1.0).

## Notes

- Deleted keys cannot be recovered; keys cannot be migrated between Google Cloud projects.
- Disabling bundle ID or package name verification removes the restriction on which apps may use the key; you must then validate the value yourself in each assessment.
- Corrected from the official docs: the iOS REST body had `"allowedBundleIds":"BUNDLE_IDs"` (a string), but `allowedBundleIds` is `array` of `string` in the Discovery document (`recaptchaenterprise` v1, `GoogleCloudRecaptchaenterpriseV1IOSKeySettings`).
- Corrected from the official docs: the Android REST body had `"allowedPackageNames":"PACKAGE_NAMES"` (a string), but `allowedPackageNames` is `array` of `string` in the Discovery document (`GoogleCloudRecaptchaenterpriseV1AndroidKeySettings`).
- The REST responses, the PowerShell / cmd.exe gcloud variants and the PowerShell `Invoke-WebRequest` request are omitted (the source response examples contain a trailing comma and unquoted placeholders).
- Source: https://docs.cloud.google.com/recaptcha/docs/create-key-mobile (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [instrument-android-apps.md](./instrument-android-apps.md)
- [manage-keys.md](./manage-keys.md)
- [choose-key-type.md](./choose-key-type.md)
