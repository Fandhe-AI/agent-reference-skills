---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/lex-bot-example.html
---

# Building an Amazon Lex chatbot

## Signature / Usage

You can create an Amazon Lex chatbot within a web application to engage your web site visitors. An Amazon Lex chatbot is functionality that performs on-line chat conversation with users without providing direct contact with a person. For example, the following illustration shows an Amazon Lex chatbot that engages a user about booking a hotel room.

The Amazon Lex chatbot created in this AWS tutorial is able to handle multiple languages. For example, a user who speaks French can enter French text and get back a response in French.

Likewise, a user can communicate with the Amazon Lex chatbot in Italian.

This AWS tutorial guides you through creating an Amazon Lex chatbot and integrating it into a Node.js web application. The AWS SDK for JavaScript (v3) is used to invoke these AWS services:
- Amazon Lex
- Amazon Comprehend
- Amazon Translate

**Cost to complete:** The AWS services included in this document are included in the [AWS Free Tier](https://aws.amazon.com/free/?all-free-tier.sort-by=item.additionalFields.SortRank&all-free-tier.sort-order=asc).

**Note:** Be sure to terminate all of the resources you create while going through this tutorial to ensure that you’re not charged.

### Prerequisites

To set up and run this example, you must first complete these tasks:
- Set up the project environment to run these Node TypeScript examples, and install the required AWS SDK for JavaScript and third-party modules. Follow the instructions on[GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javascriptv3/example_code/cross-services/lambda-scheduled-events/README.md).
- Create a shared configurations file with your user credentials. For more information about providing a shared credentials file, see [Shared config and credentials files](https://docs.aws.amazon.com/sdkref/latest/guide/file-format.html) in the *AWS SDKs and Tools Reference Guide*.

> [!IMPORTANT]
> This example uses ECMAScript6 (ES6). This requires Node.js version 13.x or higher. To download and install the latest version of Node.js, see [Node.js downloads.](https://nodejs.org/en/download).
> However, if you prefer to use CommonJS syntax, please refer to [JavaScript ES6/CommonJS syntax](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/sdk-example-javascript-syntax.html).

### Create the AWS resources

This tutorial requires the following resources.
- An unauthenticated IAM role with attached permissions to:
  - Amazon Comprehend
  - Amazon Translate
  - Amazon Lex

You can create this resources manually, but we recommend provisioning these resources using AWS CloudFormation as described in this tutorial.

#### Create the AWS resources using CloudFormation

CloudFormation enables you to create and provision AWS infrastructure deployments predictably and repeatedly. For more information about CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/).

To create the CloudFormation stack using the AWS CLI:

1. Install and configure the AWS CLI following the instructions in the [AWS CLI User Guide](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html).

1. Create a file named `setup.yaml` in the root directory of your project folder, and copy the content [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/javascriptv3/example_code/cross-services/lex-bot/setup.yaml) into it.

> [!NOTE]
> The CloudFormation template was generated using the AWS CDK available [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/resources/cdk/lex_bot_example_iam_unauth_role). For more information about the AWS CDK, see the [AWS Cloud Development Kit (AWS CDK) Developer Guide](https://docs.aws.amazon.com/cdk/latest/guide/).

1. Run the following command from the command line, replacing {{STACK\_NAME}} with a unique name for the stack.

> [!IMPORTANT]
> The stack name must be unique within an AWS Region and AWS account. You can specify up to 128 characters, and numbers and hyphens are allowed.

   ```javascript
   aws cloudformation create-stack --stack-name STACK_NAME --template-body file://setup.yaml --capabilities CAPABILITY_IAM
   ```

   For more information on the `create-stack` command parameters, see the [AWS CLI Command Reference guide](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/create-stack.html), and the [CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-cli-creating-stack.html).

   To view the resources created, open the Amazon Lex console, choose the stack, and select the **Resources** tab.

### Create an Amazon Lex bot

> [!IMPORTANT]
> Use V1 of the the Amazon Lex console to create the bot. This exmaple does not work with bots created using V2.

The first step is to create an Amazon Lex chatbot by using the Amazon Web Services Management Console. In this example, the Amazon Lex **BookTrip** example is used. For more information, see [Book Trip](https://docs.aws.amazon.com/lex/latest/dg/ex-book-trip.html).
- Sign in to the Amazon Web Services Management Console and open the Amazon Lex console at [Amazon Web Services Console](https://console.aws.amazon.com/lex/).
- On the Bots page, choose **Create**.
- Choose **BookTrip** blueprint (leave the default bot name **BookTrip**).
- Fill in the default settings and choose **Create** (the console shows the **BookTrip** bot). On the Editor tab, review the details of the preconfigured intents.
- Test the bot in the test window. Start the test by typing *I want to book a hotel room*.
- Choose **Publish** and specify an alias name (you will need this value when using the AWS SDK for JavaScript).

> [!NOTE]
> You need to reference the **bot name** and the **bot alias** in your JavaScript code.

### Create the HTML

Create a file named `index.html`. Copy and paste the code below in to `index.html`. This HTML references `main.js`. This is a bundled version of index.js, which includes the required AWS SDK for JavaScript modules. You'll create this file in [Create the HTML](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/lex-bot-example.html#lex-bot-example-html). `index.html` also references `style.css`, which adds the styles.

```html
<!doctype html>
<head>
  <title>Amazon Lex - Sample Application (BookTrip)</title>
  <link type="text/css" rel="stylesheet" href="style.css" />
</head>

<body>
  <h1 id="title">Amazon Lex - BookTrip</h1>
  <p id="intro">
    This multiple language chatbot shows you how easy it is to incorporate
    <a
      href="https://aws.amazon.com/lex/"
      title="Amazon Lex (product)"
      target="_new"
      >Amazon Lex</a
    >
    into your web apps. Try it out.
  </p>
  <div id="conversation"></div>
  <input
    type="text"
    id="wisdom"
    size="80"
    value=""
    placeholder="J'ai besoin d'une chambre d'hôtel"
  />
  <br />
  <button onclick="createResponse()">Send Text</button>
  <script type="text/javascript" src="./main.js"></script>
</body>
```

This code is also available [here on GitHub](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/resources/cdk#running-a-cdk-app).

### Create the browser script

Create a file named `index.js`. Copy and paste the code below into `index.js`. Import the required AWS SDK for JavaScript modules and commands. Create clients for Amazon Lex, Amazon Comprehend, and Amazon Translate. Replace {{REGION}} with AWS Region, and {{IDENTITY\_POOL\_ID}} with the ID of the identity pool you created in the [Create the AWS resources](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/lex-bot-example.html#lex-bot-provision-resources). To retrieve this identity pool ID, open the identity pool in the Amazon Cognito console, choose **Edit identity pool**, and choose **Sample code** in the side menu. The identity pool ID is shown in red text in the console.

First, create a `libs` directory create the required service client objects by creating three files, `comprehendClient.js`, `lexClient.js`, and `translateClient.js`. Paste the appropriate code below into each, and replace {{REGION}} and {{IDENTITY\_POOL\_ID}} in each file.

> [!NOTE]
> Use the ID of the Amazon Cognito identity pool you created in [Create the AWS resources using CloudFormation](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/lex-bot-example.html#lex-bot-example-resources-cli).

```javascript
import { CognitoIdentityClient } from "@aws-sdk/client-cognito-identity";
import { fromCognitoIdentityPool } from "@aws-sdk/credential-provider-cognito-identity";
import { ComprehendClient } from "@aws-sdk/client-comprehend";

const REGION = "REGION";
const IDENTITY_POOL_ID = "IDENTITY_POOL_ID"; // An Amazon Cognito Identity Pool ID.

// Create an Amazon Comprehend service client object.
const comprehendClient = new ComprehendClient({
  region: REGION,
  credentials: fromCognitoIdentityPool({
    client: new CognitoIdentityClient({ region: REGION }),
    identityPoolId: IDENTITY_POOL_ID,
  }),
});

export { comprehendClient };
```

```javascript
import { CognitoIdentityClient } from "@aws-sdk/client-cognito-identity";
import { fromCognitoIdentityPool } from "@aws-sdk/credential-provider-cognito-identity";
import { LexRuntimeServiceClient } from "@aws-sdk/client-lex-runtime-service";

const REGION = "REGION";
const IDENTITY_POOL_ID = "IDENTITY_POOL_ID"; // An Amazon Cognito Identity Pool ID.

// Create an Amazon Lex service client object.
const lexClient = new LexRuntimeServiceClient({
  region: REGION,
  credentials: fromCognitoIdentityPool({
    client: new CognitoIdentityClient({ region: REGION }),
    identityPoolId: IDENTITY_POOL_ID,
  }),
});

export { lexClient };
```

```javascript
import { CognitoIdentityClient } from "@aws-sdk/client-cognito-identity";
import { fromCognitoIdentityPool } from "@aws-sdk/credential-provider-cognito-identity";
import { TranslateClient } from "@aws-sdk/client-translate";

const REGION = "REGION";
const IDENTITY_POOL_ID = "IDENTITY_POOL_ID"; // An Amazon Cognito Identity Pool ID.

// Create an Amazon Translate service client object.
const translateClient = new TranslateClient({
  region: REGION,
  credentials: fromCognitoIdentityPool({
    client: new CognitoIdentityClient({ region: REGION }),
    identityPoolId: IDENTITY_POOL_ID,
  }),
});

export { translateClient };
```

This code is available [here on GitHub.](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javascriptv3/example_code/cross-services/lex-bot/src/libs).

Next, create an `index.js` file, and paste the code below into it.

Replace {{BOT\_ALIAS}} and {{BOT\_NAME}} with the alias and name of your Amazon Lex bot respectively, and {{USER\_ID}} with a user id. The `createResponse` asynchronous function does the following:
- Takes the text inputted by the user into the browser and uses Amazon Comprehend to determine its language code.
- Takes the language code and uses Amazon Translate to translate the text into English.
- Takes the translated text and uses Amazon Lex to generate a response.
- Posts the response to the browser page.

Adapted (not in the official docs): the reply from Amazon Lex is translated from English back to the detected language code with a second `TranslateTextCommand` so that the response is in the input language as described at the top of the page; `handletext` no longer posts to the undefined Spring MVC endpoint `../text` (the tutorial creates no such backend, so the request would fail); it calls `loadNewItems()` directly so the example runs in the browser alone.

```html
import { DetectDominantLanguageCommand } from "@aws-sdk/client-comprehend";
import { TranslateTextCommand } from "@aws-sdk/client-translate";
import { PostTextCommand } from "@aws-sdk/client-lex-runtime-service";
import { lexClient } from "./libs/lexClient.js";
import { translateClient } from "./libs/translateClient.js";
import { comprehendClient } from "./libs/comprehendClient.js";

let g_text = "";
// Set the focus to the input box.
document.getElementById("wisdom").focus();

function showRequest() {
  const conversationDiv = document.getElementById("conversation");
  const requestPara = document.createElement("P");
  requestPara.className = "userRequest";
  requestPara.appendChild(document.createTextNode(g_text));
  conversationDiv.appendChild(requestPara);
  conversationDiv.scrollTop = conversationDiv.scrollHeight;
}

function showResponse(lexResponse) {
  const conversationDiv = document.getElementById("conversation");
  const responsePara = document.createElement("P");
  responsePara.className = "lexResponse";

  const lexTextResponse = lexResponse;

  responsePara.appendChild(document.createTextNode(lexTextResponse));
  responsePara.appendChild(document.createElement("br"));
  conversationDiv.appendChild(responsePara);
  conversationDiv.scrollTop = conversationDiv.scrollHeight;
}

function handletext(text) {
  g_text = text;
  // The source posts the text to a Spring MVC controller ("../text") that this tutorial never creates;
  // the request is shown directly in the page instead.
  loadNewItems();
}

function loadNewItems() {
  showRequest();

  // Re-enable input.
  const wisdomText = document.getElementById("wisdom");
  wisdomText.value = "";
  wisdomText.locked = false;
}

// Respond to user's input.
const createResponse = async () => {
  // Confirm there is text to submit.
  const wisdomText = document.getElementById("wisdom");
  if (wisdomText?.value && wisdomText.value.trim().length > 0) {
    // Disable input to show it is being sent.
    const wisdom = wisdomText.value.trim();
    wisdomText.value = "...";
    wisdomText.locked = true;
    handletext(wisdom);

    const comprehendParams = {
      Text: wisdom,
    };
    try {
      const data = await comprehendClient.send(
        new DetectDominantLanguageCommand(comprehendParams),
      );
      console.log(
        "Success. The language code is: ",
        data.Languages[0].LanguageCode,
      );
      const languageCode = data.Languages[0].LanguageCode;
      const translateParams = {
        SourceLanguageCode: languageCode,
        TargetLanguageCode: "en", // For example, "en" for English.
        Text: wisdom,
      };
      try {
        const data = await translateClient.send(
          new TranslateTextCommand(translateParams),
        );
        console.log("Success. Translated text: ", data.TranslatedText);
        const lexParams = {
          botName: "BookTrip",
          botAlias: "mynewalias",
          inputText: data.TranslatedText,
          userId: "chatbot", // For example, 'chatbot-demo'.
        };
        try {
          const data = await lexClient.send(new PostTextCommand(lexParams));
          console.log("Success. Response is: ", data.message);
          let msg = data.message;
          if (languageCode !== "en") {
            // Translate the reply back to the language the user wrote in.
            const back = await translateClient.send(
              new TranslateTextCommand({
                SourceLanguageCode: "en",
                TargetLanguageCode: languageCode,
                Text: msg,
              }),
            );
            msg = back.TranslatedText;
          }
          showResponse(msg);
        } catch (err) {
          console.log("Error responding to message. ", err);
        }
      } catch (err) {
        console.log("Error translating text. ", err);
      }
    } catch (err) {
      console.log("Error identifying language. ", err);
    }
  }
};
// Make the function available to the browser.
window.createResponse = createResponse;
```

This code is available [here on GitHub.](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/javascriptv3/example_code/cross-services/lex-bot/src/index.html).

Now use webpack to bundle the `index.js` and AWS SDK for JavaScript modules into a single file, `main.js`.

1. If you haven't already, follow the [Prerequisites](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/lex-bot-example.html#lex-bot-example-prerequisites) for this example to install webpack.

> [!NOTE]
> For information about*webpack*, see [Bundle applications with webpack](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/webpack.html).

1. Run the the following in the command line to bundle the JavaScript for this example into a file called `main.js`:

   Adapted (not in the official docs): `-o main.js` is replaced with `--output-path . --output-filename main.js`, because in webpack 5 `-o` sets the output directory.

   ```javascript
   webpack index.js --mode development --target web --devtool false --output-path . --output-filename main.js
   ```

### Next steps

Congratulations\! You have created a Node.js application that uses Amazon Lex to create an interactive user experience. As stated at the beginning of this tutorial, be sure to terminate all of the resources you create while going through this tutorial to ensure that you’re not charged. You can do this by deleting the CloudFormation stack you created in the [Create the AWS resources](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/lex-bot-example.html#lex-bot-provision-resources) topic of this tutorial, as follows:

1. Open the [CloudFormation console](https://console.aws.amazon.com/cloudformation/home).

1. On the **Stacks** page, select the stack.

1. Choose **Delete**.

For more AWS cross-service examples, see [AWS SDK for JavaScript cross-service examples](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/tutorials.html).

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/lex-bot-example.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/lex-bot-example.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- Mechanical change (MD051): in-page fragment links were made absolute URLs of this page; the wording is unchanged.
- The in-page contents lists ("To build the app:" / "Topics") are omitted because their anchors do not exist as headings (markdownlint MD051); the headings below follow the same order.
- Mechanical change (MD030, MD037, MD039): extra spaces after list markers, inside link text and inside bold markers (`**Save **`) were removed; the wording is unchanged.
- Screenshots and diagrams in the source are not reproduced; the surrounding text is unchanged.
- The CloudFormation step runs `aws cloudformation create-stack ... --capabilities CAPABILITY_IAM`, so the stack creates IAM resources. The template itself is not on this page (it is linked on GitHub); review it before running the command, and delete the stack when finished. The page lists console steps only for deleting resources; no destructive command is added here.
- The CloudFormation template creates an unauthenticated (guest) IAM role for the Amazon Cognito identity pool with access to Amazon Lex, Amazon Comprehend and Amazon Translate, which the browser script uses with `fromCognitoIdentityPool`. This is example-only; for real use, limit the role to the specific bot, actions and resources you need.
- The `aws cloudformation create-stack` fence is tagged `javascript`, the `index.js` listing is tagged `html`, and the source text includes the typos "the the" and "exmaple"; all are kept as written. The page uses the Amazon Lex V1 runtime (`@aws-sdk/client-lex-runtime-service`); bots created with V2 do not work with this example.
- Adapted from the official docs: `handletext` in `index.js` called an XMLHttpRequest `POST` to `../text` ("A Spring MVC controller") that the tutorial never defines; it now calls `loadNewItems()` directly. If you need server-side handling of the text, you must provide your own backend.
- Source inconsistency: the page says a user who writes in French or Italian gets a response in that language, but the script translates the input to English (`TargetLanguageCode: "en"`) and shows the Amazon Lex reply as returned, without translating it back to the detected language; the reply is in the bot's language. The code on this page adds a second `TranslateTextCommand` from `"en"` to the detected language code so that replies are in the input language (marked Adapted). The list item "Posts the response to the browser page." and the rest of the source text are kept as written; with the adapted code, the posted response is the translated reply. The `webpack` command sets `--output-path` and `--output-filename` because `-o` is the output directory in webpack 5.
- Deleting the stack does not delete the **BookTrip** bot that you create in the Amazon Lex console; delete the bot separately.
- Boundary: the CloudFormation stack here comes from AWS CDK; Google Cloud infrastructure as code is covered by the `gcp-iac` skill.

## Related

- [code-examples-subset-with-guidance](./README.md)
- [SDK for JavaScript code examples](./sdk-code-samples.md)
- [Invoking Lambda with API Gateway](./api-gateway-invoking-lambda-example.md)
- [Creating scheduled events to execute AWS Lambda functions](./scheduled-events-invoking-lambda-example.md)
