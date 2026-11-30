---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/routes-and-domains
---

# Routes and domains in Kf (Kf 2.11)

How routes and domains work in Kf and how developers and administrators configure them for an app deployed on a Kf cluster. You must create a domain and routes to give external access to your application. Routes are made of host, domain and path (in `payroll.mydatacenter.example.com/login`: host `payroll`, domain `mydatacenter.example.com`, path `/login`).

## Signature / Usage

### List routes

```text
$ kf routes
Getting Routes in Space: my-space
Found 2 Routes in Space my-space

HOST    DOMAIN       PATH    APPS
echo    example.com  /       echo
*       example.com  /login  uaa
```

### Create a route

Adapted (not in the official docs): The `$ ` shell-prompt prefixes are removed so the commands can be pasted as they are.

```bash
# Create a Route in the targeted Space to match traffic for myapp.example.com/*
kf create-route example.com --hostname myapp

# Create a Route in the Space myspace to match traffic for myapp.example.com/*
kf create-route -n myspace example.com --hostname myapp

# Create a Route in the targeted Space to match traffic for myapp.example.com/mypath*
kf create-route example.com --hostname myapp --path /mypath

# You can also supply the Space name as the first parameter if you have
# scripts that rely on the old cf style API.
kf create-route myspace example.com --hostname myapp # myapp.example.com
```

### Map, unmap and delete a route

`map-route` creates the Route if it doesn't exist yet.

The source of this page writes `--host` and `--path mypath` for `kf map-route`, `kf unmap-route` and `kf delete-route`, while `kf create-route` above uses `--hostname` and `--path /mypath`, and the blue-green page uses `kf map-route ... --hostname` ([howto-blue-green.md](./howto-blue-green.md)). The Kf CLI reference was not checked here; confirm the flag names with `kf map-route --help` before you run the commands.

Adapted (not in the official docs): The `$ ` shell-prompt prefixes are removed so the commands can be pasted as they are.

```bash
kf map-route MYAPP mycluster.example.com --host myapp --path mypath
```

Adapted (not in the official docs): The `$ ` shell-prompt prefixes are removed so the commands can be pasted as they are.

```bash
kf unmap-route MYAPP mycluster.example.com --host myapp --path mypath
```

Adapted (not in the official docs): The `$ ` shell-prompt prefixes are removed so the commands can be pasted as they are.

```bash
kf delete-route mycluster.example.com --host myapp --path mypath
```

### Manage routes declaratively in the app manifest

```yaml
---
applications:
- name: my-app
  # ...
  routes:
  - route: example.com
  - route: www.example.com/path
```

## Options / Props

| Topic | Behavior |
|---|---|
| Internal address | `app-name.space-name.svc.cluster.local`, available by default to pods running apps in the cluster over the Cloud Service Mesh mesh network; mutual TLS is enabled by default. Not accessible from outside the cluster. |
| App load balancing | Istio routes traffic to healthy instances using a round-robin policy; it can't currently be changed. |
| No app on a Route | Requests return an HTTP 503 status code (also after `kf create-route` when no App is bound). |
| Route parts | A Route must contain a domain; host and path are optional. Multiple Routes can share the same host and domain with different paths; multiple Apps can share a Route and traffic is split between them. With Apps bound to different paths, priority is longest to shortest path. |
| Routing CRDs | `VirtualService` (one per domain, merges all Routes of that domain in a Space), `Route` (one external URL), `Service` (abstract name for all instances of an App, same name as the App), `App`. |

## Notes

- Kf doesn't currently support TCP port-based routing. Use a Kubernetes LoadBalancer to expose a TCP port to the Internet. Ports are available on the cluster internal App address `<app-name>.<space>`.
- Routes that share the same host and domain must be in the same Space.
- Declaring Routes in the manifest only creates new Routes; it does not delete Routes created manually or by a previous push.
- Deleting a Route stops traffic from being routed to all Apps listening on the Route. Try route deletion in a disposable Space first.
- Source inconsistency: this page uses `--hostname` and `--path /mypath` with `kf create-route` but `--host` and `--path mypath` with `kf map-route`, `kf unmap-route` and `kf delete-route`; the blue-green page (https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/howto-blue-green) uses `--hostname` with `kf map-route`. The commands are kept as the source writes them, and the text states the difference.
- Adapted from the official docs: the source writes these commands with a leading `$ ` shell prompt; the prompt is removed.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/routes-and-domains (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [setting-up-a-custom-domain.md](./setting-up-a-custom-domain.md)
- [howto-blue-green.md](./howto-blue-green.md)
- [manifest.md](./manifest.md)
- [service-discovery.md](./service-discovery.md)
