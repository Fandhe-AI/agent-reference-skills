---
source: https://firebase.google.com/docs/storage/web/list-files
---

# List files (Web)

List the items and prefixes ("folders") below a reference.

## Signature / Usage

### All results

```js
import { getStorage, ref, listAll } from "firebase/storage";

const storage = getStorage();

// Create a reference under which you want to list
const listRef = ref(storage, 'files/uid');

// Find all the prefixes and items.
listAll(listRef)
  .then((res) => {
    res.prefixes.forEach((folderRef) => {
      // All the prefixes under listRef.
      // You may call listAll() recursively on them.
    });
    res.items.forEach((itemRef) => {
      // All the items under listRef.
    });
  }).catch((error) => {
    // Uh-oh, an error occurred!
  });
```

### Pages

```js
import { getStorage, ref, list } from "firebase/storage";

async function pageTokenExample(){
  // Create a reference under which you want to list
  const storage = getStorage();
  const listRef = ref(storage, 'files/uid');

  // Fetch the first page of 100.
  const firstPage = await list(listRef, { maxResults: 100 });

  // Use the result.
  // processItems(firstPage.items)
  // processPrefixes(firstPage.prefixes)

  // Fetch the second page if there are more elements.
  if (firstPage.nextPageToken) {
    const secondPage = await list(listRef, {
      maxResults: 100,
      pageToken: firstPage.nextPageToken,
    });
    // processItems(secondPage.items)
    // processPrefixes(secondPage.prefixes)
  }
}
```

## Options / Props

| Result | Meaning |
| --- | --- |
| `items` | References to files directly below the reference |
| `prefixes` | References to deeper levels; list them separately |
| `nextPageToken` | Position for the next `list()` call; missing on the last page |

| Object | Result |
| --- | --- |
| `correctPrefix/happyItem` | Listed below `correctPrefix/` |
| `wrongPrefix//sadItem` | Not returned: two consecutive slashes |
| `lonelyItem/` | Not returned: ends with a slash |

## Notes

- Listing needs `rules_version = '2'` and an `allow list` (or `allow read`) rule. With version 1 the call fails with the message `Listing objects in a bucket is disallowed for rules_version = "1"`.
- `listAll()` keeps all results in memory and may not be consistent if files change meanwhile. Use `list()` for large folders.
- `allow read` includes `list`, so it also exposes the names of all files at that level. Grant `get` alone if clients need no listing.
- The sample path `files/uid` stands for a folder per user. Rules should compare that segment with `request.auth.uid`.
- Source: https://firebase.google.com/docs/storage/security/core-syntax (`get` and `list`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/web/list-files (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Core syntax of the rules](./security-core-syntax.md)
- [Create references](./web-create-reference.md)
