---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/olap-writing-lambda.html
---

# Writing Lambda functions for S3 Object Lambda Access Points

## Signature / Usage

> [!NOTE]
> As of November 7th, 2025, S3 Object Lambda is available only to existing customers that are currently using the service as well as to select AWS Partner Network (APN) partners. For capabilities similar to S3 Object Lambda, learn more here - [Amazon S3 Object Lambda availability change](https://docs.aws.amazon.com/AmazonS3/latest/userguide/amazons3-ol-change.html).

This section details how to write AWS Lambda functions for use with Amazon S3 Object Lambda Access Points.

To learn about complete end-to-end procedures for some S3 Object Lambda tasks, see the following:
- [Tutorial: Transforming data for your application with S3 Object Lambda](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tutorial-s3-object-lambda-uppercase.html)
- [Tutorial: Detecting and redacting PII data with S3 Object Lambda and Amazon Comprehend](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tutorial-s3-object-lambda-redact-pii.html)
- [Tutorial: Using S3 Object Lambda to dynamically watermark images as they are retrieved](https://aws.amazon.com/getting-started/hands-on/amazon-s3-object-lambda-to-dynamically-watermark-images/?ref=docs_gateway/amazons3/olap-writing-lambda.html)

### Working with `GetObject` requests in Lambda

This section assumes that your Object Lambda Access Point is configured to call the Lambda function for `GetObject`. S3 Object Lambda includes the Amazon S3 API operation, `WriteGetObjectResponse`, which enables the Lambda function to provide customized data and response headers to the `GetObject` caller. 

`WriteGetObjectResponse` gives you extensive control over the status code, response headers, and response body, based on your processing needs. You can use `WriteGetObjectResponse` to respond with the whole transformed object, portions of the transformed object, or other responses based on the context of your application. The following section shows unique examples of using the `WriteGetObjectResponse` API operation.
- **Example 1:** Respond with HTTP status code 403 (Forbidden) 
- **Example 2:** Respond with a transformed image
- **Example 3:** Stream compressed content

**Example 1: Respond with HTTP status code 403 (Forbidden)**

Adapted (not in the official docs): in the Node.js example, `responseType: 'arraybuffer'` was added to the `axios.get` call so that the object body is received as bytes instead of being parsed (for example, as JSON), `decompress: false` stops Axios from automatically decompressing a `Content-Encoding: gzip` object, and the `ContentEncoding` of the source object is passed through; in the Python example, the body is read with `stream=True` and `response.raw.read()` because `response.content` would decompress a gzip object and change the stored bytes (the `Content-Encoding` header is passed through as well).

You can use `WriteGetObjectResponse` to respond with the HTTP status code 403 (Forbidden) based on the content of the object.

#### Python

```python
import boto3
import requests 
from urllib.parse import urlparse, parse_qs

def signed_request_headers(s3_url, user_request_headers):
    # Forward the headers named in X-Amz-SignedHeaders (except Host) from the original request.
    names = parse_qs(urlparse(s3_url).query).get("X-Amz-SignedHeaders", [""])[0].split(";")
    wanted = {n.lower() for n in names if n and n.lower() != "host"}
    return {k: v for k, v in user_request_headers.items() if k.lower() in wanted}

def handler(event, context):
    s3 = boto3.client('s3')

    """
    Retrieve the operation context object from the event. This object indicates where the WriteGetObjectResponse request
    should be delivered and contains a presigned URL in 'inputS3Url' where we can download the requested object from.
    The 'userRequest' object has information related to the user who made this 'GetObject' request to 
    S3 Object Lambda.
    """
    get_context = event["getObjectContext"]
    user_request_headers = event["userRequest"]["headers"]

    route = get_context["outputRoute"]
    token = get_context["outputToken"]
    s3_url = get_context["inputS3Url"]

    # Check for the presence of a 'CustomHeader' header and deny or allow based on that header.
    is_token_present = "SuperSecretToken" in user_request_headers

    if is_token_present:
        # If the user presented our custom 'SuperSecretToken' header, we send the requested object back to the user.
        response = requests.get(s3_url, headers=signed_request_headers(s3_url, user_request_headers), stream=True)
        if response.status_code >= 400:
            # Do not return the error body as a successful object; report the failure to the caller.
            s3.write_get_object_response(RequestRoute=route, RequestToken=token, StatusCode=response.status_code,
                                         ErrorCode="RequestFailure", ErrorMessage="Request to S3 failed")
            return { 'status_code': 200 }
        # response.raw.read() returns the stored bytes without decoding Content-Encoding (response.content would decompress gzip).
        encoding_args = {'ContentEncoding': response.headers['Content-Encoding']} if 'Content-Encoding' in response.headers else {}
        s3.write_get_object_response(RequestRoute=route, RequestToken=token,
                                     Body=response.raw.read(), **encoding_args)
    else:
        # If the token is not present, we send an error back to the user. 
        s3.write_get_object_response(RequestRoute=route, RequestToken=token, StatusCode=403,
        ErrorCode="NoSuperSecretTokenFound", ErrorMessage="The request was not secret enough.")

    # Gracefully exit the Lambda function.
    return { 'status_code': 200 }
```

#### Node.js

```javascript
const { S3 } = require('aws-sdk');
const axios = require('axios').default;

// Forward the headers named in X-Amz-SignedHeaders (except Host) from the original request.
const signedRequestHeaders = (url, userHeaders) => {
    const names = (new URL(url).searchParams.get('X-Amz-SignedHeaders') || '').split(';');
    const wanted = new Set(names.filter((n) => n && n.toLowerCase() !== 'host').map((n) => n.toLowerCase()));
    return Object.fromEntries(Object.entries(userHeaders).filter(([k]) => wanted.has(k.toLowerCase())));
};

exports.handler = async (event) => {
    const s3 = new S3();

    // Retrieve the operation context object from the event. This object indicates where the WriteGetObjectResponse request
    // should be delivered and contains a presigned URL in 'inputS3Url' where we can download the requested object from.
    // The 'userRequest' object has information related to the user who made this 'GetObject' request to S3 Object Lambda.
    const { userRequest, getObjectContext } = event;
    const { outputRoute, outputToken, inputS3Url } = getObjectContext;

    // Check for the presence of a 'CustomHeader' header and deny or allow based on that header.
    const isTokenPresent = Object
        .keys(userRequest.headers)
        .includes("SuperSecretToken");

    if (!isTokenPresent) {
        // If the token is not present, we send an error back to the user. The 'await' in front of the request
        // indicates that we want to wait for this request to finish sending before moving on. 
        await s3.writeGetObjectResponse({
            RequestRoute: outputRoute,
            RequestToken: outputToken,
            StatusCode: 403,
            ErrorCode: "NoSuperSecretTokenFound",
            ErrorMessage: "The request was not secret enough.",
        }).promise();
    } else {
        // If the user presented our custom 'SuperSecretToken' header, we send the requested object back to the user.
        // Again, note the presence of 'await'.
        const presignedResponse = await axios.get(inputS3Url, {
            responseType: 'arraybuffer',
            decompress: false,
            headers: signedRequestHeaders(inputS3Url, userRequest.headers),
        });
        await s3.writeGetObjectResponse({
            RequestRoute: outputRoute,
            RequestToken: outputToken,
            Body: presignedResponse.data,
            ContentEncoding: presignedResponse.headers['content-encoding'],
        }).promise();
    }

    // Gracefully exit the Lambda function.
    return { statusCode: 200 };
}
```

**Example 2: Respond with a transformed image**

When performing an image transformation, you might find that you need all the bytes of the source object before you can start processing them. In this case, your `WriteGetObjectResponse` request returns the whole object to the requesting application in one call.

#### Python

```python
import boto3
import requests 
import io
from PIL import Image
from urllib.parse import urlparse, parse_qs

def signed_request_headers(s3_url, user_request_headers):
    # Forward the headers named in X-Amz-SignedHeaders (except Host) from the original request.
    names = parse_qs(urlparse(s3_url).query).get("X-Amz-SignedHeaders", [""])[0].split(";")
    wanted = {n.lower() for n in names if n and n.lower() != "host"}
    return {k: v for k, v in user_request_headers.items() if k.lower() in wanted}

def handler(event, context):
    """
    Retrieve the operation context object from the event. This object indicates where the WriteGetObjectResponse request
    should be delivered and has a presigned URL in 'inputS3Url' where we can download the requested object from.
    The 'userRequest' object has information related to the user who made this 'GetObject' request to 
    S3 Object Lambda.
    """
    get_context = event["getObjectContext"]
    route = get_context["outputRoute"]
    token = get_context["outputToken"]
    s3_url = get_context["inputS3Url"]
    s3 = boto3.client('s3')

    """
    In this case, we're resizing .png images that are stored in S3 and are accessible through the presigned URL
    'inputS3Url'.
    """
    image_request = requests.get(s3_url, headers=signed_request_headers(s3_url, event["userRequest"]["headers"]))
    if image_request.status_code >= 400:
        # Do not return the error body as a successful object; report the failure to the caller.
        s3.write_get_object_response(RequestRoute=route, RequestToken=token, StatusCode=image_request.status_code,
                                     ErrorCode="RequestFailure", ErrorMessage="Request to S3 failed")
        return {'status_code': 200}
    image = Image.open(io.BytesIO(image_request.content))
    image.thumbnail((256,256), Image.Resampling.LANCZOS)

    transformed = io.BytesIO()
    image.save(transformed, "png")

    # Send the resized image back to the client.
    s3.write_get_object_response(Body=transformed.getvalue(), RequestRoute=route, RequestToken=token)

    # Gracefully exit the Lambda function.
    return { 'status_code': 200 }
```

#### Node.js

```javascript
const { S3 } = require('aws-sdk');
const axios = require('axios').default;
const sharp = require('sharp');

// Forward the headers named in X-Amz-SignedHeaders (except Host) from the original request.
const signedRequestHeaders = (url, userHeaders) => {
    const names = (new URL(url).searchParams.get('X-Amz-SignedHeaders') || '').split(';');
    const wanted = new Set(names.filter((n) => n && n.toLowerCase() !== 'host').map((n) => n.toLowerCase()));
    return Object.fromEntries(Object.entries(userHeaders).filter(([k]) => wanted.has(k.toLowerCase())));
};

exports.handler = async (event) => {
    const s3 = new S3();

    // Retrieve the operation context object from the event. This object indicates where the WriteGetObjectResponse request
    // should be delivered and has a presigned URL in 'inputS3Url' where we can download the requested object from.
    const { userRequest, getObjectContext } = event;
    const { outputRoute, outputToken, inputS3Url } = getObjectContext;

    // In this case, we're resizing .png images that are stored in S3 and are accessible through the presigned URL
    // 'inputS3Url'.
    const { data } = await axios.get(inputS3Url, {
        responseType: 'arraybuffer',
        headers: signedRequestHeaders(inputS3Url, userRequest.headers),
    });

    // Resize the image.
    const resized = await sharp(data)
        .resize({ width: 256, height: 256 })
        .toBuffer();

    // Send the resized image back to the client.
    await s3.writeGetObjectResponse({
        RequestRoute: outputRoute,
        RequestToken: outputToken,
        Body: resized,
    }).promise();

    // Gracefully exit the Lambda function.
    return { statusCode: 200 };
}
```

**Example 3: Stream compressed content**

When you're compressing objects, compressed data is produced incrementally. Consequently, you can use your `WriteGetObjectResponse` request to return the compressed data as soon as it's ready. As shown in this example, you don't need to know the length of the completed transformation.

Adapted (not in the official docs): in the Python example, `read()` keeps a single iterator across calls and returns empty bytes after the end (a new `__iter__()` per call would run `flush()` twice and raise `zlib.error`), signed headers are forwarded to the presigned URL, a failed download is reported through `WriteGetObjectResponse`, `__iter__()` is called with its missing colon, `zlib.compressobj(wbits=31)` is used so that the output is actually gzip (the original produced zlib format while declaring `ContentEncoding="gzip"`), and `__iter__` now iterates the whole input, skipping empty chunks and flushing only at the end (the original stopped at the first empty chunk, dropping the rest, and did not handle `StopIteration`).

#### Python

```python
import boto3
import requests
import zlib
from botocore.config import Config
from urllib.parse import urlparse, parse_qs

def signed_request_headers(s3_url, user_request_headers):
    # Forward the headers named in X-Amz-SignedHeaders (except Host) from the original request.
    names = parse_qs(urlparse(s3_url).query).get("X-Amz-SignedHeaders", [""])[0].split(";")
    wanted = {n.lower() for n in names if n and n.lower() != "host"}
    return {k: v for k, v in user_request_headers.items() if k.lower() in wanted}


"""
A helper class to work with content iterators. Takes an interator and compresses the bytes that come from it. It
implements 'read' and '__iter__' so that the SDK can stream the response. 
"""
class Compress:
    def __init__(self, content_iter):
        self.content = content_iter
        # wbits=31 (16 + 15) produces gzip-format output, matching ContentEncoding="gzip".
        self.compressed_obj = zlib.compressobj(wbits=31)
        self._iter = None

    def read(self, _size=-1):
        # Keep one iterator across calls; after the end of the stream, return empty bytes.
        if self._iter is None:
            self._iter = self.__iter__()
        return next(self._iter, b"")

    def __iter__(self):
        # Iterate the whole input; skip empty chunks that the compressor buffers, and flush only at the end.
        for data in self.content:
            chunk = self.compressed_obj.compress(data)
            if chunk:
                yield chunk

        tail = self.compressed_obj.flush()
        if tail:
            yield tail


def handler(event, context):
    """
    Setting the 'payload_signing_enabled' property to False allows us to send a streamed response back to the client.
    in this scenario, a streamed response means that the bytes are not buffered into memory as we're compressing them,
    but instead are sent straight to the user.
    """
    my_config = Config(
        region_name='eu-west-1',
        signature_version='s3v4',
        s3={
            "payload_signing_enabled": False
        }
    )
    s3 = boto3.client('s3', config=my_config)

    """
    Retrieve the operation context object from the event. This object indicates where the WriteGetObjectResponse request
    should be delivered and has a presigned URL in 'inputS3Url' where we can download the requested object from.
    The 'userRequest' object has information related to the user who made this 'GetObject' request to S3 Object Lambda.
    """
    get_context = event["getObjectContext"]
    route = get_context["outputRoute"]
    token = get_context["outputToken"]
    s3_url = get_context["inputS3Url"]

    # Compress the 'get' request stream.
    with requests.get(s3_url, stream=True,
                      headers=signed_request_headers(s3_url, event["userRequest"]["headers"])) as r:
        if r.status_code >= 400:
            # Do not return the error body as a successful object; report the failure to the caller.
            s3.write_get_object_response(RequestRoute=route, RequestToken=token, StatusCode=r.status_code,
                                         ErrorCode="RequestFailure", ErrorMessage="Request to S3 failed")
            return {'status_code': 200}
        compressed = Compress(r.iter_content())

        # Send the stream back to the client.
        s3.write_get_object_response(Body=compressed, RequestRoute=route, RequestToken=token, ContentType="text/plain",
                                     ContentEncoding="gzip")

    # Gracefully exit the Lambda function.
    return {'status_code': 200}
```

#### Node.js

```javascript
const { S3 } = require('aws-sdk');
const axios = require('axios').default;
const zlib = require('zlib');

// Forward the headers named in X-Amz-SignedHeaders (except Host) from the original request.
const signedRequestHeaders = (url, userHeaders) => {
    const names = (new URL(url).searchParams.get('X-Amz-SignedHeaders') || '').split(';');
    const wanted = new Set(names.filter((n) => n && n.toLowerCase() !== 'host').map((n) => n.toLowerCase()));
    return Object.fromEntries(Object.entries(userHeaders).filter(([k]) => wanted.has(k.toLowerCase())));
};

exports.handler = async (event) => {
    const s3 = new S3();

    // Retrieve the operation context object from the event. This object indicates where the WriteGetObjectResponse request
    // should be delivered and has a presigned URL in 'inputS3Url' where we can download the requested object from.
    const { userRequest, getObjectContext } = event;
    const { outputRoute, outputToken, inputS3Url } = getObjectContext;

    // Download the object from S3 and process it as a stream, because it might be a huge object and we don't want to
    // buffer it in memory. Note the use of 'await' because we want to wait for 'writeGetObjectResponse' to finish 
    // before we can exit the Lambda function. 
    await axios({
        method: 'GET',
        url: inputS3Url,
        headers: signedRequestHeaders(inputS3Url, userRequest.headers),
        responseType: 'stream',
    }).then(
        // Gzip the stream.
        response => response.data.pipe(zlib.createGzip())
    ).then(
        // Finally send the gzip-ed stream back to the client.
        stream => s3.writeGetObjectResponse({
            RequestRoute: outputRoute,
            RequestToken: outputToken,
            Body: stream,
            ContentType: "text/plain",
            ContentEncoding: "gzip",
        }).promise()
    );

    // Gracefully exit the Lambda function.
    return { statusCode: 200 };
}
```

> [!NOTE]
> Although S3 Object Lambda allows up to 60 seconds to send a complete response to the caller through the `WriteGetObjectResponse` request, the actual amount of time available might be less. For example, your Lambda function timeout might be less than 60 seconds. In other cases, the caller might have more stringent timeouts.

For the original caller to receive a response other than HTTP status code 500 (Internal Server Error), the `WriteGetObjectResponse` call must be completed. If the Lambda function returns, with an exception or otherwise, before the `WriteGetObjectResponse` API operation is called, the original caller receives a 500 (Internal Server Error) response. Exceptions thrown during the time it takes to complete the response result in truncated responses to the caller. If the Lambda function receives an HTTP status code 200 (OK) response from the `WriteGetObjectResponse` API call, then the original caller has sent the complete request. The Lambda function's response, whether an exception is thrown or not, is ignored by S3 Object Lambda.

When calling the `WriteGetObjectResponse` API operation, Amazon S3 requires the route and request token from the event context. For more information, see [Event context format and usage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/olap-event-context.html).

The route and request token parameters are required to connect the `WriteGetObjectResult` response with the original caller. Even though it is always appropriate to retry 500 (Internal Server Error) responses, because the request token is a single-use token, subsequent attempts to use it might result in HTTP status code 400 (Bad Request) responses. Although the call to `WriteGetObjectResponse` with the route and request tokens doesn't need to be made from the invoked Lambda function, it must be made by an identity in the same account. The call also must be completed before the Lambda function finishes execution.

### Working with `HeadObject` requests in Lambda

This section assumes that your Object Lambda Access Point is configured to call the Lambda function for `HeadObject`. Lambda will receive a JSON payload that contains a key called `headObjectContext`. Inside the context, there is a single property called `inputS3Url`, which is a presigned URL for the supporting access point for `HeadObject`.

The presigned URL will include the following properties if they're specified: 
- `versionId` (in the query parameters)
- `requestPayer` (in the `x-amz-request-payer` header)
- `expectedBucketOwner` (in the `x-amz-expected-bucket-owner` header)

Other properties won't be presigned, and thus won't be included. Non-signed options sent as headers can be added manually to the request when calling the presigned URL that's found in the `userRequest` headers. Server-side encryption options are not supported for `HeadObject`.

For the request syntax URI parameters, see [`HeadObject`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_HeadObject.html) in the *Amazon Simple Storage Service API Reference*.

The following example shows a Lambda JSON input payload for `HeadObject`.

```json
{
  "xAmzRequestId": "{{requestId}}",
  "headObjectContext": {
    "inputS3Url": "https://{{my-s3-ap-111122223333}}.s3-accesspoint.{{us-east-1}}.amazonaws.com/example?X-Amz-Security-Token=<snip>"
  },
  "configuration": {
       "accessPointArn": "arn:aws:s3-object-lambda:{{us-east-1}}:{{111122223333}}:accesspoint/{{example-object-lambda-ap}}",
       "supportingAccessPointArn": "arn:aws:s3:{{us-east-1}}:{{111122223333}}:accesspoint/{{example-ap}}",
       "payload": "{}"
  },
  "userRequest": {
       "url": "https://object-lambda-{{111122223333}}.s3-object-lambda.{{us-east-1}}.amazonaws.com/{{example}}",
       "headers": {
           "Host": "object-lambda-{{111122223333}}.s3-object-lambda.{{us-east-1}}.amazonaws.com",
           "Accept-Encoding": "identity",
           "X-Amz-Content-SHA256": "{{e3b0c44298fc1example}}"
       }
   },
   "userIdentity": {
       "type": "AssumedRole",
       "principalId": "{{principalId}}",
       "arn": "arn:aws:sts::{{111122223333}}:assumed-role/Admin/{{example}}",       
       "accountId": "{{111122223333}}",
       "accessKeyId": "{{accessKeyId}}",
       "sessionContext": {
            "attributes": {
            "mfaAuthenticated": "false",
            "creationDate": "Wed Mar 10 23:41:52 UTC 2021"
       },
       "sessionIssuer": {
            "type": "Role",
            "principalId": "{{principalId}}",
            "arn": "arn:aws:iam::{{111122223333}}:role/Admin",
            "accountId": "{{111122223333}}",
            "userName": "Admin"
            }
       }
    },
  "protocolVersion": "1.00"
}
```

Your Lambda function should return a JSON object that contains the headers and values that will be returned for the `HeadObject` call.

The following example shows the structure of the Lambda response JSON for `HeadObject`.

```json
{
    "statusCode": <number>; // Required
    "errorCode": <string>;
    "errorMessage": <string>;
    "headers": {
        "Accept-Ranges": <string>,
        "x-amz-archive-status": <string>,
        "x-amz-server-side-encryption-bucket-key-enabled": <boolean>,
        "Cache-Control": <string>,
        "Content-Disposition": <string>,
        "Content-Encoding": <string>,
        "Content-Language": <string>,
        "Content-Length": <number>, // Required
        "Content-Type": <string>,
        "x-amz-delete-marker": <boolean>,
        "ETag": <string>,
        "Expires": <string>,
        "x-amz-expiration": <string>,
        "Last-Modified": <string>,
        "x-amz-missing-meta": <number>,
        "x-amz-object-lock-mode": <string>,
        "x-amz-object-lock-legal-hold": <string>,
        "x-amz-object-lock-retain-until-date": <string>,
        "x-amz-mp-parts-count": <number>,
        "x-amz-replication-status": <string>,
        "x-amz-request-charged": <string>,
        "x-amz-restore": <string>,
        "x-amz-server-side-encryption": <string>,
        "x-amz-server-side-encryption-customer-algorithm": <string>,
        "x-amz-server-side-encryption-aws-kms-key-id": <string>,
        "x-amz-server-side-encryption-customer-key-MD5": <string>,
        "x-amz-storage-class": <string>,
        "x-amz-tagging-count": <number>,
        "x-amz-version-id": <string>,
        <x-amz-meta-headers>: <string>, // user-defined metadata 
        "x-amz-meta-meta1": <string>, // example of the user-defined metadata header, it will need the x-amz-meta prefix
        "x-amz-meta-meta2": <string>
        ...
    };
}
```

The following example shows how to use the presigned URL to populate your response by modifying the header values as needed before returning the JSON.

Adapted (not in the official docs): the `print(event)` line was removed because the event contains the presigned URL (`inputS3Url`), which must not be written to CloudWatch Logs.

```python
import requests
from urllib.parse import urlparse, parse_qs

def signed_request_headers(s3_url, user_request_headers):
    # Forward the headers named in X-Amz-SignedHeaders (except Host) from the original request.
    names = parse_qs(urlparse(s3_url).query).get("X-Amz-SignedHeaders", [""])[0].split(";")
    wanted = {n.lower() for n in names if n and n.lower() != "host"}
    return {k: v for k, v in user_request_headers.items() if k.lower() in wanted}

def lambda_handler(event, context):
    # Extract the presigned URL from the input.
    s3_url = event["headObjectContext"]["inputS3Url"]

    # Get the head of the object from S3.     
    response = requests.head(s3_url, headers=signed_request_headers(s3_url, event["userRequest"]["headers"]))
    
    # Return the error to S3 Object Lambda (if applicable).           
    if (response.status_code >= 400):
        return {
            "statusCode": response.status_code,
            "errorCode": "RequestFailure",                         
            "errorMessage": "Request to S3 failed"    
    }
    
    # Store the headers in a dictionary.
    response_headers = dict(response.headers)

    # This obscures Content-Type in a transformation, it is optional to add
    response_headers["Content-Type"] = "" 

    # Return the headers to S3 Object Lambda.     
    return {
        "statusCode": response.status_code,
        "headers": response_headers     
        }
```

### Working with `ListObjects` requests in Lambda

This section assumes that your Object Lambda Access Point is configured to call the Lambda function for `ListObjects`. Lambda will receive the JSON payload with a new object named `listObjectsContext`. `listObjectsContext`contains a single property, `inputS3Url`, which is a presigned URL for the supporting access point for `ListObjects`.

Unlike `GetObject` and `HeadObject`, the presigned URL will include the following properties if they're specified:
- All the query parameters
- `requestPayer` (in the `x-amz-request-payer` header) 
- `expectedBucketOwner` (in the `x-amz-expected-bucket-owner` header)

For the request syntax URI parameters, see [`ListObjects`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjects.html) in the *Amazon Simple Storage Service API Reference*.

> [!IMPORTANT]
> We recommend that you use the newer version, [ListObjectsV2](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectsV2.html), when developing applications. For backward compatibility, Amazon S3 continues to support `ListObjects`.

The following example shows the Lambda JSON input payload for `ListObjects`.

```json
{
    "xAmzRequestId": "{{requestId}}",
     "listObjectsContext": {
     "inputS3Url": "https://{{my-s3-ap-111122223333}}.s3-accesspoint.{{us-east-1}}.amazonaws.com/?X-Amz-Security-Token=<snip>"
     },
    "configuration": {
        "accessPointArn": "arn:aws:s3-object-lambda:{{us-east-1}}:{{111122223333}}:accesspoint/{{example-object-lambda-ap}}",
        "supportingAccessPointArn": "arn:aws:s3:{{us-east-1}}:{{111122223333}}:accesspoint/{{example-ap}}",
        "payload": "{}"
    },
    "userRequest": {
        "url": "https://object-lambda-{{111122223333}}.s3-object-lambda.{{us-east-1}}.amazonaws.com/{{example}}",
        "headers": {
            "Host": "object-lambda-{{111122223333}}.s3-object-lambda.{{us-east-1}}.amazonaws.com",
            "Accept-Encoding": "identity",
            "X-Amz-Content-SHA256": "{{e3b0c44298fc1example}}"
        }
    },
    "userIdentity": {
        "type": "AssumedRole",
        "principalId": "{{principalId}}",
        "arn": "arn:aws:sts::{{111122223333}}:assumed-role/Admin/{{example}}",
        "accountId": "{{111122223333}}",
        "accessKeyId": "{{accessKeyId}}",
        "sessionContext": {
            "attributes": {
                "mfaAuthenticated": "false",
                "creationDate": "Wed Mar 10 23:41:52 UTC 2021"
            },
            "sessionIssuer": {
                "type": "Role",
                "principalId": "{{principalId}}",
                "arn": "arn:aws:iam::{{111122223333}}:role/Admin",
                "accountId": "{{111122223333}}",
                "userName": "Admin"
            }
        }
    },
  "protocolVersion": "1.00"
}
```

Your Lambda function should return a JSON object that contains the status code, list XML result, or error information that will be returned from S3 Object Lambda.

S3 Object Lambda does not process or validate `listResultXml`, but instead forwards it to `ListObjects` caller. For `listBucketResult`, S3 Object Lambda expects certain properties to be of a specific type and will throw exceptions if it cannot parse them. `listResultXml` and `listBucketResult` can not be provided at the same time.

The following example demonstrates how to use the presigned URL to call Amazon S3 and use the result to populate a response, including error checking.

Adapted (not in the official docs): in this example, `force_list=('Contents',)` and `.get('Contents', [])` were added so that responses with zero or one object do not fail, and the `listBucketResult` branch (`sanitize_response_dict`) was removed because it left `maxKeys`, `size`, and `isTruncated` as strings; the example returns `listResultXml` only. The response structure below still documents `listBucketResult`.

```python
import requests 
import xmltodict
from urllib.parse import urlparse, parse_qs

def signed_request_headers(s3_url, user_request_headers):
    # Forward the headers named in X-Amz-SignedHeaders (except Host) from the original request.
    names = parse_qs(urlparse(s3_url).query).get("X-Amz-SignedHeaders", [""])[0].split(";")
    wanted = {n.lower() for n in names if n and n.lower() != "host"}
    return {k: v for k, v in user_request_headers.items() if k.lower() in wanted}

def lambda_handler(event, context):
    # Extract the presigned URL from the input.
    s3_url = event["listObjectsContext"]["inputS3Url"]


    # Get the head of the object from Amazon S3.
    response = requests.get(s3_url, headers=signed_request_headers(s3_url, event["userRequest"]["headers"]))

    # Return the error to S3 Object Lambda (if applicable).
    if (response.status_code >= 400):
        error = xmltodict.parse(response.content)
        return {
            "statusCode": response.status_code,
            "errorCode": error["Error"]["Code"],
            "errorMessage": error["Error"]["Message"]
        }

    # Store the XML result in a dict.
    response_dict = xmltodict.parse(response.content, force_list=('Contents',))

    # This obscures StorageClass in a transformation, it is optional to add
    for item in response_dict['ListBucketResult'].get('Contents', []):
        item['StorageClass'] = ""

    # Convert back to XML.
    listResultXml = xmltodict.unparse(response_dict)
    
    # Create response with listResultXml.
    response_with_list_result_xml = {
        'statusCode': 200,
        'listResultXml': listResultXml
    }

    # Return the list to S3 Object Lambda.
    return response_with_list_result_xml
```

The following example shows the structure of the Lambda response JSON for `ListObjects`.

```json
{ 
  "statusCode": <number>; // Required
  "errorCode": <string>;
  "errorMessage": <string>;
  "listResultXml": <string>; // This can also be Error XML string in case S3 returned error response when calling the pre-signed URL

  "listBucketResult": {  // listBucketResult can be provided instead of listResultXml, however they can not both be provided in the JSON response  
        "name": <string>,  // Required for 'listBucketResult'
        "prefix": <string>,  
        "marker": <string>, 
        "nextMarker": <string>, 
        "maxKeys": <int>,   // Required for 'listBucketResult'
        "delimiter": <string>, 
        "encodingType": <string>  
        "isTruncated": <boolean>,  // Required for 'listBucketResult'
        "contents": [  { 
            "key": <string>,  // Required for 'content'
            "lastModified": <string>,  
            "eTag": <string>,  
            "checksumAlgorithm": <string>,   // CRC32,  CRC32C,  SHA1,  SHA256
            "size": <int>,   // Required for 'content'
            "owner": {  
                "displayName": <string>,  // Required for 'owner'
                "id": <string>,  // Required for 'owner'
            },  
            "storageClass": <string>  
            },  
        ...  
        ],  
        "commonPrefixes": [  {  
            "prefix": <string>   // Required for 'commonPrefix'
        },  
        ...  
        ],  
    }
}
```

### Working with `ListObjectsV2` requests in Lambda

This section assumes that your Object Lambda Access Point is configured to call the Lambda function for `ListObjectsV2`. Lambda will receive the JSON payload with a new object named `listObjectsV2Context`. `listObjectsV2Context` contains a single property, `inputS3Url`, which is a presigned URL for the supporting access point for `ListObjectsV2`.

Unlike `GetObject` and `HeadObject`, the presigned URL will include the following properties, if they're specified: 
- All the query parameters
- `requestPayer` (in the `x-amz-request-payer` header) 
- `expectedBucketOwner` (in the `x-amz-expected-bucket-owner` header)

For the request syntax URI parameters, see [`ListObjectsV2`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectsV2.html) in the *Amazon Simple Storage Service API Reference*.

The following example shows the Lambda JSON input payload for `ListObjectsV2`.

```json
{
    "xAmzRequestId": "{{requestId}}",
     "listObjectsV2Context": {
     "inputS3Url": "https://{{my-s3-ap-111122223333}}.s3-accesspoint.{{us-east-1}}.amazonaws.com/?list-type=2&X-Amz-Security-Token=<snip>"
     },
    "configuration": {
        "accessPointArn": "arn:aws:s3-object-lambda:{{us-east-1}}:{{111122223333}}:accesspoint/{{example-object-lambda-ap}}",
        "supportingAccessPointArn": "arn:aws:s3:{{us-east-1}}:{{111122223333}}:accesspoint/{{example-ap}}",
        "payload": "{}"
    },
    "userRequest": {
        "url": "https://object-lambda-{{111122223333}}.s3-object-lambda.{{us-east-1}}.amazonaws.com/{{example}}",
        "headers": {
            "Host": "object-lambda-{{111122223333}}.s3-object-lambda.{{us-east-1}}.amazonaws.com",
            "Accept-Encoding": "identity",
            "X-Amz-Content-SHA256": "{{e3b0c44298fc1example}}"
        }
    },
    "userIdentity": {
        "type": "AssumedRole",
        "principalId": "{{principalId}}",
        "arn": "arn:aws:sts::{{111122223333}}:assumed-role/Admin/{{example}}",
        "accountId": "{{111122223333}}",
        "accessKeyId": "{{accessKeyId}}",
        "sessionContext": {
            "attributes": {
                "mfaAuthenticated": "false",
                "creationDate": "Wed Mar 10 23:41:52 UTC 2021"
            },
            "sessionIssuer": {
                "type": "Role",
                "principalId": "{{principalId}}",
                "arn": "arn:aws:iam::{{111122223333}}:role/Admin",
                "accountId": "{{111122223333}}",
                "userName": "Admin"
            }
        }
    },
  "protocolVersion": "1.00" 
}
```

Your Lambda function should return a JSON object that contains the status code, list XML result, or error information that will be returned from S3 Object Lambda.

S3 Object Lambda does not process or validate `listResultXml`, but instead forwards it to `ListObjectsV2` caller. For `listBucketResult`, S3 Object Lambda expects certain properties to be of a specific type and will throw exceptions if it cannot parse them. `listResultXml` and `listBucketResult` can not be provided at the same time.

The following example demonstrates how to use the presigned URL to call Amazon S3 and use the result to populate a response, including error checking.

Adapted (not in the official docs): in this example, `force_list=('Contents',)` and `.get('Contents', [])` were added so that responses with zero or one object do not fail, and the `listBucketResult` branch (`sanitize_response_dict`) was removed because it left `maxKeys`, `size`, and `isTruncated` as strings; the example returns `listResultXml` only. The response structure below still documents `listBucketResult`.

```python
import requests 
import xmltodict
from urllib.parse import urlparse, parse_qs

def signed_request_headers(s3_url, user_request_headers):
    # Forward the headers named in X-Amz-SignedHeaders (except Host) from the original request.
    names = parse_qs(urlparse(s3_url).query).get("X-Amz-SignedHeaders", [""])[0].split(";")
    wanted = {n.lower() for n in names if n and n.lower() != "host"}
    return {k: v for k, v in user_request_headers.items() if k.lower() in wanted}

def lambda_handler(event, context):
    # Extract the presigned URL from the input.
    s3_url = event["listObjectsV2Context"]["inputS3Url"]


    # Get the head of the object from Amazon S3.
    response = requests.get(s3_url, headers=signed_request_headers(s3_url, event["userRequest"]["headers"]))

    # Return the error to S3 Object Lambda (if applicable).
    if (response.status_code >= 400):
        error = xmltodict.parse(response.content)
        return {
            "statusCode": response.status_code,
            "errorCode": error["Error"]["Code"],
            "errorMessage": error["Error"]["Message"]
        }

    # Store the XML result in a dict.
    response_dict = xmltodict.parse(response.content, force_list=('Contents',))

    # This obscures StorageClass in a transformation, it is optional to add
    for item in response_dict['ListBucketResult'].get('Contents', []):
        item['StorageClass'] = ""

    # Convert back to XML.
    listResultXml = xmltodict.unparse(response_dict)
    
    # Create response with listResultXml.
    response_with_list_result_xml = {
        'statusCode': 200,
        'listResultXml': listResultXml
    }

    # Return the list to S3 Object Lambda.
    return response_with_list_result_xml
```

The following example shows the structure of the Lambda response JSON for `ListObjectsV2`.

```json
{  
    "statusCode": <number>; // Required  
    "errorCode": <string>;  
    "errorMessage": <string>;  
    "listResultXml": <string>; // This can also be Error XML string in case S3 returned error response when calling the pre-signed URL  
  
    "listBucketResult": {  // listBucketResult can be provided instead of listResultXml, however they can not both be provided in the JSON response 
        "name": <string>, // Required for 'listBucketResult'  
        "prefix": <string>,  
        "startAfter": <string>,  
        "continuationToken": <string>,  
        "nextContinuationToken": <string>,
        "keyCount": <int>, // Required for 'listBucketResult'  
        "maxKeys": <int>, // Required for 'listBucketResult'  
        "delimiter": <string>,  
        "encodingType": <string>  
        "isTruncated": <boolean>, // Required for 'listBucketResult'  
        "contents": [ {  
            "key": <string>, // Required for 'content'  
            "lastModified": <string>,  
            "eTag": <string>,  
            "checksumAlgorithm": <string>, // CRC32, CRC32C, SHA1, SHA256  
            "size": <int>, // Required for 'content'  
            "owner": {  
                "displayName": <string>, // Required for 'owner'  
                "id": <string>, // Required for 'owner'  
            },  
            "storageClass": <string>  
            },  
            ...  
        ],  
        "commonPrefixes": [ {  
            "prefix": <string> // Required for 'commonPrefix'  
            },  
        ...  
        ],  
    }  
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/olap-writing-lambda.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/olap-writing-lambda.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Caution: the `SuperSecretToken` request-header check in Example 1 only demonstrates how to return a 403 with `WriteGetObjectResponse`. The presence of a caller-supplied header is not authentication, so do not use it for access control; use IAM and access point policies for that.
- Corrected from the official docs: the Python resize example used `Image.ANTIALIAS`, which was removed in Pillow 10; it now uses `Image.Resampling.LANCZOS`. The `ListObjects` and `ListObjectsV2` payload examples had a trailing comma after `inputS3Url`, which is not valid JSON; it was removed.
- Adapted from the official docs: the Python and Node.js examples forward the signed headers of the presigned `inputS3Url` (named in `X-Amz-SignedHeaders`, except `Host`), as required by [Event context format and usage](./olap-event-context.md), and the Python `GetObject` examples check the HTTP status of the download and return failures with `WriteGetObjectResponse` instead of sending the error XML as the object body.
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).

## Related

- [Event context format and usage](./olap-event-context.md)
- [Working with Range and partNumber headers](./range-get-olap.md)
- [Using AWS built Lambda functions](./olap-examples.md)
- [Best practices and guidelines for S3 Object Lambda](./olap-best-practices.md)
- [Configuring IAM policies for Object Lambda Access Points](./olap-policies.md)
- [Tutorial: Transforming data for your application with S3 Object Lambda](./tutorial-s3-object-lambda-uppercase.md)
- [working-with-objects](./README.md)
