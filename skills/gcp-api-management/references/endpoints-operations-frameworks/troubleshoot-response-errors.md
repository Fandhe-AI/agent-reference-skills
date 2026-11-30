---
source: https://docs.cloud.google.com/endpoints/docs/openapi/troubleshoot-response-errors
---

# Troubleshooting Endpoints response errors

How to troubleshoot error responses from requests to your Cloud Endpoints API: `BAD_GATEWAY`, ESPv2 connection failures, API key and Service Control errors, `Method does not exist`, App Engine flexible environment errors, and checking the Cloud Logging logs.

## Signature / Usage

### Allow methods not listed in the OpenAPI document

If you don't see the method you are calling in the `paths` section of your OpenAPI document, add the method or add this flag at the top level of the file:

```yaml
x-google-allow: all
```

With this flag, every call, with or without an API key or user authentication, passes through ESP to your API, so adding the missing method to `paths` is the safer fix.

### App Engine flexible `BAD_GATEWAY` (502) out of memory

Look in `vm.syslog` for an entry like:

```text
kernel: [  133.706951] Out of memory: Kill process 4490 (java) score 878 or sacrifice child
kernel: [  133.714468] Killed process 4306 (java) total-vm:5332376kB, anon-rss:2712108kB, file-rss:0kB
```

If you see `Out of memory`, add this to `app.yaml` to increase the size of the default VM:

```yaml
resources:
  memory_gb: 4
```

Then redeploy:

```bash
gcloud app deploy
```

### Windows `curl` quoting

```text
--data "{\"message\":\"hello world\"}"
```

## Options / Props

| Message / code | Meaning and fix |
|---|---|
| `BAD_GATEWAY` (error code `13`) | ESP can't reach the backend. Check the backend is running and the ESP `--backend` flag (short `-a`) has the right address and port (deployment manifest on GKE, `docker run` on Compute Engine). On App Engine flexible the code might be `502`. |
| `upstream connect error or disconnect/reset before headers. reset reason: connection failure` (HTTP `503` or gRPC `14`) | ESPv2 can't reach the backend. Backend scheme must match: OpenAPI `http://`, gRPC `grpc://`; on Cloud Run `https://` or `grpcs://`. ESPv2 resolves IPv6 first and falls back to IPv4; force IPv4 with the `--backend_dns_lookup_family` flag (common with a Serverless VPC Connector, as VPCs do not support IPv6 traffic). |
| `API ... is not enabled for the project` | The API key was created in a different Google Cloud project than the API. Create the key in the API's project, or enable the API in the key's project. |
| `Service control request failed with HTTP response code 403` (error code `14`) | `servicecontrol.googleapis.com` isn't enabled on the project, or the ESP service account lacks permissions. |
| `Method doesn't allow unregistered callers` | An API key is required in the `security` section but the request has no API key in the `key` query parameter. |
| `Method does not exist` | The HTTP method and URL path weren't found in the deployed service configuration (check **Deployment history**). |
| `error_cause` = `application` (Logs Explorer) | An issue in your code. Any other value you can't fix: export the log and include it when contacting Google. |

## Notes

- `x-google-allow: all` means all calls, with or without an API key or user authentication, pass through ESP to your API. Use it only when that is intended.
- App Engine flexible: after deployment, error `502`, `503` or another server error may appear for a few minutes; wait a minute and retry. The default flexible VM has 1GB of memory, with only 600MB available for the application container. If `rollout_strategy: managed` is set in `endpoints_api_service`, redeploy with `gcloud app deploy`.
- In the Windows PowerShell versions where the tutorial `Invoke-WebRequest` example fails, the source suggests Cloud Shell, Postman (POST, header `content-type: application/json`, body `{"message":"hello world"}`, actual API key in the URL) or `curl` for Windows with the `--data` form shown above (Windows doesn't handle double quotation marks nested inside single quotation marks).
- Checking logs: in the Logs Explorer select **Produced API** > your service, adjust the time range, expand the JSON payload and look at `error_cause`.
- Try fixes such as increasing VM memory in a disposable project first.
- Distance line: Cloud Logging is covered by the `gcp-observability` skill; the OpenAPI `x-google-*` extensions are covered in the OpenAPI pages of this skill.
- The source also shows the Console steps.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/troubleshoot-response-errors (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [troubleshoot.md](./troubleshoot.md)
- [ref-endpoints-logs.md](./ref-endpoints-logs.md)
