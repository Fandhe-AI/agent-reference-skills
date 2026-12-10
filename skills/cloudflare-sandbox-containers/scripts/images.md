---
source: https://developers.cloudflare.com/containers/guides/image-management/, https://developers.cloudflare.com/workers/wrangler/commands/containers/
---

# Images

Build, push, list, and delete images, and configure authentication for private registries. Full flag tables belong to the cloudflare-wrangler skill. Docker or a compatible CLI is required.

## Signature / Usage

### Build and push an image (one step)

```sh
npx wrangler containers build -p -t <TAG> .
```

With the Cloudflare CLI:

```sh
cf containers build . --tag <TAG> --push
```

Set the printed registry URI (`registry.cloudflare.com/<YOUR_ACCOUNT_ID>/<IMAGE>:<TAG>`) as `image` in the Wrangler configuration.

### Push an image from another registry to the Cloudflare Registry

```sh
docker pull <PUBLIC_IMAGE>
docker tag <PUBLIC_IMAGE> <IMAGE>:<TAG>
npx wrangler containers push <IMAGE>:<TAG>
```

```sh
cf containers push --tag <IMAGE>:<TAG>
```

With the `durable_object` scheduling policy, external registries cannot be referenced directly, so this procedure is required.

### Get the digest of a pushed image

```sh
docker image inspect --format '{{join .RepoDigests "\n"}}' registry.cloudflare.com/<YOUR_ACCOUNT_ID>/<IMAGE>:<TAG>
```

Use the line starting with `registry.cloudflare.com/` as the `image` of a named image (in the `@sha256:<DIGEST>` form).

### List images

```sh
npx wrangler containers images list
```

```sh
cf containers images list
```

### Delete an image

```sh
npx wrangler containers images delete <IMAGE>:<TAG>
```

```sh
cf containers images delete <IMAGE>:<TAG>
```

> **Warning**: Rolling the Worker back to an earlier version that uses a deleted image results in an error.

### Authenticate to a private Docker Hub image (interactive)

```sh
npx wrangler containers registries configure docker.io --dockerhub-username=<YOUR_DOCKERHUB_USERNAME>
```

Enter the secret (a read-only personal access token) at the interactive prompt; it is stored in Secrets Store.

### Authenticate to Docker Hub (CI / scripts)

```sh
printf '%s' "$DOCKERHUB_PAT" | npx wrangler containers registries configure docker.io --dockerhub-username=<YOUR_DOCKERHUB_USERNAME> --secret-name=<SECRET_NAME> --skip-confirmation
```

Pass the secret on stdin, not as an argument. Supply `DOCKERHUB_PAT` through the environment.

### Authenticate to Amazon ECR (interactive)

```sh
npx wrangler containers registries configure <AWS_ACCOUNT_ID>.dkr.ecr.<AWS_REGION>.amazonaws.com --aws-access-key-id=<AWS_ACCESS_KEY_ID>
```

### Authenticate to Amazon ECR (CI / scripts)

```sh
printf '%s' "$AWS_SECRET_ACCESS_KEY" | npx wrangler containers registries configure <AWS_ACCOUNT_ID>.dkr.ecr.<AWS_REGION>.amazonaws.com --aws-access-key-id=<AWS_ACCESS_KEY_ID> --secret-name=<SECRET_NAME> --skip-confirmation
```

Use a read-only IAM user. Public ECR is not supported.

### Authenticate to Google Artifact Registry (interactive)

```sh
npx wrangler containers registries configure <REGION>-docker.pkg.dev --gar-email=<SERVICE_ACCOUNT_EMAIL>
```

Only `*-docker.pkg.dev` hosts are supported (`gcr.io` is not).

### Authenticate to Google Artifact Registry (CI / scripts)

```sh
cat <PATH_TO_KEY> | npx wrangler containers registries configure <REGION>-docker.pkg.dev --gar-email=<SERVICE_ACCOUNT_EMAIL> --secret-name=<SECRET_NAME> --skip-confirmation
```

Pass the service account JSON key on stdin. Do not keep the key file in the repository.

### Reference an existing Secrets Store secret

```sh
npx wrangler containers registries configure <REGION>-docker.pkg.dev --gar-email=<SERVICE_ACCOUNT_EMAIL> --secret-name=<EXISTING_SECRET_NAME> --skip-confirmation
```

## Notes

- With the Cloudflare CLI, private registries are registered with `cf containers registries create --domain <DOMAIN> --kind <DockerHub|ECR|GAR> --auth-public-credential <PUBLIC_CREDENTIAL> --auth-private-credential-store-id <STORE_ID> --auth-private-credential-secret-name <SECRET_NAME>` after storing the credential in Secrets Store with the `containers` scope (`npx wrangler secrets-store secret create <STORE_ID> --name <SECRET_NAME> --scopes containers --remote < '<SECRET_FILE>'`, with a file holding only the credential); see image-management.md. The `durable_object` policy does not use these credentials. Adapted from the official docs: the page stores the credential with `cf secrets-store secrets create ... --body "$(cat '<SECRET_FILE>.json')"`, which places it in the process arguments; `cf` 1.0.0 has no stdin or file form for `--body`, so Wrangler reads the value from standard input. Delete the file afterward.

- Use read-only registry credentials and pass secrets on stdin or through the environment, never as command arguments. Exception: the `cf secrets-store secrets create ... --body` form above takes the value as an argument (the official page documents no stdin option), so apply the caution in the first Notes bullet.
- `containers images delete` is destructive; confirm the tag first.

## Related

- [Image management](../references/containers/image-management.md)
