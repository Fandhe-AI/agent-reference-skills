---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/mart-logs
---

# Apigee hybrid MART logs (v1.17)

Applies to Apigee hybrid v1.17. To troubleshoot MART issues, look at the log files. MART logs are written to stdout/stderr and can be viewed with `kubectl logs`, run on the Kubernetes administration machine.

## Signature / Usage

```bash
kubectl logs pod_name -n namespace
```

## Options / Props

### MART error codes

| Error | Description |
|-------|-------------|
| `ROUTING_SERVICE_NOT_ENABLED` `routing.RoutingServiceNotEnabled` | Occurs when `routing.service.enable` is set to false in this file in the MART pod: `/opt/apigee/edge-hybrid-mart-server/conf/routing-service.properties` |
| `HYBRID_MART_SERVER_ENDPOINT_NOT_FOUND routing.HybridMARTServerEndpointNotFound` | Occurs when the org does not have a value for the org property: `features.mart.server.endpoint` |
| `HYBRID_AUTHN_AUTHZ_TOKEN_ERROR` `routing.HybridAuthNAuthZTokenError` | Occurs when the AuthN-AuthZ service returns a non-200 response code or an invalid token |
| `MART_ENDPOINT_REQUIRED` `organizations.MartEndpointRequired` | Occurs when the org property `features.mart.server.endpoint` has a null or empty value. |
| `HTTPS_MART_ENDPOINT_REQUIRED` `organizations.HttpsMartEndpointRequired` | Occurs when the org property `features.mart.server.endpoint` has a value starting with "http://" when `mart.routing.https.validation.enable` is set to true in this file in the MART pod: `/opt/apigee/edge-hybrid-mart-server/conf/routing-service.properties` |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/mart-logs (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [logging.md](./logging.md)
- [apigee-connect.md](./apigee-connect.md)
