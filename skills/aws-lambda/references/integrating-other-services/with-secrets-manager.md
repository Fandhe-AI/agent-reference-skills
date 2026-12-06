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
- Omitted: the subsection "Use Secrets Manager in a Lambda Event Function" (the deployment packages with the Python and Node.js handlers, function creation, the extension layer, the inline policy and the test), the paragraph that refers to its permissions ("The required IAM permissions are the same as for the extension approach. ..."), and the "Working with secret rotation" section. Both handlers insert the secret name into the `secretId` query string without URL encoding, read `SecretString` without checking the HTTP status code of the response, and log the value of the secret; the rotation section presents the `AWSCURRENT` or `AWSPREVIOUS` staging labels as one of "two options to ensure your function uses the latest secret value" without stating whether a request with `versionStage` bypasses the extension cache. Fixing them would need code or text that is not in the source.
- Mechanical change (MD051): the in-page fragment links (`#lambda-secrets-manager-env-vars`) were made absolute URLs of this page (https://docs.aws.amazon.com/lambda/latest/dg/with-secrets-manager.html#<fragment>); the wording is unchanged.

## Related

- [integrating-other-services](./README.md)
- [lambda-services](./lambda-services.md)
