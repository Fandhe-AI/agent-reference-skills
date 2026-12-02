---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/getting-started-react-native.html
---

# Getting started in React Native

## Signature / Usage

This tutorial shows you how you can create a React Native app using [React Native CLI](https://reactnative.dev/docs/environment-setup).

**This tutorial shows you:**

- How to install and include the AWS SDK for JavaScript version 3 (V3) modules that your project uses.
- How to write code that connects to Amazon Simple Storage Service (Amazon S3) to list Amazon S3 buckets.

### The Scenario

Amazon S3 is a cloud service that enables you to store and retrieve any amount of data at any time, from anywhere on the web. React Native is a development framework that enables you to create mobile applications. This tutorial shows you how you can create a React Native app that connects to Amazon S3 to list buckets.

The app uses the following AWS SDK for JavaScript APIs:

- [`CognitoIdentityClient`](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/client/cognito-identity/) constructor
- [`S3`](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/client/s3/) constructor

### Prerequisite tasks

> [!NOTE]
> If you've already completed any of the following steps through other tutorials or existing configuration, skip those steps.

This section provides the minimal setup needed to complete this tutorial. You shouldn't consider this to be a full setup. For that, see [Set up the SDK for JavaScript](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/setting-up.html).

- Install the following tools:
  - [npm](https://docs.npmjs.com/getting-started/)
  - [Node.js](https://nodejs.org/en/download/)
  - [Xcode](https://developer.apple.com/xcode/) if you're testing on iOS
  - [Android Studio](https://developer.android.com/studio/) if you're testing on Android
- Set up your [React Native development environment](https://reactnative.dev/docs/environment-setup)
- Set up the project environment to run these Node TypeScript examples, and install the required AWS SDK for JavaScript and third-party modules. Follow the instructions on[GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/nodegetstarted/README.md).
- You must establish how your code authenticates with AWS when developing with AWS services. For more information, see [SDK authentication with AWS](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/getting-your-credentials.html).

> [!NOTE]
> Adapted (not in the official docs): the official note recommends **AmazonS3FullAccess** for the IAM role. Do not grant it to the unauthenticated guest role; Step 2 uses a read-only policy instead.

### Step 1: Create an Amazon Cognito Identity Pool

In this exercise, you create and use an Amazon Cognito Identity pool to provide unauthenticated access to your app for the Amazon S3 service. Creating an identity pool also creates two AWS Identity and Access Management (IAM) roles, one to support users authenticated by an identity provider and the other to support unauthenticated guest users.

In this exercise, we will only work with the unauthenticated user role to keep the task focused. You can integrate support for an identity provider and authenticated users later.

**To create an Amazon Cognito Identity pool**

1. Sign in to the AWS Management Console and open the Amazon Cognito console at [Amazon Web Services Console](https://console.aws.amazon.com/cognito/).

1. Choose **Identity Pools** on the console opening page.

1. On the next page, choose **Create new identity pool**.

> [!NOTE]
> If there are no other identity pools, the Amazon Cognito console will skip this page and open the next page instead.

1. In **Configure identity pool trust**, choose **Guest access** for user authentication.

1. In **Configure permissions**, choose **Create a new IAM role** and enter a name (for example, *getStartedReactRole*) in the **IAM role name**.

1. In **Configure properties**, enter a name (for example, *getStartedReactPool*) in **Identity pool name**.

1. In **Review and create**, confirm the selections that you made for your new identity pool. Select **Edit** to return to the wizard and change any settings. When you're done, select **Create identity pool**.

1. Note the identity pool ID and the Region for this newly created identity pool. You need these values to replace {{region}} and {{identityPoolId}} in your browser script.

After you create your Amazon Cognito identity pool, you're ready to add permissions for Amazon S3 that are needed by your React Native app.

### Step 2: Add a Policy to the Created IAM Role

To enable browser script access to Amazon S3 to list Amazon S3 buckets, use the unauthenticated IAM role created for your Amazon Cognito identity pool. This requires you to add an IAM policy to the role. For more information about IAM roles, see [Creating a Role to Delegate Permissions to an AWS Service](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-service.html) in the *IAM User Guide*.

**To add an Amazon S3 policy to the IAM role associated with unauthenticated users**

1. Sign in to the AWS Management Console and open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. In the left navigation pane, choose **Roles**.

1. Choose the name of the role that you want to modify (for example, *getStartedRole*), and then choose the **Permissions** tab.

1. Choose **Add permissions**.

1. Instead of attaching a managed policy, choose **Create inline policy**, switch to the **JSON** tab, and enter a policy limited to the single read-only operation the app uses, scoped to one practice bucket:

   Adapted (not in the official docs): the official step attaches **AmazonS3ReadOnlyAccess**, which is broader than needed; it is replaced with a policy that allows only `s3:ListBucket` on one practice bucket. Unauthenticated guests share one role, so the policy does not grant `s3:ListAllMyBuckets` (it would expose every bucket name in the account) or `CreateBucket` / `DeleteBucket` (any guest could delete buckets). Replace `amzn-s3-demo-bucket` with the name of a bucket created only for this tutorial.

   ```json
   {
     "Version": "2012-10-17",
     "Statement": [
       {
         "Effect": "Allow",
         "Action": ["s3:ListBucket"],
         "Resource": "arn:aws:s3:::amzn-s3-demo-bucket"
       }
     ]
   }
   ```

> [!NOTE]
> You can use this process to enable access to any AWS service.

1. Review and create the policy.

After you create your Amazon Cognito identity pool and add permissions for Amazon S3 to your IAM role for unauthenticated users, you are ready to build the app.

### Step 3: Create app using create-react-native-app

Create a React Native App by running the following command.

Adapted (not in the official docs): the official `npx react-native init ReactNativeApp --npm` no longer creates a project in current React Native (`init` moved out of the core CLI); the community CLI is used instead.

```javascript
npx @react-native-community/cli@latest init ReactNativeApp --pm npm
```

### Step 4: Install the Amazon S3 package and other dependencies

Inside the directory of the project, run the following commands to install the Amazon S3 package.

```javascript
npm install @aws-sdk/client-s3
```

This command installs the Amazon S3 package in your project, and updates `package.json` to list Amazon S3 as a project dependency. You can find information about this package by searching for "@aws-sdk" on the [https://www.npmjs.com/](https://www.npmjs.com/)npm website.

These packages and their associated code are installed in the `node_modules` subdirectory of your project.

For more information about installing Node.js packages, see [Downloading and installing packages locally](https://docs.npmjs.com/downloading-and-installing-packages-locally) and [Creating Node.js modules](https://docs.npmjs.com/creating-node-js-modules) on the [npm (Node.js package manager) website](https://www.npmjs.com/). For information about downloading and installing the AWS SDK for JavaScript, see [Install the SDK for JavaScript](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/setting-up.html#installing-jssdk).

Install other dependencies required for authentication and the polyfills imported in `App.tsx`.

Adapted (not in the official docs): the package list names `@aws-sdk/credential-providers` instead of `@aws-sdk/credential-provider-cognito-identity`, to match the imports in Step 5.

```javascript
npm install @aws-sdk/client-cognito-identity @aws-sdk/credential-providers react-native-get-random-values react-native-url-polyfill
```

### Step 5: Write the React Native code

Add the following code to the `App.tsx`. Replace {{identityPoolId}} and {{region}} with the identity pool ID and Region where your Amazon S3 bucket will be created.

Adapted (not in the official docs): the official `App.tsx` creates and deletes buckets (`CreateBucketCommand` / `DeleteBucketCommand`); this version only lists objects in one practice bucket with `ListObjectsV2Command`, because the guest role is limited to `s3:ListBucket` on that bucket (see Step 2), and it imports `fromCognitoIdentityPool` from `@aws-sdk/credential-providers`.

```javascript
import React, { useCallback, useState } from "react";
import { Button, StyleSheet, Text, View } from "react-native";
import "react-native-get-random-values";
import "react-native-url-polyfill/auto";

import {
  S3Client,
  ListObjectsV2Command,
} from "@aws-sdk/client-s3";
import { fromCognitoIdentityPool } from "@aws-sdk/credential-providers";

// Replace with the practice bucket named in the guest role policy (Step 2).
const BUCKET_NAME = "amzn-s3-demo-bucket";

const client = new S3Client({
  // The AWS Region where the Amazon Simple Storage Service (Amazon S3) bucket will be created. Replace this with your Region.
  region: "us-east-1",
  credentials: fromCognitoIdentityPool({
    // Replace the value of 'identityPoolId' with the ID of an Amazon Cognito identity pool in your Amazon Cognito Region.
    identityPoolId: "us-east-1:edbe2c04-7f5d-469b-85e5-98096bd75492",
    // Replace the value of 'region' with your Amazon Cognito Region.
    clientConfig: { region: "us-east-1" },
  }),
});

enum MessageType {
  SUCCESS = 0,
  FAILURE = 1,
  EMPTY = 2,
}

const App = () => {
  const [msg, setMsg] = useState<{ message: string; type: MessageType }>({
    message: "",
    type: MessageType.EMPTY,
  });

  const listObjects = useCallback(async () => {
    setMsg({ message: "", type: MessageType.EMPTY });

    try {
      const { Contents = [] } = await client.send(
        new ListObjectsV2Command({ Bucket: BUCKET_NAME }),
      );
      setMsg({
        message: Contents.map((o) => o.Key).join(", ") || "No objects found.",
        type: MessageType.SUCCESS,
      });
    } catch (e) {
      console.error(e);
      setMsg({
        message: e instanceof Error ? e.message : "Unknown error",
        type: MessageType.FAILURE,
      });
    }
  }, []);

  return (
    <View style={styles.container}>
      {msg.type !== MessageType.EMPTY && (
        <Text
          style={
            msg.type === MessageType.SUCCESS
              ? styles.successText
              : styles.failureText
          }
        >
          {msg.message}
        </Text>
      )}
      <View>
        <Button color="#68a0cf" title="List Objects" onPress={listObjects} />
      </View>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: "center",
    justifyContent: "center",
  },
  successText: {
    color: "green",
  },
  failureText: {
    color: "red",
  },
});

export default App;
```

The code first imports required React, React Native, and AWS SDK dependencies.

Inside the function App:

- The S3Client object is created, specifying the credentials using Amazon Cognito Identity Pool created earlier.
- The method `listObjects` lists the objects in the practice bucket.
- The React Native View displays a button that lists the objects in the practice bucket and the result or error message.

The full JavaScript page is available [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/reactnative/ReactNativeApp/App.tsx).

### Step 6: Run the Example

> [!NOTE]
> Remember to sign in\! If you are using IAM Identity Center to authenticate, remember to sign in using the AWS CLI `aws sso login` command.

Adapted (not in the official docs): only `ios` and `android` are listed because the Community CLI project from Step 3 has no `web` script.

To run the example, run `ios` or `android` command using npm.

Here is an example output of running `ios` command on macOS.

```javascript
$ npm run ios

> ReactNativeApp@0.0.1 ios /Users/trivikr/workspace/ReactNativeApp
> react-native run-ios

info Found Xcode workspace "ReactNativeApp.xcworkspace"
info Launching iPhone 11 (iOS 14.2)
info Building (using "xcodebuild -workspace ReactNativeApp.xcworkspace -configuration Debug -scheme ReactNativeApp -destination id=706C1A97-FA38-407D-AD77-CB4FCA9134E9")
success Successfully built the app
info Installing "/Users/trivikr/Library/Developer/Xcode/DerivedData/ReactNativeApp-cfhmsyhptwflqqejyspdqgjestra/Build/Products/Debug-iphonesimulator/ReactNativeApp.app"
info Launching "org.reactjs.native.example.ReactNativeApp"

success Successfully launched the app on the simulator
```

Here is an example output of running `android` command on macOS.

```javascript
$ npm run android

> ReactNativeApp@0.0.1 android
> react-native run-android

info Running jetifier to migrate libraries to AndroidX. You can disable it using "--no-jetifier" flag.
Jetifier found 970 file(s) to forward-jetify. Using 12 workers...
info Starting JS server...
info Launching emulator...
info Successfully launched emulator.
info Installing the app...

> Task :app:stripDebugDebugSymbols UP-TO-DATE
Compatible side by side NDK version was not found.

> Task :app:installDebug
02:18:38 V/ddms: execute: running am get-config
02:18:38 V/ddms: execute 'am get-config' on 'emulator-5554' : EOF hit. Read: -1
02:18:38 V/ddms: execute: returning
Installing APK 'app-debug.apk' on 'Pixel_3a_API_30_x86(AVD) - 11' for app:debug
02:18:38 D/app-debug.apk: Uploading app-debug.apk onto device 'emulator-5554'
02:18:38 D/Device: Uploading file onto device 'emulator-5554'
02:18:38 D/ddms: Reading file permission of /Users/trivikr/workspace/ReactNativeApp/android/app/build/outputs/apk/debug/app-debug.apk as: rw-r--r--
02:18:40 V/ddms: execute: running pm install -r -t "/data/local/tmp/app-debug.apk"
02:18:41 V/ddms: execute 'pm install -r -t "/data/local/tmp/app-debug.apk"' on 'emulator-5554' : EOF hit. Read: -1
02:18:41 V/ddms: execute: returning
02:18:41 V/ddms: execute: running rm "/data/local/tmp/app-debug.apk"
02:18:41 V/ddms: execute 'rm "/data/local/tmp/app-debug.apk"' on 'emulator-5554' : EOF hit. Read: -1
02:18:41 V/ddms: execute: returning
Installed on 1 device.

Deprecated Gradle features were used in this build, making it incompatible with Gradle 7.0.
Use '--warning-mode all' to show the individual deprecation warnings.
See https://docs.gradle.org/6.2/userguide/command_line_interface.html#sec:command_line_warnings

BUILD SUCCESSFUL in 6s
27 actionable tasks: 2 executed, 25 up-to-date
info Connecting to the development server...
8081
info Starting the app on "emulator-5554"...
Starting: Intent { cmp=com.reactnativeapp/.MainActivity }
```

Click **List Objects**. The command will be sent to Amazon S3, and the object keys or an error message will be displayed.

### Possible Enhancements

Here are variations on this application you can use to further explore using the AWS SDK for JavaScript in a React Native app.

- Add a button to list the objects in a bucket.
- Add a button to put text object into a bucket.
- Integrate an external identity provider like Facebook or Amazon to use with the authenticated IAM role.

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/getting-started-react-native.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/getting-started-react-native.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- Adapted from the official docs: the guest role gets an inline policy limited to `s3:ListBucket` on one practice bucket (not `s3:ListAllMyBuckets`, which would expose all bucket names in the account). The official text recommends **AmazonS3FullAccess** (Prerequisite note) and attaches **AmazonS3ReadOnlyAccess** (Step 2); both were replaced. The official app creates and deletes buckets; because every unauthenticated guest shares one IAM role, allowing `CreateBucket` / `DeleteBucket` would let any guest delete buckets created by others, so the app lists objects in the practice bucket instead.
- Create and delete operations must be authorized by a trusted backend (for example, authenticated identities with per-user scoping), not granted to the unauthenticated guest role.
- Adapted from the official docs: Step 4 installs `@aws-sdk/credential-providers`, `react-native-get-random-values` and `react-native-url-polyfill` (the official list named `@aws-sdk/credential-provider-cognito-identity`), matching the imports in Step 5.
- Adapted (not in the official docs): the `App.tsx` example was rewritten to call `ListObjectsV2Command` on one practice bucket instead of the official create / delete bucket operations, to match the read-only guest policy.
- Adapted (not in the official docs): Step 3 uses `npx @react-native-community/cli@latest init ReactNativeApp --pm npm` because `npx react-native init` no longer creates projects in current React Native.
- Adapted (not in the official docs): the official text also lists a `web` command; the Community CLI project has no `web` script (`npm run web` fails with Missing script), so it is omitted.
- Boundary: the Amazon S3 here is AWS. Cloudflare R2, Google Cloud Storage and Supabase Storage are covered by the `cloudflare-storage`, `gcp-storage` and `supabase` skills.

## Related

- [get-started](./README.md)
- [Get started in the browser](./getting-started-browser.md)
