---
source: https://docs.cloud.google.com/contact-center/ccai-platform/docs/mobileSDK-overview
---

# CCAI Platform mobile SDKs: Flutter and React Native integration

The CCAI Platform mobile SDKs (Android SDK and iOS SDK) provide voice and chat support inside your iOS or Android app. Besides the native Android SDK guide and iOS SDK guide, you can integrate through Flutter or React Native; the initial steps below are the same for both platforms. Both bridges need a JWT signing API endpoint (see web-sdk-v3-authenticate.md).

## Signature / Usage

### Flutter: run the sample app locally

Requires Flutter, Android Studio, Xcode and Cocoapods. Download and expand the Flutter example ZIP, go to its directory, then:

Adapted (not in the official docs): `cd example || exit 1` stops if the directory is missing, so the following lines do not run in the wrong directory (in an interactive terminal, `exit 1` closes it), and `cp .env.example .env` runs only if `.env` does not exist yet, so an existing `.env` is not overwritten.

```bash
cd example || exit 1
[ -e .env ] || cp .env.example .env
```

Set the environment values in `.env` (for example `API_KEY=your_api_key`, no quotation marks), run `flutter pub get`, update `ujet_company_key`, `ujet_subdomain` and `ujet_company_url` in `android/app/src/main/res/values/strings.xml`, start an Android emulator or iOS simulator, and run `flutter run`.

### Flutter: import the module

Requirements for importing the module, with the platform labels corrected (the source swaps them, see Notes): a JWT signing API endpoint; for Android, your project's `minSdkVersion` must be 21 or later (the Android SDK guide also requires "Android 5.0 (API level 21, Lollipop) or later"); for iOS, your project's deployment target must be iOS 13.0 or later (the iOS SDK guide lists "iOS 12.0+" for the native SDK, see Notes).

Copy `example/lib/ujet` into your project's `lib`; copy `UJETModule.kt`, `Application.kt`, `firebase\MyFirebaseMessagingService.kt` and `firebase\FirebaseTokenManager.kt` from `example/android/app/src/main/kotlin/co/ujet/flutter_example_app` next to your `MainActivity` (change their package declarations); drag `example/ios/Runner/UJETModule.swift` into Xcode. Edit `_getUserData` in `example/lib/ujet/ujet_module.dart` to return the end-user information.

Adapted (not in the official docs): the fixed `identifier` `id1234` is replaced with `authenticatedUserId`, read from `currentAuthenticatedUserId()`, a function your app must define that returns the signed-in user's ID from your authenticated session (not in the official docs); the signature is unchanged, and the method throws a `StateError` when the ID is null or empty, so it returns no end-user data without a signed-in user. If every installation returned `identifier` `id1234`, every end user would be signed as the same CCAI Platform account and see the same chats and history. Replace the other example values the same way; the official docs do not show how to read the session, because that depends on your app's authentication. The identifier that is actually signed should come from your signing server's own authenticated session, not from the value the app sends (not stated in the official docs; see Notes and web-sdk-v3-authenticate.md).

```dart
static Future<Map<String, String?>> _getUserData() async {

final String? authenticatedUserId = currentAuthenticatedUserId();
if (authenticatedUserId == null || authenticatedUserId.isEmpty) {
  throw StateError('No authenticated user');
}

String? name = "John Doe"; // end-user name
String? identifier = authenticatedUserId; // end user identifier
String? email = "jdoe@example.com"; // end user email
String? phone = "+12223334444"; // end user phone

return {
  "name": name,
  "identifier": identifier,
  "email": email,
  "phone": phone
  };
}
```

Implement `signPayload` in `server_api.dart` to get the signed JWT from your server API.

### Flutter: initialize and start

```dart
await UJET.init(key: 'your_ujet_key', baseUrl: 'your_ujet_base_url');
await UJET.start(UjetStartOptions(skipSplashScreen: true));
```

On iOS, if the Co-browse screen is not projected from the agent side, disable the impeller engine by setting this key in `info.plist`:

```xml
<key>FLTEnableImpeller</key>
<false/>
```

