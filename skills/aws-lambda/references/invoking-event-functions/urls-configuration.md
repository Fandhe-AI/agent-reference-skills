---
source: https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html
---

# Creating and managing Lambda function URLs

## Signature / Usage

A function URL is a dedicated HTTP(S) endpoint for your Lambda Event Function. You can create and configure a function URL through the Lambda console or the Lambda API.

> [!TIP]
> Lambda offers two ways to invoke your function through an HTTP endpoint: function URLs and Amazon API Gateway. If you're not sure which is the best method for your use case, see [Select a method to invoke your Lambda Event Function using an HTTP request](https://docs.aws.amazon.com/lambda/latest/dg/furls-http-invoke-decision.html).

When you create a function URL, Lambda automatically generates a unique URL endpoint for you. Once you create a function URL, its URL endpoint never changes. Function URL endpoints have the following format:

```
https://<url-id>.lambda-url.<region>.on.aws
```

> [!NOTE]
> Function URLs are not supported in all AWS regions. To check availability, see [AWS Regional Services](https://builder.aws.com/build/capabilities/explore?tab=service-feature) and filter by `Feature Name = Function URLs`.

Function URLs are dual stack-enabled, supporting IPv4 and IPv6. After you configure a function URL for your function, you can invoke your function through its HTTP(S) endpoint by using a web browser, curl, Postman, or any HTTP client.

> [!NOTE]
> You can access your function URL through the public Internet only. While Lambda Event Functions do support AWS PrivateLink, function URLs do not.

Lambda function URLs use [resource-based policies](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html) for security and access control. Function URLs also support cross-origin resource sharing (CORS) configuration options.

You can apply function URLs to any function alias, or to the `$LATEST` unpublished function version. You can't add a function URL to any other function version.

To add a function URL to a [durable function](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html), set the function's durable execution timeout to 1,800 seconds (30 minutes) or less.

The following section show how to create and manage a function URL using the Lambda console, AWS CLI, and CloudFormation template. For a step-by-step tutorial on using function URLs as webhook endpoints, see [Tutorial: Creating a webhook endpoint using a Lambda function URL](https://docs.aws.amazon.com/lambda/latest/dg/urls-webhook-tutorial.html).

**Topics**
- [Creating a function URL (console)](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html#create-url-console)
- [Creating a function URL (AWS CLI)](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html#create-url-cli)
- [Adding a function URL to a CloudFormation template](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html#urls-cfn)
- [Cross-origin resource sharing (CORS)](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html#urls-cors)
- [Throttling function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html#urls-throttling)
- [Deactivating function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html#urls-deactivating)
- [Deleting function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html#w2aac15c51c77c55)
- [Control access to Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-auth.html)
- [Invoking Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-invocation.html)
- [Monitoring Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-monitoring.html)
- [Select a method to invoke your Lambda Event Function using an HTTP request](https://docs.aws.amazon.com/lambda/latest/dg/furls-http-invoke-decision.html)
- [Tutorial: Creating a webhook endpoint using a Lambda function URL](https://docs.aws.amazon.com/lambda/latest/dg/urls-webhook-tutorial.html)

### Creating a function URL (console)

Follow these steps to create a function URL using the console.

#### To create a function URL for an existing function

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the name of the Event Function that you want to create the function URL for.

1. Choose the **Configuration** tab, and then choose **Function URL**.

1. Choose **Create function URL**.

1. For **Auth type**, choose **AWS\_IAM** or **NONE**. For more information about function URL authentication, see [Access control](https://docs.aws.amazon.com/lambda/latest/dg/urls-auth.html).

1. (Optional) Select **Configure cross-origin resource sharing (CORS)**, and then configure the CORS settings for your function URL. For more information about CORS, see [Cross-origin resource sharing (CORS)](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html#urls-cors).

1. Choose **Save**.

This creates a function URL for the `$LATEST` unpublished version of your function. The function URL appears in the **Function overview** section of the console.

#### To create a function URL for an existing alias

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the name of the Event Function with the alias that you want to create the function URL for.

1. Choose the **Aliases** tab, and then choose the name of the alias that you want to create the function URL for.

1. Choose the **Configuration** tab, and then choose **Function URL**.

1. Choose **Create function URL**.

1. For **Auth type**, choose **AWS\_IAM** or **NONE**. For more information about function URL authentication, see [Access control](https://docs.aws.amazon.com/lambda/latest/dg/urls-auth.html).

1. (Optional) Select **Configure cross-origin resource sharing (CORS)**, and then configure the CORS settings for your function URL. For more information about CORS, see [Cross-origin resource sharing (CORS)](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html#urls-cors).

1. Choose **Save**.

This creates a function URL for your function alias. The function URL appears in the console's **Function overview** section for your alias.

#### To create a new function with a function URL

**To create a new Event Function with a function URL (console)**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose **Create Event Function**.

1. Under **Basic information**, do the following:

   1. For **Function name**, enter a name for your function, such as **my-function**.

   1. For **Runtime**, choose the language runtime that you prefer, such as **Node.js 24**.

   1. For **Architecture**, choose either **x86\_64** or **arm64**.

   1. Expand **Permissions**, then choose whether to create a new execution role or use an existing one.

1. Expand **Advanced settings**, and then select **Function URL**.

1. For **Auth type**, choose **AWS\_IAM** or **NONE**. For more information about function URL authentication, see [Access control](https://docs.aws.amazon.com/lambda/latest/dg/urls-auth.html).

1. (Optional) Select **Configure cross-origin resource sharing (CORS)**. By selecting this option during function creation, your function URL allows requests from all origins by default. You can edit the CORS settings for your function URL after creating the function. For more information about CORS, see [Cross-origin resource sharing (CORS)](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html#urls-cors).

1. Choose **Create Event Function**.

This creates a new function with a function URL for the `$LATEST` unpublished version of the function. The function URL appears in the **Function overview** section of the console.

### Creating a function URL (AWS CLI)

To create a function URL for an existing Lambda Event Function using the AWS Command Line Interface (AWS CLI), run the following command:

Adapted (not in the official docs): removed the `// optional` annotations, which are not valid shell, added the line continuation missing after `--auth-type`, and wrote the CLI option as `--cors` (the source's `--cors-config` does not exist) with the value in the CLI shorthand syntax (`AllowOrigins` is a list of strings).

```
aws lambda create-function-url-config \
    --function-name {{my-function}} \
    --qualifier {{prod}} \
    --auth-type {{AWS_IAM}} \
    --cors {{AllowOrigins=https://example.com}}
```

This adds a function URL to the **prod** qualifier for the function **my-function**. For more information about these configuration parameters, see [CreateFunctionUrlConfig](https://docs.aws.amazon.com/lambda/latest/api/API_CreateFunctionUrlConfig.html) in the API reference.

> [!NOTE]
> To create a function URL by using the AWS CLI, the function must already exist.

### Adding a function URL to a CloudFormation template

To add an `AWS::Lambda::Url` resource to your CloudFormation template, use the following syntax:

#### JSON

```
{
  "Type" : "AWS::Lambda::Url",
  "Properties" : {
      "AuthType" : String,
      "Cors" : Cors,
      "Qualifier" : String,
      "TargetFunctionArn" : String
    }
}
```

#### YAML

```
Type: AWS::Lambda::Url
Properties: 
  AuthType: String
  Cors: 
    Cors
  Qualifier: String
  TargetFunctionArn: String
```

#### Parameters
- (Required) `AuthType` – Defines the type of authentication for your function URL. Possible values are either `AWS_IAM` or `NONE`. To restrict access to authenticated users only, set to `AWS_IAM`. To bypass IAM authentication and allow any user to make requests to your function, set to `NONE`.
- (Optional) `Cors` – Defines the [CORS settings](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html#urls-cors) for your function URL. To add `Cors` to your `AWS::Lambda::Url` resource in CloudFormation, use the following syntax.

**Example AWS::Lambda::Url.Cors (JSON)**

  ```
  {
    "AllowCredentials" : Boolean,
    "AllowHeaders" : [ String, ... ],
    "AllowMethods" : [ String, ... ],
    "AllowOrigins" : [ String, ... ],
    "ExposeHeaders" : [ String, ... ],
    "MaxAge" : Integer
  }
  ```
**Example AWS::Lambda::Url.Cors (YAML)**

  ```
    AllowCredentials: Boolean
    AllowHeaders: 
      - String
    AllowMethods: 
      - String
    AllowOrigins: 
      - String
    ExposeHeaders: 
      - String
    MaxAge: Integer
  ```
- (Optional) `Qualifier` – The alias name.
- (Required) `TargetFunctionArn` – The name or Amazon Resource Name (ARN) of the Lambda Event Function. Valid name formats include the following:
  - **Function name** – `my-function`
  - **Function ARN** – `arn:aws:lambda:us-west-2:123456789012:function:my-function`
  - **Partial ARN** – `123456789012:function:my-function`

### Cross-origin resource sharing (CORS)

To define how different origins can access your function URL, use [cross-origin resource sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS). We recommend configuring CORS if you intend to call your function URL from a different domain. Lambda supports the following CORS headers for function URLs.

| CORS header | CORS configuration property | Example values |
| --- | --- | --- |
| [Access-Control-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Access-Control-Allow-Origin) | `AllowOrigins` | `*` (allow all origins)<br />`https://www.example.com`<br />`http://localhost:60905` |
| [Access-Control-Allow-Methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Access-Control-Allow-Methods) | `AllowMethods` | `GET`, `POST`, `DELETE`, `*` |
| [Access-Control-Allow-Headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Access-Control-Allow-Headers) | `AllowHeaders` | `Date`, `Keep-Alive`, `X-Custom-Header` |
| [Access-Control-Expose-Headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Access-Control-Expose-Headers) | `ExposeHeaders` | `Date`, `Keep-Alive`, `X-Custom-Header` |
| [Access-Control-Allow-Credentials](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Access-Control-Allow-Credentials) | `AllowCredentials` | `TRUE` |
| [Access-Control-Max-Age](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Access-Control-Max-Age) | `MaxAge` | `5` (default), `300` |

When you configure CORS for a function URL using the Lambda console or the AWS CLI, Lambda automatically adds the CORS headers to all responses through the function URL. Alternatively, you can manually add CORS headers to your function response. If there are conflicting headers, the expected behavior depends on the type of request:
- For preflight requests such as OPTIONS requests, the configured CORS headers on the function URL take precedence. Lambda returns only these CORS headers in the response.
- For non-preflight requests such as GET or POST requests, Lambda returns both the configured CORS headers on the function URL, as well as the CORS headers returned by the function. This can result in duplicate CORS headers in the response. You may see an error similar to the following: `The 'Access-Control-Allow-Origin' header contains multiple values '*, *', but only one is allowed`.

In general, we recommend configuring all CORS settings on the function URL, rather than sending CORS headers manually in the function response.

### Throttling function URLs

Throttling limits the rate at which your function processes requests. This is useful in many situations, such as preventing your function from overloading downstream resources, or handling a sudden surge in requests.

You can throttle the rate of requests that your Lambda Event Function processes through a function URL by configuring reserved concurrency. Reserved concurrency limits the number of maximum concurrent invocations for your function. Your function's maximum request rate per second (RPS) is equivalent to 10 times the configured reserved concurrency. For example, if you configure your function with a reserved concurrency of 100, then the maximum RPS is 1,000.

Whenever your function concurrency exceeds the reserved concurrency, your function URL returns an HTTP `429` status code. If your function receives a request that exceeds the 10x RPS maximum based on your configured reserved concurrency, you also receive an HTTP `429` error. For more information about reserved concurrency, see [Configuring reserved concurrency for an Event Function](https://docs.aws.amazon.com/lambda/latest/dg/configuration-concurrency.html).

### Deactivating function URLs

In an emergency, you might want to reject all traffic to your function URL. To deactivate your function URL, set the reserved concurrency to zero. This throttles all requests to your function URL, resulting in HTTP `429` status responses. To reactivate your function URL, delete the reserved concurrency configuration, or set the configuration to an amount greater than zero.

### Deleting function URLs

When you delete a function URL, you can't recover it. Creating a new function URL results in a different URL address.

> [!NOTE]
> If you delete a function URL with auth type `NONE`, Lambda doesn't automatically delete the associated resource-based policy. If you want to delete this policy, you must manually do so.

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the name of the Event Function.

1. Choose the **Configuration** tab, and then choose **Function URL**.

1. Choose **Delete**.

1. Enter the word *delete* into the field to confirm the deletion.

1. Choose **Delete**.

> [!NOTE]
> When you delete a function that has a function URL, Lambda asynchronously deletes the function URL. If you immediately create a new function with the same name in the same account, it is possible that the original function URL is mapped to the new function instead of deleted.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.
- Mechanical change (MD051): the in-page fragment links (`#create-url-cli`, `#create-url-console`, `#urls-cfn`, `#urls-cors`, `#urls-deactivating`, `#urls-throttling`, `#w2aac15c51c77c55`) were made absolute URLs of this page (https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html#<fragment>); the wording is unchanged.
- Adapted from the official docs: the source `create-function-url-config` command marks `--qualifier` and `--cors-config` (the `create-function-url-config` option is `--cors`) with `// optional` (a trailing `\ // optional` breaks the line continuation), lacks the `\` after `--auth-type`, and writes the CORS value as `{{{AllowOrigins="https://example.com"}}}`; the annotations were removed, the continuation added, and the value written as the shorthand `AllowOrigins=https://example.com` (`Cors.AllowOrigins` is a list of strings in the Lambda API reference). Both `--qualifier` and `--cors` remain optional.
- Distance: the `AWS::Lambda::Url` template syntax is an AWS CloudFormation resource; CloudFormation itself is covered by the aws-cloudformation skill, and other serverless platforms' HTTP endpoints by `cloudflare-workers`, `vercel` (Functions) and `gcp-run` (Cloud Run functions).

## Related

- [invoking-event-functions](./README.md)
- [invocation-recursion](./invocation-recursion.md)
- [urls-auth](./urls-auth.md)
