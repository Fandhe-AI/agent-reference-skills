---
source: https://firebase.google.com/docs/database/rest/retrieve-data
---

# Retrieve data (REST)

Read with `GET`, filter with query parameters and stream changes with server-sent events.

## Signature / Usage

```bash
curl 'https://docs-examples.firebaseio.com/fireblog/posts.json?print=pretty'
```

### Shallow

```bash
curl 'https://docs-examples.firebaseio.com/rest/retrieving-data.json?shallow=true&print=pretty'
```

### Timeout

```bash
curl 'https://docs-examples.firebaseio.com/rest/retrieving-data.json?timeout=10s'
```

### Filter

By a child key, a nested child, the key or the value:

```bash
curl 'https://dinosaur-facts.firebaseio.com/dinosaurs.json?orderBy="height"&startAt=3&print=pretty'
```

```bash
curl 'https://dinosaur-facts.firebaseio.com/dinosaurs.json?orderBy="dimensions/height"&startAt=3&print=pretty'
```

```bash
curl 'https://dinosaur-facts.firebaseio.com/dinosaurs.json?orderBy="$key"&startAt="a"&endAt="m"&print=pretty'
```

```bash
curl 'https://dinosaur-facts.firebaseio.com/scores.json?orderBy="$value"&startAt=50&print=pretty'
```

Limits:

```bash
curl 'https://dinosaur-facts.firebaseio.com/dinosaurs.json?orderBy="weight"&limitToLast=2&print=pretty'
```

Combined, with a value read first:

Adapted (not in the official docs): the backticks are replaced with `$( )`.

```bash
MY_FAV_DINO_HEIGHT=$(curl "https://dinosaur-facts.firebaseio.com/dinosaurs/stegosaurus/height.json")
curl "https://dinosaur-facts.firebaseio.com/dinosaurs.json?orderBy=\"height\"&endAt=${MY_FAV_DINO_HEIGHT}&print=pretty"
```

### Stream

Set `Accept: text/event-stream`, follow HTTP redirects (307 in particular) and add credentials if the location needs them. The server sends events like these:

```text
// Set your entire cache to {"a": 1, "b": 2}
event: put
data: {"path": "/", "data": {"a": 1, "b": 2}}

// Put the new data in your cache under the key 'c', so that the complete cache now looks like:
// {"a": 1, "b": 2, "c": {"foo": true, "bar": false}}
event: put
data: {"path": "/c", "data": {"foo": true, "bar": false}}

// For each key in the data, update (or add) the corresponding key in your cache at path /c,
// for a final cache of: {"a": 1, "b": 2, "c": {"foo": 3, "bar": false, "baz": 4}}
event: patch
data: {"path": "/c", "data": {"foo": 3, "baz": 4}}
```

## Options / Props

| Parameter | Meaning |
| --- | --- |
| `auth` / `access_token` | Credentials, see [Authenticate requests](./rest-auth.md) |
| `print` | `pretty`, or `silent` for `204 No Content` |
| `shallow=true` | Truncates child objects to `true`; cannot be combined with filter parameters |
| `timeout` | `3ms`, `3s` or `3min`; default and maximum `15min`; exceeding it returns `400` |
| `callback` | JSONP: wraps the response in a call to the named function |
| `orderBy` | A child key or path, `"$key"`, `"$value"` or `"$priority"`; one per request |
| `limitToFirst` / `limitToLast` | At most this many children |
| `startAt` / `endAt` / `equalTo` | Inclusive range or exact match |

| Stream event | Meaning |
| --- | --- |
| `put` | Replace the data at `path` |
| `patch` | Replace each key given in `data` at `path` |
| `keep-alive` | `null`; no action |
| `cancel` | The read is no longer allowed, or the payload is too large |
| `auth_revoked` | The credential has expired |

## Notes

- Filtered results come back **unordered**. Sort them in your code.
- Every `orderBy` on a child or value needs a matching `.indexOn` rule, otherwise the request fails with `400`.
- Values sort as `null`, `false`, `true`, numbers, strings, objects. Keys that parse as 32-bit integers sort before other keys. With `"$priority"`: no priority, then numbers, then strings, ties by key.
- String values need their double quotes inside the URL. Range queries also serve pagination.
- `callback` makes the page run whatever script the endpoint returns, so it is listed here without an example.
- Source: https://firebase.google.com/docs/reference/rest/database (`cancel` event, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/rest/retrieve-data (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Save data](./rest-save-data.md)
- [Index your data](./security-indexing-data.md)
- [Retrieve data (Admin SDK)](./admin-retrieve-data.md)
