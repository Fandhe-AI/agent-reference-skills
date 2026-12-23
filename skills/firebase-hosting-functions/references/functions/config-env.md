---
source: https://firebase.google.com/docs/functions/config-env
---

# Configure your environment

Parameterized configuration (`defineString`, `defineSecret`, and others), dotenv files, Cloud Secret Manager, and migration away from `functions.config`.

## Signature / Usage
### Parameterized configuration
Cloud Functions for Firebase provides an interface for defining configuration parameters declaratively inside your codebase. The value of these parameters is available both during function deployment, when setting deployment and runtime options, and during execution. This means that the CLI will block deployment unless all parameters have a valid value.
Adapted (not in the official docs): `export const` is changed to `exports.` to match the `require` calls.
```javascript
const { onRequest } = require('firebase-functions/v2/https');
const { defineInt, defineString } = require('firebase-functions/params');

// Define some parameters
const minInstancesConfig = defineInt('HELLO_WORLD_MININSTANCES');
const welcomeMessage = defineString('WELCOME_MESSAGE');

// To use configured parameters inside the config for a function, provide them
// directly. To use them at runtime, call .value() on them.
exports.helloWorld = onRequest(
  { minInstances: minInstancesConfig },
(req, res) => {
    res.send(`${welcomeMessage.value()}! I am a function.`);
  }
);
```
When deploying a function with parameterized configuration variables, the Firebase CLI first attempts to load their values from local .env files. If they aren't present in those files, the CLI prompts for the values during deployment, pre-filling any default you've set, and then automatically saves them to a `.env` file named `.env.<project_ID>` in your `functions/` directory:
```bash
$ firebase deploy
i  functions: preparing codebase default for deployment
? Enter a string value for ENVIRONMENT: prod
i  functions: Writing new parameter values to disk: .env.projectId
...
$ firebase deploy
i  functions: Loaded environment variables from .env.projectId
```
Depending on your development workflow, it may be useful to add the generated `.env.<project_ID>` file to version control.
#### Parameters in global scope
During deployment, your functions code is loaded and inspected before your parameters have actual values. This means that fetching parameter values during global scope results in deployment failure. For cases where you want to use a parameter to initialize a global value, use the initialization callback `onInit()`. This callback runs before any functions run in production but is not be called during deploy time, so it is a safe place to access a parameter's value.
```javascript
const { GoogleGenerativeAI } = require('@google/generative-ai');
const { defineSecret } = require('firebase-functions/params');
const { onInit } = require('firebase-functions/v2/core');

const apiKey = defineSecret('GOOGLE_API_KEY');

let genAI;
onInit(() => {
  genAI = new GoogleGenerativeAI(apiKey.value());
})
```
If you use parameters of the type `Secret`, note that they are available only in the process of functions that have bound the secret. If a secret is bound only in some functions, check whether `secret.value()` is falsy before using it.
#### CLI prompts and validation
Parameters can be configured with an `Options` object that controls how the CLI will prompt for values. The following example sets options to validate the format of a phone number, to provide a simple selection option, and to populate a selection option automatically from the Firebase project:

Adapted (not in the official docs): the missing `params` and `define*` imports are added, strings split across lines are joined, and `params.PICK_STORAGE_BUCKET` is replaced by `params.BUCKET_PICKER`.
```javascript
const { defineString, defineInt, defineList } = require('firebase-functions/params');
const params = require('firebase-functions/params');

const welcomeMessage = defineString('WELCOME_MESSAGE', {default: 'Hello World',
description: 'The greeting that is returned to the caller of this function'});

const onlyPhoneNumbers = defineString('PHONE_NUMBER', {
  input: {
    text: {
      validationRegex: /\d{3}-\d{3}-\d{4}/,
      validationErrorMessage: "Please enter a phone number in the format XXX-YYY-ZZZZ"
    },
  },
});

const selectedOption = defineString('PARITY', {input: params.select(["odd", "even"])});

const memory = defineInt("MEMORY", {
  description: "How much memory do you need?",
  input: params.select({ "micro": 256, "chonky": 2048 }),
});

const extensions = defineList("EXTENSIONS", {
  description: "Which file types should be processed?",
  input: params.multiSelect(["jpg", "tiff", "png", "webp"]),
});

const storageBucket = defineString('BUCKET', {
  description: "This will automatically populate the selector field with the deploying Cloud Project's storage buckets",
  input: params.BUCKET_PICKER,
});
```
#### Parameters as runtime options
Additionally, if you need to compare against a parameter in order to know what option to pick, you'll need to use built-in comparators instead of checking the value:

Adapted (not in the official docs): the `params` import is added, and `export const` is changed to `exports.`.
```javascript
const { onRequest } = require('firebase-functions/v2/https');
const params = require('firebase-functions/params');
const environment = params.defineString('ENVIRONMENT', {default: 'dev'});

// use built-in comparators
const minInstancesConfig = environment.equals('PRODUCTION').thenElse(10, 1);
exports.helloWorld = onRequest(
  { minInstances: minInstancesConfig },
  (req, res) => {
    //...
```
Parameters used only at runtime are read with `.value()`.
#### Secret parameters
Secret parameters must be bound to individual functions that should have access to them:

