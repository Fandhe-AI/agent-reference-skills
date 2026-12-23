---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-integrate-apps.html
---

# Integrating Amazon Cognito authentication and authorization with web and mobile apps

## Signature / Usage

Implementation of Amazon Cognito is a mix of AWS Management Console or AWS SDK administrative tools, and SDK libraries in applications. The Amazon Cognito console is the visual interface for setup and management of your Amazon Cognito user pools and identity pools.

The lowest-effort integration you can create with Amazon Cognito user pools is with [managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-terms.html#terms-managedlogin). Managed login is a ready-to-use web-based sign-in application for quick testing and deployment of Amazon Cognito user pools. User pool authentication with managed login requires OpenID Connect (OIDC) libraries that direct users to hosted sign-in pages. In this series of user-interactive and redirect web endpoints, Amazon Cognito handles the flow of authentication, including third-party sign-in, multi-factor authentication (MFA), and choosing an authentication flow. Your application only has to process the authentication outcome that Amazon Cognito returns in the response.

You can also add an AWS SDK to your application, custom-build authentication interfaces, and invoke API operations for authentication and authorization of your users. [AWS Amplify](https://docs.amplify.aws/) is an AWS service for building full-stack applications, with Amazon Cognito authentication in the back end.

To build your own sign-in interface in a JavaScript app without Amplify, use the Amazon Cognito Identity SDK for JavaScript. For more information, see [Authentication with the Amazon Cognito Identity SDK for JavaScript](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-integrate-apps.html#cognito-integrate-apps-identity-js).

For example, your app might invoke managed login for user sign-in, then call the token endpoint from your app code to exchange your user's authorization code for tokens. Then your app must interpret and store your user's tokens, and present them in the appropriate context for authentication and authorization. Amplify adds guided integration tools with built-in functions for these processes.

You can also build your Amazon Cognito resources entirely in code. Identity pools don't have the same managed authentication options as user pools—for access to AWS credentials in your applications, implement identity pools operations in imported SDK modules. To get started with your own custom-built application code, visit the Amazon Cognito [code examples](https://docs.aws.amazon.com/cognito/latest/developerguide/service_code_examples.html) for [AWS SDKs](https://aws.amazon.com/developer/tools/). For integration with the Amazon Cognito as an OpenID Connect identity provider, use [OpenID Connect developer tools](https://openid.net/certified-open-id-developer-tools/).

Before you use Amazon Cognito authentication and authorization, choose an app platform and prepare your code to integrate with the service. For available platforms for AWS SDKs, see [Authentication with AWS SDKs](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-integrate-apps.html#amazon-cognito-authentication-with-sdks). The AWS CLI is a command-line SDK for Amazon Cognito and other AWS services, and is a valuable place to begin to familiarize yourself with Amazon Cognito API operations and their syntax.

> [!NOTE]
> Some components of Amazon Cognito can be configured only with the API. For example, you can only set a user pool [custom SMS or email sender](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-custom-sender-triggers.html) Lambda trigger with a request that updates the `LambdaConfig` property of the [UserPool](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_UserPoolType.html) class in a [CreateUserPool](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateUserPool.html) or [UpdateUserPool](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_UpdateUserPool.html) API request.

The Amazon Cognito user pools API shares its namespace with several classes of API operations. One class configures user pools and their processes, identity providers and users. Another includes unauthenticated operations for your users in a public client to sign in, sign out, and manage their profiles. The final class of API operations performs user operations that you authorize with your own AWS credentials in a confidential server-side client. You must know your intended app architecture before you begin to implement app code. For more information, see [Understanding API, OIDC, and managed login pages authentication](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-public-server-side.html#user-pools-API-operations).

### Authentication with AWS Amplify

AWS Amplify is a complete solution for building web and mobile applications. With Amplify, you can connect to existing resources with the Amplify libraries, or you can create and configure new resources with the Amplify command line interface (CLI). Amplify also has connected UI components like [Authenticator](https://ui.docs.amplify.aws/react/connected-components/authenticator) for setup and customization of the sign-in and sign-up experience in your app.

To use Amplify authentication features in your front-end app, see the following documentation by platform.
- [Amplify authentication for React](https://docs.amplify.aws/react/start/)
- [Amplify authentication for React Native](https://docs.amplify.aws/react-native/start/)
- [Amplify authentication for Swift (iOS)](https://docs.amplify.aws/swift/start/)
- [Amplify authentication for Android](https://docs.amplify.aws/android/start/)
- [Amplify authentication for Flutter](https://docs.amplify.aws/flutter/start/)

The Amplify libraries are open source and are available on [GitHub](https://github.com/aws-amplify). To learn more about how Amplify Auth implements Amazon Cognito authentication, visit the following libraries.
- [amplify-js](https://github.com/aws-amplify/amplify-js/tree/main/packages/auth)
- [amplify-swift](https://github.com/aws-amplify/amplify-swift/tree/main/Amplify/Categories/Auth)
- [amplify-flutter](https://github.com/aws-amplify/amplify-flutter/tree/main/packages/auth)
- [amplify-android](https://github.com/aws-amplify/amplify-android/tree/main/aws-auth-cognito)

#### Creating a user interface (UI) with Amplify

[User pool managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html) can fulfill the essential needs of an authentication front-end for a web or mobile app. To customize your user interface (UI) beyond the parameters that managed login accommodates, custom-build an application. [Amplify UI](https://ui.docs.amplify.aws/) is a customizable collection of front-end components in a variety of languages.

To get started with your custom authentication component, visit the following documentation for the Authenticator component.
- [Authenticator for Android](https://ui.docs.amplify.aws/android/connected-components/authenticator)
- [Authenticator for Angular](https://ui.docs.amplify.aws/angular/connected-components/authenticator)
- [Authenticator for Flutter](https://ui.docs.amplify.aws/flutter/connected-components/authenticator)
- [Authenticator for React](https://ui.docs.amplify.aws/react/connected-components/authenticator)
- [Authenticator for React Native](https://ui.docs.amplify.aws/react-native/connected-components/authenticator)
- [Authenticator for Swift](https://ui.docs.amplify.aws/swift/connected-components/authenticator)
- [Authenticator for Vue](https://ui.docs.amplify.aws/vue/connected-components/authenticator)

### Authentication with the Amazon Cognito Identity SDK for JavaScript

The Amazon Cognito Identity SDK for JavaScript (`amazon-cognito-identity-js`) signs users in to a user pool from your app's own sign-in interface. It runs in browsers, on Node.js servers, and in React Native apps, and it doesn't depend on Amplify or the AWS SDKs. It supports password and SRP sign-in, passkeys, one-time passwords by email or SMS, MFA, token refresh, and multi-Region replication.

In a browser or mobile app, use an app client without a client secret. On a server, use the `amazon-cognito-identity-js/server` entry, which supports app clients with a client secret and keeps user sessions in HttpOnly cookies.

The SDK doesn't sign users in through managed login, and it doesn't get AWS credentials from an identity pool. For those, use Amplify or an AWS SDK.

For more information, see the following resources:
- [amazon-cognito-identity-js](https://www.npmjs.com/package/amazon-cognito-identity-js) on npm
- [Documentation and examples](https://github.com/aws/amazon-cognito-identity-js) on GitHub
- [Migrating from version 6](https://github.com/aws/amazon-cognito-identity-js#migrating-from-version-6) on GitHub

### Authentication with AWS SDKs

To use a secure back end to build your own identity microservice that interacts with Amazon Cognito, connect to the Amazon Cognito user pools and Amazon Cognito identity pools API with an AWS SDK in the language of your choice.

For details on each API operation, see the [Amazon Cognito user pools API Reference](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_Operations.html) and the [Amazon Cognito API Reference](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/Welcome.html). These documents contain [**See also**](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_InitiateAuth.html#API_InitiateAuth_SeeAlso) sections with resources for using a variety of SDKs in supported platforms.
- [AWS Command Line Interface](https://docs.aws.amazon.com/cli/latest/reference/cognito-idp/index.html#cli-aws-cognito-idp)
- [AWS SDK for .NET](https://docs.aws.amazon.com/sdkfornet/v3/apidocs/items/CognitoIdentityProvider/TCognitoIdentityProviderClient.html)
- [AWS SDK for C\+\+](https://sdk.amazonaws.com/cpp/api/LATEST/aws-cpp-sdk-cognito-idp/html/class_aws_1_1_cognito_identity_provider_1_1_cognito_identity_provider_client.html)
- [AWS SDK for Go](https://docs.aws.amazon.com/sdk-for-go/api/service/cognitoidentityprovider/#CognitoIdentityProvider)
- [AWS SDK for Java V2](https://sdk.amazonaws.com/java/api/latest/software/amazon/awssdk/services/cognitoidentityprovider/CognitoIdentityProviderClient.html)
- [AWS SDK for JavaScript](https://docs.aws.amazon.com/AWSJavaScriptSDK/latest/AWS/CognitoIdentityServiceProvider.html)
- [AWS SDK for PHP V3](https://docs.aws.amazon.com/aws-sdk-php/v3/api/class-Aws.CognitoIdentityProvider.CognitoIdentityProviderClient.html)
- [AWS SDK for Python](https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/cognito-idp.html)
- [AWS SDK for Ruby V3](https://docs.aws.amazon.com/sdk-for-ruby/v3/api/Aws/CognitoIdentityProvider/Client.html)

### Using this service with an AWS SDK

AWS software development kits (SDKs) are available for many popular programming languages. Each SDK provides an API, code examples, and documentation that make it easier for developers to build applications in their preferred language.

| SDK documentation | Code examples | 
| --- | --- | 
| [AWS SDK for C\+\+](https://docs.aws.amazon.com/sdk-for-cpp) | [AWS SDK for C\+\+ code examples](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/cpp) | 
| [AWS CLI](https://docs.aws.amazon.com/cli) | [AWS CLI code examples](https://docs.aws.amazon.com/code-library/latest/ug/cli_2_code_examples.html) | 
| [AWS SDK for Go](https://docs.aws.amazon.com/sdk-for-go) | [AWS SDK for Go code examples](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/gov2) | 
| [AWS SDK for Java](https://docs.aws.amazon.com/sdk-for-java) | [AWS SDK for Java code examples](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javav2) | 
| [AWS SDK for JavaScript](https://docs.aws.amazon.com/sdk-for-javascript) | [AWS SDK for JavaScript code examples](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javascriptv3) | 
| [AWS SDK for Kotlin](https://docs.aws.amazon.com/sdk-for-kotlin) | [AWS SDK for Kotlin code examples](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/kotlin) | 
| [AWS SDK for .NET](https://docs.aws.amazon.com/sdk-for-net) | [AWS SDK for .NET code examples](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/dotnetv3) | 
| [AWS SDK for PHP](https://docs.aws.amazon.com/sdk-for-php) | [AWS SDK for PHP code examples](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/php) | 
| [AWS Tools for PowerShell](https://docs.aws.amazon.com/powershell) | [AWS Tools for PowerShell code examples](https://docs.aws.amazon.com/code-library/latest/ug/powershell_5_code_examples.html) | 
| [AWS SDK for Python v4](https://docs.aws.amazon.com/sdk-for-python) | [AWS SDK for Python v4 code examples](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/pythonv4) | 
| [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/sdk-for-python) | [AWS SDK for Python (Boto3) code examples](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python) | 
| [AWS SDK for Ruby](https://docs.aws.amazon.com/sdk-for-ruby) | [AWS SDK for Ruby code examples](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/ruby) | 
| [AWS SDK for Rust](https://docs.aws.amazon.com/sdk-for-rust) | [AWS SDK for Rust code examples](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/rustv1) | 
| [AWS SDK for SAP ABAP](https://docs.aws.amazon.com/sdk-for-sapabap) | [AWS SDK for SAP ABAP code examples](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/sap-abap) | 
| [AWS SDK for Swift](https://docs.aws.amazon.com/sdk-for-swift) | [AWS SDK for Swift code examples](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/swift) | 

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html

```
GET https://mydomain.auth.us-east-1.amazoncognito.com/oauth2/authorize?
response_type=code&
client_id={{1example23456789}}&
redirect_uri=https://{{www.example.com}}&
state={{abcdefg}}&
scope=openid+profile+aws.cognito.signin.user.admin
```

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-integrate-apps.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-integrate-apps.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-14)
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/sdk-general-information-section.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/sdk-general-information-section.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-14): merged as "Using this service with an AWS SDK" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html (retrieved 2026-12-11): the source page has no code, so the request that starts an authorization code grant at the authorize endpoint, which the page describes as the way that an app invokes managed login, is borrowed.
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link list is omitted; callouts are written as GitHub alerts; list markers `+` are written as `-`; links to anchors within the page are written with the page URL; the wording is unchanged.
- Omitted: the figures (images) of the source page are not reproduced; the sentences that refer to them are kept.
- Omitted: the **Example availability** callout of "Using this service with an AWS SDK", which only tells readers to use a feedback link at the bottom of the source page.
- Distinction: the identity pools operations that this page mentions return temporary AWS credentials; for IAM roles and AWS STS see the `aws-iam` skill. For SDK usage in general see the `aws-sdk-js`, `aws-sdk-python` and `aws-sdk-rust` skills.

## Related

- [README](./README.md)
- [Testing your application locally with AWS Emulator](./cognito-test-locally.md)
- [How authentication works with Amazon Cognito](./cognito-how-to-authenticate.md)
- [Authorization with Amazon Verified Permissions](./amazon-cognito-authorization-with-avp.md)
