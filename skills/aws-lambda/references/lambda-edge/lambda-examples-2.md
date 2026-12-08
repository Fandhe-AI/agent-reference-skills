---
source: https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/lambda-examples.html
---

# Lambda@Edge example functions (part 2 of 2)

## Signature / Usage

### Content-based dynamic origin selection - examples

#### Example: Use an origin request trigger to change the origin domain name based on the country header

##### Python

```python
def lambda_handler(event, context):
    request = event['Records'][0]['cf']['request']

    viewerCountry = request['headers'].get('cloudfront-viewer-country')
    if viewerCountry:
        countryCode = viewerCountry[0]['value']
        if countryCode == 'GB' or countryCode == 'DE' or countryCode == 'IE':
            domainName = 'eu.example.com'
            request['origin']['custom']['domainName'] = domainName
            request['headers']['host'] = [{'key': 'host', 'value': domainName}]
    return request
```

### Update error statuses - examples

The following examples provide guidance for how you can use Lambda@Edge to change the error status that is returned to users.

#### Example: Use an origin response trigger to update the error status code to 200

This function demonstrates how you can update the response status to 200 and generate static body content to return to the viewer in the following scenario:
- The function is triggered in an origin response.
- The response status from the origin server is an error status code (4xx or 5xx).

##### Node.js

Adapted (not in the official docs): `status` is the string `'200'` instead of the number `200`; the Lambda@Edge event structure uses a string for `status`.

```javascript
'use strict';

exports.handler = (event, context, callback) => {
    const response = event.Records[0].cf.response;

    /**
     * This function updates the response status to 200 and generates static
     * body content to return to the viewer in the following scenario:
     * 1. The function is triggered in an origin response
     * 2. The response status from the origin server is an error status code (4xx or 5xx)
     */

    if (response.status >= 400 && response.status <= 599) {
        response.status = '200';
        response.statusDescription = 'OK';
        response.body = 'Body generation example';
    }

    callback(null, response);
};
```

##### Python

Adapted (not in the official docs): `status` is the string `'200'` instead of the number `200`; the Lambda@Edge event structure uses a string for `status`.

```python
def lambda_handler(event, context):
    response = event['Records'][0]['cf']['response']

    '''
    This function updates the response status to 200 and generates static
    body content to return to the viewer in the following scenario:
    1. The function is triggered in an origin response
    2. The response status from the origin server is an error status code (4xx or 5xx)
    '''

    if int(response['status']) >= 400 and int(response['status']) <= 599:
        response['status'] = '200'
        response['statusDescription'] = 'OK'
        response['body'] = 'Body generation example'
    return response
```

#### Example: Use an origin response trigger to update the error status code to 302

This function demonstrates how you can update the HTTP status code to 302 to redirect to another path (cache behavior) that has a different origin configured. Note the following:
- The function is triggered in an origin response.
- The response status from the origin server is an error status code (4xx or 5xx).

##### Node.js

Adapted (not in the official docs): `status` is the string `'302'` instead of the number `302`; the Lambda@Edge event structure uses a string for `status`.

```javascript
'use strict';

exports.handler = (event, context, callback) => {
    const response = event.Records[0].cf.response;
    const request = event.Records[0].cf.request;

    /**
     * This function updates the HTTP status code in the response to 302, to redirect to another
     * path (cache behavior) that has a different origin configured. Note the following:
     * 1. The function is triggered in an origin response
     * 2. The response status from the origin server is an error status code (4xx or 5xx)
     */

    if (response.status >= 400 && response.status <= 599) {
        const redirect_path = `/plan-b/path?${request.querystring}`;

        response.status = '302';
        response.statusDescription = 'Found';

        /* Drop the body, as it is not required for redirects */
        response.body = '';
        response.headers['location'] = [{ key: 'Location', value: redirect_path }];
    }

    callback(null, response);
};
```

##### Python

Adapted (not in the official docs): `status` is the string `'302'` instead of the number `302`; the Lambda@Edge event structure uses a string for `status`.

```python
def lambda_handler(event, context):
    response = event['Records'][0]['cf']['response']
    request = event['Records'][0]['cf']['request']

    '''
    This function updates the HTTP status code in the response to 302, to redirect to another
    path (cache behavior) that has a different origin configured. Note the following:
    1. The function is triggered in an origin response
    2. The response status from the origin server is an error status code (4xx or 5xx)
    '''

    if int(response['status']) >= 400 and int(response['status']) <= 599:
        redirect_path = '/plan-b/path?%s' % request['querystring']

        response['status'] = '302'
        response['statusDescription'] = 'Found'

        # Drop the body as it is not required for redirects
        response['body'] = ''
        response['headers']['location'] = [{'key': 'Location', 'value': redirect_path}]

    return response
```

### Access the request body - examples

The following examples show how you can use Lambda@Edge to work with POST requests.