Adapted (not in the official docs): `export const` is changed to `exports.` to match the `require` calls.
```javascript
const { onRequest } = require('firebase-functions/v2/https');
const { defineSecret } = require('firebase-functions/params');
const discordApiKey = defineSecret('DISCORD_API_KEY');

exports.postToDiscord = onRequest(
  { secrets: [discordApiKey] },
  (req, res) => {
  const apiKey = discordApiKey.value();
    //...
```
Because the values of secrets are hidden until execution of the function, you cannot use them while configuring your function.
#### Structured JSON secrets
```javascript
const { onRequest } = require('firebase-functions/v2/https');
const { defineJsonSecret } = require('firebase-functions/params');

// Define a single secret to hold all configuration for some API
const someApiConfig = defineJsonSecret('SOMEAPI_CONFIG');

exports.myApi = onRequest(
  { secrets: [someApiConfig] },
  (req, res) => {
    // someApiConfig.value() automatically parses the JSON secret
    const { apiKey, webhookSecret, clientId } = someApiConfig.value();

    // Now you can use apiKey, webhookSecret, clientId
    // ...
  }
);
```
To create the `SOMEAPI_CONFIG` secret, you would set its value in Secret Manager to a JSON string like:
```json
{
  "apiKey": "key_...",
  "webhookSecret": "secret_...",
  "clientId": "client_..."
}
```
### Environment variables (dotenv)
To configure your environment this way, create a `.env` file in your project, add the desired variables, and deploy:
```text
# Directory layout:
#   my-project/
#     firebase.json
#     functions/
# .env
#       package.json
#       index.js
```
```text
PLANET=Earth
AUDIENCE=Humans
```
```bash
firebase deploy --only functions
# ...
# i functions: Loaded environment variables from .env.
# ...
```
```javascript
// Responds with "Hello Earth and Humans"
exports.hello = onRequest((request, response) => {
  response.send(`Hello ${process.env.PLANET} and ${process.env.AUDIENCE}`);
});
```
If you need an alternative set of environment variables for your Firebase projects (such as staging vs production), create a `.env.\<project or [alias](https://firebase.google.com/docs/cli#project_aliases)\>` file and write your project-specific environment variables there. The environment variables from `.env` and project-specific `.env` files (if they exist) will be included in all deployed functions.
### Secret Manager from the CLI
1. From the root of your local project directory, run the following command:

   ```
   firebase functions:secrets:set SECRET_NAME
   ```

2. Enter a value for SECRET_NAME.

   The CLI echoes a success message and warns that you must deploy functions for the change to take effect.
3. Before deploying, make sure your functions code allows the function to access the secret using the `secrets` option:

   ```
   const { onRequest } = require('firebase-functions/v2/https');

   exports.processPayment = onRequest(
     { secrets: ["SECRET_NAME"] },
     (req, res) => {
       const myBillingService = initializeBillingService(
         // reference the secret value
         process.env.SECRET_NAME
       );
       // Process the payment
     }
   );
   ```

4. Deploy Cloud Functions:

   ```
   firebase deploy --only functions
   ```
### Migrate from `functions.config`
The `functions.config` API is deprecated will be decommissioned in March 2027. **After that date, deployments with `functions.config` will fail.**

To prevent deployment failures, migrate your configuration to Cloud Secret Manager using the Firebase CLI. This is strongly recommended as the most efficient and secure way to migrate your configuration.

   Use the `config export` command to export your existing environment config to a new secret in Cloud Secret Manager:
```bash
$ firebase functions:config:export
```
Then bind the new secret with `defineJsonSecret` (see [Upgrade 1st gen Node.js functions to 2nd gen](./2nd-gen-upgrade.md)) and deploy.
### Built-in Firebase configuration
`process.env.FIREBASE_CONFIG` provides the Firebase project config info.

This configuration is applied automatically when you initialize the Firebase Admin SDK with no arguments.
### Reserved environment variables
Some environment variable keys are reserved for internal use. Do not use any of these keys in your `.env` files:

Keys starting with `X_GOOGLE_`, `EXT_`, or `FIREBASE_`, and `CLOUD_RUNTIME_CONFIG`, `ENTRY_POINT`, `GCP_PROJECT`, `GCLOUD_PROJECT`, `GOOGLE_CLOUD_PROJECT`, `FUNCTION_TRIGGER_TYPE`, `FUNCTION_NAME`, `FUNCTION_MEMORY_MB`, `FUNCTION_TIMEOUT_SEC`, `FUNCTION_IDENTITY`, `FUNCTION_REGION`, `FUNCTION_TARGET`, `FUNCTION_SIGNATURE_TYPE`, `K_SERVICE`, `K_REVISION`, `PORT`, `K_CONFIGURATION`.
### Managing secrets
- Whenever you set a new value for a secret, you must redeploy all functions that reference that secret for them to pick up the latest value.
- If you delete a secret, make sure that none of your deployed functions references that secret. Functions that use a secret value that has been deleted will fail silently.

