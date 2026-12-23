# maxConcurrentRequests

Source: https://syncpack.dev/config/max-concurrent-requests/

The maximum number of HTTP requests to your [registries](../commands/update.md) to keep in-flight at any given time when running the `update` command.

## Property

| Name | Type | Default |
|------|------|---------|
| `maxConcurrentRequests` | `number` | `12` |

## Configuration

```json
{
  "maxConcurrentRequests": 12
}
```

## Notes

- Source: https://syncpack.dev/config/max-concurrent-requests/ (tag `15.6.0`, retrieved 2026-12-23; the registry wording changed from "npm registry" in 15.4.0)
- Only used by the `update` command
- Lower values reduce network/registry load at the cost of slower update checks
- Higher values speed up update checks but increase concurrent connections
