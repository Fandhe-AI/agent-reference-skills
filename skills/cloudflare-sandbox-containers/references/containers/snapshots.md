---
source: https://developers.cloudflare.com/containers/guides/snapshots/
---

# Use snapshots

Save and restore a running container's filesystem with `snapshotContainer()` and the `containerSnapshot` start option. Supported only for `durable_object` scheduling policy applications.

## Signature / Usage

Adapted (not in the official docs): the two official examples (save, restore) are combined into one class, and `restoreContainer()` returns early when the container is already running because `start()` throws in that case; see Notes.

```js
import { DurableObject } from "cloudflare:workers";

export class MyDurableObject extends DurableObject {
	async saveContainer() {
		const containerSnapshot = await this.ctx.container.snapshotContainer({
			name: "before-upgrade",
		});

		await this.ctx.storage.put("containerSnapshot", containerSnapshot);
	}

	async restoreContainer() {
		const containerSnapshot = await this.ctx.storage.get("containerSnapshot");

		if (!containerSnapshot || this.ctx.container.running) {
			return;
		}

		this.ctx.container.start({ containerSnapshot, enableInternet: false });
	}
}
```

List, get, and delete snapshots with the Cloudflare CLI (`cf containers snapshots delete` asks for confirmation; pass `--force` to skip it, for example in scripts):

```sh
cf containers snapshots list
```

```sh
cf containers snapshots get <SNAPSHOT_ID>
```

```sh
cf containers snapshots delete <SNAPSHOT_ID>
```

Each list response returns a page of snapshot objects in `result` and pagination metadata in `result_info`:

```json
{
	"success": true,
	"errors": [],
	"messages": [],
	"result": [
		{
			"id": "a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c5d",
			"parent_snapshot_id": null,
			"application_id": "f1e2d3c4-b5a6-4987-8765-43210fedcba9",
			"snapshot_type": "rootfs",
			"dir_id": null,
			"image_ref": "registry.cloudflare.com/00000000000000000000000000000000/my-app@sha256:0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef",
			"image_digest": "sha256:0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef",
			"blob_size_bytes": 4728,
			"created_at": "2026-01-15T12:00:00Z"
		}
	],
	"result_info": {
		"per_page": 100,
		"next_page_token": "..."
	}
}
```

## Notes

- Adapted from the official docs: `restoreContainer()` skips the restore when the container is already running; `start()` throws `Error` in that case (see durable-object-container.md), and restoring would not replace a live filesystem anyway.
- Snapshots capture the writable filesystem but not memory or running processes; a restored container runs its entrypoint again. They are immutable: after restoring and changing files, create a new snapshot.
- A snapshot is tied to the image version it came from and is not portable to another image; after updating the image, snapshot a container running the new image.
- The returned handle is a plain data object: store it (for example in Durable Object storage) and restore it later, including from another Durable Object. The Worker API has no list, get, or delete method (use `cf` or the Cloudflare API).
- Retention: implicit 30-day time-to-live, refreshed by each restore; no custom TTL yet. Maximum snapshot size 20 GB (see limits.md). `image` and `containerSnapshot` cannot be passed together.
- `default`-policy applications cannot create or restore snapshots.
- Container snapshots are in public beta.
- Managing snapshots: use the Cloudflare CLI (`cf`) or the Cloudflare API to list, get, and delete the snapshots in your account (the API token needs **Containers Read** to list or get, **Containers Write** to delete). The Worker `ctx.container` API has no list, get, or delete methods, and snapshots are not listed in the dashboard. A snapshot is stored in the same managed registry as the image it was created from, so you cannot choose a different jurisdiction for it; if your image is in a regional managed registry, pass `--jurisdiction` (CLI) or the `jurisdiction` query parameter (API) with `eu`, `fedramp`, or `us`.
- Listing: snapshots are grouped by application, newest first within each. A new snapshot can take up to a minute to appear, and a deleted one up to a minute to disappear. Options: `application_id` (`--application-id`), `per_page` (`--per-page`, 1 to 1000, default 100), `page_token` (`--page-token`, from `result_info.next_page_token`), `jurisdiction` (`--jurisdiction`).
- Deleting is permanent and cannot be undone. Running Containers already started from the snapshot continue to run, but later `ctx.container.start()` calls that reference it fail. Large snapshots can return `202 Accepted` and finish in the background (repeat the request; `404 Not Found` after a `202` means it finished). `409 Conflict` leaves the snapshot unchanged: `SNAPSHOT_HAS_CHILDREN` (child snapshots listed in `child_ids`; delete them first) or `SNAPSHOT_IN_USE` (retry after the `expires_at` time). A missing snapshot returns `404` with `SNAPSHOT_NOT_FOUND`.
- Source: https://developers.cloudflare.com/containers/guides/snapshots/ (cloudflare-docs production `9849621`, fetched 2026-12-10).

## Related

- [Durable Object Container API](./durable-object-container.md)
- [Scheduling policy](./scheduling-policy.md)
- [Limits](./limits.md)
