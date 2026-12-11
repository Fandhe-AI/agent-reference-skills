---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-user-pools-application-other-options.html
---

# Other application options

## Signature / Usage

You might have an existing application UI that you want to integrate with Amazon Cognito authentication. You might even have your own existing authentication pages with a less functional directory setup than Amazon Cognito user pools. You can add or replace an authentication component to an application of this type with Amazon Cognito integrations in AWS SDKs for a variety of programming languages. Some examples follow.

If you create a user pool for this purpose in the Amazon Cognito console, it might not be necessary to have a [user pool domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain.html) that hosts interactive sign-in pages and OpenID Connect (OIDC) services. The process of user pool creation in the console automatically generates a domain for you. You can delete this domain from the **Domain** tab of your user pool. Other options include programmatic creation of Amazon Cognito resources for you application with API requests in AWS SDKs and with the automated-setup options in the AWS Amplify CLI. For more information, see [Integrating Amazon Cognito authentication and authorization with web and mobile apps](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-integrate-apps.html).

### Set up an example React single page application

In this tutorial, you'll create a React single page application where you can test user sign-up, confirmation, and sign-in. React is a JavaScript-based library for web and mobile apps, with a focus on the user interface (UI). This example application demonstrates some basic functions of Amazon Cognito user pools. If you're already experienced in web app development with React, [download the example app from GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javascriptv3/example_code/cognito-identity-provider/scenarios/cognito-developer-guide-react-example).

The following screenshot is of the initial authentication page in the application that you'll create.

To set up this application, your user pool must meet the following requirements:
- Users can sign in with their email address. **Cognito user pool sign-in options**: **Email**.
- Usernames are case insensitive. **User name requirements**: **Make user name case sensitive** is not selected.
- Multi-factor authentication (MFA) isn't required. **MFA enforcement**: **Optional MFA**.
- Your user pool verifies attributes for user-profile confirmation with an email message. **Attributes to verify**: **Send email message, verify email address**.
- Email is the only required attribute. **Required attributes**: **email**.
- Users can sign themselves up in your user pool. **Self-registration**: **Enable self-registration** is selected.
- Your initial app client is a public client that permits sign-in with username and password. **App type**: **Public client**, **Authentication flows**: `ALLOW_USER_PASSWORD_AUTH`.

#### Create an application

To build this application, you must set up a developer environment. The developer environment requirements are:

1. Node.js is installed and updated.

1. Node package manager (npm) is installed and updated to at least version 10.2.3.

1. The environment is accessible on TCP port 5173 in a web browser.

**To create an example React web application**

1. Sign in to your developer environment and navigate to the parent directory for your application.

   ```shell
   cd {{~/path/to/project/folder/}}
   ```

1. Create a new React service.

   ```shell
   npm create vite@latest frontend-client -- --template react-ts
   ```

1. Clone the `cognito-developer-guide-react-example` [project folder](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javascriptv3/example_code/cognito-identity-provider/scenarios/cognito-developer-guide-react-example) from the AWS code examples repository on GitHub.

   ```shell
   cd {{~/some/other/path}}
   ```

   ```shell
   git clone https://github.com/awsdocs/aws-doc-sdk-examples.git
   ```

   ```shell
   cp -r ./aws-doc-sdk-examples/javascriptv3/example_code/cognito-identity-provider/scenarios/cognito-developer-guide-react-example/frontend-client {{~/path/to/project/folder/}}
   ```

1. Navigate to the `src` directory in your project.

   ```shell
   cd {{~/path/to/project/folder/}}frontend-client/src
   ```

1. Edit `config.json` and replace the following values:

   1. Replace `YOUR_AWS_REGION` with an AWS Region code. For example: `us-east-1`.

   1. Replace `YOUR_COGNITO_USER_POOL_ID` with the ID of the user pool that you have designated for testing. For example: `us-east-1_EXAMPLE`. The user pool must be in the AWS Region that you entered in the previous step.

   1. Replace `YOUR_COGNITO_APP_CLIENT_ID` with the ID of the app client that you have designated for testing. For example: `1example23456789`. The app client must be in the user pool from the previous step.

1. If you want to access your example application from an IP other than `localhost`, edit `package.json` and change the line `"dev": "vite",` to `"dev": "vite --host 0.0.0.0",`.

1. Install your application.

   ```shell
   npm install
   ```

1. Launch the application.

   ```shell
   npm run dev
   ```

1. Access the application in a web browser at `http://localhost:5173` or `http://[IP address]:5173`.

1. Sign up a new user with a valid email address.

1. Retrieve the confirmation code from your email message. Enter the confirmation code into the application.

1. Sign in with your username and password.

#### Creating a React developer environment with Amazon Lightsail

A quick way to get started with this application is to create a virtual cloud server with Amazon Lightsail. 

With Lightsail, you can quickly create a small server instance that comes preconfigured with the prerequisites for this example application. You can SSH to your instance with a browser-based client, and connect to the web server at a public or private IP address.

**To create a Lightsail instance for this example application**