> [!NOTE]
> To use these examples, you must enable the *include body* option in the distribution's Lambda function association. It is not enabled by default.
> To enable this setting in the CloudFront console, select the check box for **Include Body** in the **Lambda Function Association**.
> To enable this setting in the CloudFront API or with CloudFormation, set the `IncludeBody` field to `true` in `LambdaFunctionAssociation`.

#### Example: Use a request trigger to read an HTML form

This function demonstrates how you can process the body of a POST request generated by an HTML form (web form), such as a "contact us" form. For example, you might have an HTML form like the following:

```html
<html>
  <form action="https://example.com" method="post">
    Param 1: <input type="text" name="name1"><br>
    Param 2: <input type="text" name="name2"><br>
    <input type="submit" value="Submit">
  </form>
</html>
```

For the example function that follows, the function must be triggered in a CloudFront viewer request or origin request.

##### Node.js

Adapted (not in the official docs): `querystring.parse(body, null, null, { maxKeys: 0 })` parses every form field instead of only the first 1,000.

```javascript
'use strict';

const querystring = require('querystring');

/**
 * This function demonstrates how you can read the body of a POST request 
 * generated by an HTML form (web form). The function is triggered in a
 * CloudFront viewer request or origin request event type.
 */

exports.handler = (event, context, callback) => {
    const request = event.Records[0].cf.request;

    if (request.method === 'POST') {
        /* HTTP body is always passed as base64-encoded string. Decode it. */
        const body = Buffer.from(request.body.data, 'base64').toString();
 
        /* HTML forms send the data in query string format. Parse it. */
        const params = querystring.parse(body, null, null, { maxKeys: 0 });
 
        /* For demonstration purposes, we only log the form fields here.
         * You can put your custom logic here. For example, you can store the 
         * fields in a database, such as Amazon DynamoDB, and generate a response
         * right from your Lambda@Edge function.
         */
        for (let param in params) {
            console.log(`For "${param}" user submitted "${params[param]}".\n`);
        }
    }
    return callback(null, request);
};
```

##### Python

Adapted (not in the official docs): the decoded body is converted to `str` (`.decode('utf-8')`) before parsing, and `parse_qs(body, keep_blank_values=True)` keeps every value of a repeated field and blank values, instead of keeping only the first value (`{k: v[0] ...}`).

```python
import base64
from urllib.parse import parse_qs

'''
Say there is a POST request body generated by an HTML such as:

<html>
<form action="https://example.com" method="post">
    Param 1: <input type="text" name="name1"><br>
    Param 2: <input type="text" name="name2"><br>
    <input type="submit" value="Submit">
</form>
</html>

'''

'''
This function demonstrates how you can read the body of a POST request 
generated by an HTML form (web form). The function is triggered in a
CloudFront viewer request or origin request event type.
'''

def lambda_handler(event, context):
    request = event['Records'][0]['cf']['request']

    if request['method'] == 'POST':
        # HTTP body is always passed as base64-encoded string. Decode it
        body = base64.b64decode(request['body']['data']).decode('utf-8')

        # HTML forms send the data in query string format. Parse it
        params = parse_qs(body, keep_blank_values=True)

        '''
        For demonstration purposes, we only log the form fields here.
        You can put your custom logic here. For example, you can store the
        fields in a database, such as Amazon DynamoDB, and generate a response
        right from your Lambda@Edge function.
        '''
        for key, value in params.items():
            print("For %s use submitted %s" % (key, value))
            
    return request
```

#### Example: Use a request trigger to modify an HTML form

This function demonstrates how you can modify the body of a POST request generated by an HTML form (web form). The function is triggered in a CloudFront viewer request or origin request.

##### Node.js

Adapted (not in the official docs): a body with `inputTruncated` set, or a replacement body over the size limit (40 KB viewer request / 1 MB origin request), gets a `413` response instead of being sent to the origin; `querystring.parse(body, null, null, { maxKeys: 0 })` parses every form field instead of only the first 1,000.

```javascript
'use strict';
				
const querystring = require('querystring');

exports.handler = (event, context, callback) => {
    var request = event.Records[0].cf.request;
    if (request.method === 'POST') {
        /* Reject a truncated body instead of forwarding partial data. */
        if (request.body.inputTruncated) {
            callback(null, { status: '413', statusDescription: 'Payload Too Large' });
            return;
        }
        /* Request body is being replaced. To do this, update the following
        /* three fields:
         *    1) body.action to 'replace'
         *    2) body.encoding to the encoding of the new data.
         *
         *       Set to one of the following values:
         *
         *           text - denotes that the generated body is in text format.
         *               Lambda@Edge will propagate this as is.
         *           base64 - denotes that the generated body is base64 encoded.
         *               Lambda@Edge will base64 decode the data before sending
         *               it to the origin.
         *    3) body.data to the new body.
         */
        request.body.action = 'replace';
        request.body.encoding = 'text';
        request.body.data = getUpdatedBody(request);
        /* Replacement body limit: 40 KB (viewer request) or 1 MB (origin request). */
        const limit = event.Records[0].cf.config.eventType === 'viewer-request' ? 40 * 1024 : 1024 * 1024;
        if (Buffer.byteLength(request.body.data) > limit) {
            callback(null, { status: '413', statusDescription: 'Payload Too Large' });
            return;
        }
    }
    callback(null, request);
};

function getUpdatedBody(request) {
    /* HTTP body is always passed as base64-encoded string. Decode it. */
    const body = Buffer.from(request.body.data, 'base64').toString();

    /* HTML forms send data in query string format. Parse it. */
    const params = querystring.parse(body, null, null, { maxKeys: 0 });

    /* For demonstration purposes, we're adding one more param.
     *
     * You can put your custom logic here. For example, you can truncate long
     * bodies from malicious requests.
     */
    params['new-param-name'] = 'new-param-value';
    return querystring.stringify(params);
}
```

