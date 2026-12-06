---
source: https://docs.aws.amazon.com/lambda/latest/dg/with-secrets-manager.html
---

# Use Secrets Manager secrets in Lambda Event Functions

## Signature / Usage

AWS Secrets Manager helps you manage credentials, API keys, and other secrets that your Lambda Event Functions need. You have two main approaches for retrieving secrets in your Lambda Event Functions, both offering better performance and lower costs compared to retrieving secrets directly using the AWS SDK:
- **AWS parameters and secrets Lambda extension** - A runtime-agnostic solution that provides a simple HTTP interface for retrieving secrets
- **Powertools for AWS Lambda parameters utility** - A code-integrated solution that supports multiple providers (Secrets Manager, Parameter Store, AppConfig) with built-in transformations

Both approaches maintain local caches of secrets, eliminating the need for your function to call Secrets Manager for every invocation. When your function requests a secret, the cache is checked first. If the secret is available and hasn't expired, it's returned immediately. Otherwise, it's retrieved from Secrets Manager, cached, and returned. This caching mechanism results in faster response times and reduced costs by minimizing API calls.

### Choosing an approach

Consider these factors when choosing between the extension and PowerTools:

Use the AWS parameters and secrets Lambda extension when:  
- You want a runtime-agnostic solution that works with any Lambda runtime
- You prefer not to add code dependencies to your function
- You only need to retrieve secrets from Secrets Manager or Parameter Store

Use Powertools for AWS Lambda parameters utility when:  
- You want an integrated development experience with your application code
- You need support for multiple providers (Secrets Manager, Parameter Store, AppConfig)
- You want built-in data transformations (JSON parsing, base64 decoding)
- You're using Python, TypeScript, Java, or .NET runtimes

### When to use Secrets Manager with Lambda

Common scenarios for using Secrets Manager with Lambda include:
- Storing database credentials that your function uses to connect to Amazon RDS or other databases
- Managing API keys for external services your function calls
- Storing encryption keys or other sensitive configuration data
- Rotating credentials automatically without needing to update your function code

### Using the AWS parameters and secrets Lambda extension