Adapted (not in the official docs): the official block omits the `firebase` command name on the `access`, `destroy`, `get`, and `prune` lines; it is added.
```
# Change the value of an existing secret
firebase functions:secrets:set SECRET_NAME

# Set secret from file
firebase functions:secrets:set SECRET_NAME --data-file file.json

# Validate secret value as json
cat file.json | firebase functions:secrets:set SECRET_NAME --format=json

# Pipe from stdin and set secret
cat file.json | firebase functions:secrets:set SECRET_NAME --format=json

# View the value of a secret
firebase functions:secrets:access SECRET_NAME

# Destroy a secret
firebase functions:secrets:destroy SECRET_NAME

# View all secret versions and their state
firebase functions:secrets:get SECRET_NAME

# Automatically clean up all secrets that aren't referenced by any of your functions
firebase functions:secrets:prune
```
For the `access` and `destroy` commands, you can provide the optional version parameter to manage a particular version. For example:

Adapted (not in the official docs): the `firebase` command name is added, and the optional version is written without brackets and quoted.
```
firebase functions:secrets:access "SECRET_NAME@VERSION"
```
### Billing
Secret Manager allows 6 active secret [versions](https://cloud.google.com/secret-manager/docs/overview#version) at no cost. This means that you can have 6 secrets per month in a Firebase project at no cost.

Secret Manager allows 10,000 unbilled monthly access operations on a secret. Function instances read only the secrets specified in their `secrets` option every time they cold start. If you have a lot of function instances reading a lot of secrets, your project may exceed this allowance, at which point you'll be charged $0.03 per 10,000 access operations.
### Emulator overrides
When using a local Cloud Functions emulator, you can override environment variables for your project by setting up a `.env.local` file. Contents of `.env.local` take precedence over `.env` and the project-specific `.env` file.

The Cloud Functions emulator supports the use of secrets to [store and access sensitive configuration information](#secret-manager-from-the-cli). By default, the emulator tries to access your production secrets using [application default credentials](https://cloud.google.com/docs/authentication/production). In certain situations like CI environments, the emulator might fail to access secret values due to permission restrictions.

Similar to Cloud Functions emulator support for environment variables, you can override secrets values by setting up a `.secret.local` file. This makes it straightforward for you to test your functions locally, especially if you don't have access to the secret value.

## Options / Props
### Parameter types
| Type | Function |
|---|---|
| Secret | `defineSecret` |
| String | `defineString` |
| Boolean | `defineBoolean` |
| Integer | `defineInt` |
| Float | `defineFloat` (see Notes) |
| List (Node.js) | `defineList` |
| JSON Secret (Node.js) | `defineJsonSecret` |
### Built-in parameters
| Name | Description |
|---|---|
| `projectID` | the Cloud project in which the function is running. |
| `databaseURL` | the URL of the Realtime Database instance associated with the function (if enabled on the Firebase project). |
| `storageBucket` | the Cloud Storage bucket associated with the function (if enabled on the Firebase project). |

## Notes
- `functions.config()` was deprecated in `firebase-functions` 6.0.0 and removed in 7.0.0; the official page still describes removal as upcoming and says new deployments using it fail after March 2027.
- `functions:secrets:destroy` and `functions:secrets:prune` delete secret versions permanently. Check the target project and that no deployed function references the secret.
- Do not put secrets in `.env` files that are committed to source control; use Secret Manager.
- The phone validation regex is not anchored; add `^` and `$` to require an exact match.
- Corrected: some official JavaScript samples use `export const` together with `require`, which fails in both CommonJS (syntax error) and ES modules (`require` is not defined); they use `exports.` here.
- Omitted: the TypeScript and service account file initialization samples, and the `FIREBASE_CONFIG` and multi-environment output listings.
- Adapted: missing `params` and `define*` imports are added, split strings are joined, `params.PICK_STORAGE_BUCKET` becomes `params.BUCKET_PICKER`, `export const` becomes `exports.`, and the missing `firebase` command name is added to the Secret Manager commands.
- The function names in the parameter type table come from the `firebase-functions` 7.4.1 `params` module. `defineFloat` is exported at runtime but marked `@internal` and missing from the type definitions, so calling it is a TypeScript error.
- Adapted: `SECRET_NAME[@VERSION]` is written as `"SECRET_NAME@VERSION"`, because unquoted brackets are a shell glob pattern. `@VERSION` is optional.
- Source: https://firebase.google.com/docs/functions/config-env (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Manage functions](./manage-functions.md)
- [Run functions locally](./local-emulator.md)
- [Upgrade 1st gen Node.js functions to 2nd gen](./2nd-gen-upgrade.md)
