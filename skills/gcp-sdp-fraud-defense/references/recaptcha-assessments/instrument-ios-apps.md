---
source: https://docs.cloud.google.com/recaptcha/docs/instrument-ios-apps
---

# Instrument iOS Apps

Integrate the Google Cloud Fraud Defense (formerly reCAPTCHA Enterprise) SDK into an iOS app: install the SDK, create a `RecaptchaClient` with your iOS key, call `execute()` with an action to get a token, and send that token to your backend for assessment. The visual checkbox challenge ("I'm not a robot") is not available for iOS apps; implement your own tiered enforcement, such as an MFA flow, for suspicious traffic.

## Signature / Usage

### Install with CocoaPods

```text
source "https://github.com/CocoaPods/Specs.git"

target 'AppTarget' do

  # Podfiles must include use_frameworks! or
  # use_frameworks! :linkage => :static
  use_frameworks!

  pod "RecaptchaEnterprise", "18.10.0-beta01"
  ...

end
```

Install the dependencies with `pod update` (running `pod clone` does not install them).

### Create the client (Swift)

```swift
import RecaptchaEnterprise

class ViewController: UIViewController {
  var recaptchaClient: RecaptchaClient?

  override func viewDidLoad() {
    super.viewDidLoad()
    Task {
      do {
        self.recaptchaClient = try await Recaptcha.fetchClient(withSiteKey: "KEY_ID")
      } catch let error as RecaptchaError {
         print("RecaptchaClient creation error: \(String(describing: error.errorMessage)).")
      }
    }
  }
}
```

### Execute and get a token (Swift)

Adapted (not in the official docs): `print(token)` is replaced with a comment, so the token is sent to your backend for assessment instead of being written to the log.

```swift
guard let recaptchaClient = recaptchaClient else {
  print("RecaptchaClient creation failed.")
  return
}
Task {
  do {
    let token = try await recaptchaClient.execute(withAction: RecaptchaAction.login)
    // Send the token to your backend to create an assessment. Do not log the token.
  } catch let error as RecaptchaError {
    print(error.errorMessage)
  }
}
```

### Set a timeout

Adapted (not in the official docs): `print(token)` is replaced with a comment, so the token is sent to your backend for assessment instead of being written to the log.

```swift
  Task {
    do {
      let token = try await recaptchaClient.execute(
        withAction: RecaptchaAction.login,
        withTimeout: 10000)
      // Send the token to your backend to create an assessment. Do not log the token.
    } catch let error as RecaptchaError {
      print(error.errorMessage)
    }
  }
```

### Migrate from `getClient` to `fetchClient`

```swift
// Migrate from getClient
func initializeWithGetClient() {
  Task {
    do {
      self.recaptchaClient = try await Recaptcha.getClient(withSiteKey: "KEY_ID")
    } catch let error as RecaptchaError {
        print("RecaptchaClient creation error: \(String(describing: error.errorMessage)).")
    }
  }
}

// Migrate to fetchClient
func initializeWithFetchClient() {
  Task {
    do {
      self.recaptchaClient = try await Recaptcha.fetchClient(withSiteKey: "KEY_ID")
    } catch let error as RecaptchaError {
        print("RecaptchaClient creation error: \(String(describing: error.errorMessage)).")
    }
  }
}
```

## Notes

- Prerequisites: set the minimum SDK of your app to iOS 15 (reCAPTCHA supports both iPhone and iPad devices); prepare your environment for Fraud Defense; create a reCAPTCHA key for the iOS app platform, or copy the ID of an existing iOS key from the Google Cloud console, with `projects.keys.list`, or with `gcloud recaptcha keys list`; have a GitHub account; read the Apple privacy details.
- SDK download: CocoaPods (`pod "RecaptchaEnterprise", "18.10.0-beta01"`); Swift Package Manager with the package URL `https://github.com/GoogleCloudPlatform/recaptcha-enterprise-mobile-sdk` (Xcode asks for a GitHub username and a personal access token with the scopes listed in the Xcode Sign In dialog); Flutter (`recaptcha_enterprise_flutter` on pub.dev); React Native (`GoogleCloudPlatform/recaptcha-enterprise-react-native`); or a direct download of the xcframeworks zip (version `v18.10.0-beta01`; add all binaries as static xcframeworks).
- Timeout: set a timeout for the `execute` APIs with `withTimeout` (`10000` in Swift, `10000.0` in Objective-C); a default timeout of 10 seconds is used for consistency.
- Test: reCAPTCHA uses Apple's App Attest as part of its detection engine. If you don't plan to use a testing key with a fixed score for local development, add the **App Attest** capability in Xcode and set the App Attest environment to `production` in the project's `.entitlements` file.
- Source inconsistency: the source sets the minimum SDK to iOS 15 but also shows trailing-closure variants "If your application's minimum OS version is less than 13". The trailing-closure variants are omitted here.
- Warning in the source: upgrade the Fraud Defense iOS Mobile SDK to prevent potential app crashes. SDK versions prior to v18.9.0 cause crashes for users on iOS 27 Beta; upgrade to version 18.9.0 or later.
- Important in the source: take note of the deprecation and decommissioning policy (https://docs.cloud.google.com/recaptcha/docs/deprecation-policy-mobile) and plan to upgrade the SDK on a regular basis.
- `fetchClient` retries initialization over network failures; `execute(timeout)` tries to initialize before returning a token or a `RecaptchaError` if the client is not yet ready.
- SDK initialization can take several seconds; initialize the client as early as possible. You shouldn't make UI elements block on the reCAPTCHA SDK, and `execute()` calls should not block a UI event, such as pressing a button.
- The SDK uses reflection and dynamic code to update detection in deployed apps; the available classes are restricted to a controlled list. reCAPTCHA uses Apple's App Attest as part of detection.
- reCAPTCHA response tokens are assessed and annotated from your backend server, not from the mobile device. To assess the token, create an assessment: https://docs.cloud.google.com/recaptcha/docs/create-assessment-mobile.
- Objective-C: if the app is written in Objective-C, add a dummy Swift file and set "Always Embed Swift Standard Libraries" to `Yes`. The source also shows Objective-C and SwiftUI variants.
- Corrected from the official docs: the Swift `execute` examples (with and without `withTimeout`) write the returned token to the log with `print(token)`. A reCAPTCHA token is a credential that your backend sends in an assessment; printing it can leak it to device logs and log collectors, so the examples replace that line with a comment. Send the token to your backend and create the assessment there (https://docs.cloud.google.com/recaptcha/docs/create-assessment-mobile).
- The Podfile fence uses a `...` elision copied from the source, so it is tagged `text`.
- Source: https://docs.cloud.google.com/recaptcha/docs/instrument-ios-apps (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: this page's source still shows `18.10.0-beta01`, while the release note of December 15, 2026 says "Fraud Defense Mobile SDK v18.10.0 is available for iOS" (reliability and concurrency improvements). The code above is copied from the source. When checked on 2026-12-24, the `18.10.0` tag for Swift Package Manager and the `v18.10.0` xcframeworks zip existed, but CocoaPods listed `18.10.0-beta01` and no `18.10.0`. The SDK README (https://github.com/GoogleCloudPlatform/recaptcha-enterprise-mobile-sdk) says that 18.9.X is the last line to support CocoaPods and that later versions are distributed through Swift Package Manager, so use Swift Package Manager for `18.10.0`.
- Source: https://docs.cloud.google.com/recaptcha/docs/release-notes (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; the iOS SDK v18.10.0 entry)

## Related

- [create-assessment-website.md](./create-assessment-website.md)
- [access-control.md](./access-control.md)
