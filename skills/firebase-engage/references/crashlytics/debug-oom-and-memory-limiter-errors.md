---
source: https://firebase.google.com/docs/crashlytics/debug-oom-and-memory-limiter-errors
---

# Debug out-of-memory and Memory Limiter errors

Android 17+ only: collect heap dumps of memory-limit terminations with the Firebase CLI and analyze them.

## Signature / Usage

Enable collection for an app (Blaze plan, creates a Cloud Storage bucket in your project):

```bash
firebase crashlytics:heapdumps:enable
```

List and download heap dumps with the Android CLI:

Adapted (not in the official docs): the placeholders are quoted, because the shell treats a bare `<` as a redirection.

```bash
android signals context --firebase-project="<PROJECT_ID>"
android signals heaps list --firebase-app="<FIREBASE_APP_ID>" --kind=all --limit=20
android signals heaps describe --firebase-app="<FIREBASE_APP_ID>" "<HEAP_ID>"
android signals heaps download --firebase-app="<FIREBASE_APP_ID>" --output=./heap_dumps "<HEAP_ID>"
```

Find the dominant retained objects in Perfetto `trace_processor` (v58.3+):

```sql
INCLUDE PERFETTO MODULE android.memory.heap_graph.dominator_tree;

SELECT d.id AS obj_id,
       COALESCE(c.deobfuscated_name, c.name) AS class_name,
       o.self_size,
       d.dominated_size_bytes,
       d.dominated_obj_count,
       d.depth
FROM heap_graph_dominator_tree d
JOIN heap_graph_object o ON d.id = o.id
JOIN heap_graph_class c ON o.type_id = c.id
ORDER BY d.dominated_size_bytes DESC
LIMIT 25;
```

## Options / Props

| Command (`firebase-tools` 16.0.1) | Purpose | Options |
| --- | --- | --- |
| `crashlytics:heapdumps:enable` | Create the bucket and start collection | `--app`, `--location`, `--force` |
| `crashlytics:heapdumps:status` | Show the state and the bucket | `--app` |
| `crashlytics:heapdumps:disable` | Stop collection | `--app` |

| Issue type | Cause |
| --- | --- |
| Out of Memory exception | The managed Java or Kotlin heap is exhausted |
| Memory Limiter Kill | The total memory of the app exceeds the per-app limit of Android |

| Action | Roles |
| --- | --- |
| Create the bucket | Owner, or Storage Admin |
| Enable or disable collection | Owner, Editor, Firebase Admin, or Crashlytics Admin |
| View or download heap dumps | Owner, Editor, or Crashlytics Viewer plus Storage Object Viewer |

## Notes

- Requirements: Crashlytics Android SDK 21.1.1+ (BoM 35.3.0+), Android 17+ (API 37+), Firebase CLI 15.37.0+. Readable class names need the Crashlytics Gradle plugin 3.0.8+ and uploaded mapping files.
- Heap dump collection is a preview; the official page links a form to request access.
- Default bucket: `firebasecrashlytics-heap-dumps-<app_hash>` in `us-east1`, 90-day deletion rule, standard Cloud Storage rates.
- Heap dumps are snapshots of app memory and can contain user data. Restrict bucket access and disclose the collection to your users.
- After you disable collection, devices can keep sending for up to 24 hours; incoming uploads are dropped.
- `<HEAP_ID>` needs the form `firebase/<session_id>`, as `android signals heaps list` prints it.
- Not every event has a heap dump: Android limits the capture rate, and the upload waits for the next start on an unmetered network.
- A small managed heap in a Memory Limiter Kill points to native memory, which the dump does not contain.
- Source: https://firebase.google.com/docs/crashlytics/debug-oom-and-memory-limiter-errors (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [ANR errors](./debug-anr-errors.md)
- [Customize crash reports](./customize-crash-reports.md)