##### Python

Adapted (not in the official docs): a body with `inputTruncated` set, or a replacement body over the size limit (40 KB viewer request / 1 MB origin request), gets a `413` response instead of being sent to the origin; the decoded body is converted to `str` (`.decode('utf-8')`) before parsing, and `parse_qs(body, keep_blank_values=True)`, `['new-param-value']` and `urlencode(params, doseq=True)` keep every value of a repeated field and blank values, instead of keeping only the first value (`{k: v[0] ...}`).

```python
import base64
from urllib.parse import parse_qs, urlencode

def lambda_handler(event, context):
    request = event['Records'][0]['cf']['request']
    if request['method'] == 'POST':
        # Reject a truncated body instead of forwarding partial data
        if request['body'].get('inputTruncated'):
            return {'status': '413', 'statusDescription': 'Payload Too Large'}
        '''
        Request body is being replaced. To do this, update the following
        three fields:
            1) body.action to 'replace'
            2) body.encoding to the encoding of the new data.
        
            Set to one of the following values:
        
                text - denotes that the generated body is in text format.
                    Lambda@Edge will propagate this as is.
                base64 - denotes that the generated body is base64 encoded.
                    Lambda@Edge will base64 decode the data before sending
                    it to the origin.
            3) body.data to the new body.
        '''
        request['body']['action'] = 'replace'
        request['body']['encoding'] = 'text'
        request['body']['data'] = getUpdatedBody(request)
        # Replacement body limit: 40 KB (viewer request) or 1 MB (origin request)
        limit = 40 * 1024 if event['Records'][0]['cf']['config']['eventType'] == 'viewer-request' else 1024 * 1024
        if len(request['body']['data'].encode('utf-8')) > limit:
            return {'status': '413', 'statusDescription': 'Payload Too Large'}
    return request

def getUpdatedBody(request):
    # HTTP body is always passed as base64-encoded string. Decode it
    body = base64.b64decode(request['body']['data']).decode('utf-8')

    # HTML forms send data in query string format. Parse it
    params = parse_qs(body, keep_blank_values=True)

    # For demonstration purposes, we're adding one more param

    # You can put your custom logic here. For example, you can truncate long
    # bodies from malicious requests
    params['new-param-name'] = ['new-param-value']
    return urlencode(params, doseq=True)
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/lambda-examples.html (Markdown twin https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/lambda-examples.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-19)
- Adapted from the official docs: in the four "update the error status code" examples (200 and 302, Node.js and Python) `status` is a string (`'200'`, `'302'`) instead of a number, as in the Lambda@Edge event structure.
- Omitted: the **Topics** link list (page navigation).
- Adapted from the official docs: in the "modify an HTML form" examples, a body with `inputTruncated` set, or a replacement body over the size limit (40 KB viewer request / 1 MB origin request), gets a `413` response instead of being sent to the origin.
- Adapted from the official docs: the form-body examples parse with all fields (Node.js `maxKeys: 0`, because `querystring.parse` stops after 1,000 parameters by default and the rest of the body would be dropped), and the Python examples keep every value of a repeated field and blank values (`parse_qs(..., keep_blank_values=True)`, `urlencode(..., doseq=True)`); both Python examples also decode the body to `str` (`.decode('utf-8')`) before parsing, because `base64.b64decode` returns `bytes` and `parse_qs` on `bytes` returns `bytes` keys, which would not match the `str` key `'new-param-name'`. Basis (retrieved 2026-12-08): https://nodejs.org/api/querystring.html (`maxKeys` default `1000`, `0` removes the limit), https://docs.python.org/3/library/urllib.parse.html (`keep_blank_values` default false ignores blank values).
- Caution: the "Use a request trigger to read an HTML form" examples write the submitted form values to the function log (`console.log` / `print`), which the source labels as demonstration only; real form fields can contain personal data, so do not log them as is.
- The example code is split in two pages for size: this page starts with the Python version of "Use an origin request trigger to change the origin domain name based on the country header" (the Node.js version and the earlier examples are on the previous page).

## Related

- [lambda-edge](./README.md)
- [lambda-examples-1](./lambda-examples-1.md)
- [lambda-event-structure](./lambda-event-structure.md)
- [lambda-generating-http-responses](./lambda-generating-http-responses.md)
