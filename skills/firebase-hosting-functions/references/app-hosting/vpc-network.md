---
source: https://firebase.google.com/docs/app-hosting/vpc-network
---

# Connect to a VPC network

Reach private services such as Cloud SQL, Spanner, Memorystore, or internal services. VPC access exists only at runtime, not at build time.

## Signature / Usage

Direct VPC egress (simpler, faster, cheaper, one IP per container; recommended) or a Serverless VPC Access connector (pools IPs for larger apps; the VM is billed):

```yaml
runConfig:
  vpcAccess:
    egress: PRIVATE_RANGES_ONLY # Default value
    networkInterfaces:
      # Specify at least one of network and/or subnetwork
      - network: my-network-id
        subnetwork: my-subnetwork-id
```

```yaml
runConfig:
  vpcAccess:
    egress: ALL_TRAFFIC
    connector: connector-id
```

### Example: Memorystore for Redis from Next.js

Create a Basic tier instance in the **same region as the backend**, on the `default` network or your own, then set the egress and the connection variables:

```yaml
runConfig:
  vpcAccess:
    egress: PRIVATE_RANGES_ONLY # Default value
    networkInterfaces:
      - network: my-network-id
```

Adapted (not in the official docs): the port is quoted so that the value is a string.
```yaml
env:
  # Sample only. Use actual values provided by Memorystore
  - variable: REDISPORT
    value: "6379"
  - variable: REDISHOST
    value: 10.127.16.3
```

Run `npm install redis@latest`, then share one client (`src/lib/redis.js`):

Adapted (not in the official docs): the connection promise is cached so that concurrent requests do not open several connections, and it is discarded when the connection fails.
```javascript
import { createClient } from "redis";

// Set these environment variables in apphosting.yaml
const REDISHOST = process.env.REDISHOST;
const REDISPORT = process.env.REDISPORT;

let clientPromise;

export function getClient() {
  if (!clientPromise) {
    const client = createClient({
      socket: {
        host: REDISHOST,
        port: Number(REDISPORT),
      },
    });
    client.on("error", (err) => console.error("Redis Client Error", err));
    clientPromise = client.connect().catch((err) => {
      clientPromise = undefined;
      throw err;
    });
  }

  return clientPromise;
}
```

Use it from a route handler (`src/app/counter/route.js`):

```javascript
import { getClient } from "@/lib/redis.js";

export async function GET(request) {
  const redisClient = await getClient();
  const count = await redisClient.get("counter");

  return Response.json({ count });
}

export async function POST(request) {
  const redisClient = await getClient();
  const count = await redisClient.incr("counter");

  return Response.json({ count });
}
```

### Local development

Point the emulator at a local Redis with `apphosting.emulator.yaml`:

```yaml
env:
  - variable: REDISHOST
    value: 127.0.0.1
```

## Notes

- The `POST` handler in the example has no authentication: anyone who can reach the URL can increment the counter. Verify the caller before changing data.
- Specify at least one of `network` or `subnetwork`. The default `egress` is `PRIVATE_RANGES_ONLY`.
- Adapted: `REDISPORT` is quoted because environment variable values are strings; unquoted, YAML reads `6379` as a number.
- Adapted: the official client module is changed to cache the connection promise, so that concurrent first requests share one connection and a failed connection is retried on the next call.
- Source: https://firebase.google.com/docs/app-hosting/vpc-network (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Configure a backend](./configure.md)
- [Test locally with the App Hosting emulator](./emulate.md)
