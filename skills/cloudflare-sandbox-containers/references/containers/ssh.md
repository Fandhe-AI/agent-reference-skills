---
source: https://developers.cloudflare.com/containers/guides/ssh/
---

# SSH

Open a shell in running container instances with the Cloudflare CLI (`cf containers ssh`) or Wrangler (`wrangler containers ssh`). Anyone with write access to a Container can do so. Containers do not expose a public port for the shell or SSH; the only way to connect is through the CLI, which authenticates against your Cloudflare account.

## Signature / Usage

Open a shell. Containers that use the `durable_object` scheduling policy (`schedulingPolicy: "durable-object"` in `cloudflare.config.ts`) need no SSH keys and no local OpenSSH install. For Containers in a jurisdiction and Containers that use the `default` scheduling policy, the command connects with your local OpenSSH client. The shell and any command run inside the remote container instance, never on your host.

```sh
wrangler containers ssh <INSTANCE_ID>
```

```sh
cf containers ssh <INSTANCE_ID>
```

Run a command instead of the default shell by passing it after `--`:

```sh
wrangler containers ssh <INSTANCE_ID> -- ls -al
```

```sh
cf containers ssh <INSTANCE_ID> -- ls -al
```

The command runs directly, not through a shell. For shell syntax such as pipes, run `sh -c`:

```sh
wrangler containers ssh <INSTANCE_ID> -- sh -c 'ls / | head'
```

```sh
cf containers ssh <INSTANCE_ID> -- sh -c 'ls / | head'
```

Pipe data to the command, for example to copy a file into the Container:

```sh
cat config.json | wrangler containers ssh <INSTANCE_ID> -- sh -c 'cat > /tmp/config.json'
```

```sh
cat config.json | cf containers ssh <INSTANCE_ID> -- sh -c 'cat > /tmp/config.json'
```

Turn off shell and SSH access in `cloudflare.config.ts`:

```ts
import { defineConfig, defineContainer, exports } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

const myContainer = defineContainer({
	name: "my-container",
	schedulingPolicy: "durable-object",
	ssh: {
		enabled: false,
	},
});

export default defineConfig({
	worker: {
		name: "my-container-worker",
		entrypoint,
		compatibilityDate: "$today",
		exports: {
			MyContainer: exports.durableObject({
				storage: "sqlite",
				container: myContainer,
			}),
		},
	},
	containers: [myContainer],
});
```

Connect with OpenSSH through a `ProxyCommand` (needed for port forwarding, and for SFTP and other tools that use the SSH protocol, such as VS Code Remote-SSH). It needs an `ssh-ed25519` public key in `authorizedKeys` (`authorized_keys` in Wrangler):

```ts
import { defineConfig, defineContainer, exports } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

const myContainer = defineContainer({
	name: "my-container",
	image: { dockerfile: "./Dockerfile" },
	authorizedKeys: [
		{
			name: "<NAME>",
			publicKey: "<YOUR_PUBLIC_KEY_HERE>",
		},
	],
});

export default defineConfig({
	worker: {
		name: "my-container-worker",
		entrypoint,
		compatibilityDate: "$today",
		exports: {
			MyContainer: exports.durableObject({
				storage: "sqlite",
				container: myContainer,
			}),
		},
	},
	containers: [myContainer],
});
```

`wrangler.jsonc` (Wrangler):

```jsonc
{
	"containers": [
		{
			// other options here...
			"authorized_keys": [
				{
					"name": "<NAME>",
					"public_key": "<YOUR_PUBLIC_KEY_HERE>"
				}
			]
		}
	]
}
```

```sh
ssh -o ProxyCommand="wrangler containers ssh %h" cloudchamber@<INSTANCE_ID>
```

```sh
ssh -o ProxyCommand="cf containers ssh %h" cloudchamber@<INSTANCE_ID>
```

Forward local port `8080` to port `8080` in the Container:

```sh
ssh -o ProxyCommand="cf containers ssh %h" -L 8080:localhost:8080 cloudchamber@<INSTANCE_ID>
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| ssh.enabled | boolean | `true` | Controls all access through `cf containers ssh` and `wrangler containers ssh`; `false` turns off shell and SSH access. |
| authorizedKeys[].name (`authorized_keys[].name` in Wrangler) | string | — | Display name of the key. |
| authorizedKeys[].publicKey (`authorized_keys[].public_key` in Wrangler) | string | — | Public key; only `ssh-ed25519` is supported. |
| `--tty` | flag | — | Always allocate a terminal. Without it, a terminal is allocated when standard input and output are terminals. |
| `--no-tty` | flag | — | Never allocate a terminal. |
| `--stdio` | flag | — | Force pipe mode for use as a ProxyCommand. |

## Notes

- Find the instance ID with `wrangler containers instances`, `cf containers applications instances list --application-id <APPLICATION_ID>` (find the application ID with `cf containers applications list`), or in the Cloudflare dashboard. The instance must be running: the CLI does not start a stopped container, and an open shell does not keep one alive.
- The CLI exits with the exit code of the remote command. If standard input and standard output are both redirected and you pass no command, it acts as an OpenSSH proxy; to run a shell with redirected streams, pass a command after `--`, or pass `--tty`.
- SFTP also needs an SFTP server in the Container image, such as the `openssh-sftp-server` package on Debian.
- Without the `containers_pid_namespace` compatibility flag, all processes in the VM are visible when you connect. The flag is on by default for Workers with a compatibility date of `2026-04-01` or later.
- The full `ssh` / `authorized_keys` key table in Wrangler is in the cloudflare-wrangler skill.
- Source: https://developers.cloudflare.com/containers/guides/ssh/ (cloudflare-docs production `9849621`, fetched 2026-12-10).

## Related

- [Configure Containers](./wrangler-configuration.md)
- [Scheduling policy](./scheduling-policy.md)