Continue with Flutter for Android (https://docs.cloud.google.com/contact-center/ccai-platform/docs/android-flutter) or Flutter for iOS (https://docs.cloud.google.com/contact-center/ccai-platform/docs/ios-flutter).

### React Native: run the sample app

Download and extract `ujet-react-native-example.zip` and follow its README.md. To run the sample's server locally:

Adapted (not in the official docs): the stray closing backticks after `npm start` in the source were removed, `cd server || exit 1` stops if the directory is missing, so the following lines do not run in the wrong directory (in an interactive terminal, `exit 1` closes it), and `cp .env.example .env` runs only if `.env` does not exist yet, so an existing `.env` is not overwritten.

```text
cd server || exit 1
[ -e .env ] || cp .env.example .env
Edit .env
nvm use
npm install
npm start
```

Then run the app in a new terminal opened at the root of the extracted sample (the server keeps running in the first terminal after `npm start`, and that terminal is inside `server`, where `cd app` does not find the app directory; the paths below such as `app/src/native_modules/...` are relative to the extracted root):

Adapted (not in the official docs): `cd app || exit 1` stops if the directory is missing, so the following lines do not run in the wrong directory (in an interactive terminal, `exit 1` closes it).

```bash
cd app || exit 1
nvm use
npm install
bundle install
npx pod-install
```

Update `UJET.initialize({})` in `src/screens/Home.tsx` and `ujet_company_key`, `ujet_subdomain`, `ujet_company_url` in `android/app/src/main/res/values/strings.xml`, run `npm start`, and run the iOS or Android app. If the command fails, specify the simulator, for example `npm run ios -- --simulator="iPhone 15 Pro"`.

### React Native: import the module

Copy `app/src/native_modules/UJETInterfaces.ts`, `app/src/native_modules/UJETNativeModule.ts`, `app/ios/UJETModule.h`, `app/ios/UJETModule.m` and `app/android/src/main/java/com/sampleapp/UJETModule.kt` into your project. In `UJETNativeModule.ts`, remove `import AsyncStorage from '@react-native-async-storage/async-storage';`, update `SIGNING_BASE_URL` to your signing endpoint, and edit `getUserData`.

Adapted (not in the official docs): as in the Flutter example, the fixed `identifier` `id1234` is replaced with `authenticatedUserId`, read from `getAuthenticatedUserId()`, a function your app must define that returns the signed-in user's ID from your authenticated session (not in the official docs); the signature is unchanged, and the function throws an `Error` when the ID is null, undefined or empty, so it returns no end-user data without a signed-in user. If every installation returned `identifier` `id1234`, every end user would be signed as the same CCAI Platform account and see the same chats and history. Replace the other example values the same way; the official docs do not show how to read the session, because that depends on your app's authentication. The identifier that is actually signed should come from your signing server's own authenticated session, not from the value the app sends (not stated in the official docs; see Notes and web-sdk-v3-authenticate.md).

```typescript
async function getUserData({ name: anonymousName }: SignPayloadData): Promise<Object> {
  // fetch the end user information from your application
  const authenticatedUserId = getAuthenticatedUserId();
  if (!authenticatedUserId) {
    throw new Error('No authenticated user');
  }
  return {
    name: 'John Doe',
    identifier: authenticatedUserId,
    email: 'jdoe@example.com',
    phone: '+12223334444'
  }
}
```

Initialize and start (replace `your-key` with the company ID and `your-base-url` with the API endpoint for the CCAI Platform host, for example `https://ccaas-host.uc1.ccaiplatform.com/api/v2/`):

```typescript
import { UJET } from '../path/UJETNativeModule';

UJET.initialize({
  key: 'your-key',
  baseUrl: 'your-base-url'
});

const startUJET = () => {
  UJET.start({
    skipSplashScreen: true
  });
};
```

Continue with React Native for Android (https://docs.cloud.google.com/contact-center/ccai-platform/docs/android-react) or React Native for iOS (https://docs.cloud.google.com/contact-center/ccai-platform/docs/ios-react).

## Notes

- Known issues with Flutter: screenshots are not captured using the screenshot SmartActions (Google is working to fix this); the Co-browse screen is not projected from the agent side during a co-browse session (iOS only; Google recommends disabling the impeller engine).
- Corrected from the official docs: the source states "For Android, your project's deployment target must be iOS 13.0 or later" and "For iOS, your project's `minSdkVersion` must be 21 or later". A deployment target of iOS 13.0 is an iOS setting and `minSdkVersion` is an Android setting, and the Android SDK guide requires "Android 5.0 (API level 21, Lollipop) or later", so the page gives Android `minSdkVersion` 21 and iOS deployment target 13.0.
- Source inconsistency: this page requires an iOS deployment target of "iOS 13.0 or later" for the Flutter module, while the iOS SDK guide's requirements list "iOS 12.0+" for the native iOS SDK. Both are kept as written; the official docs do not say whether the Flutter module needs the higher target.
- Adapted from the official docs: in `_getUserData` (Dart) and `getUserData` (TypeScript), only the literal `id1234` is replaced, with the value of an app-defined accessor (`currentAuthenticatedUserId()` in Dart, `getAuthenticatedUserId()` in TypeScript), and a guard is added that throws when it is null or empty (`StateError` in Dart, `Error` in TypeScript); the signatures and the rest of each sample are unchanged, so the callers in the copied modules keep working.
- The sample `getUserData` / `_getUserData` return hard-coded values; replace them with the signed-in end user's data, and keep the company secret on your server (JWT signing endpoint) rather than in the app. Your signing server should take the identifier from its own authenticated session rather than sign whatever identifier the app sends (not stated in the official docs; see web-sdk-v3-authenticate.md).
- The source says "enter the following code in the terminal" before the Flutter `UJET.init` / `UJET.start` lines; they are Dart code, not shell commands.
- Corrected from the official docs: the React Native server command block ends with `npm start` immediately followed by three stray backticks on the same line; the command is `npm start`. The block is tagged `text` because its line `Edit .env` is an instruction (edit the `.env` file), not a shell command.
- Adapted from the official docs: in both the Flutter and the React Native server blocks, the source's `cp .env.example .env` is `[ -e .env ] || cp .env.example .env`, so running the block again does not replace a `.env` that already holds your values.
- Adapted from the official docs: the source's `cd example`, `cd server` and `cd app` are `cd DIR || exit 1`, so a missing directory stops the block before `cp`, `npm install` or `bundle install` run in the current directory.
- Flutter and React Native are not required; use the Android SDK guide (https://docs.cloud.google.com/contact-center/ccai-platform/docs/android-sdk-guide) or iOS SDK guide (https://docs.cloud.google.com/contact-center/ccai-platform/docs/ios-sdk-guide) for native integration.
- Source: https://docs.cloud.google.com/contact-center/ccai-platform/docs/android-sdk-guide (Android requirements; retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/contact-center/ccai-platform/docs/ios-sdk-guide (iOS requirements; retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/contact-center/ccai-platform/docs/mobileSDK-overview (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [web-sdk-v3-authenticate.md](./web-sdk-v3-authenticate.md)
- [ccaas-sdks.md](./ccaas-sdks.md)
