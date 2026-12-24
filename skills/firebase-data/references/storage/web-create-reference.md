---
source: https://firebase.google.com/docs/storage/web/create-reference
---

# Create references (Web)

A reference points to a file or to a level of the path hierarchy. References are lightweight and reusable.

## Signature / Usage

```js
import { getStorage, ref } from "firebase/storage";

const storage = getStorage();

// Points to the root reference
const storageRef = ref(storage);

// Points to 'images'
const imagesRef = ref(storageRef, 'images');

// Points to 'images/space.jpg'
// Note that you can use variables to create child values
const fileName = 'space.jpg';
const spaceRef = ref(imagesRef, fileName);

// File path is 'images/space.jpg'
const path = spaceRef.fullPath;

// File name is 'space.jpg'
const name = spaceRef.name;

// Points to 'images'
const imagesRefAgain = spaceRef.parent;
```

A path can also be given at once, and references can be chained:

```js
import { getStorage, ref } from "firebase/storage";

const storage = getStorage();
const spaceRef = ref(storage, 'images/space.jpg');

// References can be chained together multiple times
const earthRef = ref(spaceRef.parent, 'earth.jpg');
// earthRef points to 'images/earth.jpg'

// nullRef is null, since the parent of root is null
const nullRef = spaceRef.root.parent;
```

## Options / Props

| Member | Meaning |
| --- | --- |
| `ref(storage)` | Root of the bucket |
| `ref(storage, path)` / `ref(reference, path)` | Location below the root / below a reference |
| `parent` | One level up; `null` for the root |
| `root` | Root of the bucket |
| `fullPath` | Full path of the file |
| `name` | Last segment of the path |
| `bucket` | Name of the bucket |

## Notes

- `fullPath` must be 1 to 1,024 bytes in UTF-8, without carriage return or line feed.
- Avoid `#`, `[`, `]`, `*` and `?` in names. They do not work well with Realtime Database and `gcloud storage`.
- The bucket contains only files. A "folder" is a common prefix of file names.
- If a name comes from a user, do not use it as a path without checks. Generate the file name and put the user ID in the path, so that the rules can check it.
- Source: https://firebase.google.com/docs/storage/web/create-reference (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Upload files](./web-upload-files.md)
- [Download files](./web-download-files.md)
- [Rule conditions](./security-rules-conditions.md)
