---
source: https://firebase.google.com/docs/functions/networking
---

# Optimize networking

Reuse outbound connections and client objects across invocations to cut CPU time and avoid exhausting connection and DNS quotas.

## Signature / Usage

The simplicity of Cloud Functions lets you quickly develop code and run it in
a serverless environment. At moderate scale, the cost of running functions is
low, and optimizing your code might not seem like a high priority. As your
deployment scales up, however, optimizing your code becomes increasingly
important.

### Maintaining persistent HTTP/S connections

Failure to maintain persistent connections can result in quickly exhausting connection quotas.

Adapted (not in the official docs): `req` is declared as a local constant, the destination is a fixed placeholder host, the response is size limited, and error details are logged instead of returned.
```javascript
const http = require('http');
const functions = require('firebase-functions');

// Setting the `keepAlive` option to `true` keeps
// connections open between function invocations
const agent = new http.Agent({keepAlive: true});
const MAX_BYTES = 1024 * 1024; // example limit

exports.function = functions.https.onRequest((request, response) => {
    const fail = e => {
        console.error(e);
        if (!response.headersSent) response.status(502).send('Upstream request failed');
    };
    const req = http.request({
        host: 'example.com', // fixed destination; do not take it from the request
        port: 80,
        path: '/',
        method: 'GET',
        timeout: 10000,
        agent: agent, // Holds the connection open after the first invocation
    }, res => {
        let rawData = '';
        res.setEncoding('utf8');
        res.on('data', chunk => {
            rawData += chunk;
            if (rawData.length > MAX_BYTES) req.destroy(new Error('Response too large'));
        });
        res.on('error', fail);
        res.on('end', () => {
            if (!response.headersSent) response.status(200).type('text/plain').send(`Data: ${rawData}`);
        });
    });
    req.on('timeout', () => req.destroy(new Error('Upstream timeout')));
    req.on('error', fail);
    req.end();
});
```

### Accessing Google APIs

The example below uses [Cloud
Pub/Sub](https://cloud.google.com/pubsub/docs/reference/libraries), but this approach
also works for other client libraries---for example, [Cloud Natural
Language](https://cloud.google.com/natural-language/docs/reference/libraries) or
[Cloud Spanner](https://cloud.google.com/spanner/docs/reference/libraries). Note that
performance improvements may depend on the current implementation of particular
client libraries.

Creating a Pub/Sub client object results in one connection and two DNS queries
per invocation. To avoid unnecessary connections and DNS queries, create the
Pub/Sub client object in global scope as shown in the sample below:

Adapted (not in the official docs): updated to the current `@google-cloud/pubsub` API (`new PubSub()`, `publishMessage`), with a placeholder topic name and no error details in the response.
```javascript
const {PubSub} = require('@google-cloud/pubsub');
const functions = require('firebase-functions');
const pubsub = new PubSub();

exports.function = functions.https.onRequest(async (req, res) => {
    const topic = pubsub.topic('my-topic');

    try {
        await topic.publishMessage({data: Buffer.from('Test message')});
        res.status(200).send('1 message published');
    } catch (err) {
        console.error(err);
        res.status(500).send('Error publishing the message');
    }
});
```

### Outbound connections

#### Outbound request timeouts

There is a timeout after 10 minutes of idle time for requests from your function
to the VPC network. For requests from your function to the internet, there is a
timeout after 20 minutes of idle time.

#### Outbound connection resets

Connection streams from your function to both the [VPC
network](https://cloud.google.com/run/docs/configuring/connecting-vpc) and
internet can be occasionally terminated and replaced when underlying
infrastructure is restarted or updated. If your application reuses long-lived
connections, we recommend that you configure your application to re-establish
connections to avoid the reuse of a dead connection.

### Load-testing your function

To measure how many connections your function performs on average, deploy
it as a HTTP function and use a performance-testing framework to invoke it at
certain QPS. One possible choice is [Artillery](https://artillery.io/), which
you can invoke with a single line:

```
$ artillery quick -d 300 -r 30 URL
```

This command fetches the given URL at 30 QPS for 300 seconds.

After performing the test, check the usage of your connection quota on the
[Cloud Functions API quota page](https://console.cloud.google.com/apis/api/cloudfunctions.googleapis.com/quotas)
in the Google Cloud console. If the usage is consistently around 30 (or its
multiple), you are establishing one (or several) connections in every
invocation. After you optimize your code, you should see a few (10-30)
connections occur only at the beginning of the test.

You can also compare the CPU cost before and after the optimization on the CPU quota plot on the same page.

## Notes

- Load-test only functions you own, in a test project: the command generates billable traffic and can affect other services that the function calls.
- Both samples are `onRequest` functions without authentication. Restrict who can call them before deploying; the Pub/Sub one publishes a message on every request.
- Adapted: the official samples use the root `firebase-functions` import with `functions.https.onRequest`. In `firebase-functions` 7.4.1 the root export is the 2nd gen API.
- Adapted: the official Pub/Sub sample calls `PubSub()` without `new` and `topic.publish()`, which the current `@google-cloud/pubsub` types no longer offer as shown; the HTTP sample assigns an undeclared `req` and leaves the host and path empty.
- Current connection and DNS quotas: https://cloud.google.com/functions/quotas
- Source: https://firebase.google.com/docs/functions/networking (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Tips and tricks](./tips.md)
- [HTTP triggers](./http-events.md)
- [Quotas and limits](./quotas.md)