The AWS parameters and secrets Lambda extension uses a simple HTTP interface compatible with any Lambda runtime. By default, it caches secrets for 300 seconds (5 minutes) and can hold up to 1,000 secrets. You can [customize these settings with environment variables](https://docs.aws.amazon.com/lambda/latest/dg/with-secrets-manager.html#lambda-secrets-manager-env-vars).

#### Use Secrets Manager in a Lambda Event Function

This section assumes that you already have a Secrets Manager secret. To create a secret, see [Create an AWS Secrets Manager secret](https://docs.aws.amazon.com/secretsmanager/latest/userguide/create_secret.html).

##### Create the deployment package

Choose your preferred runtime and follow the steps to create a function that retrieves secrets from Secrets Manager. The example function retrieves a secret from Secrets Manager and can be used to access database credentials, API keys, or other sensitive configuration data in your applications.

###### Python

**To create a Python Event Function**

1. Create and navigate to a new project directory. Example:

   ```
   mkdir my_function
   cd my_function
   ```

1. Create a file named `lambda_function.py` with the following code. For `secret_name`, use the name or Amazon Resource Name (ARN) of your secret.

   Adapted (not in the official docs): the line that writes the retrieved secret value to the logs (`print(f"Retrieved secret: {secret}")`) is removed; the secret name is passed through `requests` `params` so that it is URL-encoded; `raise_for_status()` sends a failed retrieval to the error path.

   ```python
   import json
   import boto3
   import requests

   def lambda_handler(event, context):
       try:
           # Replace with the name or ARN of your secret
           secret_name = "{{arn:aws:secretsmanager:us-east-1:111122223333:secret:SECRET_NAME}}"

           # Resolve the session token from the credential provider chain so that this
           # works across all initialization modes, including SnapStart. Resolve inside
           # the handler so the token stays fresh after a SnapStart restore.
           session_token = boto3.Session().get_credentials().get_frozen_credentials().token

           secrets_extension_endpoint = "http://localhost:2773/secretsmanager/get"
           headers = {"X-Aws-Parameters-Secrets-Token": session_token}

           # params URL-encodes the secret name (for example, "+" becomes "%2B")
           response = requests.get(secrets_extension_endpoint, params={"secretId": secret_name}, headers=headers)
           print(f"Response status code: {response.status_code}")

           response.raise_for_status()
           secret = json.loads(response.text)["SecretString"]

           return {
               'statusCode': response.status_code,
               'body': json.dumps({
                   'message': 'Successfully retrieved secret',
                   'secretRetrieved': True
               })
           }

       except Exception as e:
           print(f"Error: {str(e)}")
           return {
               'statusCode': 500,
               'body': json.dumps({
                   'message': 'Error retrieving secret',
                   'error': str(e)
               })
           }
   ```

1. Create a file named `requirements.txt` with this content:

   Adapted (not in the official docs): `boto3` is added to `requirements.txt` so that boto3 and `urllib3` are resolved and packaged together.

   ```
   requests
   boto3
   ```

1. Install the dependencies:

   ```
   pip install -r requirements.txt -t .
   ```

1. Create a .zip file containing all files:

   ```
   zip -r function.zip .
   ```

###### Node.js

**To create a Node.js Event Function**

1. Create and navigate to a new project directory. Example:

   ```
   mkdir my_function
   cd my_function
   ```

1. Create a file named `index.mjs` with the following code. For `secret_name`, use the name or Amazon Resource Name (ARN) of your secret.

   Adapted (not in the official docs): the line that writes the retrieved secret value to the logs (`console.log('Retrieved secret:', secret);`) is removed; the secret name is URL-encoded with `URLSearchParams`; the HTTP status and the presence of `SecretString` are checked so that a failed retrieval goes to the error path.

   ```javascript
   import http from 'http';
   import { fromNodeProviderChain } from '@aws-sdk/credential-providers';

   export const handler = async (event) => {
       try {
           // Replace with the name or ARN of your secret
           const secretName = "{{arn:aws:secretsmanager:us-east-1:111122223333:secret:SECRET_NAME}}";

           // Resolve the session token from the credential provider chain so that this
           // works across all initialization modes, including SnapStart. Resolve inside
           // the handler so the token stays fresh after a SnapStart restore.
           const { sessionToken } = await fromNodeProviderChain()();

           // URLSearchParams URL-encodes the secret name (for example, "+" becomes "%2B")
           const query = new URLSearchParams({ secretId: secretName }).toString();

           const options = {
               hostname: 'localhost',
               port: 2773,
               path: `/secretsmanager/get?${query}`,
               headers: {
                   'X-Aws-Parameters-Secrets-Token': sessionToken
               }
           };

           const response = await new Promise((resolve, reject) => {
               http.get(options, (res) => {
                   let data = '';
                   res.on('data', (chunk) => { data += chunk; });
                   res.on('end', () => {
                       resolve({
                           statusCode: res.statusCode,
                           body: data
                       });
                   });
               }).on('error', reject);
           });

           // http.get does not reject on HTTP error statuses, so check the status and the payload
           if (response.statusCode !== 200) {
               throw new Error(`Secrets extension returned HTTP ${response.statusCode}`);
           }
           const secret = JSON.parse(response.body).SecretString;
           if (secret === undefined) {
               throw new Error('The response does not contain SecretString');
           }

           return {
               statusCode: response.statusCode,
               body: JSON.stringify({
                   message: 'Successfully retrieved secret',
                   secretRetrieved: true
               })
           };
       } catch (error) {
           console.error('Error:', error);
           return {
               statusCode: 500,
               body: JSON.stringify({
                   message: 'Error retrieving secret',
                   error: error.message
               })
           };
       }
   };
   ```

1. Create a .zip file containing the `index.mjs` file:

   ```
   zip -r function.zip index.mjs
   ```

##### Create the Event Function

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose **Create Event Function**.

1. Select **Author from scratch**.

1. For **Function name**, enter **secret-retrieval-demo**.

1. Choose your preferred **Runtime**.

1. Choose **Create Event Function**.

**To upload the deployment package**

1. In the function's **Code** tab, choose **Upload from** and select **.zip file** (for Python and Node.js) or **.jar file** (for Java).

1. Upload the deployment package you created earlier.

1. Choose **Save**.

##### Add the extension

**To add the AWS Parameters and Secrets Lambda extension as a layer**

1. In the function's **Code** tab, scroll down to **Layers**.

1. Choose **Add a layer**.

1. Select **AWS layers**.

1. Choose **AWS-Parameters-and-Secrets-Lambda-Extension**.

1. Select the latest version.

1. Choose **Add**.

##### Add permissions

**To add Secrets Manager permissions to your execution role**

1. Choose the **Configuration** tab, and then choose **Permissions**.

1. Under **Role name**, choose the link to your execution role. This link opens the role in the IAM console.  

1. Choose **Add permissions**, and then choose **Create inline policy**.  

1. Choose the **JSON** tab and add the following policy. For `Resource`, enter the ARN of your secret.

   *JSON*

   ```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Effect": "Allow",
               "Action": "secretsmanager:GetSecretValue",
               "Resource": "{{arn:aws:secretsmanager:us-east-1:{{111122223333}}:secret:SECRET_NAME}}"
           }
       ]
   }
   ```

1. Choose **Next**.

1. Enter a name for the policy.

1. Choose **Create policy**.

##### Test the Event Function

**To test the Event Function**

1. Return to the Lambda console.

1. Select the **Test** tab.

1. Choose **Test**. You should see the following response:  

#### Working with secret rotation

If you rotate secrets frequently, the default 300-second cache duration might cause your function to use outdated secrets. To limit how stale a secret can be, reduce the cache TTL by setting the `SECRETS_MANAGER_TTL` environment variable to a lower value (in seconds). For example, setting it to `60` ensures your function will never use a secret that's more than one minute old. Setting it to `0` disables caching.

Staging labels select which version of the secret is requested; they do not refresh the extension's cache. Within the TTL, the cached value can be returned even after rotation, regardless of the label. To pick a specific version, use the `AWSCURRENT` or `AWSPREVIOUS` staging label in your secret request:

  ```
  secretsmanager/get?secretId=YOUR_SECRET_NAME&versionStage=AWSCURRENT
  ```

Choose the TTL that best balances your needs for performance and freshness. A lower TTL means more frequent calls to Secrets Manager but ensures you're working with the most recent secret values.

### Using the parameters utility from Powertools for AWS Lambda

The parameters utility from Powertools for AWS Lambda provides a unified interface for retrieving secrets from multiple providers including Secrets Manager, parameter store, and AppConfig. It handles caching, transformations, and provides a more integrated development experience compared to the extension approach.

#### Benefits of the parameters utility

- **Multiple providers** - Retrieve parameters from Secrets Manager, Parameter Store, and AppConfig using the same interface
- **Built-in transformations** - Automatic JSON parsing, base64 decoding, and other data transformations
- **Integrated caching** - Configurable caching with TTL support to reduce API calls
- **Type safety** - Strong typing support in TypeScript and other supported runtimes
- **Error handling** - Built-in retry logic and error handling

#### Code examples

The following examples show how to retrieve secrets using the Parameters utility in different runtimes:

**Python**  
For complete examples and setup instructions, see the [Parameters utility documentation](https://docs.aws.amazon.com/powertools/python/latest/utilities/parameters/).
Retrieving secrets from Secrets Manager with Powertools for AWS Lambda Parameters utility.  

```python
from aws_lambda_powertools import Logger
from aws_lambda_powertools.utilities import parameters

logger = Logger()

def lambda_handler(event, context):
    try:
        # Get secret with caching (default TTL: 5 seconds)
        secret_value = parameters.get_secret("my-secret-name")

        # Get secret with custom TTL
        secret_with_ttl = parameters.get_secret("my-secret-name", max_age=300)

        # Get secret and transform JSON
        secret_json = parameters.get_secret("my-json-secret", transform="json")

        logger.info("Successfully retrieved secrets")

        return {
            'statusCode': 200,
            'body': 'Successfully retrieved secrets'
        }

    except Exception as e:
        logger.error(f"Error retrieving secret: {str(e)}")
        return {
            'statusCode': 500,
            'body': f'Error: {str(e)}'
        }
```

**TypeScript**  
For complete examples and setup instructions, see the [Parameters utility documentation](https://docs.aws.amazon.com/powertools/typescript/2.1.1/utilities/parameters/).
Retrieving secrets from Secrets Manager with Powertools for AWS Lambda Parameters utility.  

```typescript
import { Logger } from '@aws-lambda-powertools/logger';
import { getSecret } from '@aws-lambda-powertools/parameters/secrets';
import type { Context } from 'aws-lambda';

const logger = new Logger();

export const handler = async (event: any, context: Context) => {
    try {
        // Get secret with caching (default TTL: 5 seconds)
        const secretValue = await getSecret('my-secret-name');

        // Get secret with custom TTL
        const secretWithTtl = await getSecret('my-secret-name', { maxAge: 300 });

        // Get secret and transform JSON
        const secretJson = await getSecret('my-json-secret', { transform: 'json' });

        logger.info('Successfully retrieved secrets');

        return {
            statusCode: 200,
            body: 'Successfully retrieved secrets'
        };

    } catch (error) {
        logger.error('Error retrieving secret', { error });
        return {
            statusCode: 500,
            body: `Error: ${error}`
        };
    }
};
```

#### Setup and permissions

To use the Parameters utility, you need to:

1. Install Powertools for AWS Lambda for your runtime. For details, see [Powertools for AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/powertools-for-lambda.html).

1. Add the necessary IAM permissions to your function's execution role. Refer to [Managing permissions in AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/lambda-permissions.html) for details.

1. Configure any optional settings through [environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html).

The required IAM permissions are the same as for the extension approach. The utility automatically handles caching and API calls to Secrets Manager based on your configuration.

## Options / Props

### Environment variables

The AWS Parameters and Secrets Lambda extension uses the following default settings. You can override these settings by creating the corresponding [environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html#create-environment-variables). To view the current settings for a function, set `PARAMETERS_SECRETS_EXTENSION_LOG_LEVEL` to `DEBUG`. The extension will log its configuration information to CloudWatch Logs at the start of each function invocation.

| Setting | Default value | Valid values | Environment variable | Details |
| --- | --- | --- | --- | --- |
| HTTP port | 2773 | 1 - 65535 | PARAMETERS\_SECRETS\_EXTENSION\_HTTP\_PORT | Port for the local HTTP server |
| Cache enabled | TRUE | TRUE \| FALSE | PARAMETERS\_SECRETS\_EXTENSION\_CACHE\_ENABLED | Enable or disable the cache |
| Cache size | 1000 | 0 - 1000 | PARAMETERS\_SECRETS\_EXTENSION\_CACHE\_SIZE | Set to 0 to disable caching |
| Secrets Manager TTL | 300 seconds | 0 - 300 seconds | SECRETS\_MANAGER\_TTL | Time-to-live for cached secrets. Set to 0 to disable caching. This variable is ignored if the value for PARAMETERS\_SECRETS\_EXTENSION\_CACHE\_SIZE is 0. |
| Parameter Store TTL | 300 seconds | 0 - 300 seconds | SSM\_PARAMETER\_STORE\_TTL | Time-to-live for cached parameters. Set to 0 to disable caching. This variable is ignored if the value for PARAMETERS\_SECRETS\_EXTENSION\_CACHE\_SIZE is 0. |
| Log level | INFO | DEBUG \| INFO \| WARN \| ERROR \| NONE | PARAMETERS\_SECRETS\_EXTENSION\_LOG\_LEVEL | The level of detail reported in logs for the extension |
| Max connections | 3 | 1 or greater | PARAMETERS\_SECRETS\_EXTENSION\_MAX\_CONNECTIONS | Maximum number of HTTP connections for requests to Parameter Store or Secrets Manager |
| Secrets Manager timeout | 0 (no timeout) | All whole numbers | SECRETS\_MANAGER\_TIMEOUT\_MILLIS | Timeout for requests to Secrets Manager (in milliseconds) |
| Parameter Store timeout | 0 (no timeout) | All whole numbers | SSM\_PARAMETER\_STORE\_TIMEOUT\_MILLIS | Timeout for requests to Parameter Store (in milliseconds) |

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/with-secrets-manager.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/with-secrets-manager.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: Java, csharp, java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Adapted from the official docs: the Python example no longer runs `print(f"Retrieved secret: {secret}")` and the Node.js example no longer runs `console.log('Retrieved secret:', secret);`, because both lines write the value of the secret to Amazon CloudWatch Logs.
- Caution: the inline policy example grants `secretsmanager:GetSecretValue` on one secret ARN; keep `Resource` limited to the secret that the function reads.
- Adapted from the official docs: the Python `requirements.txt` also lists `boto3` (the source lists only `requests`), so that pip resolves boto3 and `urllib3` together; bundling only `requests` and `urllib3` can override the runtime's SDK and cause compatibility problems (see the python-package page of this skill).
- Corrected from the official docs: the official text presents the staging labels as a way to get the latest value; the extension cache is not invalidated by a label, so freshness is controlled by `SECRETS_MANAGER_TTL` and the label only selects the version.
- Mechanical change (MD051): the in-page fragment links (`#lambda-secrets-manager-env-vars`) were made absolute URLs of this page (https://docs.aws.amazon.com/lambda/latest/dg/with-secrets-manager.html#<fragment>); the wording is unchanged.

## Related

- [integrating-other-services](./README.md)
- [lambda-services](./lambda-services.md)
