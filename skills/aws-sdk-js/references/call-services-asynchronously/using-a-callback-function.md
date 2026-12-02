---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/using-a-callback-function.html
---

# Use an anonymous callback function

## Signature / Usage

Each service object method can accept an anonymous callback function as the last parameter. The signature of this callback function is as follows.

```javascript
function(error, data) {
    // callback handling code
};
```

This callback function executes when either a successful response or error data returns. If the method call succeeds, the contents of the response are available to the callback function in the `data` parameter. If the call doesn't succeed, the details about the failure are provided in the `error` parameter.

Typically the code inside the callback function tests for an error, which it processes if one is returned. If an error is not returned, the code then retrieves the data in the response from the `data` parameter. The basic form of the callback function looks like this example.

```javascript
function(error, data) {
    if (error) {
        // error handling code
        console.log(error);
    } else {
        // data handling code
        console.log(data);
    }
};
```

In the previous example, the details of either the error or the returned data are logged to the console. Here is an example that shows a callback function passed as part of calling a method on a service object.

Adapted (not in the official docs): the official example passed only the callback; the v3 aggregated client method takes the input first, so `{}` is added. `ec2` is the aggregated `EC2` client from `@aws-sdk/client-ec2`.

```javascript
ec2.describeInstances({}, function(error, data) {
  if (error) {
    console.log(error); // an error occurred
  } else {
    console.log(data); // request succeeded
  }
});
```

## Notes

- Adapted from the official docs: `ec2.describeInstances(function...)` became `ec2.describeInstances({}, function...)` (input first, callback last).
- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/using-a-callback-function.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/using-a-callback-function.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)

## Related

- [call-services-asynchronously](./README.md)
- [Use promises](./using-promises.md)
