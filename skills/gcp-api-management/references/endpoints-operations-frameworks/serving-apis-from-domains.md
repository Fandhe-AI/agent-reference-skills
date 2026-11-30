---
source: https://docs.cloud.google.com/endpoints/docs/openapi/serving-apis-from-domains
---

# Serving an Endpoints API from your domain name

How to serve a Cloud Endpoints API from a custom domain you own, for example `example.com`. As an alternative you can use a domain name managed by Google (see the cloud.goog page of this category).

## Signature / Usage

### GKE: expose ESP as a service

Create `service.yaml` for your API backends:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: echo
spec:
  ports:
  - port: 80
    targetPort: 8081
    protocol: TCP
  selector:
    app: echo-app
  type: LoadBalancer
```

Deploy and view the external IP address:

```bash
kubectl apply -f service.yaml
```

```bash
kubectl get services
```

```text
NAME         CLUSTER-IP     EXTERNAL-IP      PORT(S)    AGE
hello-node   10.X.XXX.202   10X.XXX.XX.123   8080/TCP   1m
```

The output above is the source's illustration (`hello-node`, `8080/TCP`); for the `service.yaml` above, look for the `echo` service on port `80` and its `EXTERNAL-IP`.

## Options / Props

| Platform | Setup |
|---|---|
| App Engine | Follow "Adding a custom domain for your application" (App Engine flexible). |
| Compute Engine | Reserve a global static external IP (**Attached to**: None), create an A record for your API name (for example `myapi.example.com`), create an instance group with the VM running the API and ESP, then create an HTTP(S) load balancer. |
| GKE | Expose ESP as a Kubernetes service of `type: LoadBalancer`, make the external IP static, then create an A record with that IP. |

| Compute Engine load balancer setting | Value |
|---|---|
| Backend service protocol | HTTP or HTTPS |
| Instance group port numbers | `8080` |
| Health check port | `8080` |
| Host and path rules | none needed (default **Any unmatched**) |
| Frontend IP | the reserved external IP address |
| Frontend HTTPS certificate | the SSL certificate you want |

## Notes

- Before you begin: obtain a domain name from a registrar, verify domain ownership, name your API host name with your domain name, obtain and upload your SSL certificate if you use SSL, and deploy your API and ESP.
- Compute Engine: the recommended way is a load balancer across an instance group. If requests don't reach the backend, check firewall rules so instances accept traffic on the default ESP port `8080`.
- GKE: change `selector` to match your backend labels (`app: echo-app` here) and make sure `targetPort` matches the port ESP listens on in your Deployment (the source says "ESP uses port `8081` by default"; the GKE manifests in this skill set `--http_port=8081`, see [tracing.md](./tracing.md)). The external IP can take a while to appear, so run `kubectl get services` several times. Change the generated external IP from ephemeral to **Static** on the External IP Addresses page, then create the A record.
- Source inconsistency: the same source gives "the default ESP port `8080`" for Compute Engine and "ESP uses port `8081` by default" for GKE; the GKE ESP manifests set `--http_port=8081`, and the Compute Engine `docker run` publishes container port `8080`. Use the port that your own ESP configuration sets.
- Source inconsistency: the sample `kubectl get services` output names the service `hello-node` with port `8080/TCP`, while the `service.yaml` above defines a service named `echo` on port `80`; the output is illustrative.
- The source also shows the Console steps for the load balancer and IP addresses.
- Distance line: load balancer configuration is covered by the `gcp-load-balancing` skill and DNS by `gcp-networking`.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/serving-apis-from-domains (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- GKE access: `kubectl` authenticates to GKE through `gke-gcloud-auth-plugin`, which the GKE page "Install kubectl and configure cluster access" (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl, retrieved 2026-11-16, as summarized in the `gcp-gke` skill) says `kubectl` and other clients require (mandatory for Kubernetes 1.26 and later clients). Before the `kubectl` commands, check and install the plugin and fetch the cluster credentials with `gcloud container clusters get-credentials`, as shown in `endpoints-openapi-espv2-deploy/get-started-kubernetes-engine-espv2.md`.

## Related

- [cloud-goog-dns-configure.md](./cloud-goog-dns-configure.md)