1. Go to the [Lightsail console](https://lightsail.aws.amazon.com/ls/webapp/). If prompted, enter your AWS credentials.

1. Choose **Create instance**.

1. For **Select a platform**, choose **Linux/Unix**.

1. For **Select a blueprint**, choose **Node.js**.

1. Under **Identify your instance**, give your development environment a friendly name.

1. Choose **Create instance**.

1. After Lightsail has created your instance, select it and from the **Connect** tab, choose **Connect using SSH**.

1. An SSH session opens in a browser window. Run `node -v` and `npm -v` to confirm that your instance was provisioned with Node.js and the minimum npm version of 10.2.3.

1. Proceed to [configure your React application](https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-user-pools-application-other-options.html#getting-started-test-application-react).

### Set up an example Android app with Flutter

In this tutorial, you'll create a mobile application in Android Studio where you can emulate a device and test user sign-up, confirmation, and sign-in. This example application creates a basic Amazon Cognito user pools mobile client for Android in Flutter. If you're already experienced in mobile app development with Flutter, [download the example app from GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/kotlin/usecases/cognito_flutter_mobile_app).

The following screenshot shows the app running on a virtual Android device.

To set up this application, you user pool must meet the following requirements:
- Users can sign in with their email address. **Cognito user pool sign-in options**: **Email**.
- Usernames are case insensitive. **User name requirements**: **Make user name case sensitive** is not selected.
- Multi-factor authentication (MFA) isn't required. **MFA enforcement**: **Optional MFA**.
- Your user pool verifies attributes for user-profile confirmation with an email message. **Attributes to verify**: **Send email message, verify email address**.
- Email is the only required attribute. **Required attributes**: **email**.
- Users can sign themselves up in your user pool. **Self-registration**: **Enable self-registration** is selected.
- Your initial app client is a public client that permits sign-in with username and password. **App type**: **Public client**, **Authentication flows**: `ALLOW_USER_PASSWORD_AUTH`.

#### Create an application

**To create an example Android app**

1. Install [Android studio](https://developer.android.com/studio) and [command-line tools](https://developer.android.com/tools).

1. In Android Studio, install the [Flutter plugin](https://docs.flutter.dev/get-started/editor?tab=androidstudio).

1. Create a new Android Studio project from the contents of the `cognito_flutter_mobile_app` directory in [this example app](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/kotlin/usecases/cognito_flutter_mobile_app).

   1. Edit `assets/config.json` and replace `<<YOUR USER POOL ID>>` and `<< YOUR CLIENT ID>>` with the IDs of your user pool and app client.

1. Install [Flutter](https://docs.flutter.dev/get-started/install).

   1. Add Flutter to your PATH variable.

   1. Accept licenses with the following command.

      `flutter doctor --android-licenses`

   1. Verify your Flutter environment and install any missing components.

      `flutter doctor`

      1. If any components are missing, run `flutter doctor -v` to learn how to fix the issue.

   1. Change to the directory of your new Flutter project and install dependencies.

      1. Run `flutter pub add amazon_cognito_identity_dart_2`.

   1. Run `flutter pub add flutter_secure_storage`.

1. Create a virtual Android device.

   1. In the Android studio GUI, create a new device with the [device manager](https://developer.android.com/studio/run/managing-avds).

   1. In the CLI, run `flutter emulators --create --name android-device`.

1. Launch your virtual Android device.

   1. In the Android Studio GUI, select the start ![Play button icon with a blue triangle pointing to the right.](https://docs.aws.amazon.com/cognito/latest/developerguide/images/cognito-getting-started-android-virtual-device-start.png) icon next to your virtual device.

   1. In the CLI, run `flutter emulators --launch android-device`.

1. Launch your app on your virtual device.

   1. In the Android Studio GUI, select the deploy ![Green play button icon representing a start or play action.](https://docs.aws.amazon.com/cognito/latest/developerguide/images/cognito-getting-started-android-app-start.png) icon.

   1. In the CLI, run `flutter run`.

1. Navigate to your running virtual device in Android Studio.

1. Sign up a new user with a valid email address.

1. Retrieve the confirmation code from your email message. Enter the confirmation code into the application.

1. Sign in with your username and password.

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-user-pools-application-other-options.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-user-pools-application-other-options.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists at the start of pages and sections are omitted; links to in-page anchors that have no heading in this skill page are written as absolute links to the source page; list markers `+` are written as `-`; the wording is unchanged.
- Omitted: the figures (images) of the source page are not reproduced; the sentences that refer to them are kept.
- Distinction: this page describes Amazon Cognito user pools as an AWS service. For a TypeScript authentication library see the `better-auth` skill, for Supabase Auth the `supabase` skill, and for Google Cloud Identity Platform the `gcp-security` skill.

## Related

- [README](./README.md)
- [Your first sign-in: an end-to-end walkthrough](./get-started-first-sign-in.md)
- [Create a new application in the Amazon Cognito console](./getting-started-user-pools-application.md)
- [Add more features and security options to your user pool](./user-pool-next-steps.md)
- [Add social sign-in to your user pool](./tutorial-create-user-pool-social-idp.md)
- [Add a SAML 2.0 identity provider](./tutorial-create-user-pool-saml-idp.md)
- [Guided setup options for Amazon Cognito](./cognito-guided-setup.md)
