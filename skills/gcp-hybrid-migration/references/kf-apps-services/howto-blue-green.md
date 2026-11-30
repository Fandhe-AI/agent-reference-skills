---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/howto-blue-green
---

# Blue-green deployment in Kf (Kf 2.11)

Deploy a new version of an application and migrate traffic from the old to the new version by mapping both Apps to the same route with weights.

## Signature / Usage

### Push the initial App

Adapted (not in the official docs): The `$ ` shell-prompt prefixes are removed so the commands can be pasted as they are.

```bash
kf push app-v1 --route my-app.my-space.example.com
```

### Push the updated App without routes

Adapted (not in the official docs): The `$ ` shell-prompt prefixes are removed so the commands can be pasted as they are.

```bash
kf push app-v2 --no-route
```

### Add routes to the updated App

Bind the existing routes to the updated App with a weight of 0 so it gets no requests.

Adapted (not in the official docs): The `$ ` shell-prompt prefixes are removed so the commands can be pasted as they are.

```bash
kf map-route app-v2 my-space.example.com --hostname my-app --weight 0
```

### Shift traffic

Adapted (not in the official docs): The `$ ` shell-prompt prefixes are removed so the commands can be pasted as they are.

```bash
kf map-route app-v1 my-space.example.com --hostname my-app --weight 80
kf map-route app-v2 my-space.example.com --hostname my-app --weight 20
```

If the deployment is going well, shift more traffic:

Adapted (not in the official docs): The `$ ` shell-prompt prefixes are removed so the commands can be pasted as they are.

```bash
kf map-route app-v1 my-space.example.com --hostname my-app --weight 50
kf map-route app-v2 my-space.example.com --hostname my-app --weight 50
```

### Complete traffic shifting

Adapted (not in the official docs): The `$ ` shell-prompt prefixes are removed so the commands can be pasted as they are.

```bash
kf map-route app-v1 my-space.example.com --hostname my-app --weight 0
kf map-route app-v2 my-space.example.com --hostname my-app --weight 100
```

### Turn down the original App

Remove the original route and stop the App:

Adapted (not in the official docs): the domain is `my-space.example.com`, as in every other command on the page; the `$ ` shell-prompt prefixes are removed so the commands can be pasted as they are.

```bash
kf unmap-route app-v1 my-space.example.com --hostname my-app
kf stop app-v1
```

Or delete the App and all associated route mappings:

Adapted (not in the official docs): The `$ ` shell-prompt prefixes are removed so the commands can be pasted as they are.

```bash
kf delete app-v1
```

## Options / Props

| Flag | Description |
|---|---|
| `--weight` | Weights split traffic proportionally to the sum of the weights of all Apps mapped to the route. It's common to treat weights as percentages. |

## Notes

- Corrected from the official docs: the source writes `kf unmap-route app-v1 myspace.example.com --hostname my-app`, while the route in the same walkthrough is `my-space.example.com`.
- Turn down the original App only after you are satisfied that quick rollbacks aren't needed. `kf delete app-v1` deletes the App and its route mappings; try the flow in a disposable Space first.
- Multiple Apps sharing a Route split traffic between them, as described in [routes-and-domains.md](./routes-and-domains.md).
- Adapted from the official docs: the source writes these commands with a leading `$ ` shell prompt; the prompt is removed.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/howto-blue-green (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [routes-and-domains.md](./routes-and-domains.md)
- [deploying-an-app.md](./deploying-an-app.md)
